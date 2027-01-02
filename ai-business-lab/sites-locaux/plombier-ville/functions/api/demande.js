// Réception des demandes du formulaire des sites « plombier par ville » (fonction Cloudflare Pages).
// Une seule fonction sert les quatre villes : la ville est déduite de l'adresse du site qui l'appelle
// (voir VILLES). La demande est contrôlée ici, puis rangée dans la même base que les messages de dig16.fr
// (https://dig16.fr/api/contact, base Cloudflare D1 en Europe de l'Ouest). DIG16 la lit avec ses autres
// messages puis la traite lui-même (aucun plombier partenaire pour l'instant). Rien d'autre n'est appelé, aucune adresse IP
// n'est enregistrée par cette fonction. Si l'enregistrement échoue, le site propose l'envoi par email.
//
// Projet Cloudflare Pages attendu : nommé « <ville>-plombier » (ex. la-rochelle-plombier), ce qui donne
// l'adresse de test <ville>-plombier.pages.dev, autorisée comme le domaine définitif.
const DESTINATION = "https://dig16.fr/api/contact";
const VILLES = {
  "la-rochelle": { nom: "La Rochelle", domaine: "la-rochelle-plombier.com" },
  "poitiers": { nom: "Poitiers", domaine: "poitiers-plombier.com" },
  "limoges": { nom: "Limoges", domaine: "limoges-plombier.com" },
  "angouleme": { nom: "Angoulême", domaine: "angouleme-plombier.com" }
};
const BESOINS = [
  "Fuite ou urgence",
  "Dépannage chauffe-eau ou chaudière",
  "Salle de bains, WC, robinetterie",
  "Débouchage et canalisations",
  "Installation ou rénovation",
  "Autre"
];

// Hôtes autorisés pour une ville : domaine, www, adresse de test pages.dev et ses déploiements d'aperçu.
function hoteAutorise(hote, cle) {
  const v = VILLES[cle];
  const test = cle + "-plombier.pages.dev";
  return hote === v.domaine || hote === "www." + v.domaine || hote === test || hote.endsWith("." + test);
}

function villeDeLHote(hote) {
  for (const cle in VILLES) if (hoteAutorise(hote, cle)) return cle;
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
  const cle = villeDeLHote(new URL(req.url).hostname);
  if (!cle) return reponse(403, { ok: false, erreur: "origine refusée" });
  const ville = VILLES[cle];
  const type = String(req.headers.get("content-type") || "").toLowerCase();
  if (!type.startsWith("application/json")) return reponse(415, { ok: false, erreur: "format invalide" });
  const origine = req.headers.get("origin");
  if (origine) {
    let hoteOrigine = "";
    try { const o = new URL(origine); hoteOrigine = o.protocol === "https:" ? o.hostname : ""; } catch (e) { hoteOrigine = ""; }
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
  if (BESOINS.indexOf(besoin) === -1) return reponse(400, { ok: false, erreur: "besoin inconnu" });
  if (!/^[0-9 .+]{10,20}$/.test(telephone)) return reponse(400, { ok: false, erreur: "téléphone invalide" });
  if (d.accord !== true) return reponse(400, { ok: false, erreur: "accord manquant" });
  // Case facultative « C'est urgent » : absente = non urgent ; présente, elle doit être un vrai booléen.
  if (d.urgent !== undefined && typeof d.urgent !== "boolean") return reponse(400, { ok: false, erreur: "urgence invalide" });
  const urgent = d.urgent === true;

  const envoi = {
    nom: nom,
    entreprise: "Demande plombier : " + besoin,
    commune: commune,
    contact: telephone,
    site: ville.domaine,
    message: (urgent ? "[URGENT] " : "") + "[PLOMBIER " + ville.nom.toUpperCase() + "] Besoin : " + besoin + ". Page : " + (page || "/") +
      ". Accord donné : DIG16 me rappelle ; transmission à un plombier seulement avec mon accord.\n\n" + description,
    _duree: Number(d.duree)
  };
  try {
    const r = await fetch(DESTINATION, {
      method: "POST",
      headers: { "Content-Type": "application/json", "User-Agent": "plombier-" + cle + "-formulaire" },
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
