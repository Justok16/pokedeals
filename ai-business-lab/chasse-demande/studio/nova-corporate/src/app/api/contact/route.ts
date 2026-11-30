import { NextResponse } from "next/server";
import { appendFile, mkdir } from "node:fs/promises";
import path from "node:path";
import { erreursParChamp, schemaContact } from "@/lib/contact";

/**
 * Traitement du formulaire de contact.
 * 1. Refuse les envois venus d'un autre site, les envois trop gros et les rafales (10 par adresse IP en 10 minutes).
 * 2. Vérifie les champs avec les mêmes règles que le navigateur.
 * 3. Enregistre le message : dans un fichier du serveur (.data/messages.jsonl), et vers l'adresse CONTACT_WEBHOOK_URL
 *    si elle est réglée. Si rien n'a pu être enregistré, la réponse est une erreur : jamais de fausse confirmation.
 *
 * Avec CONTACT_DEMO="true", l'étape 3 est sautée : aucune donnée personnelle n'est gardée, et le visiteur en est informé.
 *
 * Limites connues : le compteur de rafales vit en mémoire (remis à zéro au redémarrage, non partagé entre serveurs),
 * et le fichier ne survit pas sur un hébergement sans disque durable. Pour un vrai site : régler CONTACT_WEBHOOK_URL.
 */

const FENETRE_MS = 10 * 60 * 1000;
const MAX_PAR_FENETRE = 10;
const TAILLE_MAX = 20_000;
const essais = new Map<string, number[]>();

function tropDEssais(ip: string) {
  const maintenant = Date.now();
  const recents = (essais.get(ip) ?? []).filter((t) => maintenant - t < FENETRE_MS);
  recents.push(maintenant);
  essais.set(ip, recents);
  if (essais.size > 5000) essais.clear();
  return recents.length > MAX_PAR_FENETRE;
}

export async function POST(request: Request) {
  const origine = request.headers.get("origin");
  const hote = request.headers.get("host");
  if (origine && hote) {
    let hoteOrigine = "";
    try {
      hoteOrigine = new URL(origine).host;
    } catch {
      /* origine illisible : refusée ci-dessous */
    }
    if (hoteOrigine !== hote) return NextResponse.json({ ok: false, message: "Origine refusée." }, { status: 403 });
  }

  const ip = (request.headers.get("x-forwarded-for") ?? "inconnue").split(",")[0].trim();
  if (tropDEssais(ip)) {
    return NextResponse.json(
      { ok: false, message: "Trop d’envois en peu de temps. Réessayez dans quelques minutes." },
      { status: 429, headers: { "Retry-After": "600" } },
    );
  }

  const texte = await request.text();
  if (texte.length > TAILLE_MAX) return NextResponse.json({ ok: false, message: "Message trop volumineux." }, { status: 413 });
  let corps: unknown;
  try {
    corps = JSON.parse(texte);
  } catch {
    return NextResponse.json({ ok: false, message: "Envoi illisible." }, { status: 400 });
  }

  // Piège à robots : ce champ est invisible pour une personne. S'il est rempli, on répond poliment sans rien garder.
  if (corps && typeof corps === "object" && "site" in corps && (corps as { site?: unknown }).site) {
    return NextResponse.json({ ok: true });
  }

  const resultat = schemaContact.safeParse(corps);
  if (!resultat.success) {
    return NextResponse.json({ ok: false, message: "Certains champs sont à corriger.", erreurs: erreursParChamp(resultat.error) }, { status: 400 });
  }

  // Mode démonstration (site public de démonstration) : le message est vérifié, mais rien n'est conservé ni transmis.
  if (process.env.CONTACT_DEMO === "true") return NextResponse.json({ ok: true, enregistre: false, demo: true });

  const { nom, societe, email, sujet, message } = resultat.data;
  const fiche = { date: new Date().toISOString(), nom, societe, email, sujet, message };
  let enregistre = false;

  try {
    const dossier = path.join(process.cwd(), ".data");
    await mkdir(dossier, { recursive: true });
    await appendFile(path.join(dossier, "messages.jsonl"), JSON.stringify(fiche) + "\n", "utf8");
    enregistre = true;
  } catch {
    /* disque non inscriptible : on tente le relais ci-dessous */
  }

  const relais = process.env.CONTACT_WEBHOOK_URL;
  // Le relais doit être une adresse https : les messages contiennent des données personnelles.
  if (relais && relais.startsWith("https://")) {
    try {
      const reponse = await fetch(relais, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(fiche) });
      if (reponse.ok) enregistre = true;
    } catch {
      /* relais injoignable */
    }
  }

  if (!enregistre) {
    return NextResponse.json(
      { ok: false, message: "Votre message n’a pas pu être enregistré. Réessayez plus tard ou écrivez-nous directement." },
      { status: 503 },
    );
  }
  return NextResponse.json({ ok: true, enregistre: true });
}
