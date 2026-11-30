// Réception des demandes du formulaire de couvreurs-charente.com (fonction Vercel).
// La demande est contrôlée ici, puis rangée dans la même base que les messages de dig16.fr
// (https://dig16.fr/api/contact, base Cloudflare D1 en Europe de l'Ouest). DIG16 la lit avec ses
// autres messages et la transmet à un couvreur local. Rien d'autre n'est appelé, aucune adresse IP
// n'est enregistrée par cette fonction. Si l'enregistrement échoue, le site propose l'envoi par email.
const DESTINATION = "https://dig16.fr/api/contact";
const ORIGINES = ["https://couvreurs-charente.com", "https://couvreur-charente-justok1.vercel.app"];
const BESOINS = ["Fuite ou urgence", "Réparation", "Rénovation complète", "Démoussage et nettoyage", "Zinguerie et gouttières", "Autre"];

function texte(v, max) {
  return String(v == null ? "" : v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "").trim().slice(0, max);
}

module.exports = async function (req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") return res.status(405).json({ ok: false, erreur: "méthode non autorisée" });
  const type = String(req.headers["content-type"] || "").toLowerCase();
  if (!type.startsWith("application/json")) return res.status(415).json({ ok: false, erreur: "format invalide" });
  const origine = req.headers.origin;
  if (origine && ORIGINES.indexOf(origine) === -1) return res.status(403).json({ ok: false, erreur: "origine refusée" });
  const d = req.body;
  if (!d || typeof d !== "object" || Array.isArray(d)) return res.status(400).json({ ok: false, erreur: "format invalide" });
  if (JSON.stringify(d).length > 6000) return res.status(413).json({ ok: false, erreur: "demande trop longue" });
  // Champ piège : un robot le remplit, un visiteur ne le voit pas. On répond « reçu » sans rien garder.
  if (d.piege) return res.status(200).json({ ok: true });

  const besoin = texte(d.besoin, 60);
  const commune = texte(d.commune, 80);
  const description = texte(d.description, 1500);
  const nom = texte(d.nom, 80);
  const telephone = texte(d.telephone, 20);
  const page = texte(d.page, 80);
  if (!besoin || !commune || !description || !nom || !telephone) return res.status(400).json({ ok: false, erreur: "champ manquant" });
  if (BESOINS.indexOf(besoin) === -1) return res.status(400).json({ ok: false, erreur: "besoin inconnu" });
  if (!/^[0-9 .+]{10,20}$/.test(telephone)) return res.status(400).json({ ok: false, erreur: "téléphone invalide" });
  if (d.accord !== true) return res.status(400).json({ ok: false, erreur: "accord manquant" });

  const envoi = {
    nom: nom,
    entreprise: "Demande couvreur : " + besoin,
    commune: commune,
    contact: telephone,
    site: "couvreurs-charente.com",
    message: "[COUVREUR CHARENTE] Besoin : " + besoin + ". Page : " + (page || "/") +
      ". Accord donné pour transmettre la demande à un couvreur local.\n\n" + description,
    _duree: Number(d.duree)
  };
  try {
    const r = await fetch(DESTINATION, {
      method: "POST",
      headers: { "Content-Type": "application/json", "User-Agent": "couvreurs-charente-formulaire" },
      body: JSON.stringify(envoi)
    });
    const retour = await r.json().catch(function () { return null; });
    if (!r.ok || !retour || retour.success !== "true") return res.status(502).json({ ok: false, erreur: "enregistrement impossible" });
  } catch (e) {
    return res.status(502).json({ ok: false, erreur: "enregistrement impossible" });
  }
  return res.status(200).json({ ok: true });
};
