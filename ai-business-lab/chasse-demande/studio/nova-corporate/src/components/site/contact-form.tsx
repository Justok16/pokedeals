"use client";

import { useRef, useState } from "react";
import { ArrowUpRight, Check, LoaderCircle } from "lucide-react";
import { SUJETS, erreursParChamp, schemaContact, type ErreursContact } from "@/lib/contact";

type Etat = "repos" | "envoi" | "succes" | "echec";
const ORDRE = ["nom", "societe", "email", "sujet", "message", "accord"] as const;

const champ =
  "mt-2 w-full rounded-lg border border-ink/25 bg-white px-4 py-3.5 text-base text-ink transition-colors placeholder:text-ink/45 hover:border-ink/50 focus:border-bronze aria-[invalid=true]:border-[#a3261b]";

/** Formulaire de contact : vérifié dans le navigateur, puis vérifié et enregistré par le serveur (/api/contact). */
export function ContactForm() {
  const formulaire = useRef<HTMLFormElement>(null);
  const [erreurs, setErreurs] = useState<ErreursContact>({});
  const [etat, setEtat] = useState<Etat>("repos");
  const [messageServeur, setMessageServeur] = useState("");
  const [conserve, setConserve] = useState(true);

  function montrerErreurs(liste: ErreursContact) {
    setErreurs(liste);
    const premier = ORDRE.find((nom) => liste[nom]);
    if (premier) formulaire.current?.querySelector<HTMLElement>(`[name="${premier}"]`)?.focus();
  }

  async function envoyer(evenement: React.FormEvent<HTMLFormElement>) {
    evenement.preventDefault();
    if (etat === "envoi") return;
    const donnees = new FormData(evenement.currentTarget);
    const brut = {
      nom: String(donnees.get("nom") ?? ""),
      societe: String(donnees.get("societe") ?? ""),
      email: String(donnees.get("email") ?? ""),
      sujet: String(donnees.get("sujet") ?? "") || undefined,
      message: String(donnees.get("message") ?? ""),
      accord: donnees.get("accord") === "on",
      site: String(donnees.get("site") ?? ""),
    };
    const verification = schemaContact.safeParse(brut);
    if (!verification.success) {
      setEtat("repos");
      montrerErreurs(erreursParChamp(verification.error));
      return;
    }
    setErreurs({});
    setEtat("envoi");
    try {
      const reponse = await fetch("/api/contact", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ ...verification.data, site: brut.site }),
      });
      const retour = (await reponse.json().catch(() => ({}))) as { ok?: boolean; enregistre?: boolean; message?: string; erreurs?: ErreursContact };
      if (reponse.ok && retour.ok) {
        setConserve(retour.enregistre === true);
        setEtat("succes");
        return;
      }
      if (retour.erreurs) montrerErreurs(retour.erreurs);
      setMessageServeur(retour.message ?? "L’envoi n’a pas abouti. Réessayez dans un instant.");
      setEtat("echec");
    } catch {
      setMessageServeur("Connexion impossible. Vérifiez votre réseau, puis réessayez.");
      setEtat("echec");
    }
  }

  if (etat === "succes") {
    return (
      <div role="status" className="rounded-2xl border border-ink/15 bg-white p-8 md:p-12">
        <span className="flex size-12 items-center justify-center rounded-full bg-bronze text-ink">
          <Check className="size-6" aria-hidden />
        </span>
        <h2 className="display mt-6 text-4xl md:text-5xl">Message bien reçu.</h2>
        <p className="mt-4 max-w-md leading-relaxed text-ink/75">
          {conserve
            ? "Votre message est enregistré. Ceci est un site de démonstration : aucune réponse ne vous sera envoyée."
            : "Votre message a été vérifié. Ceci est un site de démonstration : il n’est ni conservé ni transmis, et aucune réponse ne vous sera envoyée."}
        </p>
        <button
          type="button"
          className="fil mt-8 text-[0.95rem] font-medium"
          onClick={() => {
            setEtat("repos");
            setMessageServeur("");
          }}
        >
          Écrire un autre message
        </button>
      </div>
    );
  }

  const aide = (nom: keyof ErreursContact) =>
    erreurs[nom] ? (
      <p id={`erreur-${nom}`} role="alert" className="mt-2 text-sm font-medium text-[#a3261b]">
        {erreurs[nom]}
      </p>
    ) : null;
  const attributs = (nom: keyof ErreursContact) => ({
    "aria-invalid": erreurs[nom] ? (true as const) : undefined,
    "aria-describedby": erreurs[nom] ? `erreur-${nom}` : undefined,
  });

  return (
    <form ref={formulaire} onSubmit={envoyer} noValidate className="grid gap-6">
      <p className="text-sm text-ink/70">
        Les champs marqués d’un astérisque <span aria-hidden>(*)</span> sont obligatoires.
      </p>
      <div className="grid gap-6 sm:grid-cols-2">
        <div>
          <label htmlFor="nom" className="text-sm font-medium">
            Nom <span aria-hidden>*</span>
          </label>
          <input id="nom" name="nom" type="text" autoComplete="name" required maxLength={80} className={champ} {...attributs("nom")} />
          {aide("nom")}
        </div>
        <div>
          <label htmlFor="societe" className="text-sm font-medium">
            Société
          </label>
          <input id="societe" name="societe" type="text" autoComplete="organization" maxLength={120} className={champ} {...attributs("societe")} />
          {aide("societe")}
        </div>
      </div>
      <div className="grid gap-6 sm:grid-cols-2">
        <div>
          <label htmlFor="email" className="text-sm font-medium">
            Adresse e-mail <span aria-hidden>*</span>
          </label>
          <input
            id="email"
            name="email"
            type="email"
            inputMode="email"
            autoComplete="email"
            spellCheck={false}
            required
            maxLength={160}
            className={champ}
            {...attributs("email")}
          />
          {aide("email")}
        </div>
        <div>
          <label htmlFor="sujet" className="text-sm font-medium">
            Sujet
          </label>
          <select id="sujet" name="sujet" defaultValue="Autre demande" className={champ} {...attributs("sujet")}>
            {SUJETS.map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </select>
          {aide("sujet")}
        </div>
      </div>
      <div>
        <label htmlFor="message" className="text-sm font-medium">
          Votre besoin <span aria-hidden>*</span>
        </label>
        <textarea id="message" name="message" rows={6} required maxLength={3000} className={`${champ} resize-y`} {...attributs("message")} />
        {aide("message")}
      </div>

      {/* Piège à robots : invisible et hors du parcours clavier. Une personne ne le remplit jamais. */}
      <div aria-hidden className="absolute -left-[9999px] h-0 w-0 overflow-hidden">
        <label htmlFor="site">Ne pas remplir</label>
        <input id="site" name="site" type="text" tabIndex={-1} autoComplete="off" />
      </div>

      <div>
        <label className="flex cursor-pointer items-start gap-3 text-sm leading-relaxed">
          <input type="checkbox" name="accord" required className="mt-0.5 size-5 shrink-0 accent-[#a58a62]" {...attributs("accord")} />
          <span>
            J’accepte que ce message soit enregistré pour traiter ma demande. <span aria-hidden>*</span>
          </span>
        </label>
        {aide("accord")}
      </div>

      {etat === "echec" && (
        <p role="alert" className="rounded-lg border border-[#a3261b]/40 bg-[#a3261b]/5 px-4 py-3 text-sm font-medium text-[#a3261b]">
          {messageServeur}
        </p>
      )}

      <div className="flex flex-wrap items-center gap-5">
        <button
          type="submit"
          aria-disabled={etat === "envoi"}
          className="group inline-flex min-h-12 items-center gap-3 rounded-full bg-ink px-8 py-4 text-paper transition-colors duration-300 hover:bg-bronze hover:text-ink aria-disabled:opacity-70"
        >
          {etat === "envoi" ? "Envoi en cours…" : "Envoyer le message"}
          {etat === "envoi" ? (
            <LoaderCircle className="size-4 animate-spin" aria-hidden />
          ) : (
            <ArrowUpRight className="size-4 transition-transform duration-300 group-hover:-translate-y-0.5 group-hover:translate-x-0.5" aria-hidden />
          )}
        </button>
        <p className="max-w-xs text-sm text-ink/70">Site de démonstration : personne ne répond aux messages.</p>
      </div>
    </form>
  );
}
