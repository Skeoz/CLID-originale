/* CLID - helps for choosing in the pages: trees of tags, + and − buttons, tag checkboxes, new tags of a book,
   fields where people (authors, curators, translators) and books are chosen, periods of use, questions in
   a window, information about the application, passwords that can be shown. Every check is done again by the
   server. */
"use strict";

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".tree-toggle").forEach(initToggle);
  document.querySelectorAll("[data-tag-search]").forEach(initTagSearch);
  document.querySelectorAll("[data-kind-switch]").forEach(initKindSwitch);
  document.querySelectorAll("[data-tag-checks]").forEach(initTagChecks);
  document.querySelectorAll("[data-picker]").forEach(initPicker);
  document.querySelectorAll("dialog[data-new-data]").forEach(initNewData);
  document.querySelectorAll("[data-periods]").forEach(initPeriods);
  document.querySelectorAll("[data-range]").forEach(initRange);
  document.querySelectorAll("[data-password-toggle]").forEach(initPasswordToggle);
  document.querySelectorAll("dialog[data-modal]").forEach(initModal);
  document.querySelectorAll("[data-open-info]").forEach(initInfo);
  closeMenusOnOutsideClick();
});

function normalize(text) {
  return text.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
}

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

/* --- Trees: the triangle opens and closes the sub-tags ------------------------------------- */

function setOpen(button, open) {
  const list = button.closest("li").querySelector(":scope > .tree-children");
  if (!list) return;
  list.hidden = !open;
  button.setAttribute("aria-expanded", open ? "true" : "false");
}

function initToggle(button) {
  button.addEventListener("click", () => setOpen(button, button.getAttribute("aria-expanded") !== "true"));
}

/* Open the trees that contain a chosen tag, so that the choice can be seen. */
function openAncestors(node) {
  let list = node.closest(".tree-children");
  while (list) {
    const item = list.parentElement;
    const button = item.querySelector(":scope > .tree-row .tree-toggle");
    if (button) setOpen(button, true);
    list = item.parentElement.closest(".tree-children");
  }
}

/* --- Search by tag: + required, − forbidden ------------------------------------------------- */

function initTagSearch(form) {
  const state = new Map(); // tag id -> "+" or "-", in the order of the choices
  form.querySelectorAll("[data-hidden-inputs] input").forEach((input) => {
    state.set(input.value, input.name === "richiesto" ? "+" : "-");
  });
  const names = {};
  form.querySelectorAll(".tree-row").forEach((row) => { names[row.dataset.tagId] = row.dataset.tagName; });
  const inputs = form.querySelector("[data-hidden-inputs]");
  const line = form.querySelector("[data-selection]");

  function render() {
    // A tag under more super-tags appears more times: the choice is shown everywhere.
    form.querySelectorAll(".tree-row").forEach((row) => {
      const sign = state.get(row.dataset.tagId);
      row.classList.toggle("is-required", sign === "+");
      row.classList.toggle("is-forbidden", sign === "-");
      row.querySelectorAll(".pm").forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.sign === sign));
      });
    });
    inputs.replaceChildren();
    line.replaceChildren();
    state.forEach((sign, id) => {
      const input = element("input");
      input.type = "hidden";
      input.name = sign === "+" ? "richiesto" : "vietato";
      input.value = id;
      inputs.append(input);
      line.append(element("span", sign === "+" ? "sel sel-plus" : "sel sel-minus",
        (sign === "+" ? "+" : "−") + names[id]), " ");
    });
    if (state.size === 0) line.append(element("span", "muted", "nessun tag scelto"));
  }

  form.addEventListener("click", (event) => {
    const button = event.target.closest(".pm");
    if (!button) return;
    const id = button.closest(".tree-row").dataset.tagId;
    const same = state.get(id) === button.dataset.sign;
    state.delete(id); // + and − of the same tag exclude each other
    if (!same) state.set(id, button.dataset.sign);
    render();
  });
  form.querySelectorAll(".tree-row").forEach((row) => { if (state.has(row.dataset.tagId)) openAncestors(row); });
  render();
}

/* --- Trees with a checkbox for each tag ------------------------------------------------------- */

