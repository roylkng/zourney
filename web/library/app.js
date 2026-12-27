"use strict";

// Source strings are always text nodes. No source or query data becomes HTML.
const $ = (id) => document.getElementById(id);
const state = {mode: "library", work: null, works: [], kind: "passage", selected: null, translationSourceId: "",
  workOffset: 0, passageOffset: 0, searchOffset: 0, assertionOffset: 0, generation: 0, detailGeneration: 0, listGeneration: 0,
  workListGeneration: 0, searchGeneration: 0, assertionGeneration: 0};
const number = (value) => Number(value || 0).toLocaleString();
const readable = (value) => String(value || "").replaceAll("_", " ");
const asText = (value) => typeof value === "string" ? value : JSON.stringify(value, null, 2);
const array = (value) => value == null ? [] : Array.isArray(value) ? value : [value];
const recordEndpoint = (kind) => ({passage: "/api/passages", source_view: "/api/source-views", translation: "/api/translations"})[kind];
const recordLabel = (kind) => ({passage: "structured passage", source_view: "whole-source view", translation: "English translation"})[kind];

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = String(text);
  return node;
}
function add(parent, ...children) {
  for (const child of children.flat()) if (child) parent.append(child);
  return parent;
}
function clear(node) { node.replaceChildren(); return node; }
function paragraph(text, className = "") { return element("p", className, asText(text)); }
function badge(text, type = "") { return element("span", `badge ${type}`, text); }
function action(text, fn, className = "secondary") {
  const button = element("button", className, text);
  button.type = "button";
  button.addEventListener("click", () => Promise.resolve(fn()).catch(showError));
  return button;
}
function link(label, href) {
  const node = element("a", "", label);
  try {
    const url = new URL(href, location.origin);
    if (!["http:", "https:"].includes(url.protocol)) return element("span", "", label);
    if (url.origin !== location.origin) { node.target = "_blank"; node.rel = "noopener noreferrer"; }
    node.href = url.href;
  } catch { return element("span", "", label); }
  return node;
}
function details(title, ...content) { return add(element("details"), element("summary", "", title), ...content); }
function list(values, className = "") {
  const node = element("ul", className);
  for (const value of array(values)) add(node, element("li", "", asText(value)));
  return node;
}
function tell(message, error = false) {
  $("notice").textContent = message;
  $("notice").classList.toggle("error", error);
}
function showError(error) { tell(error.message || String(error), true); }
async function api(path, params = {}) {
  const query = new URLSearchParams(Object.entries(params).filter(([, value]) => value !== "" && value != null));
  const response = await fetch(path + (query.size ? `?${query}` : ""), {headers: {Accept: "application/json"}});
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || `Request failed (${response.status})`);
  return result;
}
function setMode(mode) {
  state.mode = mode;
  for (const name of ["library", "search", "knowledge"]) $(name + "-panel").hidden = name !== mode;
  for (const button of document.querySelectorAll("[data-mode]")) {
    const active = button.dataset.mode === mode;
    button.classList.toggle("active", active);
    button.setAttribute("aria-pressed", String(active));
  }
}
function routeHash(values, replace = false) {
  const fragment = new URLSearchParams(values).toString();
  const target = "#" + fragment;
  if (location.hash !== target) history[replace ? "replaceState" : "pushState"](null, "", target);
}
function pager(target, page, callback) {
  clear(target);
  if (!page.total) return;
  const previous = action("Previous", () => callback(Math.max(0, page.offset - page.limit)));
  const next = action("Next", () => callback(page.offset + page.limit));
  previous.disabled = page.offset === 0;
  next.disabled = !page.has_more;
  add(target, previous, element("span", "", `${number(page.offset + 1)}–${number(page.offset + page.items.length)} of ${number(page.total)}`), next);
}
function renderCounts(meta) {
  const values = [
    ["Structured records", meta.counts.structured_passages, ""],
    ["Source views", meta.counts.source_views, ""],
    ["English records", meta.counts.translation_records, ""],
    ["Catalogue records", meta.counts.works, ""],
    ["First passes", meta.counts.word_studies, "study-count"],
    ["Reading drafts", meta.counts.word_drafts, ""],
    ["Source-token studies", meta.counts.source_token_studies, "study-count"],
    ["Narrative studies", meta.counts.narrative_studies, "study-count"],
    ["Independent reviews", meta.counts.independent_reviews, "study-count"]
  ];
  clear($("counts"));
  for (const [label, value, className] of values) add($("counts"), add(element("div", className), element("dt", "", label), element("dd", "", number(value))));
  $("index-status").textContent = `Index as of ${meta.as_of || "the current archive"}. ${number(meta.canonical_input_files)} canonical input files. ${meta.fts5 ? "FTS5 literal-term search" : "Literal substring search"}. Fingerprint: ${meta.fingerprint.slice(0, 16)}.`;
}
function workSubtitle(work) {
  const translations = work.translation_count ? ` · ${number(work.translation_count)} English records` : "";
  if (work.passage_count) return `${number(work.passage_count)} source records${translations}${work.reading_count ? ` · ${number(work.reading_count)} first passes` : ""}${work.token_ledger_count ? ` · ${number(work.token_ledger_count)} source-token studies` : ""}${work.narrative_count ? ` · ${number(work.narrative_count)} narrative studies` : ""}`;
  if (work.source_view_count) return `${number(work.source_view_count)} whole-source view${work.source_view_count === 1 ? "" : "s"}${translations} · segmentation pending`;
  if (work.translation_count) return `${number(work.translation_count)} English translation records · Sanskrit witness ${work.acquired_source_count ? "acquired" : "not acquired"}`;
  return work.acquired_source_count ? "Witness acquired · segmentation pending" : "Catalogue record · source not acquired";
}
function renderWorkList(page) {
  clear($("work-list"));
  $("work-count").textContent = `${number(page.total)} records`;
  for (const work of page.items) {
    const button = action("", () => selectWork(work.id, {kind: $("availability-filter").value === "translation" && work.translation_count ? "translation" : undefined}), "work-item");
    button.dataset.workId = work.id;
    button.classList.toggle("selected", state.work?.id === work.id);
    button.setAttribute("aria-current", state.work?.id === work.id ? "true" : "false");
    add(button, element("strong", "", work.title_iast || work.title), element("small", "", `${work.family} · ${workSubtitle(work)}`));
    add($("work-list"), button);
  }
  if (!page.items.length) add($("work-list"), paragraph("No catalogue records match these filters.", "empty"));
  pager($("work-pager"), page, loadWorks);
}
async function loadWorks(offset = 0) {
  const generation = ++state.workListGeneration;
  state.workOffset = offset;
  const page = await api("/api/works", {query: $("work-query").value.trim(), family: $("family-filter").value, available: $("availability-filter").value, offset, limit: 200});
  if (generation !== state.workListGeneration) return;
  renderWorkList(page);
}
function definition(entries) {
  const dl = element("dl");
  for (const [name, value] of entries) if (value != null && value !== "") add(dl, element("dt", "", name), element("dd", "", asText(value)));
  return dl;
}
function sourceEntry(source) {
  const node = element("section", "source-entry");
  add(node, element("h4", "", source.label || source.title || source.id));
  const urls = [["Source", source.url], ["Repository", source.repository], ["Reuse terms", source.license_url]];
  const links = element("p");
  for (const [label, url] of urls) if (url) add(links, link(label, url), document.createTextNode("  "));
  add(node, links, definition([["Source ID", source.id], ["Text layer", source.text_type], ["Language", source.language], ["Status", source.status], ["License", source.license], ["Text license", source.derived_text_license], ["Pinned revision", source.commit || source.revision_id || source.source_revision_id || source.source_version], ["Attribution", source.attribution]]));
  if (source.notes?.length) add(node, list(source.notes));
  if (source.warnings?.length) add(node, list(source.warnings));
  if (source.local_files?.length) {
    const files = element("div");
    for (const file of source.local_files) add(files, definition([["Snapshot", file.path], ["SHA-256", file.sha256], ["Bytes", file.bytes == null ? null : number(file.bytes)]]));
    add(node, details("Snapshot files and checksums", files));
  }
  add(node, details("Complete source-register record", element("pre", "record-json", JSON.stringify(source, null, 2))));
  return node;
}
function renderWork(work) {
  const node = clear($("work-detail"));
  const record = work.record;
  add(node, paragraph(work.family, "eyebrow"), element("h2", "", work.title_iast || work.title));
  add(node, paragraph(record.description || "", "description"));
  const badges = add(element("div", "badges"), badge(`${number(work.passage_count)} structured source records`), badge(`${number(work.source_view_count)} whole-source views`));
  if (work.translation_count) add(badges, badge(`${number(work.translation_count)} English translation records`));
  if (work.reading_count) add(badges, badge(`${number(work.reading_count)} first passes`, "study"));
  if (work.token_ledger_count) add(badges, badge(`${number(work.token_ledger_count)} source-token studies`, "study"));
  if (work.narrative_count) add(badges, badge(`${number(work.narrative_count)} narrative studies`, "study"));
  add(node, badges);
  if (work.translation_count) add(node, action("Read English translation", () => {
    ++state.detailGeneration;
    $("view-kind").value = "translation";
    return loadPassages(0, true);
  }));
  if (!work.reading_count && !work.narrative_count && !work.token_ledger_count) add(node, paragraph("No project reading is recorded for this work. Source availability does not imply study or understanding.", "study-note"));
  if (record.chronology) add(node, details("Dating and catalogue context", definition(Object.entries(record.chronology).map(([k, v]) => [readable(k), v])), definition([["Kind", record.kind], ["Veda association", array(record.veda_association).join(", ")]])));
  if (record.identity_notes?.length) add(node, details("Work identity and extent qualifications", list(record.identity_notes)));
  if (record.relationships?.length) {
    const relations = element("ul", "citation-list");
    for (const relation of record.relationships) {
      const item = element("li");
      const target = state.works.find((candidate) => candidate.id === relation.target_id);
      const targetLink = link(target?.title_iast || target?.title || relation.target_id, `#${new URLSearchParams({work: relation.target_id})}`);
      targetLink.addEventListener("click", (event) => { event.preventDefault(); selectWork(relation.target_id).catch(showError); });
      add(item, document.createTextNode(`${readable(relation.type)}: `), targetLink);
      if (relation.note) add(item, paragraph(relation.note, "study-note"));
      if (relation.source_url) add(item, link("Relationship source", relation.source_url));
      add(relations, item);
    }
    add(node, details("Relations to other works", relations));
  }
  if (record.sources?.length) add(node, details("Catalogue references", citations(record.sources)));
  if (work.sources.length) add(node, details(`Sources and reuse terms (${work.sources.length})`, add(element("div", "provenance"), work.sources.map(sourceEntry))));
  else add(node, paragraph("No acquired witness is linked to this catalogue record.", "study-note"));
  for (const button of document.querySelectorAll(".work-item")) {
    const selected = button.dataset.workId === work.id;
    button.classList.toggle("selected", selected);
    button.setAttribute("aria-current", selected ? "true" : "false");
  }
}
function selectTranslationEdition(sourceId = "") {
  const editions = state.work?.translation_editions || [];
  state.translationSourceId = editions.some((edition) => edition.source_id === sourceId) ? sourceId : editions[0]?.source_id || "";
  $("translation-edition").value = state.translationSourceId;
}
function renderTranslationEditions(work, sourceId = "") {
  clear($("translation-edition"));
  for (const edition of work.translation_editions || []) {
    add($("translation-edition"), new Option(`${edition.label} · ${number(edition.record_count)} records`, edition.source_id));
  }
  selectTranslationEdition(sourceId);
  $("translation-edition-controls").hidden = state.kind !== "translation";
}
async function selectWork(workId, options = {}) {
  const generation = ++state.generation;
  if (!options.preserveDetail) ++state.detailGeneration;
  tell("Loading the selected work…");
  setMode("library");
  const work = await api(`/api/works/${encodeURIComponent(workId)}`);
  if (generation !== state.generation) return;
  state.work = work;
  state.selected = null;
  state.passageOffset = 0;
  state.kind = options.kind || (work.passage_count ? "passage" : work.source_view_count ? "source_view" : "translation");
  $("view-kind").value = state.kind;
  $("view-kind").options[0].disabled = !work.passage_count;
  $("view-kind").options[1].disabled = !work.source_view_count;
  $("view-kind").options[2].disabled = !work.translation_count;
  $("study-filter").value = "all";
  $("study-filter").disabled = state.kind !== "passage";
  $("reading").hidden = true;
  renderWork(work);
  renderTranslationEditions(work, options.sourceId);
  $("passage-browser").hidden = !work.passage_count && !work.source_view_count && !work.translation_count;
  if (work.passage_count || work.source_view_count || work.translation_count) await loadPassages(0, options.openFirst !== false);
  else tell("Catalogue context is available. No source text or published translation has been indexed for this work.");
  if (generation === state.generation && options.openFirst !== false && !state.selected) routeHash({work: workId});
}
async function loadPassages(offset = 0, openFirst = false) {
  if (!state.work) return;
  state.passageOffset = offset;
  state.kind = $("view-kind").value;
  $("study-filter").disabled = state.kind !== "passage";
  $("translation-edition-controls").hidden = state.kind !== "translation";
  if (state.kind === "translation") selectTranslationEdition($("translation-edition").value);
  const generation = state.generation;
  const listGeneration = ++state.listGeneration;
  const workId = state.work.id;
  const kind = state.kind;
  const sourceId = kind === "translation" ? state.translationSourceId : null;
  const path = recordEndpoint(kind);
  const page = await api(path, {work_id: workId, source_id: sourceId, offset, limit: 20, study: kind === "passage" ? $("study-filter").value : null});
  if (generation !== state.generation || listGeneration !== state.listGeneration || kind !== state.kind || (kind === "translation" && sourceId !== state.translationSourceId)) return;
  clear($("passage-list"));
  $("passage-list-title").textContent = kind === "translation" ? "English translation records" : kind === "source_view" ? "Whole-source views" : "Structured passages";
  $("passage-count").textContent = `${number(page.total)} records${kind === "translation" ? " in this edition" : ""}`;
  for (const item of page.items) {
    const button = action(item.reference, () => openRecord(item.id, kind), "passage-button");
    button.dataset.passageId = item.id;
    button.classList.toggle("selected", state.selected === item.id);
    button.classList.toggle("studied", ["word_study", "narrative_study", "source_token_study"].includes(item.study_status));
    button.classList.toggle("warn", Boolean(item.has_warnings));
    button.title = kind === "translation" ? `${item.reference} · ${item.translator} · ${item.edition_title}` : `${item.id}${item.study_status ? ` · ${readable(item.study_status)}` : " · source view, not counted as a structured passage"}`;
    if (item.study_status === "word_draft") add(button, element("small", "edition-label", "Draft"));
    if (kind === "translation") add(button, element("small", "edition-label", item.translator));
    add($("passage-list"), button);
  }
  if (!page.items.length) add($("passage-list"), paragraph("No records match this selection.", "empty"));
  pager($("passage-pager"), page, (next) => loadPassages(next));
  tell(`Loaded ${page.items.length} record summaries. Source text is fetched only when you open a record.`);
  if (openFirst && page.items.length) await openRecord(page.items[0].id, kind);
}
function citations(refs) {
  const ul = element("ul", "citation-list");
  for (const ref of array(refs)) {
    const li = element("li");
    if (ref.url) add(li, link(ref.label || ref.url, ref.url));
    else li.textContent = asText(ref);
    add(ul, li);
  }
  return ul;
}
function wordTable(words) {
  const table = element("table");
  const head = element("thead");
  add(head, add(element("tr"), ["Word / source unit", "Morphology", "Meaning and alternatives"].map((text) => {
    const th = element("th", "", text); th.scope = "col"; return th;
  })));
  const body = element("tbody");
  for (const word of words) {
    const unit = array(word.source_pada_unit_position).join(", ");
    const first = add(element("td", "word"), element("span", "", word.surface || word.lemma || word.source_pada_unit), element("small", "", `Entry ${word.position} · source unit ${unit || "see source mapping"}`));
    if (word.lemma) add(first, element("small", "", `Lemma: ${word.lemma}`));
    if (word.source_pada_unit) add(first, element("small", "", `Source: ${word.source_pada_unit}`));
    const morphology = element("td", "grammar", asText(word.grammar));
    const meaning = add(element("td", "meaning"), paragraph(word.gloss));
    if (word.status === "uncertain") {
      add(meaning, badge("Uncertain", "warning"));
      if (word.uncertainty_reason) add(meaning, paragraph(word.uncertainty_reason, "study-note"));
    }
    if (word.alternatives?.length) add(meaning, details("Recorded alternatives", list(word.alternatives)));
    if (word.source_url) add(meaning, link("Source reference", word.source_url));
    add(body, add(element("tr"), first, morphology, meaning));
  }
  add(table, head, body);
  return add(element("div", "word-table-wrap"), table);
}
function renderStudy(study, narrative = false) {
  const node = element("section", "study-section");
  const record = study.record, document = study.document;
  const draft = !narrative && study.effective_status === "draft";
  add(node, paragraph(narrative ? "Narrative study · provisional" : draft ? "Draft · excluded from first passes" : "Word-by-word study · provisional", "eyebrow"));
  if (draft) {
    add(node, paragraph("This draft may repeat Sanskrit or contain incorrect grammar and unfinished English. Check the published sources before relying on it.", "study-note"),
      details("Inspect draft wording", paragraph(record.translation, "translation")));
  } else {
    add(node, element("h3", "", "Original project translation"), paragraph(record.translation, "translation"));
    const evidence = record.first_pass_evidence;
    if (evidence) add(node, element("h4", "", "Syntax and context"),
      paragraph(evidence.syntax), paragraph(evidence.context), paragraph(evidence.grammar_reference, "study-note"),
      element("h4", "", "Published comparison"), paragraph(evidence.quote),
      paragraph(evidence.translation_id, "study-note"), paragraph(evidence.comparison));
  }
  if (narrative) add(node, paragraph("This close reading explains the passage, but does not claim complete word-by-word source accounting or independent review.", "study-note"));
  else add(node, paragraph(`${number(record.words?.length)} teaching entries · ${number(record.source_pada_unit_count)} source Pada units. Counts describe this annotation system. Prepared study material does not record personal mastery.`, "study-note"));
  if (record.analysis?.length) add(node, element("h4", "", "Reading the passage"), list(record.analysis));
  if (record.notes?.length) add(node, element("h4", "", "Interpretive notes"), list(record.notes));
  if (record.key_terms?.length) add(node, details("Key terms and compounds", list(record.key_terms)));
  if (record.words?.length) add(node, details(`Word ledger (${record.words.length} entries)`, wordTable(record.words)));
  if (record.open_questions?.length) add(node, details("Unresolved questions", list(record.open_questions)));
  if (record.padapatha_reference) add(node, details("Separated source units and reading aid", paragraph(record.padapatha_reference, "sanskrit"), record.padapatha_reference_url ? link("Padapāṭha reference", record.padapatha_reference_url) : null, paragraph(study.gretil_reference || record.samhita_unaccented_reference || "", "sanskrit"), paragraph(document.tokenization_note || "", "study-note")));
  if (document.review_note || document.text_policy) add(node, details("Status and method", paragraph(document.review_note || "This material is provisional and has no independent human review."), paragraph(document.text_policy || "")));
  if (study.note_path) add(node, add(paragraph("", "note-link"), link("Open the full Markdown study note", "/" + study.note_path)));
  if (document.source_refs?.length) add(node, details("Study references", citations(document.source_refs)));
  return node;
}
function renderTokenLedger(study) {
  const record = study.record, document = study.document;
  const node = element("section", "study-section");
  const componentCount = record.analysis_groups.reduce((sum, group) => sum + group.components.length, 0);
  add(node, paragraph("Source-token ledger · provisional", "eyebrow"), element("h3", "", "Every written source token accounted for"));
  add(node, paragraph(record.translation, "translation"));
  add(node, paragraph(`${number(record.source_tokens.length)} source graphic tokens · ${number(record.analysis_groups.length)} analysis groups · ${number(componentCount)} teaching components. These measurements are separate from the Rigveda Padapāṭha units. Grammar and interpretation remain provisional.`, "study-note"));
  const table = element("table");
  const head = element("thead");
  add(head, add(element("tr"), ["Source wording", "Parsed form", "Morphology", "Meaning"].map((text) => {
    const th = element("th", "", text); th.scope = "col"; return th;
  })));
  const body = element("tbody");
  for (const group of record.analysis_groups) {
    group.components.forEach((component, index) => {
      const row = element("tr");
      if (index === 0) {
        const source = add(element("td", "word"), element("span", "sanskrit", group.source_text));
        source.rowSpan = group.components.length;
        if (group.note) add(source, paragraph(group.note, "study-note"));
        add(source, details("Exact source mapping", definition([["Group", group.id], ["Source tokens", group.source_token_ids.join(", ")], ["Character span", group.source_span]])));
        add(row, source);
      }
      const form = add(element("td", "word"), element("span", "", component.form));
      if (component.lemma) add(form, element("small", "", `Lemma: ${component.lemma}`));
      if (component.compound_members) add(form, paragraph(component.compound_members, "study-note"));
      const meaning = add(element("td", "meaning"), paragraph(component.gloss));
      if (component.note) add(meaning, paragraph(component.note, "study-note"));
      add(row, form, element("td", "grammar", asText(component.morphology)), meaning);
      add(body, row);
    });
  }
  add(table, head, body);
  add(node, details(`Word ledger (${componentCount} teaching components)`, add(element("div", "word-table-wrap"), table)));
  if (record.open_questions?.length) add(node, details("Unresolved questions", list(record.open_questions)));
  if (document.method) add(node, details("Accounting method", definition(Object.entries(document.method).map(([key, value]) => [readable(key), value]))));
  add(node, details("Exact character partition and source tokens", element("pre", "record-json", JSON.stringify({source_field: record.source_field, text_sha256: record.text_sha256, source_tokens: record.source_tokens, character_partition: record.character_partition}, null, 2))));
  if (study.note_path) add(node, add(paragraph("", "note-link"), link("Open the full Markdown word study", "/" + study.note_path)));
  if (document.source_refs?.length) add(node, details("Study references", citations(document.source_refs)));
  return node;
}
function assertionCard(assertion) {
  const card = element("article", "result-card");
  add(card, paragraph(`${readable(assertion.assertion_type)} · ${assertion.id}`, "kind-label"), paragraph(assertion.statement, "assertion-statement"));
  add(card, add(element("div", "badges"), badge(readable(assertion.status), assertion.status === "text_attested" ? "study" : "warning"), badge(assertion.independently_reviewed ? "Independently reviewed" : "No independent review")));
  const scope = assertion.scope || {};
  if (scope.tradition) add(card, paragraph(`Context: ${asText(scope.tradition)}`, "assertion-scope"));
  if (scope.limits) add(card, paragraph(scope.limits, "assertion-scope"));
  if (scope.work_ids?.length) add(card, paragraph(`Work scope: ${scope.work_ids.join(", ")}`, "assertion-scope"));
  if (assertion.reasoning) add(card, details("Reasoning and qualifications", paragraph(assertion.reasoning), assertion.open_questions?.length ? list(assertion.open_questions) : null));
  for (const evidence of assertion.evidence || []) {
    const item = element("div", "evidence-item");
    const evidenceLink = link(`${readable(evidence.relationship)} · ${evidence.passage_id}`, `#${new URLSearchParams({passage: evidence.passage_id})}`);
    evidenceLink.addEventListener("click", (event) => { event.preventDefault(); openRecord(evidence.passage_id, "passage", true).catch(showError); });
    add(item, evidenceLink, element("blockquote", "", evidence.quote));
    add(item, paragraph(`Source: ${evidence.source_id} · ${evidence.field} · code points ${evidence.start}–${evidence.end}`, "study-note"));
    add(card, item);
  }
  add(card, paragraph(`Producer: ${assertion.producer?.name || assertion.producer?.type || "unspecified"}${assertion.created_at ? ` · ${assertion.created_at}` : ""}`, "study-note"));
  const relationBox = details("Complete assertion and related claims", element("pre", "record-json", JSON.stringify(assertion, null, 2)));
  relationBox.addEventListener("toggle", async () => {
    if (!relationBox.open || relationBox.dataset.loaded) return;
    relationBox.dataset.loaded = "true";
    try {
      const result = await api(`/api/assertions/${encodeURIComponent(assertion.id)}`);
      if (result.relations.length) {
        add(relationBox, element("h4", "", "Recorded relations"));
        for (const relation of result.relations) add(relationBox, paragraph(`${relation.from_id} ${readable(relation.relation)} ${relation.to_id}: ${relation.rationale}`));
      } else add(relationBox, paragraph("No relations recorded yet.", "study-note"));
    } catch (error) { add(relationBox, paragraph(error.message)); }
  });
  add(card, relationBox);
  return card;
}
function renderRecord(detail) {
  const record = detail.record;
  const node = clear($("reading"));
  node.hidden = false;
  const heading = add(element("div"), element("h2", "", record.reference || record.id), paragraph(record.id, "reference-id"));
  const navigation = element("div", "reading-nav");
  for (const [label, neighbor] of [["← Previous", detail.previous], ["Next →", detail.next]]) {
    const button = action(label, () => openRecord(neighbor.id, detail.kind));
    button.disabled = !neighbor;
    if (neighbor) button.title = neighbor.reference;
    add(navigation, button);
  }
  add(node, add(element("header", "reading-header"), heading, navigation));
  if (detail.kind === "source_view") add(node, add(element("div", "warning-box"), paragraph(`Whole-source view: ${readable(record.view_type)}. This record is excluded from structured-passage and reading-completion counts.`)));
  if (detail.kind === "translation") {
    add(node, paragraph(record.unit_kind === "translation_ocr_page" ? "Published English translation · OCR page" : "Published English translation", "eyebrow"), element("h3", "", record.edition_title));
    add(node, paragraph(`${record.translator}${record.publication_year ? ` · ${record.publication_year}` : ""}`, "edition-credit"));
    add(node, paragraph("This edition retains its own section labels. Its capture does not mark the Sanskrit as studied or establish passage-by-passage alignment.", "study-note"));
  }
  if (detail.warnings.length) add(node, add(element("div", "warning-box"), element("strong", "", "Source qualifications"), list(detail.warnings)));
  const versions = element("div", `source-texts ${detail.display_versions.length === 2 ? "two-versions" : ""}`);
  for (const version of detail.display_versions) {
    const translation = detail.kind === "translation";
    const text = paragraph(version.text, translation ? "english-text" : "sanskrit" + (/Deva/i.test(version.script) ? " devanagari" : ""));
    text.lang = translation ? "en" : /Deva/i.test(version.script) ? "sa-Deva" : "sa-Latn";
    const title = translation ? "English · captured transcription" : `${version.id === "source" ? "Source text" : version.id} · ${version.script || "source script"}`;
    add(versions, add(element("section", "source-text"), element("h3", "", title), text));
  }
  add(node, versions);
  if (detail.kind === "translation" && record.commentary_text) {
    const commentary = element("section", "translation-commentary");
    const text = paragraph(record.commentary_text, "english-text");
    text.lang = "en";
    add(commentary, element("h3", "", "Translator’s commentary"), text);
    add(node, commentary);
  }
  if (detail.kind === "translation" && record.notes?.length) add(node, details("Edition and capture notes", list(record.notes)));
  if (record.source_notes?.length) add(node, details("Source and segmentation notes", list(record.source_notes)));
  if (detail.word_reading) add(node, renderStudy(detail.word_reading));
  if (detail.word_ledger) add(node, renderTokenLedger(detail.word_ledger));
  if (detail.narrative_reading) add(node, renderStudy(detail.narrative_reading, true));
  if (detail.kind === "passage" && !detail.word_reading && !detail.narrative_reading && !detail.word_ledger) add(node, paragraph("This source record has no project translation or reading study yet.", "study-note"));
  if (detail.assertions?.length) add(node, details(`Assertions citing this passage (${detail.assertions.length})`, detail.assertions.map(assertionCard)));
  const provenance = element("div", "provenance");
  add(provenance, definition([["Archive record", `${detail.provenance.canonical_path} · line ${detail.provenance.canonical_line}`], ["Source reference", record.source_ref], ["Source path", record.source_path], ["Source SHA-256", record.source_sha256], ["Revision", record.source_revision_id || record.source_revid || record.source_version], ["Source boundary", record.source_span || record.source_spans], ["Source unit kind", record.source_record_kind || record.passage_unit || record.unit_kind]]));
  if (record.source_url) add(provenance, link("Open upstream source", record.source_url));
  add(provenance, detail.sources.map(sourceEntry));
  add(node, details("Exact provenance, witnesses and reuse terms", provenance));
  add(node, details("Complete preserved source record", element("pre", "record-json", JSON.stringify(record, null, 2))));
  for (const button of document.querySelectorAll(".passage-button")) {
    const selected = button.dataset.passageId === record.id;
    button.classList.toggle("selected", selected);
    button.setAttribute("aria-current", selected ? "true" : "false");
  }
}
async function openRecord(id, kind = "passage", scroll = false) {
  const generation = ++state.detailGeneration;
  ++state.listGeneration;
  tell("Loading source text, provenance and any recorded study…");
  const detail = await api(`${recordEndpoint(kind)}/${encodeURIComponent(id)}`);
  if (generation !== state.detailGeneration) return;
  setMode("library");
  if (state.work?.id !== detail.record.work_id) await selectWork(detail.record.work_id, {openFirst: false, preserveDetail: true, kind, sourceId: kind === "translation" ? detail.record.source_id : undefined});
  if (generation !== state.detailGeneration) return;
  state.kind = kind;
  state.selected = id;
  $("view-kind").value = kind;
  $("study-filter").disabled = kind !== "passage";
  $("translation-edition-controls").hidden = kind !== "translation";
  if (kind === "translation") selectTranslationEdition(detail.record.source_id);
  if (![...document.querySelectorAll(".passage-button")].some((button) => button.dataset.passageId === id)) {
    $("study-filter").value = "all";
    await loadPassages(Math.floor(((kind === "translation" ? detail.edition_ordinal : detail.ordinal) - 1) / 20) * 20);
    if (generation !== state.detailGeneration) return;
  }
  renderRecord(detail);
  routeHash({work: detail.record.work_id, [kind === "translation" ? "translation" : kind === "source_view" ? "view" : "passage"]: id});
  tell(`Opened ${detail.record.reference || id}${kind === "translation" ? ` · ${detail.record.translator}. Captured wording and edition qualifications are preserved.` : ". Source text and project interpretation are shown separately."}`);
  if (scroll) $("reading").scrollIntoView({block: "start"});
}
async function runSearch(offset = 0) {
  const generation = ++state.searchGeneration;
  state.searchOffset = offset;
  const query = $("search-query").value.trim();
  if (!query) return;
  tell("Searching the local corpus…");
  const page = await api("/api/search", {q: query, work_id: $("search-work").value, kind: $("search-kind").value, offset, limit: 20});
  if (generation !== state.searchGeneration) return;
  clear($("search-results"));
  $("search-summary").textContent = `${number(page.total)} matching records. ${page.search_mode === "fts5_literal_terms" ? "All query terms must match." : "Literal substring fallback. All query terms must occur."} Display excerpts retain source spelling.`;
  for (const result of page.items) {
    const card = element("article", "result-card");
    add(card, paragraph(`${result.work_title} · ${recordLabel(result.kind)}`, "kind-label"));
    add(card, add(element("h3"), action(result.reference, () => openRecord(result.id, result.kind, true), "link-button")), paragraph(result.excerpt, "excerpt"));
    if (result.kind === "translation") add(card, paragraph(`${result.translator} · ${result.edition_title}`, "study-note"));
    add($("search-results"), card);
  }
  if (!page.items.length) add($("search-results"), paragraph("No matching records. Try a shorter term, a passage reference, or the spelling used in the selected witness.", "empty"));
  pager($("search-pager"), page, runSearch);
  tell(`Search returned ${number(page.total)} matching records. Only this result page was loaded.`);
}
async function loadAssertions(offset = 0) {
  const generation = ++state.assertionGeneration;
  state.assertionOffset = offset;
  const page = await api("/api/assertions", {entity_id: $("entity-filter").value, status: $("assertion-status").value, offset, limit: 10});
  if (generation !== state.assertionGeneration) return;
  clear($("assertion-list"));
  $("assertion-summary").textContent = `${number(page.total)} scoped assertions. Evidence links open the cited source passage.`;
  add($("assertion-list"), page.items.map(assertionCard));
  if (!page.items.length) add($("assertion-list"), paragraph("No assertions match this selection. The schema supports new evidence-backed records without changing the source archive.", "empty"));
  pager($("assertion-pager"), page, loadAssertions);
}
async function openKnowledge() {
  setMode("knowledge");
  const page = await api("/api/knowledge", {limit: 200});
  const selected = $("entity-filter").value;
  clear($("entity-filter"));
  add($("entity-filter"), new Option("All entities", ""));
  for (const item of page.items) add($("entity-filter"), new Option(`${item.label} (${item.assertion_count})`, item.id));
  $("entity-filter").value = selected;
  await loadAssertions();
  tell(page.policy);
}
async function handleRoute() {
  const hash = new URLSearchParams(location.hash.slice(1));
  if (hash.has("passage")) await openRecord(hash.get("passage"));
  else if (hash.has("view")) await openRecord(hash.get("view"), "source_view");
  else if (hash.has("translation")) await openRecord(hash.get("translation"), "translation");
  else if (hash.has("work")) await selectWork(hash.get("work"));
  else await selectWork("rigveda-samhita-sakala");
}

