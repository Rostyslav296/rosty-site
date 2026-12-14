// What Rosty gives the app: a place to keep things, and nothing else. In a plain browser it forgets when the page closes.
window.rosty = (() => {
  const port = window.webkit?.messageHandlers?.rosty, mem = {};
  const ask = (o) => (port ? port.postMessage(o) : Promise.resolve(null));
  return {
    all: async () => Object.fromEntries(Object.entries((await ask({ do: "all" })) || mem).map(([k, v]) => [k, JSON.parse(v)])),
    save: (k, v) => { const s = JSON.stringify(v); mem[k] = s; return ask({ do: "save", key: k, value: s }); },
    drop: (k) => { delete mem[k]; return ask({ do: "drop", key: k }); },
    changed: null,                                             // called when the owner's other device changed something
  };
})();
