// Safe inline scientific formatting (sub/sup/i/em/b only) and bibliographic/affiliation details card for SP_Bench.
window.spBenchAppendRichText = function(parent, raw) {
  const text = raw == null ? '' : String(raw);
  const allowed = { sub: 'sub', sup: 'sup', i: 'i', em: 'em', b: 'b' };
  const tokenRe = /<(\/?)(sub|sup|i|em|b)>/gi;
  const stack = [parent];
  let lastIndex = 0;
  let match;
  while ((match = tokenRe.exec(text)) !== null) {
    if (match.index > lastIndex) {
      stack[stack.length - 1].appendChild(document.createTextNode(text.slice(lastIndex, match.index)));
    }
    const isClose = match[1] === '/';
    const tag = allowed[match[2].toLowerCase()];
    if (!isClose) {
      const node = document.createElement(tag);
      stack[stack.length - 1].appendChild(node);
      stack.push(node);
    } else if (stack.length > 1 && stack[stack.length - 1].tagName.toLowerCase() === tag) {
      stack.pop();
    }
    lastIndex = tokenRe.lastIndex;
  }
  if (lastIndex < text.length) {
    stack[stack.length - 1].appendChild(document.createTextNode(text.slice(lastIndex)));
  }
};

window.spBenchPublication = function(record) {
  const r = record && typeof record === 'object' ? record : {};
  const txt = (v) => (v == null ? '' : String(v).trim());
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  const safeUrl = (u) => {
    try {
      const p = new URL(txt(u));
      return p.protocol === 'http:' || p.protocol === 'https:' ? p.href : '';
    } catch (_) { return ''; }
  };
  const link = (href, label) => {
    const a = el('a', 'sp-pub-link', label);
    a.href = href;
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    a.setAttribute('aria-label', label + ' (opens in a new tab)');
    return a;
  };
  const formatType = (v) => {
    const raw = txt(v);
    const map = { PUBLICATION: 'Publication', PATENT: 'Patent', DATASET: 'Dataset' };
    return map[raw.toUpperCase()] || raw || 'Not specified';
  };
  const formatTier = (v) => {
    const raw = txt(v);
    const map = {
      direct_measurement_evidence: 'Direct measurement provider / group / consortium',
      source_institution_evidence: 'Primary study institution / patent assignee (physical testing site may be internal or contracted)'
    };
    return map[raw] || raw || 'Not specified';
  };
  const formatYearBasis = (v) => {
    const labels = {
      'ChEMBL original document year': 'ChEMBL source document year',
      'ChEMBL date for non-publication source': 'Registered as a dataset source (no publication year)',
      'Publication year unavailable': 'Publication year unavailable in source'
    };
    return labels[txt(v)] || txt(v);
  };
  const authors = Array.isArray(r.authors) ? r.authors.map(txt).filter(Boolean).join(', ') : txt(r.authors);
  const year = typeof r.year === 'number' ? (Number.isInteger(r.year) && r.year > 0 ? String(r.year) : '') : txt(r.year);
  const pubType = formatType(r.documentType);

  const details = el('details', 'sp-bench-publication');
  details.appendChild(el('summary', 'sp-pub-summary', 'Publication & affiliation details'));
  const dl = el('dl', 'sp-pub-meta');
  dl.setAttribute('aria-label', 'Bibliographic and laboratory metadata');

  const addRow = (term, val, missing) => {
    dl.appendChild(el('dt', 'sp-pub-term', term));
    const dd = el('dd', 'sp-pub-desc');
    if (val && val.nodeType === 1) dd.appendChild(val);
    else dd.textContent = val || missing;
    dl.appendChild(dd);
  };
  const addRichRow = (term, rawText, missing) => {
    dl.appendChild(el('dt', 'sp-pub-term', term));
    const dd = el('dd', 'sp-pub-desc');
    const clean = txt(rawText);
    if (clean) window.spBenchAppendRichText(dd, clean);
    else dd.textContent = missing;
    dl.appendChild(dd);
  };
  const addLink = (term, raw, href, label, missing) =>
    addRow(term, !raw ? '' : (href ? link(href, label || href) : 'Invalid URL (HTTP/HTTPS only)'), missing);

  const doiRaw = txt(r.doi).replace(/^doi:\s*/i, '');
  const doiHref = /^https?:\/\//i.test(doiRaw) ? safeUrl(doiRaw)
    : (/^10\.\d+(?:\.\d+)*\/\S+$/.test(doiRaw) ? safeUrl('https://doi.org/' + encodeURI(doiRaw)) : '');
  const pmidRaw = txt(r.pmid).replace(/^pmid:\s*/i, '');
  const pmidHref = /^https?:\/\//i.test(pmidRaw) ? safeUrl(pmidRaw)
    : (/^[1-9]\d*$/.test(pmidRaw) ? safeUrl('https://pubmed.ncbi.nlm.nih.gov/' + pmidRaw + '/') : '');
  const sourceRaw = txt(r.sourceUrl);
  const assayRaw = txt(r.assay), assayUrlRaw = txt(r.assayUrl);
  const assayHref = assayUrlRaw ? safeUrl(assayUrlRaw)
    : (/^CHEMBL\d+$/i.test(assayRaw) ? safeUrl('https://www.ebi.ac.uk/chembl/explore/assay/' + assayRaw.toUpperCase()) : '');
  const assayVal = assayHref ? link(assayHref, assayRaw || assayHref)
    : (assayUrlRaw ? (assayRaw ? assayRaw + ' (invalid URL; HTTP/HTTPS only)' : 'Invalid URL (HTTP/HTTPS only)') : assayRaw);

  const instLabel = txt(r.group) + (txt(r.country) ? ` (${txt(r.country)})` : '');
  addRow('Institution / Laboratory', instLabel, 'Not assigned');
  addRow('Attribution Tier', formatTier(r.attributionTier), 'Not specified');
  addRow('Source Affiliation / Department', txt(r.rawAffiliation), 'Not available');
  addRichRow('Title', r.title, 'Title not specified');
  addRow('Authors', authors, 'Authors not specified');
  addRow('Journal / Venue', txt(r.journal), 'Journal not specified');
  addRow('Publication Year', year, 'Year unavailable');
  addRow('Year Basis', formatYearBasis(r.yearBasis), 'Not specified');
  addRow('Document Type', pubType, 'Not specified');
  addLink('DOI', doiRaw, doiHref, doiRaw, 'Not assigned');
  addLink('PMID', pmidRaw, pmidHref, pmidRaw, 'Not assigned');
  addRow('Patent ID', txt(r.patent), 'Not assigned');
  addRow('ChEMBL Document ID', txt(r.document), 'Not specified');
  addLink('Primary Source', sourceRaw, safeUrl(sourceRaw), 'Open source document', 'Not available');
  addRow('ChEMBL Assay', assayVal, 'Not available');

  details.appendChild(dl);
  return details;
};
