// Test de functions/api/demande.js avec fetch simulé (aucun appel réseau).  node tests/demande.test.mjs
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const ici = path.dirname(fileURLToPath(import.meta.url));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "demande-"));
const copie = path.join(tmp, "demande.mjs");
fs.copyFileSync(path.join(ici, "..", "functions", "api", "demande.js"), copie);
const { onRequest } = await import(pathToFileURL(copie).href);

let appels = [];
let retourDestination = { ok: true, json: { success: "true" } };
globalThis.fetch = async (u, opts) => {
  appels.push({ u, opts });
  return { ok: retourDestination.ok, json: async () => retourDestination.json };
};

const valide = {
  "recherche-fuite-la-rochelle": { besoin: "Compteur qui tourne", marque: "RECHERCHE DE FUITE LA ROCHELLE", ent: "Demande recherche de fuite : Compteur qui tourne" },
  "recherche-fuite-poitiers": { besoin: "Dégât des eaux (assurance)", marque: "RECHERCHE DE FUITE POITIERS", ent: "Demande recherche de fuite : Dégât des eaux (assurance)" },
  "la-rochelle-electricien": { besoin: "Disjoncteur qui saute", marque: "ÉLECTRICIEN LA ROCHELLE", ent: "Demande électricien : Disjoncteur qui saute" }
};
const corps = (besoin, plus) => Object.assign({ besoin, commune: "Lagord", description: "Test de description.", nom: "Jean Test", telephone: "06 12 34 56 78", accord: true, page: "/", duree: 12 }, plus || {});
const requete = (hote, donnees, entetes, methode) => new Request("https://" + hote + "/api/demande", {
  method: methode || "POST",
  headers: Object.assign({ "Content-Type": "application/json" }, entetes || {}),
  body: methode === "GET" ? undefined : (typeof donnees === "string" ? donnees : JSON.stringify(donnees))
});
const appel = async (r) => { const rep = await onRequest({ request: r }); return { statut: rep.status, corps: await rep.json() }; };
let n = 0;
const ok = (nom) => { n++; console.log("ok  " + nom); };

for (const [cle, v] of Object.entries(valide)) {
  const domaine = cle + ".com";
  for (const hote of [domaine, "www." + domaine, cle + ".pages.dev", "abc123." + cle + ".pages.dev"]) {
    for (const urgent of [true, false]) {
      appels = [];
      const r = await appel(requete(hote, corps(v.besoin, { urgent }), { Origin: "https://" + hote }));
      assert.equal(r.statut, 200, hote);
      assert.equal(appels.length, 1);
      assert.equal(appels[0].u, "https://dig16.fr/api/contact");
      const envoi = JSON.parse(appels[0].opts.body);
      assert.equal(envoi.message.startsWith("[URGENT] ["), urgent, "préfixe urgent " + hote);
      assert.ok(envoi.message.includes("[" + v.marque + "]"));
      assert.equal(envoi.entreprise, v.ent);
      assert.equal(envoi.site, domaine);
      assert.equal(envoi.contact, "06 12 34 56 78");
    }
  }
  ok(cle + " : hôtes, urgent true/false, étiquette");
}

// Urgent absent = non urgent ; non booléen refusé.
appels = [];
let r = await appel(requete("recherche-fuite-poitiers.com", corps(valide["recherche-fuite-poitiers"].besoin)));
assert.equal(r.statut, 200);
assert.ok(!JSON.parse(appels[0].opts.body).message.startsWith("[URGENT]"));
r = await appel(requete("recherche-fuite-poitiers.com", corps(valide["recherche-fuite-poitiers"].besoin, { urgent: "oui" })));
assert.equal(r.statut, 400);
ok("urgent absent / invalide");

// Hôtes inconnus refusés, sans appel sortant.
for (const hote of ["example.com", "dig16.fr", "recherche-fuite-poitiers.com.evil.com", "evilrecherche-fuite-poitiers.com", "autre.pages.dev", "la-rochelle-plombier.com", "xrecherche-fuite-poitiers.pages.dev"]) {
  appels = [];
  r = await appel(requete(hote, corps("Autre")));
  assert.equal(r.statut, 403, hote);
  assert.equal(appels.length, 0);
}
ok("hôte inconnu refusé (403)");

// Origine inconnue ou d'un autre site refusée.
for (const origine of ["https://evil.com", "http://recherche-fuite-poitiers.com", "https://la-rochelle-electricien.com", "null"]) {
  appels = [];
  r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre"), { Origin: origine }));
  assert.equal(r.statut, 403, origine);
  assert.equal(appels.length, 0);
}
ok("origine inconnue refusée (403)");

// Besoin d'un autre site refusé ; autres validations.
r = await appel(requete("la-rochelle-electricien.com", corps("Compteur qui tourne"))); assert.equal(r.statut, 400);
r = await appel(requete("recherche-fuite-poitiers.com", corps("Disjoncteur qui saute"))); assert.equal(r.statut, 400);
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre", { accord: false }))); assert.equal(r.statut, 400);
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre", { telephone: "abc" }))); assert.equal(r.statut, 400);
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre", { nom: "" }))); assert.equal(r.statut, 400);
r = await appel(requete("recherche-fuite-poitiers.com", "pas du json")); assert.equal(r.statut, 400);
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre", { description: "x".repeat(7000) }))); assert.equal(r.statut, 413);
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre"), { "Content-Type": "text/plain" })); assert.equal(r.statut, 415);
r = await appel(requete("recherche-fuite-poitiers.com", null, {}, "GET")); assert.equal(r.statut, 405);
ok("validations (besoin croisé, accord, téléphone, nom, json, taille, type, méthode)");

// Champ piège : « reçu » sans appel sortant.
appels = [];
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre", { piege: "http://spam" })));
assert.equal(r.statut, 200); assert.equal(appels.length, 0);
ok("champ piège");

// Échec de la destination : 502.
retourDestination = { ok: false, json: { success: "false" } };
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre"))); assert.equal(r.statut, 502);
retourDestination = { ok: true, json: { success: "true" } };
globalThis.fetch = async () => { throw new Error("réseau"); };
r = await appel(requete("recherche-fuite-poitiers.com", corps("Autre"))); assert.equal(r.statut, 502);
ok("échec de l'enregistrement : 502");

fs.rmSync(tmp, { recursive: true, force: true });
console.log("\n" + n + " groupes de tests réussis");