function initTagChecks(box) {
  const line = box.querySelector("[data-chosen]");
  const emptyText = line ? line.dataset.empty : "";
  const newTags = box.querySelector("[data-new-tags]"); // the new tags of a book (RF-15), if there can be some

  function render() {
    const chosen = [];
    const seen = new Set();
    box.querySelectorAll("input.tag-check").forEach((check) => {
      const row = check.closest(".tree-row");
      row.classList.toggle("is-checked", check.checked);
      if (check.checked && !seen.has(check.value)) {
        seen.add(check.value);
        chosen.push(row);
      }
    });
    if (!line) return;
    line.replaceChildren();
    chosen.forEach((row) => {
      const kind = row.dataset.tagKind === "argomento" ? "tag tag-topic" : "tag tag-level";
      line.append(element("span", kind, row.dataset.tagName), " ");
    });
    if (!chosen.length && !(newTags && newTags.children.length)) line.append(element("span", "muted", emptyText));
  }

  box.addEventListener("click", (event) => {
    const button = event.target.closest("[data-remove-tag]");
    if (!button) return;
    button.closest(".new-tag-chip").remove();
    render();
  });
  box.addEventListener("tags-changed", render); // a new tag was added (initNewData)
  const form = box.closest("form");
  if (form) form.addEventListener("reset", () => setTimeout(render)); // the window «Nuovo tag» opened again
  box.addEventListener("change", (event) => {
    const check = event.target.closest("input.tag-check");
    if (!check) return;
    box.querySelectorAll(`input.tag-check[value="${CSS.escape(check.value)}"]`).forEach((other) => {
      other.checked = check.checked;
    });
    render();
  });
  box.querySelectorAll("input.tag-check:checked").forEach(openAncestors);
  render();
}

/* New tag: only the super-tags of the chosen kind can be chosen. */
function initKindSwitch(form) {
  function apply() {
    const chosen = form.querySelector('input[name="kind"]:checked');
    form.querySelectorAll(".tag-block").forEach((block) => {
      const hide = Boolean(chosen) && block.dataset.kind !== chosen.value;
      block.hidden = hide;
      if (hide) {
        block.querySelectorAll("input.tag-check:checked").forEach((check) => {
          check.checked = false;
          check.dispatchEvent(new Event("change", { bubbles: true }));
        });
      }
    });
  }
  form.querySelectorAll('input[name="kind"]').forEach((radio) => radio.addEventListener("change", apply));
  form.addEventListener("reset", () => setTimeout(apply)); // the window «Nuovo tag» opened again
  apply();
}

/* --- Fields where the user writes and chooses a person (author, curator, translator) or a book ----- */

function initPicker(picker) {
  const options = JSON.parse(picker.querySelector(".picker-options").textContent);
  const name = picker.dataset.name;
  const multiple = picker.dataset.multiple === "true";
  const ordered = picker.dataset.ordered === "true";
  const chosenList = picker.querySelector(".picker-chosen");
  const input = picker.querySelector(".picker-input");
  const list = picker.querySelector(".picker-list");
  let matches = [];
  let active = -1;

  const chosenIds = () => Array.from(chosenList.querySelectorAll('input[type="hidden"]'), (hidden) => hidden.value);

  function chipButton(text, label, move) {
    const button = element("button", "chip-btn", text);
    button.type = "button";
    button.setAttribute("aria-label", label);
    if (move) button.dataset.move = move;
    else button.dataset.remove = "";
    return button;
  }

  function addChip(option) {
    const item = element("li", "chip");
    item.dataset.id = option.id;
    const hidden = element("input");
    hidden.type = "hidden";
    hidden.name = name;
    hidden.value = option.id;
    item.append(element("span", "chip-label", option.label), hidden);
    if (ordered) item.append(chipButton("↑", "Sposta prima", "up"), chipButton("↓", "Sposta dopo", "down"));
    item.append(chipButton("×", "Togli", null));
    chosenList.append(item);
  }

  function closeList() {
    list.hidden = true;
    input.setAttribute("aria-expanded", "false");
  }

  function showMatches() {
    const text = normalize(input.value.trim());
    const taken = new Set(chosenIds());
    matches = text ? options.filter((option) => !taken.has(String(option.id)) && normalize(option.label).includes(text))
      .slice(0, 12) : [];
    active = matches.length ? 0 : -1;
    list.replaceChildren();
    matches.forEach((option, index) => {
      const item = element("li", "", option.label);
      item.setAttribute("role", "option");
      item.setAttribute("aria-selected", String(index === active));
      item.addEventListener("mousedown", (event) => {
        event.preventDefault();
        choose(option);
      });
      list.append(item);
    });
    if (text && !matches.length) list.append(element("li", "empty", "Nessun risultato"));
    list.hidden = !text;
    input.setAttribute("aria-expanded", String(!list.hidden));
  }

  function updateInput() {
    input.hidden = !multiple && chosenIds().length > 0; // only one book can be chosen
  }

  function choose(option) {
    if (!chosenIds().includes(String(option.id))) addChip(option); // the same one counts once
    input.value = "";
    closeList();
    updateInput();
    if (!input.hidden) input.focus();
  }
  picker.choose = choose; // also for the new people (initNewData)
  // A new person of the book can be chosen also in the other roles (initNewData).
  picker.addOption = (option) => {
    if (!options.some((other) => String(other.id) === String(option.id))) options.push(option);
  };

  input.addEventListener("input", showMatches);
  input.addEventListener("blur", closeList);
  input.addEventListener("keydown", (event) => {
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      if (!matches.length) return;
      event.preventDefault();
      active = (active + (event.key === "ArrowDown" ? 1 : matches.length - 1)) % matches.length;
      list.querySelectorAll("li").forEach((item, index) => item.setAttribute("aria-selected", String(index === active)));
    } else if (event.key === "Enter") {
      event.preventDefault(); // Enter chooses, it does not send the form
      if (active >= 0 && matches[active]) choose(matches[active]);
    } else if (event.key === "Escape") {
      closeList();
    }
  });
  chosenList.addEventListener("click", (event) => {
    const button = event.target.closest(".chip-btn");
    if (!button) return;
    const item = button.closest(".chip");
    if (button.dataset.move === "up" && item.previousElementSibling) {
      item.previousElementSibling.before(item);
    } else if (button.dataset.move === "down" && item.nextElementSibling) {
      item.nextElementSibling.after(item);
    } else if ("remove" in button.dataset) {
      item.remove();
      updateInput();
      if (!input.hidden) input.focus();
    }
  });
  updateInput();
}

