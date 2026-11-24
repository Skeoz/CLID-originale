"""Tags and their hierarchy (section 2.4, RT-01..RT-04)."""
from collections import defaultdict

from clid.text import clean_line, int_list, sort_key

KINDS = ["argomento", "tipo di istruzione"]
KIND_WITH_ARTICLE = {"argomento": "un argomento", "tipo di istruzione": "un tipo di istruzione"}
NEW_TAG = 0  # id of a tag that is not saved yet


class Hierarchy:
    """All the tags with their super-tags, in memory."""

    def __init__(self, tags, parents):
        self.tags = tags  # id -> {"id", "name", "kind"}
        self.parents = {tag_id: set(parents.get(tag_id, ())) for tag_id in tags}
        self.children = defaultdict(set)
        for tag_id, parent_ids in self.parents.items():
            for parent_id in parent_ids:
                self.children[parent_id].add(tag_id)

    def sorted_ids(self, ids):
        return sorted(ids, key=lambda tag_id: sort_key(self.tags[tag_id]["name"]))

    def descendants(self, tag_id):
        """Sub-tags, their sub-tags and so on."""
        found, to_visit = set(), [tag_id]
        while to_visit:
            for child in self.children[to_visit.pop()]:
                if child not in found:
                    found.add(child)
                    to_visit.append(child)
        return found

    def covered(self, tag_id):
        """A book falls within a tag if it has the tag or one of its descendants."""
        return {tag_id} | self.descendants(tag_id)

    def changed(self, tag_id, name=None, kind=None, parents=None):
        """A copy of the hierarchy with one tag added or changed, to check it before saving."""
        tags = {key: dict(tag) for key, tag in self.tags.items()}
        tag = tags.setdefault(tag_id, {"id": tag_id, "name": name, "kind": kind})
        if name is not None:
            tag["name"] = name
        if kind is not None:
            tag["kind"] = kind
        all_parents = {key: set(value) for key, value in self.parents.items()}
        if parents is not None:
            all_parents[tag_id] = set(parents)
        return Hierarchy(tags, all_parents)

    def errors(self):
        """Messages for each rule of a well-formed hierarchy that is not respected."""
        messages = []
        by_name = defaultdict(int)
        for tag in self.tags.values():
            by_name[tag["name"]] += 1
        messages += [f"Esiste già un tag con il nome «{name}»." for name, count in by_name.items() if count > 1]
        for tag_id, parent_ids in self.parents.items():
            tag = self.tags[tag_id]
            for parent_id in self.sorted_ids(parent_ids & self.tags.keys()):
                parent = self.tags[parent_id]
                if parent["kind"] != tag["kind"]:
                    messages.append(
                        f"Un tag deve essere dello stesso tipo dei suoi super-tag: «{tag['name']}» è "
                        f"{KIND_WITH_ARTICLE[tag['kind']]}, «{parent['name']}» è {KIND_WITH_ARTICLE[parent['kind']]}.")
        in_cycle = [tag["name"] for tag_id, tag in self.tags.items() if tag_id in self.descendants(tag_id)]
        if in_cycle:
            names = ", ".join(f"«{name}»" for name in sorted(in_cycle, key=sort_key))
            messages.append(f"Un tag non può essere discendente di sé stesso: lo diventerebbe {names}.")
        return messages

    def forest(self):
        """For each kind, the trees of tags in alphabetical order, from the tags without super-tags.
        A tag with more super-tags appears under each of them ("also_under" lists the others)."""
        def build(tag_id, via, path):
            tag = self.tags[tag_id]
            others = [self.tags[p]["name"] for p in self.sorted_ids(self.parents[tag_id] & self.tags.keys())
                      if p != via]
            children = [] if tag_id in path else [build(child, tag_id, path | {tag_id})
                                                  for child in self.sorted_ids(self.children[tag_id])]
            return {"id": tag_id, "name": tag["name"], "kind": tag["kind"], "also_under": others,
                    "children": children}

        roots = self.sorted_ids(tag_id for tag_id in self.tags if not self.parents[tag_id])
        return {kind: [build(tag_id, None, frozenset()) for tag_id in roots if self.tags[tag_id]["kind"] == kind]
                for kind in KINDS}


