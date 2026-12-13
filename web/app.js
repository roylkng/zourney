(function () {
  'use strict';

  const data = window.ZOURNEY || {};
  const asArray = (value) => Array.isArray(value) ? value : [];
  const textOf = (value) => {
    if (value === null || value === undefined) return '';
    if (typeof value === 'string' || typeof value === 'number') return String(value);
    if (Array.isArray(value)) return value.map(textOf).filter(Boolean).join(' · ');
    if (typeof value === 'object') return textOf(value.text || value.note || value.description || value.label || value.title || value.value || '');
    return String(value);
  };
  const byId = (id) => document.getElementById(id);
  const make = (tag, className, text) => {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined && text !== null) element.textContent = textOf(text);
    return element;
  };
  const clear = (element) => element.replaceChildren();
  const number = (value) => Number(value).toLocaleString('en-US');
  const countOr = (value, fallback) => Number.isFinite(Number(value)) && value !== null && value !== undefined ? Number(value) : fallback;
  const normalize = (value) => textOf(value).normalize('NFKD').replace(/[\u0300-\u036f\u0951\u0952\u1cd0-\u1cd2\u1cd4-\u1ce1\u1cf4\u1cf8\u1cf9]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
  const humanize = (value) => textOf(value).replace(/[_-]+/g, ' ').trim();
  const workTitle = (work) => textOf(work && (work.title_iast || work.title || work.id));
  const statusIsReviewed = (record) => Boolean(record && record.status === 'independently_reviewed' && record.reviewer);
  const statusIsFirstPass = (status) => /first.?pass|draft|provisional/.test(textOf(status).toLowerCase());
  const safeURL = (raw) => {
    try {
      const url = new URL(textOf(raw));
      return url.protocol === 'https:' || url.protocol === 'http:' ? url.href : null;
    } catch (_) { return null; }
  };
  const externalLink = (raw, label, className) => {
    const url = safeURL(raw);
    if (!url) return null;
    const link = make('a', className || '', label || new URL(url).hostname);
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.setAttribute('aria-label', textOf(label || new URL(url).hostname) + ', opens an external source');
    return link;
  };
  const internalLink = (key, value, label, className) => {
    const link = make('a', className || 'text-link', label);
    link.href = '#' + key + '=' + encodeURIComponent(value);
    return link;
  };
  const label = (text, type) => make('span', 'label' + (type ? ' label-' + type : ''), text);
  const announce = (message) => { byId('announcement').textContent = message; };

  const works = asArray(data.works).filter((work) => work && work.id);
  const workMap = new Map(works.map((work) => [String(work.id), work]));
  const sources = asArray(data.sources);
  const sourceMap = new Map(sources.map((source) => [textOf(source.id || source.source_id), source]));
  const readings = data.readings && typeof data.readings === 'object' ? data.readings : {};
  const narrativeReadings = data.narrative_readings && typeof data.narrative_readings === 'object' ? data.narrative_readings : {};
  const passageMap = new Map();
  asArray(data.passages).forEach((passage) => {
    if (passage && passage.id && !passageMap.has(String(passage.id))) passageMap.set(String(passage.id), passage);
  });
  const passages = [...passageMap.values()];
  const workPassages = new Map();
  const workReadingCounts = new Map();
  passages.forEach((passage) => {
    const id = textOf(passage.work_id);
    if (!workPassages.has(id)) workPassages.set(id, []);
    workPassages.get(id).push(passage);
    if (readings[passage.id]) {
      const counts = workReadingCounts.get(id) || { first: 0, reviewed: 0 };
      if (statusIsReviewed(readings[passage.id])) counts.reviewed += 1;
      else counts.first += 1;
      workReadingCounts.set(id, counts);
    }
  });

  const isRigveda = (workId) => /rigveda|rgveda/i.test(workId);
  const isKatha = (workId) => /katha/i.test(workId);
  const passageReference = (passage) => textOf(passage.reference || passage.id);
  const partsFor = (passage) => {
    if (passage.navigation) {
      const nav = passage.navigation;
      const book = textOf(nav.book);
      return { book, section: textOf(nav.section),
        groupKey: book + '::' + textOf(passage.group),
        bookLabel: textOf(nav.book_label), groupLabel: textOf(nav.group_label) };
    }
    const digits = textOf(passage.id).match(/\d+/g) || [];
    if (isKatha(passage.work_id)) {
      const section = digits.length ? String(Number(digits[0])) : textOf(passage.group || '1');
      return { book: 'all', section, groupKey: 'all::' + (textOf(passage.group) || section), bookLabel: 'All six vallīs', groupLabel: textOf(passage.group_label) || 'Vallī ' + section };
    }
    const book = digits.length > 1 ? String(Number(digits[0])) : textOf(passage.group || '1');
    const section = digits.length > 2 ? String(Number(digits[1])) : textOf(passage.group || '1');
    const rawGroup = textOf(passage.group) || book + '.' + section;
    const groupKey = book + '::' + rawGroup;
    const bookLabel = (isRigveda(passage.work_id) ? 'Maṇḍala ' : isKatha(passage.work_id) ? 'Adhyāya ' : 'Book ') + book;
    const groupLabel = textOf(passage.group_label) || (isRigveda(passage.work_id) ? 'Hymn ' : isKatha(passage.work_id) ? 'Vallī ' : 'Section ') + section;
    return { book, section, groupKey, bookLabel, groupLabel };
  };
  const workIndexes = new Map();
  workPassages.forEach((items, workId) => {
    const books = [];
    const booksMap = new Map();
    const groups = [];
    const groupsMap = new Map();
    items.forEach((passage) => {
      const part = partsFor(passage);
      if (!booksMap.has(part.book)) {
        const book = { key: part.book, label: part.bookLabel, groups: [] };
        booksMap.set(part.book, book);
        books.push(book);
      }
      if (!groupsMap.has(part.groupKey)) {
        const group = { key: part.groupKey, book: part.book, label: part.groupLabel, passages: [] };
        groupsMap.set(part.groupKey, group);
        groups.push(group);
        booksMap.get(part.book).groups.push(group);
      }
      groupsMap.get(part.groupKey).passages.push(passage);
    });
    workIndexes.set(workId, { passages: items, books, booksMap, groups, groupsMap });
  });

  const collectedWorks = works.filter((work) => workPassages.has(work.id));
  workPassages.forEach((_, id) => {
    if (!workMap.has(id)) {
      const fallback = { id, title: humanize(id), family: 'Collected text', sources: [], relationships: [] };
      workMap.set(id, fallback);
      collectedWorks.push(fallback);
    }
  });
  const readingIds = Object.keys(readings).filter((id) => passageMap.has(id));
  readingIds.sort((a, b) => passages.indexOf(passageMap.get(a)) - passages.indexOf(passageMap.get(b)));
  const firstWorkId = collectedWorks.find((work) => isRigveda(work.id))?.id || collectedWorks[0]?.id || works[0]?.id || '';
  const firstReadingId = readingIds.includes('rv.01.001.01') ? 'rv.01.001.01' : readingIds[0] || '';
  const state = {
    view: 'reader',
    workId: firstWorkId || works[0]?.id || '',
    deskId: firstReadingId,
    reader: { workId: firstWorkId, book: '', group: '', mode: 'group', query: '', page: 0, results: [], targetId: null }
  };
  const PAGE_SIZE = 50;
  const searchCache = new Map();

  function sourceURLs(source) {
    if (!source) return [];
    if (typeof source === 'string') return safeURL(source) ? [source] : sourceURLs(sourceMap.get(source));
    const candidates = [source.url, source.source_url, source.landing_url, source.landing_page, source.homepage, source.download_url, source.repository_url];
    if (Array.isArray(source.urls)) candidates.push(...source.urls);
    else if (source.urls && typeof source.urls === 'object') candidates.push(...Object.values(source.urls));
    return [...new Set(candidates.map(safeURL).filter(Boolean))];
  }
  function sourceLabel(source, url) {
    return textOf(source && (source.label || source.title || source.name || source.id)) || (url ? new URL(url).hostname : 'Source');
  }
  function editionLabels(passage) {
    const values = passage?.edition_labels;
    return (Array.isArray(values) ? values : values && typeof values === 'object' ? Object.values(values) : values ? [values] : []).map(textOf).filter(Boolean);
  }
  function sourceCredit(container, source) {
    if (!source || typeof source !== 'object') return;
    if (source.attribution) container.append(make('p', 'source-credit', source.attribution));
    if (source.license || source.derived_text_license) {
      const license = make('p', 'source-credit');
      license.append(make('strong', '', 'Text licence: ' + textOf(source.derived_text_license || source.license) + '. '));
      const terms = externalLink(source.license_url, 'Read the licence terms');
      if (terms) license.append(terms);
      if (/BY-NC-SA/i.test(textOf(source.license || source.derived_text_license))) license.append(document.createTextNode(' Attribution, noncommercial use and share-alike conditions apply to the source text and adaptations.'));
      container.append(license);
    }
    asArray(source.rights_evidence).forEach((evidence) => {
      if (evidence.statement) container.append(make('p', 'source-credit', evidence.statement));
    });
  }
  function sourcesForWork(work) {
    if (!work) return [];
    const result = [...asArray(work.sources)];
    asArray(work.source_ids).forEach((id) => { if (sourceMap.has(id)) result.push(sourceMap.get(id)); });
    sources.forEach((source) => {
      if (source.work_id === work.id || asArray(source.work_ids).includes(work.id)) result.push(source);
    });
    const firstPassage = workPassages.get(work.id)?.[0];
    if (firstPassage && sourceMap.has(firstPassage.source_id)) result.push(sourceMap.get(firstPassage.source_id));
    return result;
  }
  function appendSources(container, records, extraURLs) {
    const list = make('ul', 'source-list');
    const seen = new Set();
    asArray(records).forEach((record) => {
      const source = typeof record === 'string' && sourceMap.has(record) ? sourceMap.get(record) : record;
      sourceURLs(source).forEach((url, index) => {
        if (seen.has(url)) return;
        seen.add(url);
        const item = make('li');
        item.append(externalLink(url, sourceLabel(source, url) + (index > 0 ? ' · additional source' : '')));
        if (index === 0) sourceCredit(item, source);
        list.append(item);
      });
    });
    asArray(extraURLs).forEach((raw) => {
      const url = safeURL(raw);
      if (!url || seen.has(url)) return;
      seen.add(url);
      const item = make('li');
      item.append(externalLink(url, new URL(url).hostname + ' · reading evidence'));
      list.append(item);
    });
    if (list.children.length) container.append(list);
    else container.append(make('p', 'field-help', 'No external source link is recorded for this item.'));
  }
  function writeHash(key, value) {
    const hash = '#' + key + '=' + encodeURIComponent(value);
    if (window.location.hash === hash) return;
    try { window.history.replaceState(null, '', hash); }
    catch (_) { window.location.hash = hash; }
  }
  function showView(view, updateHash) {
    if (!['reader', 'desk', 'collection', 'scope'].includes(view)) view = 'reader';
    state.view = view;
    document.querySelectorAll('.view').forEach((element) => { element.hidden = element.id !== 'view-' + view; });
    document.querySelectorAll('[data-view]').forEach((button) => {
      if (button.dataset.view === view) button.setAttribute('aria-current', 'page');
      else button.removeAttribute('aria-current');
    });
    if (view === 'desk') renderDesk();
    if (view === 'collection') renderCollection();
    if (view === 'scope') renderStudy();
    if (updateHash) writeHash('view', view);
  }
  function displayOriginal(container, passage, mode) {
    const iast = textOf(passage.text_iast);
    const deva = textOf(passage.text_deva);
    if ((mode === 'both' || mode === 'deva') && deva) {
      const paragraph = make('p', 'passage-original text-deva', deva);
      paragraph.lang = 'sa-Deva';
      container.append(paragraph);
    }
    if ((mode === 'both' || mode === 'iast') && iast) {
      const paragraph = make('p', 'passage-original text-iast', iast);
      paragraph.lang = 'sa-Latn';
      container.append(paragraph);
    }
    if (!iast && !deva) container.append(make('p', 'muted', 'The original text is not embedded for this passage.'));
    else if (mode === 'deva' && !deva) {
      container.append(make('p', 'field-help', 'Devanagari is not recorded for this passage. IAST is shown.'));
      const paragraph = make('p', 'passage-original text-iast', iast);
      paragraph.lang = 'sa-Latn';
      container.append(paragraph);
    } else if (mode === 'iast' && !iast) {
      container.append(make('p', 'field-help', 'IAST is not recorded for this passage. Devanagari is shown.'));
      const paragraph = make('p', 'passage-original text-deva', deva);
      paragraph.lang = 'sa-Deva';
      container.append(paragraph);
    }
  }
  function passageStatus(passage) {
    const reading = readings[passage.id];
    if (!reading) return narrativeReadings[passage.id] ? label('Provisional passage study', 'first') : label('Text collected');
    if (statusIsReviewed(reading)) return label('Independently reviewed', 'reviewed');
    return label('First-pass reading', 'first');
  }
  function populateSelect(select, options, selected) {
    clear(select);
    options.forEach((item) => {
      const option = make('option', '', item.label);
      option.value = item.value;
      if (item.value === selected) option.selected = true;
      select.append(option);
    });
  }
  function syncReaderSelectors(preferredPassage) {
    const current = state.reader;
    const index = workIndexes.get(current.workId);
    if (!index) {
      populateSelect(byId('reader-book'), [{ value: '', label: 'No text available' }], '');
      populateSelect(byId('reader-group'), [{ value: '', label: 'No text available' }], '');
      return;
    }
    const preferred = preferredPassage ? partsFor(preferredPassage) : null;
    current.book = preferred?.book || (index.booksMap.has(current.book) ? current.book : index.books[0]?.key || '');
    const book = index.booksMap.get(current.book);
    current.group = preferred?.groupKey || (book?.groups.some((group) => group.key === current.group) ? current.group : book?.groups[0]?.key || '');
    byId('reader-work').value = current.workId;
    byId('reader-book-label').textContent = isRigveda(current.workId) ? 'Maṇḍala' : isKatha(current.workId) ? 'Source structure' : 'Book';
    byId('reader-group-label').textContent = isRigveda(current.workId) ? 'Hymn' : isKatha(current.workId) ? 'Vallī' : 'Section';
    populateSelect(byId('reader-book'), index.books.map((item) => ({ value: item.key, label: item.label })), current.book);
    populateSelect(byId('reader-group'), (book?.groups || []).map((item) => ({ value: item.key, label: item.label })), current.group);
  }
  function useGroup(updateHash) {
    const current = state.reader;
    const index = workIndexes.get(current.workId);
    current.mode = 'group';
    current.query = '';
    current.page = 0;
    current.targetId = null;
    current.results = index?.groupsMap.get(current.group)?.passages || [];
    byId('reader-query').value = '';
    renderReader();
    if (updateHash && current.results[0]) writeHash('passage', current.results[0].id);
  }
  function openPassage(id, updateHash, scroll) {
    const passage = passageMap.get(id);
    if (!passage) {
      announce('That passage identifier is not in the embedded collection.');
      return false;
    }
    state.reader.workId = textOf(passage.work_id);
    syncReaderSelectors(passage);
    useGroup(false);
    state.reader.targetId = id;
    const position = state.reader.results.findIndex((item) => item.id === id);
    state.reader.page = Math.max(0, Math.floor(position / PAGE_SIZE));
    showView('reader', false);
    renderReader();
    if (updateHash) writeHash('passage', id);
    if (scroll) requestAnimationFrame(() => {
      const element = [...document.querySelectorAll('[data-passage-id]')].find((item) => item.dataset.passageId === id);
      if (element) element.scrollIntoView({ block: 'start' });
    });
    return true;
  }
  function renderReaderSources() {
    const target = byId('reader-source-content');
    clear(target);
    const selectedWorks = state.reader.mode === 'search' && byId('search-all').checked ? collectedWorks : [workMap.get(state.reader.workId)].filter(Boolean);
    selectedWorks.forEach((work) => {
      target.append(make('h4', '', workTitle(work)));
      const first = workPassages.get(work.id)?.[0];
      const editions = editionLabels(first);
      if (editions.length) target.append(make('p', 'field-help', 'Recorded edition: ' + editions.join(' · ')));
      appendSources(target, sourcesForWork(work));
    });
    target.append(make('p', 'field-help', 'Source references describe the collected text. Reading notes and independent review have separate status.'));
  }
  function passageCard(passage) {
    const card = make('article', 'passage-card' + (passage.id === state.reader.targetId ? ' is-target' : ''));
    card.dataset.passageId = passage.id;
    const header = make('div', 'passage-header');
    header.append(make('span', 'passage-reference', passageReference(passage)), passageStatus(passage));
    card.append(header);
    displayOriginal(card, passage, byId('script-mode').value);
    const narrative = narrativeReadings[passage.id];
    if (narrative) {
      const study = make('details', 'source-disclosure narrative-study');
      study.append(make('summary', '', 'Translation and passage study'));
      study.append(make('p', 'field-help', 'Provisional narrative interpretation and selected terms. Exhaustive word analysis and independent review remain pending.'));
      study.append(make('p', 'translation-text', narrative.translation));
      study.append(notesPanel('Reading the passage', narrative.analysis, false));
      study.append(notesPanel('Key terms and constructions', narrative.key_terms, false));
      study.append(notesPanel('Open questions', narrative.open_questions, true));
      appendSources(study, narrative.source_refs);
      card.append(study);
    }
    const unit = passage.passage_unit || passage.unit_kind || passage.source_record_kind;
    if (unit) card.append(make('p', 'field-help', 'Source unit: ' + humanize(unit) + '.'));
    if (passage.source_encoding_status) card.append(make('p', 'field-help', 'Encoding: ' + humanize(passage.source_encoding_status) + '. See the source notes below.'));
    const sourceNotes = [...asArray(passage.source_warnings), ...asArray(passage.source_notes)];
    if (sourceNotes.length || asArray(passage.related_source_material).length || asArray(passage.source_segments).length) {
      const details = make('details', 'source-disclosure');
      details.append(make('summary', '', 'Source boundaries and labels'));
      const list = make('ul');
      sourceNotes.forEach((note) => list.append(make('li', '', typeof note === 'string' ? note : textOf(note.note || note.description || JSON.stringify(note)))));
      details.append(list);
      if (asArray(passage.source_segments).length) {
        const segments = make('div', 'notes-panel');
        segments.append(make('p', 'field-help', 'Segments as marked in this source. These divisions depend on the witness and are not automatically word or verse boundaries.'));
        asArray(passage.source_segments).forEach((part) => {
          segments.append(make('p', 'passage-original text-iast', textOf(part.label) + ' · ' + textOf(part.source_text)));
        });
        details.append(segments);
      }
      asArray(passage.related_source_material).forEach((material) => {
        const item = make('div', 'notes-panel');
        item.append(make('p', 'field-help', textOf(material.note || material.description || material.reason || 'Related source material. Its relation to the primary passage remains under review.')));
        const text = material.text || material.source_text || asArray(material.source_fragments).map((fragment) => fragment.text || '').join('\n');
        if (text) item.append(make('p', 'passage-original text-iast', text));
        details.append(item);
      });
      card.append(details);
    }
    const footer = make('div', 'passage-footer');
    const edition = editionLabels(passage).join(' · ');
    const identifier = make('div');
    identifier.append(make('span', 'passage-id', passage.id));
    if (edition) identifier.append(make('span', '', ' · ' + edition));
    footer.append(identifier);
    const actions = make('div', 'passage-actions');
    actions.append(internalLink('passage', passage.id, 'Passage link'));
    if (readings[passage.id]) actions.append(internalLink('desk', passage.id, 'Study the words ↗'));
    else actions.append(make('span', '', narrative ? 'Passage study above · word analysis pending' : 'Word study unstarted'));
    footer.append(actions);
    card.append(footer);
    return card;
  }
  function renderReader() {
    const current = state.reader;
    const index = workIndexes.get(current.workId);
    const group = index?.groupsMap.get(current.group);
    const book = index?.booksMap.get(current.book);
    const resultCount = current.results.length;
    const pages = Math.max(1, Math.ceil(resultCount / PAGE_SIZE));
    current.page = Math.min(Math.max(0, current.page), pages - 1);
    const start = current.page * PAGE_SIZE;
    const end = Math.min(start + PAGE_SIZE, resultCount);
    if (current.mode === 'search') {
      byId('reader-context-title').textContent = 'Search: “' + current.query + '”';
      const scope = byId('search-all').checked ? 'all collected texts' : workTitle(workMap.get(current.workId));
      byId('reader-result-status').textContent = number(resultCount) + ' matching passages in ' + scope + (resultCount ? '. Showing ' + number(start + 1) + ' to ' + number(end) + '.' : '.');
    } else {
      byId('reader-context-title').textContent = group?.label && book?.label && group.label.includes(book.label) ? group.label : [book?.label, group?.label].filter(Boolean).join(' · ') || 'Collected passages';
      byId('reader-result-status').textContent = resultCount ? number(resultCount) + ' passages in this section' + (resultCount > PAGE_SIZE ? '. Showing ' + number(start + 1) + ' to ' + number(end) + '.' : '.') : 'No passages are embedded for this selection.';
    }
    const position = index ? index.groups.findIndex((item) => item.key === current.group) : -1;
    byId('previous-group').disabled = current.mode !== 'group' || position <= 0;
    byId('next-group').disabled = current.mode !== 'group' || !index || position < 0 || position >= index.groups.length - 1;
    document.querySelector('.group-controls').hidden = current.mode === 'search';
    const result = byId('reader-results');
    const fragment = document.createDocumentFragment();
    current.results.slice(start, end).forEach((passage) => fragment.append(passageCard(passage)));
    clear(result);
    if (resultCount) result.append(fragment);
    else result.append(make('p', 'empty-state', current.mode === 'search' ? 'No matching passages. Try a shorter word, an IAST form without accents, Devanagari or an exact passage identifier.' : 'The collection map is available. No primary text units are embedded for this selection.'));
    byId('reader-page-status').textContent = 'Page ' + number(current.page + 1) + ' of ' + number(pages);
    byId('reader-page-previous').disabled = current.page === 0;
    byId('reader-page-next').disabled = current.page >= pages - 1;
    document.querySelector('.pagination').hidden = resultCount <= PAGE_SIZE;
    renderReaderSources();
  }
  function searchPassages(event) {
    if (event) event.preventDefault();
    const query = byId('reader-query').value.trim();
    if (!query) { useGroup(false); return; }
    const exact = passageMap.has(query) ? query : passageMap.has(query.toLowerCase()) ? query.toLowerCase() : null;
    if (exact) {
      openPassage(exact, true, true);
      announce('Opened ' + passageReference(passageMap.get(exact)) + '.');
      return;
    }
    const normalizedQuery = normalize(query);
    const pool = byId('search-all').checked ? passages : workPassages.get(state.reader.workId) || [];
    state.reader.results = pool.filter((passage) => {
      if (!searchCache.has(passage.id)) searchCache.set(passage.id, normalize([passage.id, passage.reference, passage.text_iast, passage.text_deva].map(textOf).join(' ')));
      return searchCache.get(passage.id).includes(normalizedQuery);
    });
    state.reader.mode = 'search';
    state.reader.query = query;
    state.reader.page = 0;
    state.reader.targetId = null;
    renderReader();
    writeHash('view', 'reader');
    announce(number(state.reader.results.length) + ' matching passages.');
  }
  function moveGroup(direction) {
    const index = workIndexes.get(state.reader.workId);
    if (!index) return;
    const position = index.groups.findIndex((item) => item.key === state.reader.group);
    const group = index.groups[position + direction];
    if (!group) return;
    syncReaderSelectors(group.passages[0]);
    useGroup(true);
    byId('reader-context-title').scrollIntoView({ block: 'start' });
  }

  function notesPanel(title, notes, questions) {
    const panel = make('section', 'notes-panel' + (questions ? ' questions' : ''));
    panel.append(make('h3', '', title));
    const items = Array.isArray(notes) ? notes : notes ? [notes] : [];
    if (!items.length) panel.append(make('p', 'field-help', questions ? 'No open question is recorded for this passage yet.' : 'No additional note is recorded for this passage.'));
    else {
      const list = make('ul');
      items.forEach((note) => { if (textOf(note)) list.append(make('li', '', textOf(note))); });
      panel.append(list);
    }
    return panel;
  }
  function renderWordTable(words, passage) {
    const region = make('div', 'table-scroll');
    region.tabIndex = 0;
    region.setAttribute('role', 'region');
    region.setAttribute('aria-label', 'Word table, scroll horizontally on a small screen');
    const table = make('table', 'word-table');
    table.append(make('caption', '', 'Word-by-word notes for ' + passageReference(passage) + '. Alternatives remain attached to each word.'));
    const head = make('thead');
    const headingRow = make('tr');
    ['Word and lemma', 'Grammar', 'Meaning and alternatives'].forEach((title) => {
      const th = make('th', '', title);
      th.scope = 'col';
      headingRow.append(th);
    });
    head.append(headingRow);
    table.append(head);
    const body = make('tbody');
    words.forEach((word, index) => {
      const row = make('tr');
      const wordCell = make('td');
      wordCell.append(make('span', 'word-position', word.position || index + 1));
      const surface = make('span', 'word-surface', word.surface || word.word || 'Word');
      surface.lang = 'sa-Latn';
      wordCell.append(surface);
      if (word.lemma) wordCell.append(make('span', 'word-lemma', 'Lemma: ' + textOf(word.lemma)));
      row.append(wordCell, make('td', '', word.grammar || 'No grammatical analysis is recorded.'));
      const meaning = make('td');
      meaning.append(make('div', 'word-meaning', word.gloss || word.meaning || 'No gloss is recorded.'));
      const alternatives = Array.isArray(word.alternatives) ? word.alternatives : word.alternatives ? [word.alternatives] : [];
      if (alternatives.length) {
        const details = make('details', 'word-alternatives');
        details.append(make('summary', '', 'Alternatives and cautions (' + alternatives.length + ')'));
        const list = make('ul');
        alternatives.forEach((alternative) => list.append(make('li', '', alternative)));
        details.append(list);
        meaning.append(details);
      }
      const evidence = make('div', 'word-evidence');
      evidence.append(label(statusIsReviewed(word) ? 'Independently reviewed' : 'Provisional annotation', statusIsReviewed(word) ? 'reviewed' : 'first'));
      const source = externalLink(word.source_url, 'Source for ' + textOf(word.surface || 'this word'));
      if (source) evidence.append(source);
      meaning.append(evidence);
      row.append(meaning);
      body.append(row);
    });
    table.append(body);
    region.append(table);
    return region;
  }
  function renderDesk() {
    const nav = byId('desk-passages');
    clear(nav);
    readingIds.forEach((id) => {
      const button = make('button', 'desk-verse-button');
      button.type = 'button';
      button.append(make('span', '', passageReference(passageMap.get(id))), make('span', 'verse-dot'));
      if (id === state.deskId) button.setAttribute('aria-current', 'true');
      button.addEventListener('click', () => { state.deskId = id; writeHash('desk', id); renderDesk(); });
      nav.append(button);
    });
    const target = byId('desk-content');
    clear(target);
    if (!readingIds.length) {
      target.append(make('p', 'empty-state', 'No passage-level reading notes are embedded yet. The original texts remain available in the reader.'));
      return;
    }
    if (!readings[state.deskId] || !passageMap.has(state.deskId)) state.deskId = firstReadingId;
    const passage = passageMap.get(state.deskId);
    const reading = readings[state.deskId];
    const words = asArray(reading.words);
    const original = make('section', 'desk-source-text');
    const header = make('div', 'passage-header');
    header.append(make('span', 'passage-reference', passageReference(passage)), passageStatus(passage));
    original.append(header);
    displayOriginal(original, passage, 'both');
    const footer = make('div', 'passage-footer');
    footer.append(make('span', 'passage-id', passage.id), internalLink('passage', passage.id, 'Open in the full text ↗'));
    original.append(footer);
    target.append(original);
    if (reading.padapatha_reference) {
      const pada = make('details', 'source-disclosure padapatha-disclosure');
      pada.append(make('summary', '', 'Padapāṭha reference and source word units'));
      const body = make('div');
      const reference = make('p', 'passage-original text-iast', reading.padapatha_reference);
      reference.lang = 'sa-Latn';
      body.append(reference);
      if (reading.source_pada_unit_count !== undefined) body.append(make('p', 'field-help', number(reading.source_pada_unit_count) + ' source Padapāṭha units · ' + number(words.length) + ' teaching entries. These are different counting units.'));
      pada.append(body);
      target.append(pada);
    }
    const translation = make('section', 'translation-card');
    translation.append(make('p', 'eyebrow', 'WORKING TRANSLATION'), make('p', 'translation-text', reading.translation || 'A translation has not been recorded for this passage.'));
    translation.append(make('p', 'translation-caption', statusIsReviewed(reading) ? 'This passage is marked as independently reviewed and has a named reviewer in the reading record.' : 'Prepared first-pass interpretation. This does not record the user having read or mastered the passage.'));
    if (reading.review_note) {
      const review = make('details', 'word-alternatives');
      review.append(make('summary', '', 'Preparation and review status'), make('p', 'translation-caption', reading.review_note));
      translation.append(review);
    }
    target.append(translation);
    const heading = make('div', 'subsection-heading');
    const unitNote = reading.source_pada_unit_count !== undefined ? ' · ' + number(reading.source_pada_unit_count) + ' source units' : '';
    heading.append(make('h3', '', 'Every word, in context'), make('span', 'small-meta', number(words.length) + ' teaching entries' + unitNote));
    target.append(heading);
    if (words.length) target.append(renderWordTable(words, passage));
    else target.append(make('p', 'empty-state', 'This passage has no word-level entries yet.'));
    const notes = make('div', 'notes-grid');
    notes.append(notesPanel('Reading notes', reading.notes, false), notesPanel('Questions to carry forward', reading.open_questions, true));
    target.append(notes);
    const evidence = make('details', 'source-disclosure desk-reading-sources');
    evidence.append(make('summary', '', 'Sources behind this reading'));
    const evidenceBody = make('div');
    const extra = words.map((word) => word.source_url).filter(Boolean);
    const records = [...asArray(reading.sources), ...asArray(reading.source_refs)];
    if (sourceMap.has(passage.source_id)) records.push(sourceMap.get(passage.source_id));
    if (!records.length) records.push(...sourcesForWork(workMap.get(passage.work_id)));
    appendSources(evidenceBody, records, extra);
    evidence.append(evidenceBody);
    target.append(evidence);
    byId('desk-intro').textContent = number(readingIds.length) + ' passages with reading records. Translation, grammar, alternatives and open questions stay together.';
  }

  const familyNames = [...new Set(works.map((work) => textOf(work.family) || 'Other works'))];
  const graphNodes = new Map(asArray(data.graph?.nodes).map((node) => [textOf(node.id), node]));
  const graphEdges = [];
  const edgeKeys = new Set();
  function addEdge(edge) {
    const source = textOf(typeof edge.source === 'object' ? edge.source?.id : edge.source);
    const target = textOf(typeof edge.target === 'object' ? edge.target?.id : edge.target);
    const type = textOf(edge.type || 'related_to');
    if (!source || !target) return;
    const key = source + '|' + target + '|' + type;
    if (edgeKeys.has(key)) return;
    edgeKeys.add(key);
    graphEdges.push({ source, target, type, source_url: edge.source_url, note: edge.note });
  }
  asArray(data.graph?.edges).forEach(addEdge);
  works.forEach((work) => asArray(work.relationships).forEach((edge) => addEdge({ source: work.id, target: edge.target_id, ...edge })));
  const nodeTitle = (id) => workMap.has(id) ? workTitle(workMap.get(id)) : textOf(graphNodes.get(id)?.label) || humanize(id);
  function workAvailability(work) {
    const count = workPassages.get(work.id)?.length || 0;
    if (count) return number(count) + ' source units in reader';
    return work.availability && work.availability !== 'catalogued' ? humanize(work.availability) : 'Catalogued';
  }
  function workReadStatus(work) {
    const count = workReadingCounts.get(work.id);
    if (!count) return work.narrative_passages ? number(work.narrative_passages) + ' provisional passage studies · word analysis pending' : 'Reading unstarted';
    const labels = [];
    if (count.first) labels.push(number(count.first) + ' first-pass passages');
    if (count.reviewed) labels.push(number(count.reviewed) + ' independently reviewed');
    return labels.join(' · ');
  }
  function filteredWorks() {
    const query = normalize(byId('collection-filter').value);
    const family = byId('collection-family').value;
    return works.filter((work) => (!family || work.family === family) && (!query || normalize([work.title, work.title_iast, work.id, work.family, work.kind, ...asArray(work.veda_association)].join(' ')).includes(query)));
  }
  function renderCollectionTree() {
    const filtered = filteredWorks();
    const tree = byId('collection-tree');
    clear(tree);
    byId('collection-count').textContent = number(filtered.length) + ' of ' + number(works.length) + ' catalogue records. Embedded sections and their parent works can both appear.';
    if (!filtered.length) {
      tree.append(make('p', 'field-help', 'No work matches these filters.'));
      return;
    }
    familyNames.forEach((family) => {
      const children = filtered.filter((work) => (work.family || 'Other works') === family);
      if (!children.length) return;
      const group = make('details', 'family-group');
      group.open = Boolean(byId('collection-filter').value || byId('collection-family').value || children.some((work) => work.id === state.workId));
      const summary = make('summary', '', family);
      summary.append(make('span', 'family-count', children.length));
      group.append(summary);
      const childList = make('div', 'family-works');
      children.forEach((work) => {
        const button = make('button', 'work-item');
        button.type = 'button';
        button.append(make('span', '', workTitle(work)), make('span', 'work-item-status', workAvailability(work)));
        if (work.id === state.workId) button.setAttribute('aria-current', 'true');
        button.addEventListener('click', () => openWork(work.id, true, false));
        childList.append(button);
      });
      group.append(childList);
      tree.append(group);
    });
  }
  const svgNS = 'http://www.w3.org/2000/svg';
  function svgElement(tag, attrs, text) {
    const element = document.createElementNS(svgNS, tag);
    Object.entries(attrs || {}).forEach(([key, value]) => element.setAttribute(key, String(value)));
    if (text !== undefined) element.textContent = text;
    return element;
  }
  function wrapLabel(text, maximum, lines) {
    const words = textOf(text).split(/\s+/);
    const result = [];
    let line = '';
    words.forEach((word) => {
      if (line && (line + ' ' + word).length > maximum) { result.push(line); line = word; }
      else line += (line ? ' ' : '') + word;
    });
    if (line) result.push(line);
    if (result.length > lines) return [...result.slice(0, lines - 1), result.slice(lines - 1).join(' ').slice(0, maximum - 1) + '…'];
    return result;
  }
  function svgNode(svg, x, y, width, title, central) {
    const node = svgElement('g');
    node.append(svgElement('rect', { x, y: y - 32, width, height: 64, rx: 7, class: central ? 'graph-node graph-node-center' : 'graph-node' }));
    const lines = wrapLabel(title, central ? 28 : 23, 3);
    const text = svgElement('text', { x: x + width / 2, y: y - (lines.length - 1) * 7 + 4, 'text-anchor': 'middle', class: central ? 'graph-text graph-text-center' : 'graph-text' });
    lines.forEach((line, index) => text.append(svgElement('tspan', { x: x + width / 2, dy: index ? 14 : 0 }, line)));
    node.append(text);
    svg.append(node);
  }
  function drawNeighbourhood(work, edges) {
    const neighbors = [...new Set(edges.map((edge) => edge.source === work.id ? edge.target : edge.source))];
    const shown = neighbors.slice(0, 6);
    const rows = Math.max(1, Math.ceil(shown.length / 2));
    const height = Math.max(155, rows * 98 + 28);
    const middle = height / 2;
    const wrapper = make('div', 'neighbourhood');
    const svg = svgElement('svg', { viewBox: '0 0 720 ' + height, 'aria-hidden': 'true', focusable: 'false' });
    const defs = svgElement('defs');
    const marker = svgElement('marker', { id: 'neighborhood-arrow', markerWidth: 7, markerHeight: 7, refX: 6, refY: 3.5, orient: 'auto', markerUnits: 'strokeWidth' });
    marker.append(svgElement('path', { d: 'M0,0 L7,3.5 L0,7 z', fill: '#8ca69a' }));
    defs.append(marker);
    svg.append(defs);
    const positions = shown.map((id, index) => {
      const left = index % 2 === 0;
      const row = Math.floor(index / 2);
      const sideCount = Math.ceil((shown.length - (left ? 0 : 1)) / 2);
      const y = sideCount === 1 ? middle : 48 + row * ((height - 96) / (sideCount - 1));
      return { id, left, x: left ? 10 : 530, y };
    });
    positions.forEach((position) => {
      const edge = edges.find((item) => item.source === position.id || item.target === position.id);
      const centerX = position.left ? 260 : 460;
      const neighborX = position.left ? 190 : 530;
      const outward = edge.source === work.id;
      const startX = outward ? centerX : neighborX;
      const startY = outward ? middle : position.y;
      const endX = outward ? neighborX : centerX;
      const endY = outward ? position.y : middle;
      const control = (startX + endX) / 2;
      const isContainment = /embedded|contains|part_of/.test(edge.type);
      svg.append(svgElement('path', { d: 'M' + startX + ',' + startY + ' C' + control + ',' + startY + ' ' + control + ',' + endY + ' ' + endX + ',' + endY, class: 'graph-edge' + (isContainment ? '' : ' graph-edge-association'), 'marker-end': 'url(#neighborhood-arrow)' }));
      const relationLabel = svgElement('text', { x: control, y: (startY + endY) / 2 - 10, 'text-anchor': 'middle', class: 'graph-edge-label' });
      wrapLabel(humanize(edge.type), 13, 2).forEach((line, index) => relationLabel.append(svgElement('tspan', { x: control, dy: index ? 10 : 0 }, line)));
      svg.append(relationLabel);
    });
    positions.forEach((position) => svgNode(svg, position.x, position.y, 180, nodeTitle(position.id), false));
    svgNode(svg, 260, middle, 200, workTitle(work), true);
    wrapper.append(svg);
    if (neighbors.length > shown.length) wrapper.append(make('p', 'field-help', 'The diagram shows ' + shown.length + ' of ' + neighbors.length + ' neighbours. All recorded connections are listed below.'));
    return wrapper;
  }
  function relationNodeLink(id, selectedId) {
    if (id === selectedId) return make('strong', '', nodeTitle(id));
    if (workMap.has(id)) return internalLink('work', id, nodeTitle(id));
    return make('span', '', nodeTitle(id));
  }
  function renderRelationships(container, work) {
    const edges = graphEdges.filter((edge) => edge.source === work.id || edge.target === work.id);
    container.append(make('h4', '', 'A neighbourhood of related texts'));
    if (!edges.length) {
      container.append(make('p', 'graph-intro', 'No sourced connection is recorded for this work yet. Its Vedic association and textual family remain visible above.'));
      return;
    }
    container.append(make('p', 'graph-intro', 'Arrows follow the named relationship. Textual containment, school affiliation and parallel recensions are different connections.'));
    container.append(drawNeighbourhood(work, edges));
    const list = make('ul', 'relationship-list');
    list.setAttribute('aria-label', 'Text equivalents of the relationship graph');
    edges.forEach((edge) => {
      const item = make('li');
      const line = make('div', 'relation-line');
      line.append(relationNodeLink(edge.source, work.id), make('span', 'relation-type', humanize(edge.type)), relationNodeLink(edge.target, work.id));
      item.append(line);
      if (edge.note) item.append(make('p', 'relation-note', edge.note));
      const source = externalLink(edge.source_url, 'Source for this connection', 'relation-source');
      if (source) item.append(source);
      list.append(item);
    });
    container.append(list);
  }
  function renderWorkDetail() {
    const target = byId('work-detail');
    clear(target);
    const work = workMap.get(state.workId) || works[0];
    if (!work) { target.append(make('p', 'empty-state', 'No catalogue records are embedded.')); return; }
    state.workId = work.id;
    target.append(make('p', 'eyebrow', work.family || 'CATALOGUE RECORD'), make('h3', '', workTitle(work)));
    if (work.title && work.title_iast && work.title !== work.title_iast) target.append(make('p', 'work-subtitle', work.title));
    if (work.description) target.append(make('p', 'work-description', work.description));
    const states = make('div', 'work-status-row');
    states.append(label(workAvailability(work)), label(workReadStatus(work), workReadingCounts.has(work.id) ? 'first' : ''));
    asArray(work.veda_association).forEach((veda) => states.append(label(veda)));
    target.append(states);
    const collected = workPassages.get(work.id) || [];
    const firstReading = collected.find((passage) => readings[passage.id]);
    if (collected.length) {
      const actions = make('div', 'work-actions');
      actions.append(internalLink('passage', collected[0].id, 'Read the collected text ↗', 'button button-primary'));
      if (firstReading) actions.append(internalLink('desk', firstReading.id, 'Open reading notes', 'button'));
      target.append(actions);
    }
    const chronology = work.chronology || {};
    target.append(make('hr', 'detail-divider'), make('h4', '', 'Chronology and traditional status'));
    const facts = make('dl', 'chronology-list');
    if (chronology.historical) facts.append(make('dt', '', 'Historical frame'), make('dd', '', chronology.historical));
    if (chronology.traditional) facts.append(make('dt', '', 'Traditional status'), make('dd', '', chronology.traditional));
    if (chronology.certainty) facts.append(make('dt', '', 'Dating confidence'), make('dd', '', humanize(chronology.certainty)));
    if (!facts.children.length) facts.append(make('dd', '', 'A work-specific chronology has not been recorded.'));
    target.append(facts, make('hr', 'detail-divider'));
    renderRelationships(target, work);
    target.append(make('hr', 'detail-divider'), make('h4', '', 'Sources and editions'));
    appendSources(target, sourcesForWork(work));
    target.append(make('p', 'field-help', 'Catalogue identifier: ' + work.id));
  }
  function renderCollection() { renderCollectionTree(); renderWorkDetail(); }
  function openWork(id, updateHash, resetFilters) {
    if (!workMap.has(id)) { announce('That work is not in the catalogue.'); return; }
    state.workId = id;
    if (resetFilters) { byId('collection-filter').value = ''; byId('collection-family').value = ''; }
    showView('collection', false);
    if (updateHash) writeHash('work', id);
  }

  function initializeStats() {
    const progress = data.progress || {};
    const readingValues = Object.values(readings).filter(Boolean);
    const independentlyReviewed = readingValues.filter((reading) => statusIsReviewed(reading)).length;
    const firstPass = readingValues.filter((reading) => !statusIsReviewed(reading)).length;
    const words = readingValues.reduce((count, reading) => count + asArray(reading.words).length, 0);
    byId('stat-collected').textContent = number(countOr(progress.structured_passages, passages.length));
    byId('stat-first-pass').textContent = number(countOr(progress.first_pass_passages, firstPass));
    byId('stat-words').textContent = number(countOr(progress.word_annotations, words));
    const padaUnits = countOr(progress.source_padapatha_units_annotated, readingValues.reduce((count, reading) => count + countOr(reading.source_pada_unit_count, 0), 0));
    byId('stat-source-units').textContent = padaUnits ? number(padaUnits) + ' source Padapāṭha units' : '';
    byId('stat-reviewed').textContent = number(countOr(progress.independently_reviewed_passages, independentlyReviewed));
    const date = textOf(data.meta?.date);
    byId('edition-date').textContent = date ? 'COLLECTION SNAPSHOT · ' + date : 'OFFLINE READING EDITION';
    byId('scope-note').textContent = textOf(data.meta?.scope_note) || 'An expanding collection. Catalogue records, collected passages and reviewed readings measure different kinds of progress.';
    const coverage = collectedWorks.map((work) => workTitle(work) + ': ' + number(workPassages.get(work.id)?.length || 0) + ' text units');
    byId('reader-coverage').textContent = coverage.join(' · ');
    byId('collection-intro').textContent = number(works.length) + ' named works or recension records. The map can grow across Vedic, philosophical, narrative and devotional traditions.';
    const terms = byId('source-terms-content');
    terms.append(make('p', '', 'The embedded reader groups source segments into passages and normalizes spacing. Search uses a separate form with selected accent marks removed. Displayed source text keeps its recorded spelling and accents. No English source translation is imported.'));
    appendSources(terms, sources);
    sources.forEach((source) => {
      const notes = asArray(source.notes);
      if (!notes.length) return;
      const details = make('details', 'source-record-notes');
      details.append(make('summary', '', sourceLabel(source) + ' · credits and source notes'));
      const list = make('ul', 'source-list');
      notes.forEach((note) => list.append(make('li', '', note)));
      details.append(list);
      terms.append(details);
    });
    terms.append(make('p', '', 'Source-text licences do not automatically license the project software. Catalogue-only and acquired-but-unsegmented works have not been marked as read.'));
    if (collectedWorks.length && firstReadingId) {
      byId('opening-description').textContent = number(collectedWorks.length) + ' named works have passages in the reader. ' + number(readingIds.length) + ' passages have provisional word studies. Begin with the opening Rigvedic hymns and keep source questions in view.';
      byId('start-reading').href = '#desk=' + encodeURIComponent(firstReadingId);
    } else if (collectedWorks.length) {
      byId('opening-description').textContent = 'The original passages are collected here. Read a complete section, search a word and keep its source in view.';
      byId('start-reading').href = '#passage=' + encodeURIComponent(workPassages.get(firstWorkId)?.[0]?.id || '');
      byId('start-reading').textContent = 'Open the primary text ↗';
    } else {
      byId('opening-description').textContent = 'Explore the source-grounded catalogue and the relationships between its texts.';
      byId('start-reading').href = '#view=collection';
      byId('start-reading').textContent = 'Explore the collection ↗';
    }
  }
  function studyTable(headers, rows, caption) {
    const wrapper = make('div', 'table-scroll');
    const table = make('table', 'word-table scope-table');
    table.append(make('caption', '', caption));
    const head = make('thead');
    const tr = make('tr');
    headers.forEach((heading) => { const th = make('th', '', heading); th.scope = 'col'; tr.append(th); });
    head.append(tr);
    table.append(head);
    const body = make('tbody');
    rows.forEach((values) => {
      const row = make('tr');
      values.forEach((value) => {
        const cell = make('td');
        if (value instanceof Node) cell.append(value);
        else cell.textContent = textOf(value);
        row.append(cell);
      });
      body.append(row);
    });
    table.append(body);
    wrapper.append(table);
    return wrapper;
  }
  function studyWorkLink(record) {
    const first = workPassages.get(record.work_id)?.[0];
    return internalLink(first ? 'passage' : 'work', first?.id || record.work_id, record.title || record.title_iast);
  }
  function renderStudy() {
    const study = data.study;
    const overview = byId('study-overview');
    clear(overview);
    if (!study) { overview.append(make('p', 'field-help', 'The study coverage register has not been generated.')); return; }
    const counts = study.upanishads_108_counts || {};
    overview.append(make('p', 'section-intro', number(counts.listed) + ' Muktikā list members identified · ' + number(counts.with_acquired_source) + ' with a captured source · ' + number(counts.with_structured_passages) + ' with passages in the reader.'));
    overview.append(make('p', 'field-help', study.note));
    overview.append(studyTable(['Vedic tradition', 'Named works', 'Sources acquired', 'Works in reader', 'Word-study passages'], asArray(study.veda_coverage).map((row) => [row.veda, number(row.catalogued_works), number(row.acquired_works), number(row.structured_works), number(row.first_pass_passages)]), 'Four traditions. Works and recensions overlap. Word studies and narrative passage notes are separate.'));
    overview.append(studyTable(['Representative Saṃhitā', 'Source', 'Structured units', 'Word-study passages'], asArray(study.minimum_samhita_witnesses).map((row) => [studyWorkLink(row), row.source_acquired ? 'Acquired' : 'Source needed', number(row.structured_passages), number(row.first_pass_passages)]), 'Five named witnesses cover the four Vedas and both Yajurveda branches. Other recensions remain in the catalogue.'));
    const principal = make('details', 'source-disclosure');
    principal.append(make('summary', '', 'The thirteen principal Upaniṣads in this study'));
    principal.append(studyTable(['Upaniṣad', 'Source', 'Structured units', 'Word studies', 'Narrative studies'], asArray(study.principal_upanishads).map((row) => [studyWorkLink(row), row.source_acquired ? 'Acquired' : 'Source needed', number(row.structured_passages), number(row.first_pass_passages), number(row.narrative_passages)]), 'An explicit selection of thirteen. Narrative studies explain whole passages and selected terms. They do not count as exhaustive word coverage.'));
    overview.append(principal);
    const query = normalize(byId('scope-filter').value);
    const status = byId('scope-status').value;
    const members = asArray(study.upanishads_108).filter((row) => {
      const matches = normalize([row.muktika_no, row.title, row.title_deva, row.work_id, row.traditional_veda].join(' ')).includes(query);
      return matches && (status === 'all' || (status === 'missing' && !row.source_acquired) || (status === 'acquired' && row.source_acquired) || (status === 'structured' && row.structured_passages > 0));
    });
    byId('scope-count').textContent = number(members.length) + ' of 108 members shown. Traditional Veda assignments below are the Muktikā list’s claims. They are not claims of composition date or textual containment.';
    const target = byId('scope-members');
    clear(target);
    target.append(studyTable(['No.', 'Upaniṣad', 'Traditional Veda', 'Source coverage', 'Reading'], members.map((row) => {
      const title = make('div');
      title.append(studyWorkLink(row));
      asArray(row.identity_notes).forEach((note) => { const details = make('details', 'word-alternatives'); details.append(make('summary', '', 'Identity or source note'), make('p', '', note)); title.append(details); });
      return [row.muktika_no, title, row.traditional_veda,
        row.structured_passages ? number(row.structured_passages) + ' source units in reader' : row.source_acquired ? 'Captured, structure or edition review pending' : 'Source still needed',
        row.first_pass_passages ? number(row.first_pass_passages) + ' provisional word studies' : row.narrative_passages ? number(row.narrative_passages) + ' passage studies, word analysis pending' : 'Close reading unstarted'];
    }), 'The complete named Muktikā membership register. Captured sources can still be partial, mixed with commentary, or transcriptionally uncertain.'));
    const method = byId('study-method');
    clear(method);
    method.append(notesPanel('What thorough completion requires', study.completion_requirements, false));
    method.append(notesPanel('Scope qualifications', study.scope_limits, false));
  }
  function readHash(scroll) {
    let params;
    try { params = new URLSearchParams(window.location.hash.slice(1)); }
    catch (_) { return; }
    if (params.has('passage')) {
      openPassage(params.get('passage'), false, scroll);
    } else if (params.has('desk')) {
      const id = params.get('desk');
      if (readings[id] && passageMap.has(id)) { state.deskId = id; showView('desk', false); }
      else if (passageMap.has(id)) { openPassage(id, false, scroll); announce('There are no reading notes for that passage yet. The original text is shown.'); }
      else announce('That reading identifier is not in the collection.');
    } else if (params.has('work')) {
      openWork(params.get('work'), false, true);
    } else if (params.has('view')) showView(params.get('view'), false);
  }

  initializeStats();
  populateSelect(byId('reader-work'), collectedWorks.map((work) => ({ value: work.id, label: workTitle(work) })), firstWorkId);
  familyNames.forEach((family) => {
    const option = make('option', '', family);
    option.value = family;
    byId('collection-family').append(option);
  });
  syncReaderSelectors();
  useGroup(false);
  document.querySelectorAll('[data-view]').forEach((button) => button.addEventListener('click', () => showView(button.dataset.view, true)));
  byId('reader-work').addEventListener('change', () => { state.reader.workId = byId('reader-work').value; state.reader.book = ''; state.reader.group = ''; syncReaderSelectors(); useGroup(true); });
  byId('reader-book').addEventListener('change', () => { state.reader.book = byId('reader-book').value; state.reader.group = ''; syncReaderSelectors(); useGroup(true); });
  byId('reader-group').addEventListener('change', () => { state.reader.group = byId('reader-group').value; useGroup(true); });
  byId('script-mode').addEventListener('change', renderReader);
  byId('reader-search').addEventListener('submit', searchPassages);
  byId('clear-search').addEventListener('click', () => { byId('reader-query').value = ''; useGroup(false); byId('reader-query').focus(); });
  byId('previous-group').addEventListener('click', () => moveGroup(-1));
  byId('next-group').addEventListener('click', () => moveGroup(1));
  byId('reader-page-previous').addEventListener('click', () => { state.reader.page -= 1; renderReader(); byId('reader-context-title').scrollIntoView({ block: 'start' }); });
  byId('reader-page-next').addEventListener('click', () => { state.reader.page += 1; renderReader(); byId('reader-context-title').scrollIntoView({ block: 'start' }); });
  let filterTimer;
  byId('collection-filter').addEventListener('input', () => { clearTimeout(filterTimer); filterTimer = setTimeout(renderCollectionTree, 150); });
  byId('collection-family').addEventListener('change', renderCollectionTree);
  byId('scope-filter').addEventListener('input', renderStudy);
  byId('scope-status').addEventListener('change', renderStudy);
  window.addEventListener('hashchange', () => readHash(true));
  readHash(Boolean(window.location.hash));
})();
