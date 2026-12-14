// The rules of learning, without a screen (tests/sent_app_training.mjs runs them).
const Cards = (() => {
  const DAYS = [0, 1, 3, 7, 14, 30];                          // how long a card rests after the 1st, 2nd … right answer in a row
  const id = (c) => { let h = 5381; for (const x of c.q) h = ((h * 33) ^ x.codePointAt(0)) >>> 0; return h.toString(36); };
  const today = (d = new Date()) => Math.floor((d.getTime() - d.getTimezoneOffset() * 60000) / 86400000);
  const shuffle = (a, r = Math.random) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };

  /** seen: {card: [right answers in a row, the day it comes back]} */
  const known = (topic, seen) => topic.cards.filter((c) => (seen[id(c)]?.[0] || 0) >= 1).length;
  /** Cards to study now: the ones due, oldest first, then new ones; all of them when nothing is due. */
  function next(topic, seen, day, most = 15) {
    const due = topic.cards.filter((c) => seen[id(c)] && seen[id(c)][1] <= day).sort((a, b) => seen[id(a)][1] - seen[id(b)][1]), fresh = topic.cards.filter((c) => !seen[id(c)]);
    const now = [...due, ...fresh].slice(0, most);
    return now.length ? now : shuffle(topic.cards).slice(0, most);
  }
  function answered(seen, card, right, day) {
    const box = right ? Math.min((seen[id(card)]?.[0] || 0) + 1, DAYS.length - 1) : 0;
    return { ...seen, [id(card)]: [box, day + DAYS[box]] };
  }

  const same = (a, b) => a.trim().toLowerCase() === b.trim().toLowerCase();
  /** Wrong answers for a card: other cards' answers of the same kind first (a price among prices), never the right one twice. */
  function choices(card, topic, r = Math.random) {
    const out = [card.a], add = (list) => { for (const c of shuffle(list, r)) if (out.length < 4 && !out.some((x) => same(x, c.a))) out.push(c.a); };
    add(topic.cards.filter((c) => (c.k || "") === (card.k || "") && !same(c.q, card.q)));
    if (out.length < 3 && !card.k) add(topic.cards.filter((c) => !c.k));
    return out.length < 3 ? null : shuffle(out, r);
  }
  /** Questions for a practice test: only cards with at least two believable wrong answers. */
  const test = (topics, n, r = Math.random) => shuffle(topics.flatMap((t) => t.cards.map((c) => ({ card: c, topic: t, options: choices(c, t, r) }))).filter((q) => q.options), r).slice(0, n);

  /** "Question = answer", one on each line; also "question, answer" from a spreadsheet, quotes and all. */
  function read(text) {
    const cards = [], odd = [];
    for (const line of text.split(/\r?\n/).map((s) => s.trim()).filter(Boolean)) {
      const m = /^(.+?)\s*(?:=|\t|\s\|\s)\s*(.+)$/.exec(line) || /^"((?:[^"]|"")+)"\s*,\s*"?(.+?)"?$/.exec(line) || /^([^,]+?)\s*,\s*(.+)$/.exec(line) || /^(.+?\?)\s+(.+)$/.exec(line);
      if (m && !(/^question$/i.test(m[1]) && /^answer$/i.test(m[2]))) cards.push({ q: m[1].replace(/""/g, '"').slice(0, 300), a: m[2].replace(/""/g, '"').slice(0, 400) });
      else if (!m) odd.push(line);
    }
    return { cards: cards.slice(0, 500), odd };
  }
  return { id, today, shuffle, known, next, answered, choices, test, read };
})();
if (typeof module !== "undefined") module.exports = Cards;
