// Réception des demandes du formulaire des sites « métier + ville » (fonction Cloudflare Pages).
// Une seule fonction sert les trois sites (voir SITES) : le site est déduit du nom d'hôte de la requête
// (domaine prévu, www, ou adresse de test <site>.pages.dev et ses déploiements d'aperçu). Un hôte inconnu
// ou une origine inconnue est refusé. La demande est contrôlée ici, puis rangée dans la même base que les
// messages de dig16.fr (https://dig16.fr/api/contact, base Cloudflare D1 en Europe de l'Ouest). DIG16 la lit
// avec ses autres messages puis la traite lui-même (aucun professionnel partenaire pour l'instant). Rien d'autre n'est appelé, aucune adresse IP
// n'est enregistrée par cette fonction. Si l'enregistrement échoue, le site propose l'envoi par email.
//
// Projet Cloudflare Pages attendu : nommé comme la clé du site (ex. recherche-fuite-la-rochelle), ce qui
// donne l'adresse de test <site>.pages.dev.
const DESTINATION = "https://dig16.fr/api/contact";
const BESOINS_FUITE = [
  "Compteur qui tourne",
  "Tache ou humidité au plafond ou au mur",
  "Dégât des eaux (assurance)",
  "Facture élevée ou consommation anormale",
  "Fuite extérieure ou enterrée",
  "Autre"
];
const BESOINS_ELECTRICIEN = [
  "Panne de courant",
  "Disjoncteur qui saute",
  "Tableau électrique",
  "Prise ou interrupteur défaillant",
  "Mise en sécurité ou remise aux normes",
  "Autre"
];
const SITES = {
  "recherche-fuite-la-rochelle": {
    nom: "Recherche de fuite La Rochelle", domaine: "recherche-fuite-la-rochelle.com",
    etiquette: "RECHERCHE DE FUITE LA ROCHELLE", entreprise: "Demande recherche de fuite",
    cible: "une entreprise de recherche de fuite", besoins: BESOINS_FUITE
  },
  "recherche-fuite-poitiers": {
    nom: "Recherche de fuite Poitiers", domaine: "recherche-fuite-poitiers.com",
    etiquette: "RECHERCHE DE FUITE POITIERS", entreprise: "Demande recherche de fuite",
    cible: "une entreprise de recherche de fuite", besoins: BESOINS_FUITE
  },
  "la-rochelle-electricien": {
    nom: "Électricien La Rochelle", domaine: "la-rochelle-electricien.com",
    etiquette: "ÉLECTRICIEN LA ROCHELLE", entreprise: "Demande électricien",
    cible: "une entreprise d'électricité", besoins: BESOINS_ELECTRICIEN
  }
};

// Hôtes autorisés pour un site : domaine, www, adresse de test pages.dev et ses déploiements d'aperçu.
function hoteAutorise(hote, cle) {
  const s = SITES[cle];
  const test = cle + ".pages.dev";
  return hote === s.domaine || hote === "www." + s.domaine || hote === test || hote.endsWith("." + test);
}

function siteDeLHote(hote) {
  const h = String(hote || "").toLowerCase();
  for (const cle in SITES) if (hoteAutorise(h, cle)) return cle;
  return null;
}

function texte(v, max) {
  return String(v == null ? "" : v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "").trim().slice(0, max);
}

function reponse(statut, corps) {
  return new Response(JSON.stringify(corps), {
    status: statut,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" }
  });
}

