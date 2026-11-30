import { z } from "zod";

export const SUJETS = ["Stratégie et transformation", "Innovation et nouveaux produits", "Organisation et performance", "Solutions numériques", "Autre demande"] as const;

/** Règles du formulaire de contact : les mêmes dans le navigateur et sur le serveur. */
export const schemaContact = z.object({
  nom: z.string().trim().min(2, "Indiquez votre nom (2 caractères au moins).").max(80, "Nom trop long (80 caractères au plus)."),
  societe: z.string().trim().max(120, "Nom de société trop long (120 caractères au plus).").optional().default(""),
  email: z.string().trim().max(160, "Adresse trop longue.").pipe(z.email("Indiquez une adresse e-mail valide, par exemple nom@societe.fr.")),
  sujet: z.enum(SUJETS, "Choisissez un sujet dans la liste.").optional().default("Autre demande"),
  message: z.string().trim().min(20, "Décrivez votre besoin en quelques mots (20 caractères au moins).").max(3000, "Message trop long (3 000 caractères au plus)."),
  accord: z.literal(true, "Cochez la case pour nous autoriser à traiter votre message."),
});

export type Contact = z.infer<typeof schemaContact>;
export type ErreursContact = Partial<Record<keyof Contact, string>>;

/** Première erreur de chaque champ, dans l'ordre du formulaire. */
export function erreursParChamp(erreur: z.ZodError): ErreursContact {
  const sortie: ErreursContact = {};
  for (const probleme of erreur.issues) {
    const champ = String(probleme.path[0]) as keyof Contact;
    if (!sortie[champ]) sortie[champ] = probleme.message;
  }
  return sortie;
}
