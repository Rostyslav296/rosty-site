// rostyai.com/start and /account.html: a business's Rosty account (api.rostyai.com; rosty-server/src/account.js). No cookies: the key to the
// account is in this tab only and is gone when it closes. Nothing here asks for a card: that is Stripe's page.
(function () {
  "use strict";
  var local = /^(127\.0\.0\.1|localhost)$/.test(location.hostname), API = (local && new URLSearchParams(location.search).get("api")) || "https://api.rostyai.com";
  var PLANS = { assistant: ["Assistant", "$49"], automation: ["Automation", "$99"], custom: ["Custom", "$299"] };
  var page = document.getElementById("account"), start = page.dataset.page === "start", key = "", a = null, email = "", trial = "", name = "", code = "", isNew = false;
  var store = { get: function (b, k) { try { return b.getItem(k) || ""; } catch (x) { return ""; } }, set: function (b, k, v) { try { v ? b.setItem(k, v) : b.removeItem(k); } catch (x) {} } };

  function el(tag, props, kids) {
    var n = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) { if (k in n && k !== "list") n[k] = props[k]; else n.setAttribute(k, props[k]); });
    [].concat(kids || []).forEach(function (c) { if (c) n.append(c); });
    return n;
  }
  function nice(day) { return day ? new Date(day + "T12:00:00").toLocaleDateString("en-US", { month: "long", day: "numeric", year: "numeric" }) : ""; }
  function ago(sec) {
    var m = Math.round((Date.now() / 1000 - sec) / 60);
    return m < 2 ? "just now" : m < 60 ? m + " minutes ago" : m < 1440 ? Math.round(m / 60) + (m < 90 ? " hour ago" : " hours ago") : Math.round(m / 1440) + (m < 2160 ? " day ago" : " days ago");
  }
  function call(method, path, body) {
    var h = {};
    if (key) h.Authorization = "Bearer " + key;
    if (body) h["Content-Type"] = "application/json";
    return fetch(API + path, { method: method, headers: h, body: body ? JSON.stringify(body) : undefined }).catch(function () { throw { message: "Rosty wasn’t reached. Check the internet and try again." }; })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (o) { if (r.ok) return o; var e = o.error || {}; throw { status: r.status, code: e.code, message: e.message || "Something went wrong. Try again in a minute." }; }); });
  }
  /** This browser's own random number, so it is one line in the account's list however often it signs in. */
  function device() {
    var id = store.get(localStorage, "rosty.browser");
    if (!id) { id = "web-" + Array.from(crypto.getRandomValues(new Uint8Array(12)), function (b) { return b.toString(16).padStart(2, "0"); }).join(""); store.set(localStorage, "rosty.browser", id); }
    var u = navigator.userAgent, on = /iPad/.test(u) ? "iPad" : /iPhone/.test(u) ? "iPhone" : /Android/.test(u) ? "Android" : /Windows/.test(u) ? "Windows" : /Mac/.test(u) ? "Mac" : "a computer";
    return { id: id, system: "Browser on " + on, app: "rostyai.com" };
  }

  // ── the pieces ──
  function show() { page.replaceChildren.apply(page, arguments); }
  function field(label, props, hint) { var i = el("input", props); return el("label", { className: "full" }, [label, hint ? el("span", {}, " " + hint) : null, i]); }
  function button(text, how, f) {
    var b = el("button", { className: "btn " + how, type: f ? "button" : "submit", textContent: text });
    if (f) b.addEventListener("click", function () { busy(b, f); });
    return b;
  }
  function busy(b, f) {
    var was = b.textContent, say = page.querySelector("[role=alert]");
    if (say) say.textContent = "";
    b.disabled = true; b.textContent = "One moment…";
    return Promise.resolve().then(f).catch(function (e) {
      if (e && e.status === 401) { forget(); signIn("You were signed out. Sign in again."); return; }
      var n = page.querySelector("[role=alert]");
      if (n) n.textContent = (e && e.message) || "Something went wrong. Try again in a minute.";
    }).then(function () { b.disabled = false; b.textContent = was; });
  }
  function form(title, lead, kids, go, text) {
    var b = button(text, "primary"), f = el("form", { className: "card form", noValidate: false }, [el("div", { className: "full" }, [el("h2", { textContent: title }), lead ? el("p", {}, lead) : null])].concat(kids, [el("div", { className: "full send" }, [b]), el("p", { className: "note full", role: "alert" })]));
    f.addEventListener("submit", function (ev) { ev.preventDefault(); busy(b, function () { return go(new FormData(f)); }); });
    return f;
  }
  function forget() { key = ""; a = null; store.set(sessionStorage, "rosty.key", ""); }
  function took(r) { key = r.key; a = r.account; store.set(sessionStorage, "rosty.key", key); }

  // ── signing in ──
  function signIn(note) {
    var kids = [];
    if (start) {
      kids.push(field("Your key", { name: "trial", value: trial, placeholder: "ROSTY-XXXX-XXXX-XXXX", autocomplete: "off", spellcheck: false, required: true, className: "mono" }));
      kids.push(field("Your business’s name", { name: "name", value: name, autocomplete: "organization", maxLength: 120, required: true }));
    }
    kids.push(field("Email address", { name: "email", type: "email", value: email, autocomplete: "email", maxLength: 200, required: true }, start ? "You’ll sign in to Rosty with it. No password." : ""));
    var f = form(start ? "Open your Rosty" : "Sign in", start ? "" : "With the email address you use in Rosty. No password.", kids, function (d) {
      email = String(d.get("email")).trim(); trial = String(d.get("trial") || ""); name = String(d.get("name") || ""); code = ""; isNew = false;
      return call("POST", "/account/code", { email: email }).then(function () { numbers(); });
    }, "Email me six numbers");
    show(f);
    if (note) f.querySelector("[role=alert]").textContent = note;
  }
  function numbers() {
    var kids = [field("The six numbers", { name: "code", value: code, inputMode: "numeric", autocomplete: "one-time-code", maxLength: 9, placeholder: "000 000", required: true, className: "mono" })];
    if (isNew) kids.push(field("Your business’s name", { name: "name", autocomplete: "organization", maxLength: 120, required: true }));
    var f = form("Look in your email", "We sent six numbers to " + email + ". They work for ten minutes. Not there? Look in your junk mail.", kids, function (d) {
      if (isNew) name = String(d.get("name"));
      code = String(d.get("code"));
      return call("POST", "/account/open", { email: email, code: code, name: name, trial: trial, make: isNew, device: device() }).then(function (r) { took(r); trial = code = ""; start ? opened() : account(); window.scrollTo(0, 0); }, function (e) {
        if (e.code !== "none") throw e;
        isNew = true; numbers(); page.querySelector("[role=alert]").textContent = "There’s no Rosty account with this address. Check it, or type your business’s name to make one.";
      });
    }, isNew ? "Make the account" : start ? "Open Rosty" : "Sign in");
    f.querySelector(".send").append(button("Start over", "line", function () { signIn(); }));
    show(f);
    f.querySelector(isNew ? "[name=name]" : "input").focus();
  }

  // ── after a key ──
  function opened() {
    show(el("div", { className: "card open" }, [
      el("p", { className: "big", textContent: "Rosty is open." }),
      el("p", { textContent: "Rosty " + PLANS[a.plan][0] + (a.until ? ", free until " + nice(a.until) + "." : ".") + " There’s no card on it, and nothing is charged when it ends." }),
      el("h3", { textContent: "Now open Rosty on your own devices" }),
      el("ol", {}, [el("li", { textContent: page.dataset.get }), el("li", { textContent: "Choose Sign in, and use " + a.email + "." }), el("li", { textContent: "Every device you sign in on is open. They keep your records on them, not with us." })]),
      el("p", {}, [el("a", { className: "btn line", href: "account.html", textContent: "See my account" })]),
    ]));
  }

  // ── the account ──
  function standing() {
    if (!a.by) return "A trial key from your Rosty rep opens it" + (a.card ? ", or choose a plan here." : ", or a plan you choose in the Rosty app on an iPhone, iPad or Mac.");
    if (!a.open) return (a.by === "trial" ? "Your free trial ended" : "This plan ended") + (a.until ? " on " + nice(a.until) : "") + ". Nothing was deleted.";
    return { apple: "Apple bills it. This month runs to " + nice(a.until) + ". Change or cancel it in your Apple Account, under Subscriptions.", card: "Paid by card. This month runs to " + nice(a.until) + ".",
      trial: "Free until " + nice(a.until) + ". No card, and nothing is charged when it ends." }[a.by] || (a.until ? "From your Rosty rep, until " + nice(a.until) + "." : "From your Rosty rep.");
  }
  function again(r) { a = r; account(); }
  function account(note) {
    var out = [], plan = [el("p", { className: "big", textContent: a.by ? "Rosty " + PLANS[a.plan][0] : "No plan yet" }), el("p", { textContent: standing() })];
    if (a.open) plan.push(el("p", { textContent: Math.round(a.used * 100) + "% of this month’s AI used." }));
    if (a.by === "card" && a.open && a.bills) plan.push(button("Change plan, card or receipts", "primary", function () { return call("POST", "/account/bills", {}).then(function (r) { location.href = r.url; }); }));
    else if (a.card && !(a.open && (a.by === "apple" || (a.by === "rep" && !a.until)))) {
      plan.push(el("div", { className: "choose" }, Object.keys(PLANS).map(function (p) {
        return el("div", {}, [el("b", { textContent: PLANS[p][0] }), el("span", { textContent: PLANS[p][1] + " a month" }), button("Pay by card", p === "automation" ? "primary small" : "line small", function () { return call("POST", "/account/card", { plan: p }).then(function (r) { location.href = r.url; }); })]);
      })));
      plan.push(el("p", { className: "fine", textContent: "You pay on Stripe’s page; we never see your card number. It renews every month until you cancel, here." }));
    }
    out.push(el("div", { className: "card" }, plan));

    var f = form("Use a trial key", "A key from your Rosty rep adds to the days you have.", [field("Key", { name: "trial", placeholder: "ROSTY-XXXX-XXXX-XXXX", autocomplete: "off", required: true, className: "mono" })], function (d) { return call("POST", "/account/trial", { trial: d.get("trial") }).then(again); }, "Use it");
    out.push(f);

    out.push(el("div", { className: "card" }, [el("h2", { textContent: "Signed in on" }), el("ul", { className: "devices" }, a.devices.map(function (d) {
      return el("li", {}, [el("span", {}, [el("b", { textContent: d.system || "A device" }), el("small", { textContent: d.here ? "This browser" : "Last seen " + ago(d.seen) })]),
        d.here ? null : button("Sign out", "line small", function () { return call("DELETE", "/account/devices/" + d.id).then(again); })]);
    }))]));
    out.push(el("div", { className: "card" }, [el("h2", { textContent: a.name || "Your business" }), el("p", { textContent: "Signed in as " + a.email + "." }), el("p", { className: "send" }, [
      button("Sign out here", "line", function () { return call("POST", "/account/leave", {}).catch(function () {}).then(function () { forget(); signIn(); }); }), button("Delete the account", "plain", function () { ask(); })])]));
    out.push(el("p", { className: "note", role: "alert", textContent: note || "" }));
    show.apply(null, out);
  }
  function ask() {
    show(el("div", { className: "card" }, [el("h2", { textContent: "Delete this account?" }),
      el("p", { textContent: "Your email address, plan, list of devices and your rep’s setup are deleted from our service, and every device is signed out. Your files stay on your own devices. This can’t be undone." + (a.by === "apple" ? " Apple goes on billing the subscription until you cancel it in your Apple Account." : "") }),
      el("p", { className: "send" }, [button("Delete the account", "primary", function () { return call("DELETE", "/account").then(function () { forget(); show(el("div", { className: "card" }, [el("h2", { textContent: "Deleted." }), el("p", { textContent: a.apple ? "Until the paid month and the calendar month are over, we keep a scrambled number for your Apple subscription, its plan and last day, and how much AI it used. Nothing else of your account is left on our service." : "Nothing of your account is left on our service." })])); }); }), button("Keep it", "line", function () { account(); })]),
      el("p", { className: "note", role: "alert" })]));
  }

  // ── begin ──
  if (start) {
    trial = decodeURIComponent(location.hash.slice(1)).slice(0, 40);
    if (trial) history.replaceState(null, "", location.pathname + location.search);          // a key isn't left in the address
    signIn();
  } else {
    key = store.get(sessionStorage, "rosty.key");
    var back = new URLSearchParams(location.search), paid = back.has("paid");
    if (!key) signIn(); else call("GET", "/account").then(function (r) { a = r; account(paid ? "Thank you. Your plan opens in a moment; reload this page if it doesn’t show yet." : ""); }, function (e) { if (e.status === 401) { forget(); signIn(); } else { signIn(e.message); } });
  }
})();