export async function onRequest(contexte) {
  const req = contexte.request;
  if (req.method !== "POST") return reponse(405, { ok: false, erreur: "méthode non autorisée" });
  const cle = siteDeLHote(new URL(req.url).hostname);
  if (!cle) return reponse(403, { ok: false, erreur: "origine refusée" });
  const site = SITES[cle];
  const type = String(req.headers.get("content-type") || "").toLowerCase();
  if (!type.startsWith("application/json")) return reponse(415, { ok: false, erreur: "format invalide" });
  const origine = req.headers.get("origin");
  if (origine) {
    let hoteOrigine = "";
    try { const o = new URL(origine); hoteOrigine = o.protocol === "https:" ? o.hostname.toLowerCase() : ""; } catch (e) { hoteOrigine = ""; }
    if (!hoteOrigine || !hoteAutorise(hoteOrigine, cle)) return reponse(403, { ok: false, erreur: "origine refusée" });
  }
  let brut;
  try { brut = await req.text(); } catch (e) { return reponse(400, { ok: false, erreur: "format invalide" }); }
  if (brut.length > 6000) return reponse(413, { ok: false, erreur: "demande trop longue" });
  let d;
  try { d = JSON.parse(brut); } catch (e) { return reponse(400, { ok: false, erreur: "format invalide" }); }
  if (!d || typeof d !== "object" || Array.isArray(d)) return reponse(400, { ok: false, erreur: "format invalide" });
  // Champ piège : un robot le remplit, un visiteur ne le voit pas. On répond « reçu » sans rien garder.
  if (d.piege) return reponse(200, { ok: true });

  const besoin = texte(d.besoin, 60);
  const commune = texte(d.commune, 80);
  const description = texte(d.description, 1500);
  const nom = texte(d.nom, 80);
  const telephone = texte(d.telephone, 20);
  const page = texte(d.page, 80);
  if (!besoin || !commune || !description || !nom || !telephone) return reponse(400, { ok: false, erreur: "champ manquant" });
  if (site.besoins.indexOf(besoin) === -1) return reponse(400, { ok: false, erreur: "besoin inconnu" });
  if (!/^[0-9 .+]{10,20}$/.test(telephone)) return reponse(400, { ok: false, erreur: "téléphone invalide" });
  if (d.accord !== true) return reponse(400, { ok: false, erreur: "accord manquant" });
  // Case facultative « C'est urgent » : absente = non urgent ; présente, elle doit être un vrai booléen.
  if (d.urgent !== undefined && typeof d.urgent !== "boolean") return reponse(400, { ok: false, erreur: "urgence invalide" });
  const urgent = d.urgent === true;

  const envoi = {
    nom: nom,
    entreprise: site.entreprise + " : " + besoin,
    commune: commune,
    contact: telephone,
    site: site.domaine,
    message: (urgent ? "[URGENT] " : "") + "[" + site.etiquette + "] Besoin : " + besoin + ". Page : " + (page || "/") +
      ". Accord donné : DIG16 me rappelle ; transmission à un professionnel seulement avec mon accord.\n\n" + description,
    _duree: Number(d.duree)
  };
  try {
    const r = await fetch(DESTINATION, {
      method: "POST",
      headers: { "Content-Type": "application/json", "User-Agent": cle + "-formulaire" },
      body: JSON.stringify(envoi)
    });
    const retour = await r.json().catch(function () { return null; });
    if (!r.ok || !retour || retour.success !== "true") return reponse(502, { ok: false, erreur: "enregistrement impossible" });
  } catch (e) {
    return reponse(502, { ok: false, erreur: "enregistrement impossible" });
  }
  // Alerte e-mail immédiate à DIG16 (Worker « dig16-alerte » via la liaison de service ALERTE).
  // Envoyée en tâche de fond après l'enregistrement : une panne de l'alerte ne bloque jamais la demande.
  if (contexte.env && contexte.env.ALERTE) {
    const alerte = {
      site: envoi.site, besoin: besoin, commune: commune, nom: nom, telephone: telephone,
      urgent: String(envoi.message || "").indexOf("[URGENT]") === 0, description: description
    };
    contexte.waitUntil(contexte.env.ALERTE.fetch("https://dig16-alerte.interne/", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(alerte)
    }).catch(function () {}));
  }
  return reponse(200, { ok: true });
}
