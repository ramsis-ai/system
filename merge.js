// Zusammenführen und Vergleichen von Datenständen (ohne DOM, einzeln testbar).
// merge3: gemeinsamer Ausgangsstand (base) + eigener Stand (local) + anderer Stand (remote) → beide Änderungen bleiben erhalten.
// compareCopy: zeigt, was in einer Sicherung steht, im aktuellen Stand aber fehlt. Ergänzt nur, löscht nie.

const isObj = v => v !== null && typeof v === "object" && !Array.isArray(v);
const clone = v => v === undefined ? undefined : JSON.parse(JSON.stringify(v));
export function eq(a, b){
  if (a === b) return true;
  if (Array.isArray(a)) return Array.isArray(b) && a.length === b.length && a.every((x, i) => eq(x, b[i]));
  if (isObj(a) && isObj(b)) { const k = new Set([...Object.keys(a), ...Object.keys(b)]); for (const x of k) if (!eq(a[x], b[x])) return false; return true; }
  return false;
}
const AUTO = new Set(["dq", "wq", "evDyn"]);
const POS = new Set(["builders", "ms"]);              // feste Plätze: Position zählt
const WHOLE = new Set(["s", "order", "chestList"]);   // nur als Ganzes sinnvoll
const ADD = new Set(["essenz", "seelen"]);            // Guthaben: beide Änderungen verrechnen
const MULTI = new Set(["deko", "buys", "chests"]);    // Gleiches darf mehrfach vorkommen (id ist hier die Artikel-Nummer)
const keyOf = (x, name) => {
  if (!isObj(x)) return "v:" + JSON.stringify(x);
  if (MULTI.has(name)) return "j:" + JSON.stringify(x);
  if (x.id !== undefined) return "i:" + x.id;
  if (name === "actions") return "n:" + x.name;
  if (["weights", "food", "steps", "sleep"].includes(name) && x.d) return "d:" + x.d;
  if (name === "kinoNew") return "t:" + x.title;
  return "j:" + JSON.stringify(x);
};
const uniq = (arr, name) => { const s = new Set(arr.map(x => keyOf(x, name))); return s.size === arr.length; };