def load(db):
    tags = {row["id"]: {"id": row["id"], "name": row["name"], "kind": row["kind"]}
            for row in db.execute("SELECT id, name, kind FROM tags")}
    parents = defaultdict(set)
    for row in db.execute("SELECT tag_id, parent_id FROM tag_parents"):
        parents[row["tag_id"]].add(row["parent_id"])
    return Hierarchy(tags, parents)


def get_tag(db, tag_id):
    return db.execute("SELECT * FROM tags WHERE id = ?", (tag_id,)).fetchone()


def book_counts(db):
    return {row["tag_id"]: row["books"]
            for row in db.execute("SELECT tag_id, COUNT(*) AS books FROM book_tags GROUP BY tag_id")}


# --- Checks ---------------------------------------------------------------------------

def clean_new(values):
    """The data of a new tag as they are saved: name, kind and super-tags (ids, in increasing order)."""
    kind, parents = values.get("kind"), values.get("parents")
    return {"name": clean_line(str(values.get("name") or "")), "kind": kind if kind in KINDS else "",
            "parents": sorted(int_list(parents if isinstance(parents, list) else []))}


def validate_new(db, values, others=()):
    """A new tag (RT-01): name, kind and super-tags among the existing tags. `others` are the other new tags of the
    same book (RF-15), that will be inserted with it: they cannot have the same name (one with the same data is the
    same tag)."""
    data = clean_new(values)
    name, kind, parents = data["name"], data["kind"], data["parents"]
    errors = {}
    hierarchy = load(db)
    if not name:
        errors["name"] = "Scrivi il nome."
    elif (any(tag["name"] == name for tag in hierarchy.tags.values())
          or any(other["name"] == name for other in others if other != data)):
        errors["name"] = "Esiste già un tag con questo nome."
    if kind not in KINDS:
        errors["kind"] = "Scegli il tipo."
    if set(parents) - hierarchy.tags.keys():
        errors["parents"] = "Un super-tag scelto non esiste più."
    if not errors:
        problems = hierarchy.changed(NEW_TAG, name=name, kind=kind, parents=parents).errors()
        if problems:
            errors["parents"] = " ".join(problems)
    return data, errors


def validate_rename(db, tag_id, value):
    """RT-02: (new name, error message or None)."""
    name = clean_line(value)
    hierarchy = load(db)
    if not name:
        return name, "Scrivi il nome."
    if any(tag["name"] == name and other_id != tag_id for other_id, tag in hierarchy.tags.items()):
        return name, "Esiste già un tag con questo nome."
    problems = hierarchy.changed(tag_id, name=name).errors()
    return name, " ".join(problems) or None


def validate_parents(db, tag_id, values):
    """RT-03: (new super-tags, error message or None)."""
    parents = int_list(values)
    hierarchy = load(db)
    if set(parents) - hierarchy.tags.keys():
        return parents, "Un super-tag scelto non esiste più."
    problems = hierarchy.changed(tag_id, parents=parents).errors()
    return hierarchy.sorted_ids(parents), " ".join(problems) or None


def delete_error(db, tag_id):
    """RT-04: a tag can be deleted only if no book has it and it has no sub-tags."""
    tag = get_tag(db, tag_id)
    books = db.execute("SELECT COUNT(*) FROM book_tags WHERE tag_id = ?", (tag_id,)).fetchone()[0]
    if books:
        return f"Il tag «{tag['name']}» non può essere eliminato: è assegnato a {books} " \
               f"{'libro' if books == 1 else 'libri'}."
    if db.execute("SELECT 1 FROM tag_parents WHERE parent_id = ?", (tag_id,)).fetchone():
        return f"Il tag «{tag['name']}» non può essere eliminato: ha dei sotto-tag."
    return None


# --- Changes --------------------------------------------------------------------------

def insert(db, data):
    tag_id = db.execute("INSERT INTO tags (name, kind) VALUES (?, ?)", (data["name"], data["kind"])).lastrowid
    set_parents(db, tag_id, data["parents"])
    return tag_id


def rename(db, tag_id, name):
    db.execute("UPDATE tags SET name = ? WHERE id = ?", (name, tag_id))


def set_parents(db, tag_id, parent_ids):
    db.execute("DELETE FROM tag_parents WHERE tag_id = ?", (tag_id,))
    db.executemany("INSERT INTO tag_parents (tag_id, parent_id) VALUES (?, ?)",
                   [(tag_id, parent_id) for parent_id in parent_ids])


def delete(db, tag_id):
    db.execute("DELETE FROM tags WHERE id = ?", (tag_id,))
