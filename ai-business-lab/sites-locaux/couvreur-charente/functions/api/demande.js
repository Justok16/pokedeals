// Réception des demandes du formulaire de couvreurs-charente.com (fonction Cloudflare Pages).
// La demande est contrôlée ici, puis rangée dans la même base que les messages de dig16.fr
// (https://dig16.fr/api/contact, base Cloudflare D1 en Europe de l'Ouest). DIG16 la lit avec ses
// autres messages, puis rappelle la personne. Rien n'est transmis à un couvreur ici. Si la liaison ALERTE est active, DIG16 reçoit
// aussi un email d'alerte (le dire dans les mentions légales, § 4). Aucune adresse IP n'est enregistrée par cette fonction.
// Si l'enregistrement échoue, le site propose l'envoi par email.
const DESTINATION = "https://dig16.fr/api/contact";
const ORIGINES = ["https://couvreurs-charente.com", "https://www.couvreurs-charente.com", "https://couvreurs-charente.pages.dev"];
const BESOINS = ["Fuite ou urgence", "Réparation", "Rénovation complète", "Démoussage et nettoyage", "Zinguerie et gouttières", "Autre"];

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
  const type = String(req.headers.get("content-type") || "").toLowerCase();
  if (!type.startsWith("application/json")) return reponse(415, { ok: false, erreur: "format invalide" });
  const origine = req.headers.get("origin");
  if (origine && ORIGINES.indexOf(origine) === -1) return reponse(403, { ok: false, erreur: "origine refusée" });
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
  const telephone = texte(d.telephone, 30);
  const page = texte(d.page, 80);
  if (!besoin || !commune || !description || !nom || !telephone) return reponse(400, { ok: false, erreur: "champ manquant" });
  if (BESOINS.indexOf(besoin) === -1) return reponse(400, { ok: false, erreur: "besoin inconnu" });
  const chiffres = telephone.replace(/\D/g, "").length;
  if (!/^[0-9 .+()\/-]{10,30}$/.test(telephone) || chiffres < 10 || chiffres > 15) return reponse(400, { ok: false, erreur: "téléphone invalide" });
  if (d.accord !== true) return reponse(400, { ok: false, erreur: "accord manquant" });

  const envoi = {
    nom: nom,
    entreprise: "Demande couvreur : " + besoin,
    commune: commune,
    contact: telephone,
    site: "couvreurs-charente.com",
    message: "[COUVREUR CHARENTE] Besoin : " + besoin + ". Page : " + (page || "/") +
      ". Accord donné : DIG16 me rappelle ; transmission à un couvreur seulement avec mon accord.\n\n" + description,
    _duree: Number(d.duree)
  };
  try {
    const r = await fetch(DESTINATION, {
      method: "POST",
      headers: { "Content-Type": "application/json", "User-Agent": "couvreurs-charente-formulaire" },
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