function mergeArr(b, l, r, name){
  b = Array.isArray(b) ? b : [];
  if (WHOLE.has(name)) return clone(l);
  if (POS.has(name)) return l.length === r.length ? l.map((x, i) => merge3(b[i], x, r[i], name)) : clone(l.length > r.length ? l : r);
  if (!MULTI.has(name) && uniq(b, name) && uniq(l, name) && uniq(r, name)) {
    const mk = a => new Map(a.map(x => [keyOf(x, name), x])), B = mk(b), L = mk(l), R = mk(r), out = [];
    const put = (k, own, other) => {
      const o = own.get(k);
      if (other.has(k)) out.push(merge3(B.get(k), L.get(k), R.get(k), name));
      else if (!B.has(k) || !eq(o, B.get(k))) out.push(clone(o)); // neu oder geändert: behalten. Sonst auf der anderen Seite bewusst gelöscht.
    };
    for (const k of L.keys()) put(k, L, R);
    for (const k of R.keys()) if (!L.has(k)) put(k, R, L);
    return out;
  }
  const cnt = a => { const m = new Map(); a.forEach(x => { const k = JSON.stringify(x); m.set(k, (m.get(k) || 0) + 1); }); return m; };
  const B = cnt(b), L = cnt(l), R = cnt(r), out = [];
  new Set([...L.keys(), ...R.keys()]).forEach(k => {
    const n = Math.max(0, (L.get(k) || 0) + (R.get(k) || 0) - (B.get(k) || 0));
    for (let i = 0; i < n; i++) out.push(JSON.parse(k));
  });
  return out;
}
// Hat ein Gerät mit altem Stand überschrieben? Jeder Speichervorgang trägt seine Kennung (wid) in die Liste wids ein.
// Fehlt die Kennung des letzten bekannten Stands im neuen Stand, stammt dieser nicht davon ab. Reicht die Liste nicht weit genug zurück, gilt er als in Ordnung.
export function fork(known, next){
  if (!known || !next || !known.wid || known.wid === next.wid) return false;
  const w = next.wids || []; if (w.includes(known.wid)) return false;
  return !((next.rev || 0) - (known.rev || 0) >= Math.max(1, w.length));
}
export function merge3(base, local, remote, name = ""){
  if (eq(local, remote)) return clone(local);
  if (eq(local, base)) return clone(remote);
  if (eq(remote, base)) return clone(local);
  if (Array.isArray(local) && Array.isArray(remote)) return mergeArr(base, local, remote, name);
  if (isObj(local) && isObj(remote)) {
    const b = isObj(base) ? base : {}, out = {};
    // Gezeigte Stufen im Dorf: neuere Saison gilt, innerhalb einer Saison die höhere Stufe
    if (name === "geb" && "k" in local && "k" in remote) {
      if (local.k !== remote.k) return clone(local.k > remote.k ? local : remote);
      const s = {...remote.s}; Object.entries(local.s || {}).forEach(([k, v]) => { s[k] = Math.max(v, s[k] || 0); }); return {...clone(remote), u: Math.max(local.u || 0, remote.u || 0), s};
    }
    // Automatisch erzeugte Quests und Ereignisse: Was schon im Konto steht, gilt (sonst verdoppeln zwei Geräte die Liste). Abgeholt bleibt abgeholt.
    if (AUTO.has(name)) {
      for (const k of new Set([...Object.keys(remote), ...Object.keys(local)])) {
        const l = local[k], r = remote[k];
        out[k] = clone(r === undefined ? l : l === undefined || b[k] === undefined || !eq(r, b[k]) ? r : l);
        if (isObj(l) && isObj(r) && (l.claimed || r.claimed)) out[k].claimed = l.claimed || r.claimed;
      }
      return out;
    }
    for (const k of new Set([...Object.keys(remote), ...Object.keys(local)])) { const v = merge3(b[k], local[k], remote[k], k); if (v !== undefined) out[k] = v; }
    return out;
  }
  if (ADD.has(name) && typeof local === "number" && typeof remote === "number") return Math.max(0, local + remote - (Number(base) || 0));
  if (local === undefined) return clone(remote); // geändert schlägt gelöscht
  return clone(local);
}
// Automatische Garmin-Einträge und Bibliothekstitel können auf zwei Geräten gleichzeitig entstehen: nur einmal behalten.
export function dedupe(D){
  const seen = new Set();
  D.log = (D.log || []).filter(l => { if (!/automatisch/.test(l.note || "")) return true; const k = l.d + "|" + l.a; if (seen.has(k)) return false; seen.add(k); return true; });
  const t = new Set();
  D.lib = (D.lib || []).filter(x => { const k = x.cat + "|" + String(x.title).trim().toLowerCase(); if (t.has(k)) return false; t.add(k); return true; });
  return D;
}

// Derselbe Meisterstern auf zwei Geräten gleichzeitig gutgeschrieben: Essenz nur einmal zählen (Guthaben werden sonst addiert)
export function sterneAusgleich(b, l, r, m){
  const L = x => ((x || {}).ui || {}).sterne || [], alt = new Set(L(b).map(x => x.id)), dort = new Map(L(r).map(x => [x.id, x.e || 0]));
  const zuviel = L(l).filter(x => !alt.has(x.id) && dort.has(x.id)).reduce((s, x) => s + Math.min(x.e || 0, dort.get(x.id)), 0);
  if (zuviel && m.inv) m.inv.essenz = Math.max(0, (m.inv.essenz || 0) - zuviel);
  return m;
}

// ---------- Vergleich mit einer Sicherung ----------
const de = iso => { const m = String(iso || "").match(/^(\d{4})-(\d\d)-(\d\d)/); return m ? `${m[3]}.${m[2]}.` : ""; };
const has = v => v !== undefined && v !== null && v !== "" && v !== false && v !== 0 && !(Array.isArray(v) && !v.length) && !(isObj(v) && !Object.keys(v).length);
const ONCE = new Set(["Tagesplanung gemacht", "Tagesabschluss gemacht", "Schlafziel erreicht", "Schrittziel erreicht", "Pünktlich aufgestanden", "Pünktlich ins Bett", "active365-Einheit", "Ausgaben eingetragen"]);
const SKIP = new Set(["v", "rev", "wid", "wids", "weg", "sync", "body", "cal", "ui", "dq", "kinoNew", "lootV", "libUndo", "profile", "log", "tasks", "coc", "lib", "settings", "loot", "chestList"]);
const GRP = {tb: "Tagebuch", rb: "Rückblicke", css: "active365", bank: "Bank", dorf: "Dorf", termine: "Prüfungstermine", studium: "Studium", ideen: "Ideen", skills: "Fertigkeiten", spend: "Ausgaben", jokers: "Joker", chests: "Truhen", boxes: "Lootboxen", buys: "Shop-Käufe", inv: "Inventar", woop: "Sessions", recov: "Recovery-Quests", srbaiLog: "Automatik-Check", yg: "Jahresziele", sleep: "Schlaf", wish: "Wunschliste", plans: "Tagesplan", reihen: "Reihen", watch: "Watchliste", relics: "Relikte", ibosses: "Bosse", actions: "Aktionen", evClaim: "Events", evDyn: "Events", wq: "Zusatzquest", equip: "Ausrüstung"};
const nameOf = x => isObj(x) ? [de(x.d), x.t && !/^\d\d:\d\d$/.test(x.t) ? x.t : "", x.what || x.name || x.title || x.w || x.n || x.h || "", x.amt ? x.amt + " €" : "", !x.d && !x.t && !x.what && !x.name && !x.title && !x.w ? x.id || "" : ""].filter(v => v !== "").join(" · ") : /^\d{4}-\d\d-\d\d$/.test(x) ? de(x) : String(x);

