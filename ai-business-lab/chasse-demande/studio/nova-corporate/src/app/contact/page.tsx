import { PageIntro } from "@/components/site/page-intro";
import { ContactForm } from "@/components/site/contact-form";
import { meta } from "@/lib/meta";

export const metadata = meta({
  titre: "Contact",
  description:
    "Écrire à Nova : un formulaire court pour décrire votre besoin, et des coordonnées de démonstration. Entreprise fictive, aucune réponse n’est envoyée.",
  chemin: "/contact",
});

export default function Contact() {
  return (
    <>
      <PageIntro
        surtitre="Contact"
        lignes={["Parlons de", <em key="e">votre projet.</em>]}
        intro="Décrivez votre besoin en quelques lignes. Un premier échange de trente minutes suffit souvent pour savoir si nous pouvons vous être utiles."
      />

      <section className="on-paper bg-paper">
        <div className="mx-auto grid max-w-[1400px] gap-14 px-5 py-20 md:grid-cols-[1.5fr_1fr] md:gap-20 md:px-10 md:py-32">
          <div>
            <h2 className="display text-4xl md:text-5xl">Votre message</h2>
            <div className="mt-8">
              <ContactForm />
            </div>
          </div>
          <aside aria-label="Coordonnées">
            <h2 className="display text-4xl md:text-5xl">Coordonnées</h2>
            <p className="mt-3 text-sm text-ink/70">Coordonnées de démonstration : cette adresse, ce numéro et ce courriel n’existent pas.</p>
            <dl className="mt-8">
              {(
                [
                  ["Adresse", "12 rue de l’Exemple, 75000 Paris"],
                  ["Courriel", "contact@nova-corporate.example"],
                  ["Téléphone", "01 00 00 00 00"],
                  ["Horaires", "Du lundi au vendredi, de 9 h à 18 h"],
                ] as const
              ).map(([terme, valeur]) => (
                <div key={terme} className="border-t border-ink/15 py-5">
                  <dt className="text-sm text-ink/65">{terme}</dt>
                  <dd className="mt-1 text-lg">{valeur}</dd>
                </div>
              ))}
            </dl>
          </aside>
        </div>
      </section>
    </>
  );
}
