import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import { PageIntro } from "@/components/site/page-intro";
import { Appel } from "@/components/site/appel";
import { services } from "@/content/site";
import { meta } from "@/lib/meta";

export const metadata = meta({
  titre: "Services",
  description:
    "Stratégie, innovation, organisation et solutions numériques : les quatre métiers de Nova, avec ce que vous recevez à chaque mission. Entreprise fictive.",
  chemin: "/services",
});

export default function Services() {
  return (
    <>
      <PageIntro
        surtitre="Services"
        lignes={["Quatre métiers,", <em key="e">un seul cap.</em>]}
        intro="Chaque mission a un début, une fin et un résultat mesuré. Voici ce que nous faisons, pour qui, et ce que vous recevez."
      />

      <section className="on-paper bg-paper">
        <div className="mx-auto grid max-w-[1400px] gap-12 px-5 py-20 md:grid-cols-[16rem_1fr] md:gap-20 md:px-10 md:py-32">
          <nav aria-label="Sommaire des services" className="hidden md:block">
            <ul className="sticky top-32 space-y-4 text-sm">
              {services.map((s, i) => (
                <li key={s.slug}>
                  <a href={`#${s.slug}`} className="fil inline-flex gap-3 text-ink/75 hover:text-ink">
                    <span className="tabular-nums text-ink/50">0{i + 1}</span>
                    {s.titre}
                  </a>
                </li>
              ))}
            </ul>
          </nav>

          <div>
            {services.map((s, i) => (
              <article key={s.slug} id={s.slug} className="border-t border-ink/15 py-12 first:border-t-0 first:pt-0 md:py-20">
                <p className="text-sm tabular-nums text-ink/60" data-reveal>
                  0{i + 1} / 0{services.length}
                </p>
                <h2 className="display mt-4 text-[2.6rem] md:text-6xl" data-reveal>
                  {s.titre}
                </h2>
                <p className="mt-6 max-w-2xl text-lg leading-relaxed md:text-xl" data-reveal>
                  {s.resume}
                </p>
                <div className="mt-10 grid gap-10 sm:grid-cols-2" data-reveal>
                  <div>
                    <h3 className="text-sm font-semibold">Pour qui</h3>
                    <p className="mt-3 leading-relaxed text-ink/75">{s.pourQui}</p>
                  </div>
                  <div>
                    <h3 className="text-sm font-semibold">Ce que vous recevez</h3>
                    <ul className="mt-3 space-y-2.5 text-ink/75">
                      {s.points.map((p) => (
                        <li key={p} className="flex gap-3">
                          <span aria-hidden className="mt-[0.7em] block h-px w-5 shrink-0 bg-bronze" />
                          {p}
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              </article>
            ))}
            <Link href="/expertises" className="fil inline-flex items-center gap-2 text-[0.95rem] font-medium" data-reveal>
              Comment se déroule une mission <ArrowUpRight className="size-4" aria-hidden />
            </Link>
          </div>
        </div>
      </section>

      <Appel lignes={["Un besoin", "à préciser ?"]} />
    </>
  );
}
