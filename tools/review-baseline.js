// The "before" version the studio's review page compares an item with (js/review.js): backup/before/<id>.json.
//
// An item carries a review note (item.authorReview) while the author has not checked the tools' changes yet.
// Its baseline is the last version the author had accepted: the one without a note, or, for an item that was
// added with a note, the first version that was added. It stays the same however many times the item changes
// under that note, and goes away once the item is marked as reviewed.

const noteOf = item => (item && item.authorReview && String(item.authorReview.note || '').trim()) || '';

// Content only: the note and the edit date are not changes to the question.
function content(item) {
  const { authorReview, updatedAt, ...rest } = item;
  return rest;
}

function canonical(value) {
  if (Array.isArray(value)) return value.map(canonical);
  if (value && typeof value === 'object') return Object.keys(value).sort().reduce((o, k) => { o[k] = canonical(value[k]); return o; }, {});
  return value;
}
const sameContent = (a, b) => JSON.stringify(canonical(content(a))) === JSON.stringify(canonical(content(b)));

// prev: the item in the previous backup (null when it is new); item: now; baseline: the one kept so far.
function nextBaseline(prev, item, baseline) {
  if (!noteOf(item)) return null;
  if (!prev) return baseline || null;
  const strip = v => { const { authorReview, ...rest } = v; return rest; };
  if (!noteOf(prev)) return strip(prev);
  // A new note that does not continue the old one: the old one was reviewed between two backups.
  if (!noteOf(item).includes(noteOf(prev)) && prev.authorReview.flaggedAt !== item.authorReview.flaggedAt) return strip(prev);
  if (baseline) return baseline;
  return sameContent(prev, item) ? null : strip(prev);
}

module.exports = { nextBaseline, sameContent, noteOf };
