// Verbindung zu athletedata: Claude schreibt die Daten verschlüsselt in den veröffentlichten Sheet-Tab „Sync“.
// Nur deine App hat den privaten Schlüssel (liegt in deinem Firestore-Dokument). Öffentlich ist nur Kauderwelsch.
const b64 = buf => { let s = ""; new Uint8Array(buf).forEach(c => s += String.fromCharCode(c)); return btoa(s); };
const unb64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
const RSA = {name: "RSA-OAEP", hash: "SHA-256"};

export async function makeKeys(){
  const kp = await crypto.subtle.generateKey({...RSA, modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1])}, true, ["encrypt", "decrypt"]);
  return {priv: await crypto.subtle.exportKey("jwk", kp.privateKey), pub: b64(await crypto.subtle.exportKey("spki", kp.publicKey))};
}

async function openRow(cells, priv){
  const [v, ek, iv, ct] = cells;
  if ((v !== "v1" && v !== "v2") || !ek || !iv || !ct) return null;
  const aesRaw = await crypto.subtle.decrypt(RSA, priv, unb64(ek));
  const aes = await crypto.subtle.importKey("raw", aesRaw, "AES-GCM", false, ["decrypt"]);
  let pt = await crypto.subtle.decrypt({name: "AES-GCM", iv: unb64(iv)}, aes, unb64(ct));
  if (v === "v2") pt = await new Response(new Blob([pt]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
  return JSON.parse(new TextDecoder().decode(pt));
}

// Liest Zeile 1 (Tagesdaten) und Zeile 2 (Monatsvorschlag) des veröffentlichten CSV
export async function fetchSync(url, privJwk){
  const res = await fetch(url + (url.includes("?") ? "&" : "?") + "t=" + Date.now(), {cache: "no-store"});
  if (!res.ok) throw new Error("Sheet nicht erreichbar (" + res.status + ")");
  const rows = (await res.text()).split(/\r?\n/).map(l => l.split(",").map(c => c.replace(/^"|"$/g, "").trim().replace(/^'/, "")));
  const priv = await crypto.subtle.importKey("jwk", privJwk, RSA, false, ["decrypt"]);
  const out = {};
  out.data = rows[0] ? await openRow(rows[0], priv).catch(() => null) : null;
  out.plan = rows[1] ? await openRow(rows[1], priv).catch(() => null) : null;
  if (!out.data && !out.plan) throw new Error("Keine lesbaren Sync-Daten (Schlüssel oder Tab prüfen)");
  return out;
}