const descOf = (k, b) => {
  const n = {days: "Tage", goals: "Ziele", star: "Sparziele", price: "Preise", want: "Kaufwunsch", bought: "Gekauft", st: "Bewertungen", wk: "Wochen", done: "Fortschritt", seen: "Gesehen", goal: "Ziel", yg: "Jahre", plans: "Tage"}[k] || (/^\d{4}-\d\d-\d\d$/.test(k) ? de(k) : k);
  if (!isObj(b)) return Array.isArray(b) ? `${n} (${b.length})` : typeof b === "number" && b > 1e11 ? n : `${n} ${b}`;
  if (Array.isArray(b.goals)) return `${n}: ${b.goals.map(g => g.title).join(", ")}`;
  const K = Object.keys(b); return `${n} (${K.slice(0, 4).map(x => de(x) || x).join(", ")}${K.length > 4 ? ` und ${K.length - 4} weitere` : ""})`;
};

// v113: Neustart am ersten Erwachen (app.js, packTruhe). Haben zwei Geräte unabhängig gepackt (eines war offline und hatte einen alten Stand), gilt das Archiv des anderen Stands.
// Guthaben werden sonst als Differenzen verrechnet und fielen dabei auf 0: Beide Seiten zählen seit ihrem Packen von 0, also zusammenzählen. Dasselbe gilt für die Listen des Inventars.
// v114: Der Neustart gilt an jedem Jahreswechsel. truheNeu: das jüngste Jahr, das in neu gepackt ist und in alt noch nicht
const truhen = x => ((x || {}).ui || {}).truhe || {}, truheNeu = (alt, neu) => Object.keys(truhen(neu)).filter(j => !truhen(alt)[j]).sort().pop();
export function truheAusgleich(b, l, r, m){
  const J = truheNeu(b, l), R = truhen(r)[J];
  if (!J || !R || !m.ui || !m.inv) return m;
  m.ui.truhe = {...(m.ui.truhe || {}), [J]: clone(R)};
  const von = (x, k) => (x.inv || {})[k] || [];
  const mit = (x, k) => ((truhen(x)[J] || {}).mit || {})[k] || 0; // v115: Was beide Geräte aus einem Event über den Jahreswechsel mitgenommen haben, zählt nur einmal
  ["essenz", "seelen"].forEach(k => { m.inv[k] = Math.max(0, ((l.inv || {})[k] || 0) + ((r.inv || {})[k] || 0) - Math.min(mit(l, k), mit(r, k))); });
  ["titles", "skins", "pets", "extras"].forEach(k => { m.inv[k] = [...new Set([...von(r, k), ...von(l, k)])]; }); m.inv.deko = [...von(r, "deko"), ...von(l, "deko")]; // was seit dem Packen neu verdient wurde, sähe für merge3 wie ein alter, entfernter Eintrag aus
  return m;
}
// Sicherung von vor dem Neustart: Ihr altes Inventar liegt im Archiv des aktuellen Stands und gilt deshalb nicht als fehlend
function ohneAltesInventar(cur, bak){
  const T = truhen(cur)[truheNeu(bak, cur)]; if (!T) return bak;
  const n = clone(bak); n.inv = {...(n.inv || {}), essenz: 0, seelen: 0, titles: [], skins: [], deko: [], pets: [], extras: []};
  n.buys = (n.buys || []).filter(x => x.id === "joker" || x.id === "box"); n.equip = {...(n.equip || {}), umhang: "", waffe: "", aura: "", pet: "", mount: "", bskin: ""}; n.dorf = {...(n.dorf || {}), s: {}, k: {}, w: {}};
  if (T.title && n.activeTitle === T.title) n.activeTitle = "";
  return n;
}
// Protokoll des Entfernten: Was stand im Stand vor dem Speichern und jetzt nicht mehr? Steht als weg: [{at, dev, g, t}] im Datenstand.
export function removed(before, after, at, dev){
  try { return compareCopy({...after, weg: []}, before).filter(x => x.on).slice(0, 60).map(x => ({at, dev, g: x.g, t: x.t.slice(0, 160)})); } catch (e) { return []; }
}
// weg: laut Protokoll auf einem Gerät entfernt, erledigt oder ersetzt. Zählt dann nicht als fehlend.
export function compareCopy(cur, bak, now = Date.now()){
  bak = ohneAltesInventar(cur, bak);
  const gone = new Map((cur.weg || []).map(w => [w.g + "|" + w.t, w]));
  const out = [], add = (g, t, on, fn) => { const w = on && gone.get(g + "|" + t.slice(0, 160)); out.push(w ? {g, t, on: false, fn, weg: w} : {g, t, on, fn}); };
  // Log: gleiche id oder gleicher Inhalt gilt als vorhanden
  const cid = new Set(cur.log.map(l => l.id)), bid = new Set(bak.log.map(l => l.id)), pool = new Map();
  const ck = l => [l.d, l.a, l.n ?? 1, l.note || ""].join("|");
  cur.log.forEach(l => { if (!l.id || !bid.has(l.id)) pool.set(ck(l), (pool.get(ck(l)) || 0) + 1); });
  bak.log.forEach(l => {
    if (l.id && cid.has(l.id)) return;
    if (pool.get(ck(l))) { pool.set(ck(l), pool.get(ck(l)) - 1); return; }
    if ((ONCE.has(l.a) || /automatisch/.test(l.note || "")) && cur.log.some(x => x.d === l.d && x.a === l.a)) return;
    add("Einträge", `${de(l.d)} ${l.t || ""} · ${l.a}${(l.n ?? 1) != 1 ? " × " + l.n : ""}${l.note ? " · " + l.note : ""}`, true, D => D.log.push(clone(l)));
  });
  // Aufgaben
  const ct = new Map(cur.tasks.map(t => [t.id, t])), btid = new Set(bak.tasks.map(t => t.id));
  bak.tasks.forEach(t => {
    const c = ct.get(t.id), find = D => D.tasks.find(x => x.id === t.id);
    if (!c) {
      if (cur.tasks.some(x => !btid.has(x.id) && x.t === t.t && (x.due || "") === (t.due || "") && !!x.done === !!t.done)) return;
      add("Aufgaben", `${t.t}${t.done ? ` (erledigt ${de(t.done)})` : t.due ? ` (offen, Frist ${de(t.due)})` : " (offen)"}`, true, D => D.tasks.push(clone(t))); return;
    }
    if (t.done && !c.done) add("Aufgaben", `${t.t}: erledigt am ${de(t.done)}`, true, D => { const x = find(D); x.done = t.done; x.rep = t.rep; delete x.repBis; if (t.subs) x.subs = clone(t.subs); });
    else if (!c.done) {
      (t.subs || []).forEach(s => { const cs = (c.subs || []).find(x => x.id === s.id);
        if (!cs) add("Aufgaben", `${t.t}: Unterziel ${s.t}`, true, D => { const x = find(D); (x.subs = x.subs || []).push(clone(s)); });
        else if (s.d && !cs.d) add("Aufgaben", `${t.t}: ${s.t} ✓`, true, D => { find(D).subs.find(x => x.id === s.id).d = s.d; }); });
      if ((t.due || "") !== (c.due || "")) add("Aufgaben", `${t.t}: Frist ${de(t.due) || "keine"} statt ${de(c.due) || "keine"}`, false, D => { const x = find(D); x.due = t.due; x.sched = t.sched; x.moved = t.moved; });
    }
  });
  // Clash-Zentrale: Accounts über id oder Name zuordnen
  const G = "Clash-Zentrale", bc = bak.coc || {}, cc = cur.coc || {};
  (bc.accts || []).forEach(a => {
    const same = x => x.id === a.id || x.name === a.name, c = (cc.accts || []).find(same), get = D => D.coc.accts.find(same);
    if (!c) { add(G, `Account ${a.name}`, true, D => { D.coc.accts.push(clone(a)); if ((bc.done || {})[a.id]) D.coc.done[a.id] = clone(bc.done[a.id]); }); return; }
    (a.builders || []).forEach((b, i) => { const x = (c.builders || [])[i] || {end: 0}, slot = i < 6 ? "Bauarbeiter " + (i + 1) : i === 6 ? "Labor" : "Tierhaus";
      const when = new Date(b.end || 0).toLocaleString("de-DE", {day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit"});
      const put = D => { const y = get(D); y.builders = y.builders || []; while (y.builders.length <= i) y.builders.push({end: 0, what: ""}); y.builders[i] = clone(b); };
      if ((b.end || 0) > now && b.end !== x.end && !x.maxed) add(G, `${a.name}: ${slot} fertig ${when}${b.what ? " · " + b.what : ""}`, !(x.end > now), put);
      else if (b.maxed && !x.maxed && !(x.end > now)) add(G, `${a.name}: ${slot} maxed`, true, put); });
    const pc = new Set((c.plan || []).map(p => JSON.stringify(p)));
    (a.plan || []).forEach(p => { if (!pc.has(JSON.stringify(p))) add(G, `${a.name}: Plan „${p.t}“`, true, D => { const y = get(D); (y.plan = y.plan || []).push(clone(p)); }); });
    if (a.league && !c.league) add(G, `${a.name}: Liga ${a.league}, ${a.rankN}/${a.rankDay ? "Tag" : "Woche"}`, true, D => { const y = get(D); ["league", "lgSince", "lgWk", "lgHist", "rankN", "rankDay"].forEach(k => { if (a[k] !== undefined) y[k] = clone(a[k]); }); });
    ["inCk", "inCwl"].forEach(k => { if (a[k] === false && c[k] === undefined) add(G, `${a.name}: ${k === "inCk" ? "nicht im Clankrieg" : "nicht in der CWL"}`, true, D => { get(D)[k] = false; }); });
    if (a.tag && !c.tag) add(G, `${a.name}: Spieler-Tag`, true, D => { get(D).tag = a.tag; });
    Object.entries((bc.done || {})[a.id] || {}).forEach(([k, v]) => { const w = ((cc.done || {})[c.id] || {})[k] || 0;
      if (v > w) add(G, `${a.name}: ${{rk: "Liga", rkd: "Liga", ck: "Clankrieg", cwl: "CWL", raid: "Clanstadt", cg: "Clanspiele", gp: "Goldpass", ev: "Event"}[k.split(":")[0]] || k} ${de(k.split(":")[1])} ${v} statt ${w}`, true, D => { (D.coc.done[c.id] = D.coc.done[c.id] || {})[k] = v; }); });
  });
  (bc.events || []).forEach(e => { if (!(cc.events || []).some(x => x.id === e.id)) add(G, `Event ${e.t}`, true, D => D.coc.events.push(clone(e))); });
  if (bc.warAnchor && !cc.warAnchor) add(G, "Kampftag-Rhythmus", true, D => { D.coc.warAnchor = bc.warAnchor; });
  { const f = Object.keys(bc.tage || {}).filter(d => !(cc.tage || {})[d]); if (f.length) add(G, `${f.length} Clash-${f.length === 1 ? "Tag" : "Tage"} der Kriegsfestung`, true, D => { D.coc.tage = D.coc.tage || {}; f.forEach(d => { D.coc.tage[d] = 1; }); }); } // v112
  [["warAt", "Kampftag-Start"], ["cwlAt", "CWL-Start"]].forEach(([k, l]) => { if (bc[k] && !cc[k]) add(G, l, true, D => { D.coc[k] = bc[k]; }); });
  Object.entries(bc.lgN || {}).forEach(([k, v]) => { if (!(cc.lgN || {})[k]) add(G, `Angriffe für Liga ${k}: ${v.n}/${v.day ? "Tag" : "Woche"}`, true, D => { (D.coc.lgN = D.coc.lgN || {})[k] = clone(v); }); });
  // Bibliothek
  const lk = x => x.cat + "|" + String(x.title).trim().toLowerCase(), pos = x => (x.season || 0) * 1e4 + (x.ep || x.prog || 0);
  bak.lib.forEach(x => { const c = cur.lib.find(y => y.id === x.id || lk(y) === lk(x));
    if (!c) { if (!(cur.libGone || []).includes(lk(x))) add("Bibliothek", x.title, true, D => D.lib.push(clone(x))); return; }
    const get = D => D.lib.find(y => y.id === c.id);
    if (pos(x) > pos(c) || (x.status === "fertig" && c.status !== "fertig")) add("Bibliothek", `${x.title}: ${x.season ? `S${x.season} E${x.ep || 0}` : x.prog || ""} ${x.status === "fertig" ? "fertig" : ""} (jetzt ${c.season ? `S${c.season} E${c.ep || 0}` : c.prog || c.status})`, true, D => Object.assign(get(D), {status: x.status, prog: x.prog}, x.season !== undefined ? {season: x.season, ep: x.ep} : {}));
    if (x.rating && !c.rating) add("Bibliothek", `${x.title}: Bewertung ${x.rating}`, true, D => { get(D).rating = x.rating; });
  });
  // Alles andere: Fehlendes ergänzen, abweichende Werte nur anbieten
  const at = (D, p) => p.reduce((o, k) => k && k.key ? o.find(x => keyOf(x, k.name) === k.key) : o[k], D);
  const walk = (c, b, p, g, lbl) => {
    if (eq(c, b) || !has(b)) return;
    const name = p.length ? p[p.length - 1] : "", key = name && name.key ? null : name;
    if (!has(c)) {
      if (isObj(b) || Array.isArray(b) || p.length > 1) {
        if (Array.isArray(b) && !WHOLE.has(key) && !POS.has(key)) { b.forEach(x => add(g, lbl + nameOf(x), true, D => { const o = at(D, p.slice(0, -1)); (o[key] = Array.isArray(o[key]) ? o[key] : []).push(clone(x)); })); return; }
        const off = g === "Ausrüstung" || ADD.has(key);
        add(g, lbl + descOf(key, b), !off, D => { at(D, p.slice(0, -1))[key] = clone(b); });
      } else add(g, `${key}: ${b}`, false, D => { D[key] = clone(b); });
      return;
    }
    if (Array.isArray(b) && Array.isArray(c)) {
      if (WHOLE.has(key)) return;
      if (POS.has(key)) { b.forEach((x, i) => { if (i < c.length) walk(c[i], x, [...p, i], g, lbl + (i + 1) + ": "); }); return; }
      const m = new Map(); c.forEach(x => { const k = keyOf(x, key); m.set(k, [...(m.get(k) || []), x]); });
      b.forEach(x => { const k = keyOf(x, key), q = m.get(k); if (q && q.length) { const y = q.shift(); if (isObj(x) && k[0] !== "j") walk(y, x, [...p, {key: k, name: key}], g, lbl + (nameOf(x) || "") + ": "); return; }
        if (isObj(x) && x.d && c.some(y => !b.some(z => keyOf(z, key) === keyOf(y, key)) && nameOf(y) === nameOf(x))) return;
        add(g, lbl + nameOf(x), true, D => at(D, p).push(clone(x))); });
      return;
    }
    if (isObj(b) && isObj(c)) { Object.keys(b).forEach(k => walk(c[k], b[k], [...p, k], g, p.length ? lbl + (/^\d{4}-\d\d-\d\d$/.test(k) ? de(k) + " " : ADD.has(k) || ["days", "goals", "st", "done", "goal"].includes(k) ? "" : k + " ") : lbl)); return; }
    if (typeof b === "object" || typeof c === "object") return;
    if (key === "xp" || key === "at" || key === "hint") return;
    add(g, `${lbl}${key === "essenz" ? "Essenz" : key === "seelen" ? "Seelensteine" : ""} ${b} statt ${c}`.trim(), false, D => { at(D, p.slice(0, -1))[key] = clone(b); });
  };
  Object.keys(bak).forEach(k => { if (!SKIP.has(k)) walk(cur[k], bak[k], [k], GRP[k] || "Sonstiges", ""); });
  return out;
}
// Kurzprofil eines Standes: letzter Eintrag und Zustand der Bauarbeiter (laufend / abgelaufen / nie gesetzt)
export function profileOf(D, now = Date.now()){
  let last = ""; (D.log || []).forEach(l => { const k = l.d + " " + (l.t || ""); if (k > last) last = k; });
  const c = {accts: ((D.coc || {}).accts || []).length, run: 0, exp: 0, empty: 0, lastEnd: 0};
  ((D.coc || {}).accts || []).forEach(a => { if ((a.mods || {}).bau) (a.builders || []).forEach(b => { if (b.maxed) return; if (!b.end) c.empty++; else if (b.end > now) c.run++; else { c.exp++; c.lastEnd = Math.max(c.lastEnd, b.end); } }); });
  return {log: (D.log || []).length, tasks: (D.tasks || []).length, last: last.trim(), coc: c};
}
