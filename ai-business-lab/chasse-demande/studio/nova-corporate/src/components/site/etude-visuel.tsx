/**
 * Visuel d'une étude de cas fictive : une composition abstraite dessinée en SVG (aucune photo de banque d'images,
 * aucune image présentée comme celle d'un vrai client). À remplacer par les photographies du client réel.
 */
const palettes = {
  bronze: { fond: "#1b1712", a: "#a58a62", b: "#e6cfa6", c: "#3a2e1e" },
  nuit: { fond: "#0f1418", a: "#5d7388", b: "#c9d4dd", c: "#1d2a35" },
  pierre: { fond: "#1a1a18", a: "#8d8a80", b: "#f4f2ed", c: "#33322e" },
} as const;

export type Teinte = keyof typeof palettes;

export function EtudeVisuel({ teinte, className = "" }: { teinte: Teinte; className?: string }) {
  const p = palettes[teinte];
  const id = `g-${teinte}`;
  return (
    <svg viewBox="0 0 800 1000" preserveAspectRatio="xMidYMid slice" className={className} aria-hidden>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={p.b} />
          <stop offset="0.5" stopColor={p.a} />
          <stop offset="1" stopColor={p.c} />
        </linearGradient>
        <radialGradient id={`${id}-halo`} cx="0.7" cy="0.25" r="0.8">
          <stop offset="0" stopColor={p.a} stopOpacity="0.45" />
          <stop offset="1" stopColor={p.fond} stopOpacity="0" />
        </radialGradient>
      </defs>
      <rect width="800" height="1000" fill={p.fond} />
      <rect width="800" height="1000" fill={`url(#${id}-halo)`} />
      {teinte === "bronze" && (
        <>
          <circle cx="400" cy="520" r="250" fill="none" stroke={`url(#${id})`} strokeWidth="64" />
          <path d="M150 520 H650" stroke={p.fond} strokeWidth="26" />
          <circle cx="400" cy="520" r="96" fill={`url(#${id})`} />
        </>
      )}
      {teinte === "nuit" && (
        <>
          <path d="M-20 760 C 180 520, 320 880, 520 600 S 760 420, 840 520 V1020 H-20Z" fill={`url(#${id})`} opacity="0.9" />
          <path d="M-20 860 C 200 700, 380 940, 560 760 S 780 640, 840 700 V1020 H-20Z" fill={p.fond} opacity="0.75" />
          <circle cx="590" cy="260" r="74" fill={p.b} opacity="0.9" />
        </>
      )}
      {teinte === "pierre" && (
        <>
          {[0, 1, 2, 3, 4].map((i) => (
            <rect key={i} x={150 + i * 104} y={300 - i * 34} width="72" height={520 + i * 34} fill={`url(#${id})`} opacity={0.35 + i * 0.15} />
          ))}
          <path d="M100 822 H700" stroke={p.b} strokeWidth="2" />
        </>
      )}
    </svg>
  );
}
