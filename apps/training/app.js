// Staff training: study a topic's cards, take a practice test, add your own. Everybody has a name and their own progress.
(async () => {
  const root = document.getElementById("app"), C = window.CONTENT;
  const tint = /^#[0-9a-f]{6}$/i.test(C.color) ? C.color : "#C8321F", [r, g, b] = [1, 3, 5].map((i) => (parseInt(tint.slice(i, i + 2), 16) / 255) ** 2.2);
  document.documentElement.style.setProperty("--tint", tint);
  document.documentElement.style.setProperty("--on", 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.3 ? "#14110e" : "#fff");        // words on a light brand color are dark
  let kept = await rosty.all(), who = "", page = null;

  /** h("button.big", {onclick}, "words", child): text always goes in as text. */
  function h(tag, props, ...kids) {
    const [name, ...cls] = tag.split("."), e = document.createElement(name);
    if (cls.length) e.className = cls.join(" ");
    for (const [k, v] of Object.entries(props || {})) k in e ? (e[k] = v) : e.setAttribute(k, v);
    e.append(...kids.flat().filter((k) => k !== null && k !== undefined && k !== false));
    return e;
  }
  const show = (draw) => { page = draw; root.replaceChildren(...draw().flat().filter(Boolean)); scrollTo(0, 0); };
  const keep = (k, v) => { kept[k] = v; rosty.save(k, v); };
  const drop = (k) => { delete kept[k]; rosty.drop(k); };
  const of = (start) => Object.entries(kept).filter(([k]) => k.startsWith(start));
  const people = () => of("p:").map(([k, v]) => ({ id: k.slice(2), ...v })).sort((a, b) => a.name.localeCompare(b.name));
  const own = () => of("c:").map(([k, v]) => ({ id: k, name: v.name, cards: v.cards, own: true }));
  const topics = () => [...C.topics, ...own()].filter((t) => t.cards.length);
  const seen = (t) => kept[`s:${who}:${t.id}`] || {};
  const back = (to) => h("button.back", { onclick: () => show(to), ariaLabel: "Back" }, "‹ Back");
  const count = (n, one) => `${n} ${one}${n === 1 ? "" : "s"}`;

  rosty.changed = async () => { kept = await rosty.all(); if (page === home || page === names) show(page); };       // never in the middle of a card

  // ── who ──
  function names() {
    const field = h("input", { placeholder: "First name", maxLength: 30, autocomplete: "off", enterKeyHint: "done" });
    const add = () => {
      const name = field.value.trim();
      if (!name) return;
      const had = people().find((p) => p.name.toLowerCase() === name.toLowerCase());
      who = had ? had.id : Math.random().toString(36).slice(2, 10);
      if (!had) keep("p:" + who, { name });
      show(home);
    };
    field.onkeydown = (e) => { if (e.key === "Enter") add(); };
    return [h("p.small", {}, C.business), h("h1", {}, "Who’s training?"),
      h("div.people", {}, people().map((p) => h("button.person", { onclick: () => { who = p.id; show(home); } }, h("b", {}, p.name), h("span", {}, last(p.id))))),
      h("div.row", {}, field, h("button.main", { onclick: add }, "Start"))];
  }
  function last(id) {
    const t = of(`t:${id}:`).map(([, v]) => v).sort((a, b) => b.at - a.at)[0];
    return t ? `Last test: ${t.right} of ${t.of}` : "No test yet";
  }

  // ── home ──
  function home() {
    const me = people().find((p) => p.id === who);
    if (!me) return names();
    const list = topics(), all = list.reduce((n, t) => n + t.cards.length, 0), got = list.reduce((n, t) => n + Cards.known(t, seen(t)), 0);
    const tests = of(`t:${who}:`).map(([, v]) => v).sort((a, b) => b.at - a.at).slice(0, 5);
    return [h("div.top", {}, h("p.small", {}, C.business), h("button.quiet", { onclick: () => show(names) }, "Not " + me.name + "?")),
      h("h1", {}, "Hi, " + me.name + "."), h("p.lead", {}, got ? `You know ${got} of ${all} cards.` : `${count(all, "card")} to learn. Pick a topic.`),
      h("div.topics", {}, list.map((t) => {
        const n = Cards.known(t, seen(t)), due = t.cards.filter((c) => seen(t)[Cards.id(c)]?.[1] <= Cards.today()).length;
        return h("button.topic", { onclick: () => study(t) }, h("b", {}, t.name), h("span", {}, n === t.cards.length ? "You know them all" : due ? `${due} to look at again` : `${n} of ${t.cards.length}`),
          h("i", {}, h("u", { style: `width:${Math.round(100 * n / t.cards.length)}%` })));
      })),
      h("button.main.wide", { onclick: () => test() }, "Take a practice test"),
      tests.length ? h("section", {}, h("h2", {}, "Your last tests"), tests.map((t) => h("div.line", {}, h("span", {}, new Date(t.at).toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric" })), h("b", {}, `${t.right} of ${t.of}`)))) : null,
      h("button.quiet", { onclick: () => show(lists) }, "Add your own cards")];
  }

  // ── study ──
  function study(topic) {
    let todo = Cards.next(topic, seen(topic), Cards.today()), right = 0, firsts = todo.length, wrong = new Set();
    const card = () => {
      const c = todo[0];
      if (!c) return [h("h1", {}, "Done."), h("p.lead", {}, `${right} of ${firsts} right the first time.` + (right === firsts ? "" : " The others come first next time.")),
        h("button.main.wide", { onclick: () => study(topic) }, "Keep going"), h("button.quiet", { onclick: () => show(home) }, "Back to the topics")];
      return [h("div.top", {}, back(home), h("p.small", {}, `${topic.name} · ${todo.length} left`)), h("div.card", {}, h("p", {}, c.q)), h("button.main.wide", { onclick: () => show(() => answer(c)) }, "Show the answer")];
    };
    const say = (c, yes) => {
      todo.shift();
      if (yes && !wrong.has(c)) right++;
      if (!yes) { wrong.add(c); todo.splice(Math.min(3, todo.length), 0, c); }                                     // once more in this round
      if (yes ? !wrong.has(c) : true) keep(`s:${who}:${topic.id}`, Cards.answered(seen(topic), c, yes, Cards.today()));
      show(card);
    };
    const answer = (c) => [h("div.top", {}, back(home), h("p.small", {}, `${topic.name} · ${todo.length} left`)), h("div.card.open", {}, h("p.asked", {}, c.q), h("p", {}, c.a), c.more ? h("p.more", {}, c.more) : null),
      h("div.two", {}, h("button.main.no", { onclick: () => say(c, false) }, "Not yet"), h("button.main", { onclick: () => say(c, true) }, "I knew it"))];
    show(card);
  }

  // ── a practice test ──
  function test() {
    const qs = Cards.test(topics(), 10), missed = [];
    let at = 0;
    if (qs.length < 3) return show(() => [back(home), h("h1", {}, "Not enough cards yet."), h("p.lead", {}, "A test needs at least three cards with answers that can be mixed up.")]);
    const ask = () => {
      const q = qs[at];
      if (!q) {
        const n = qs.length - missed.length;
        keep(`t:${who}:${Date.now()}`, { at: Date.now(), right: n, of: qs.length });
        return [h("h1", {}, `${n} of ${qs.length}`), h("p.lead", {}, n === qs.length ? "Every one right." : "Look at these again:"),
          missed.map((m) => h("div.missed", {}, h("p", {}, m.card.q), h("b", {}, m.card.a))),
          h("button.main.wide", { onclick: test }, "Another test"), h("button.quiet", { onclick: () => show(home) }, "Back to the topics")];
      }
      const next = h("button.main.wide", { hidden: true, onclick: () => { at++; show(ask); } }, at + 1 === qs.length ? "See your score" : "Next");
      const opts = q.options.map((o) => h("button.option", { onclick: (e) => {
        if (!next.hidden) return;
        if (o !== q.card.a) { missed.push(q); e.currentTarget.classList.add("bad"); }
        opts.find((b) => b.textContent === q.card.a).classList.add("good");
        next.hidden = false; next.scrollIntoView({ block: "nearest" });
      } }, o));
      return [h("div.top", {}, back(home), h("p.small", {}, `Question ${at + 1} of ${qs.length}`)), h("h2.ask", {}, q.card.q), h("div.options", {}, opts), next];
    };
    show(ask);
  }

  // ── your own cards ──
  function lists() {
    const name = h("input", { placeholder: "Name of the list, like Opening", maxLength: 40 }), text = h("textarea", { rows: 8, placeholder: "When do we open? = 11 in the morning\nWhere are the to-go boxes? = Under the register" });
    const note = h("p.small", {}, "One card on each line: the question, =, the answer. You can paste two columns from a spreadsheet.");
    const read = () => Cards.read(text.value);
    text.oninput = () => { const { cards, odd } = read(); note.textContent = cards.length || odd.length ? count(cards.length, "card") + (odd.length ? `. No answer found in: ${odd[0].slice(0, 60)}` : ".") : "One card on each line: the question, =, the answer."; };
    const save = () => {
      const { cards } = read();
      if (!cards.length) { note.textContent = "Write at least one line with a question, =, and its answer."; return; }
      const title = name.value.trim() || "Our own", had = own().find((t) => t.name.toLowerCase() === title.toLowerCase());
      keep(had ? had.id : "c:" + Date.now().toString(36), { name: title, cards: had ? [...had.cards.filter((c) => !cards.some((n) => n.q === c.q)), ...cards] : cards });
      show(lists);
    };
    return [back(home), h("h1", {}, "Your own cards"), own().map((t) => {
      const b = h("button.quiet", { onclick: () => { if (b.dataset.sure) { drop(t.id); of("s:").filter(([k]) => k.endsWith(":" + t.id)).forEach(([k]) => drop(k)); show(lists); } else { b.dataset.sure = "1"; b.textContent = "Delete it?"; } } }, "Delete");
      return h("div.line", {}, h("span", {}, t.name), h("b", {}, count(t.cards.length, "card")), b);
    }), name, text, note, h("button.main.wide", { onclick: save }, "Save these cards"),
      people().length ? h("section", {}, h("h2", {}, "People"), people().map((p) => {
        const b = h("button.quiet", { onclick: () => { if (b.dataset.sure) { [`s:${p.id}:`, `t:${p.id}:`].flatMap(of).forEach(([k]) => drop(k)); drop("p:" + p.id); if (p.id === who) who = ""; show(p.id === who || !who ? names : lists); } else { b.dataset.sure = "1"; b.textContent = "Delete them and their progress?"; } } }, "Delete");
        return h("div.line", {}, h("span", {}, p.name), h("b", {}, last(p.id)), b);
      })) : null];
  }

  show(people().length === 1 ? (who = people()[0].id, home) : names);
})();