for (const button of document.querySelectorAll("[data-mode]")) button.addEventListener("click", () => {
  ++state.generation;
  ++state.detailGeneration;
  if (button.dataset.mode === "knowledge") openKnowledge().catch(showError);
  else { setMode(button.dataset.mode); if (button.dataset.mode === "search") $("search-query").focus(); }
});
$("work-filter").addEventListener("submit", (event) => { event.preventDefault(); loadWorks().catch(showError); });
$("search-form").addEventListener("submit", (event) => { event.preventDefault(); runSearch().catch(showError); });
$("assertion-filter").addEventListener("submit", (event) => { event.preventDefault(); loadAssertions().catch(showError); });
$("view-kind").addEventListener("change", () => { ++state.detailGeneration; loadPassages(0, true).catch(showError); });
$("study-filter").addEventListener("change", () => { ++state.detailGeneration; loadPassages(0, true).catch(showError); });
$("translation-edition").addEventListener("change", () => { ++state.detailGeneration; $("reading").hidden = true; loadPassages(0, true).catch(showError); });
window.addEventListener("hashchange", () => handleRoute().catch(showError));

async function initialize() {
  const [meta, catalogue] = await Promise.all([api("/api/meta"), api("/api/works", {limit: 200})]);
  renderCounts(meta);
  state.works = catalogue.items;
  renderWorkList(catalogue);
  const families = [...new Set(catalogue.items.map((work) => work.family))].sort();
  for (const family of families) add($("family-filter"), new Option(family, family));
  for (const work of catalogue.items) add($("search-work"), new Option(work.title_iast || work.title, work.id));
  await handleRoute();
}
initialize().catch(showError);