/* --- New data of a book (RF-15): a person (author, curator or translator), a publisher, a location, a donor or
   a tag, written in a window, checked by the server and chosen in the form ------------------------------ */

function newTagChip(option) {
  const chip = element("span", "new-tag-chip");
  chip.dataset.id = option.id;
  const hidden = element("input");
  hidden.type = "hidden";
  hidden.name = "tag";
  hidden.value = option.id;
  const button = element("button", "chip-btn", "×");
  button.type = "button";
  button.dataset.removeTag = "";
  button.setAttribute("aria-label", `Togli ${option.label}`);
  chip.append(element("span", option.kind === "argomento" ? "tag tag-topic" : "tag tag-level", option.label), hidden,
    button);
  return chip;
}

function initNewData(dialog) {
  const form = dialog.querySelector("form");
  // the field of the authors (curators...), a select, or the new tags among the chosen tags
  const target = document.querySelector(dialog.dataset.target);
  const isPicker = target.matches("[data-picker]");
  const isTags = target.matches("[data-new-tags]");
  // the fields of the authors, curators and translators: their new people are checked together
  const people = target.matches("[data-people]") ? Array.from(document.querySelectorAll("[data-picker][data-people]")) : [];
  // where the other new data of the same kind are: they are sent as "altro" and checked together
  const others = isTags ? [target] : people;
  const openButton = document.querySelector(`[data-open-new][aria-controls="${dialog.id}"]`);
  const warning = dialog.querySelector("[data-warning]");
  const submit = form.querySelector('button[type="submit"]');
  const submitText = submit.textContent;
  const csrf = document.querySelector('input[name="csrf_token"]').value;
  let proceed = false; // the user has seen the warning about similar data and goes on

  function showErrors(errors) {
    form.querySelectorAll("[data-error]").forEach((line) => {
      const message = errors[line.dataset.error];
      line.textContent = message || "";
      line.hidden = !message;
      const field = line.closest(".field");
      if (field) field.classList.toggle("has-error", Boolean(message));
    });
  }

  function restart() {
    proceed = false;
    warning.hidden = true;
    submit.textContent = submitText;
    showErrors({});
  }

  function choose(option) {
    if (isTags) {
      if (!Array.from(target.children).some((chip) => chip.dataset.id === String(option.id))) {
        target.append(newTagChip(option)); // the same new tag counts once
      }
      target.closest("[data-tag-checks]").dispatchEvent(new Event("tags-changed"));
      return;
    }
    if (isPicker) {
      people.forEach((picker) => picker.addOption(option)); // to choose it also in the other roles of the book
      target.choose(option);
      return;
    }
    // In a select the new item takes the place of the new one chosen before, if there is one.
    target.querySelectorAll("option[data-new]").forEach((old) => old.remove());
    const item = element("option", "", option.label);
    item.value = option.id;
    item.dataset.new = "";
    target.append(item);
    target.value = option.id;
  }

  openButton.hidden = false;
  openButton.addEventListener("click", () => {
    form.reset();
    restart();
    dialog.showModal();
  });
  dialog.querySelector("[data-cancel]").addEventListener("click", () => dialog.close());
  form.addEventListener("input", restart); // changed data are checked again
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const body = new FormData(form);
    body.append("csrf_token", csrf);
    // the other new people of the book, in any role (or the other new tags): they are checked together
    others.forEach((box) => {
      box.querySelectorAll('input[type="hidden"]').forEach((hidden) => {
        if (hidden.value.startsWith("nuovo:")) body.append("altro", hidden.value);
      });
    });
    if (proceed) body.append("azione", "prosegui");
    let answer;
    try {
      const response = await fetch(dialog.dataset.url, { method: "POST", body, credentials: "same-origin" });
      answer = await response.json();
    } catch (error) {
      answer = { errors: { general: "Non è stato possibile controllare i dati: riprova." } };
    }
    if (answer.option) {
      choose(answer.option);
      dialog.close();
    } else if (answer.warning) {
      warning.textContent = answer.warning;
      warning.hidden = false;
      proceed = true;
      submit.textContent = "Prosegui";
    } else {
      showErrors(answer.errors || {});
    }
  });
}

