import { PageIntro } from "@/components/site/page-intro";
import { Appel } from "@/components/site/appel";
import { EtudeVisuel } from "@/components/site/etude-visuel";
import { realisations } from "@/content/site";
import { meta } from "@/lib/meta";

export const metadata = meta({
  titre: "Réalisations",
  description:
    "Trois études de cas fictives, écrites pour la démonstration : le contexte, le travail mené et ce qui a changé. Aucun client réel n’est présenté.",
  chemin: "/realisations",
});

export default function Realisations() {
  return (
    <>
      <PageIntro
        surtitre="Réalisations"
        lignes={["Trois missions,", <em key="e">racontées.</em>]}
        intro="Ces études de cas sont fictives : elles montrent comment nous présenterions une mission réelle. Aucun client, aucun chiffre réel n’y figure."
      />

      <section className="bg-ink text-paper">
        <div className="mx-auto max-w-[1400px] px-5 pb-24 md:px-10 md:pb-40">
          {realisations.map((r, i) => (
            <article
              key={r.slug}
              id={r.slug}
              className="grid gap-8 border-t border-white/15 py-14 md:grid-cols-2 md:items-center md:gap-20 md:py-24"
            >
              <div className={`relative aspect-[4/5] overflow-hidden rounded-xl md:aspect-[5/6] ${i % 2 === 1 ? "md:order-2" : ""}`} data-reveal>
                <div data-parallax className="h-full w-full scale-[1.14]">
                  <EtudeVisuel teinte={r.teinte} className="h-full w-full" />
                </div>
                <span className="absolute left-4 top-4 rounded-full bg-ink/70 px-3 py-1 text-xs text-paper backdrop-blur">Étude fictive</span>
              </div>
              <div>
                <p className="text-sm text-paper/65" data-reveal>
                  {r.client} · {r.secteur}
                </p>
                <h2 className="display mt-4 text-[2.6rem] md:text-6xl" data-reveal>
                  {r.titre}
                </h2>
                <p className="mt-6 text-lg leading-relaxed text-paper/85" data-reveal>
                  {r.resume}
                </p>
                <dl className="mt-10 space-y-7" data-reveal>
                  {(
                    [
                      ["Le contexte", r.contexte],
                      ["Notre travail", r.travail],
                      ["Ce qui a changé", r.resultat],
                    ] as const
                  ).map(([terme, texte]) => (
                    <div key={terme} className="grid gap-2 border-t border-white/15 pt-5 sm:grid-cols-[10rem_1fr]">
                      <dt className="text-sm font-semibold text-bronze-light">{terme}</dt>
                      <dd className="leading-relaxed text-paper/75">{texte}</dd>
                    </div>
                  ))}
                </dl>
              </div>
            </article>
          ))}
        </div>
      </section>

      <Appel lignes={["Votre projet,", "la prochaine étude ?"]} />
    </>
  );
}