/* --- Periods of use: add and remove rows ---------------------------------------------------- */

function initPeriods(box) {
  const rows = box.querySelector(".period-rows");
  const template = box.querySelector("template");
  box.querySelector("[data-add-period]").addEventListener("click", () => {
    rows.append(template.content.cloneNode(true));
  });
  rows.addEventListener("click", (event) => {
    const button = event.target.closest("[data-remove-period]");
    if (button) button.closest(".period-row").remove();
  });
}

/* --- Questions in a window in front of the page (pop-up) ------------------------------------------ */

/* The page below cannot be used until the user answers; the Esc key is the same as «Annulla». */
function initModal(dialog) {
  dialog.addEventListener("cancel", (event) => {
    event.preventDefault();
    dialog.querySelector("[data-modal-cancel]").click();
  });
  dialog.showModal();
}

/* --- Information about the application (RF-44): the «i» button opens a window in front of the page;
   «Chiudi» and the Esc key (the browser does it) close it --------------------------------------------- */

function initInfo(button) {
  const dialog = document.getElementById(button.getAttribute("aria-controls"));
  button.hidden = false;
  button.addEventListener("click", () => {
    dialog.showModal();
    dialog.querySelector(".info-body").scrollTop = 0; // always from the beginning
  });
  dialog.querySelector("[data-close-info]").addEventListener("click", () => dialog.close());
}

/* --- Password fields: «Mostra» shows what is written, «Nascondi» hides it again ---------------------- */

/* --- Condition on a number (search by conditions): only the values that the chosen condition needs ------- */

function initRange(row) {
  const select = row.querySelector("select");
  const first = row.querySelectorAll("[data-range-first]");
  const second = row.querySelectorAll("[data-range-second]");

  function show(elements, visible) {
    elements.forEach((item) => {
      item.hidden = !visible;
      if (item.matches("input")) item.disabled = !visible;  // a hidden value is not sent
    });
  }

  function apply(atStart) {
    const operator = select.value;
    // at the start a value already written stays visible, so that its error message can be understood
    const written = (items) => atStart && Array.from(items).some((item) => item.matches("input") && item.value !== "");
    const showSecond = operator === "tra" || written(second);
    show(first, operator !== "" || written(first) || showSecond);
    show(second, showSecond);
    row.classList.toggle("only-first", !showSecond);
  }

  select.addEventListener("change", () => apply(false));
  apply(true);
}

function initPasswordToggle(button) {
  const input = document.getElementById(button.getAttribute("aria-controls"));

  function show(visible) {
    input.type = visible ? "text" : "password";
    button.textContent = visible ? "Nascondi" : "Mostra";
    button.setAttribute("aria-label", visible ? "Nascondi la password" : "Mostra la password");
  }

  button.hidden = false;
  button.addEventListener("click", () => show(input.type === "password"));
  // Hidden again when the form is sent, so that the browser does not keep it among the texts written in forms.
  input.form.addEventListener("submit", () => show(false));
}

/* --- Drop-down menus (account, filter) close when clicking elsewhere ----------------------------- */

function closeMenusOnOutsideClick() {
  document.addEventListener("click", (event) => {
    document.querySelectorAll("details.account-menu[open], details.filter-menu[open]").forEach((menu) => {
      if (!menu.contains(event.target)) menu.open = false;
    });
  });
}
