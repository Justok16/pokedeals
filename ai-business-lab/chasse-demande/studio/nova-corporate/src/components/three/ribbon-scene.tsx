"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Environment, Lightformer, PerformanceMonitor } from "@react-three/drei";
import gsap from "gsap";
import * as THREE from "three";

/**
 * Hero 3D de NOVA CORPORATE : le ruban de bronze.
 *
 * - Objet : une bande de métal brossé qui suit une courbe fermée et se vrille. La géométrie est calculée ici
 *   (aucun fichier 3D à télécharger) ; l'éclairage vient de panneaux lumineux définis dans la scène
 *   (aucune image HDR chargée depuis un serveur tiers).
 * - Entrée : le ruban se déroule (GSAP anime la portion dessinée), puis tourne lentement.
 * - Caméra : elle suit la souris avec de l'inertie. Sur écran tactile, où il n'y a pas de survol, une dérive
 *   lente et automatique la remplace, et le défilement fait le reste.
 * - Défilement : en quittant le hero, le ruban pivote, monte et la caméra recule.
 * - Performance : moins de segments sur petit écran, résolution plafonnée puis abaissée si l'appareil peine,
 *   rendu mis en pause dès que le hero n'est plus à l'écran, ressources libérées au démontage.
 */

type Entrees = { x: number; y: number; defilement: number; tactile: boolean };

function rubanGeometrie(segments: number, largeur = 0.62, tours = 3) {
  const positions: number[] = [];
  const uvs: number[] = [];
  const indices: number[] = [];
  const p = new THREE.Vector3();
  const suivant = new THREE.Vector3();
  const tangente = new THREE.Vector3();
  const normale = new THREE.Vector3();
  const binormale = new THREE.Vector3();
  const dir = new THREE.Vector3();
  const haut = new THREE.Vector3(0, 1, 0);

  // Courbe fermée en forme de nœud ouvert, plus large que haute pour occuper l'écran.
  const point = (t: number, cible: THREE.Vector3) => {
    const a = t * Math.PI * 2;
    return cible.set(
      Math.sin(a) * 2.5 + Math.sin(2 * a) * 0.55,
      Math.cos(2 * a) * 0.95 + Math.sin(3 * a) * 0.18,
      Math.cos(a) * 1.15 + Math.cos(3 * a) * 0.35,
    );
  };

  for (let i = 0; i <= segments; i++) {
    const t = i / segments;
    point(t, p);
    point(t + 1 / segments, suivant);
    tangente.subVectors(suivant, p).normalize();
    normale.crossVectors(tangente, haut).normalize();
    binormale.crossVectors(tangente, normale).normalize();
    const vrille = t * Math.PI * tours;
    dir.copy(normale).multiplyScalar(Math.cos(vrille)).addScaledVector(binormale, Math.sin(vrille));
    const demi = largeur / 2;
    positions.push(p.x + dir.x * demi, p.y + dir.y * demi, p.z + dir.z * demi);
    positions.push(p.x - dir.x * demi, p.y - dir.y * demi, p.z - dir.z * demi);
    uvs.push(t * 8, 0, t * 8, 1);
    if (i < segments) {
      const k = i * 2;
      indices.push(k, k + 1, k + 2, k + 1, k + 3, k + 2);
    }
  }

  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  g.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
  g.setIndex(indices);
  g.computeVertexNormals();
  return g;
}

function Ruban({ entrees }: { entrees: React.RefObject<Entrees> }) {
  const groupe = useRef<THREE.Group>(null);
  const largeurVue = useThree((etat) => etat.viewport.width);
  const petit = largeurVue < 4.2;
  // Sur un écran étroit, le ruban est réduit pour rester entier dans le cadre, et allégé.
  const echelle = Math.min(0.78, largeurVue / (petit ? 7 : 6.2));
  // La scène couvre tout le hero (aucun bord de découpe visible) : le ruban est décalé vers la droite sur grand
  // écran, et remonté sur téléphone pour laisser le titre lisible.
  const baseX = petit ? 0 : largeurVue * 0.215;
  const baseY = petit ? 1.3 : 0.62;
  const geometrie = useMemo(() => rubanGeometrie(petit ? 220 : 360), [petit]);

  // Entrée : le ruban se déroule d'un bout à l'autre, puis reste entièrement dessiné.
  useEffect(() => {
    const total = geometrie.index?.count ?? 0;
    const etat = { part: 0 };
    geometrie.setDrawRange(0, 0);
    const anim = gsap.to(etat, {
      part: 1,
      duration: 2.4,
      delay: 0.25,
      ease: "power3.inOut",
      onUpdate: () => geometrie.setDrawRange(0, Math.floor((etat.part * total) / 6) * 6),
      onComplete: () => geometrie.setDrawRange(0, Infinity),
    });
    return () => {
      anim.kill();
      geometrie.dispose();
    };
  }, [geometrie]);

  useFrame((etat, delta) => {
    const g = groupe.current;
    const e = entrees.current;
    if (!g || !e) return;
    const dt = Math.min(delta, 0.05);
    const t = etat.clock.elapsedTime;

    // Souris : valeurs entre -1 et 1. Tactile : dérive lente qui dessine un huit.
    const vx = e.tactile ? Math.sin(t * 0.22) * 0.6 : e.x;
    const vy = e.tactile ? Math.sin(t * 0.31) * 0.35 : e.y;

    // Ruban : rotation continue, inclinaison vers le pointeur, puis pivot et montée au défilement.
    g.rotation.y += dt * 0.12;
    g.rotation.x += (0.25 + vy * 0.22 + e.defilement * 0.9 - g.rotation.x) * 0.05;
    g.rotation.z += (-0.08 - vx * 0.16 - g.rotation.z) * 0.05;
    g.position.y += (baseY + e.defilement * 1.6 - g.position.y) * 0.08;

    // Caméra : léger travelling avec inertie, et recul quand on quitte le hero.
    const cam = etat.camera;
    cam.position.x += (vx * 0.55 - cam.position.x) * 0.04;
    cam.position.y += (vy * 0.3 - cam.position.y) * 0.04;
    cam.position.z += (6.4 + e.defilement * 1.4 - cam.position.z) * 0.06;
    cam.lookAt(0, 0, 0);
  });

  return (
    <group ref={groupe} position={[baseX, baseY, 0]} rotation={[0.25, 0.6, -0.08]} scale={echelle}>
      <mesh geometry={geometrie} frustumCulled={false}>
        {/* Métal brossé : reflets étirés dans le sens du ruban (anisotropie), fin vernis pour l'éclat. */}
        <meshPhysicalMaterial
          color="#b3946a"
          metalness={1}
          roughness={0.3}
          anisotropy={0.55}
          clearcoat={0.25}
          clearcoatRoughness={0.4}
          envMapIntensity={1.25}
          side={THREE.DoubleSide}
        />
      </mesh>
    </group>
  );
}

export default function RibbonScene() {
  const conteneur = useRef<HTMLDivElement>(null);
  const entrees = useRef<Entrees>({ x: 0, y: 0, defilement: 0, tactile: false });
  const [visible, setVisible] = useState(true);
  const [dpr, setDpr] = useState(1.5);

  useEffect(() => {
    const e = entrees.current;
    e.tactile = window.matchMedia("(hover: none)").matches;

    const surPointeur = (ev: PointerEvent) => {
      if (ev.pointerType === "touch") return;
      e.x = (ev.clientX / window.innerWidth) * 2 - 1;
      e.y = -((ev.clientY / window.innerHeight) * 2 - 1);
    };
    const surDefilement = () => {
      e.defilement = Math.min(1, Math.max(0, window.scrollY / window.innerHeight));
    };
    surDefilement();
    window.addEventListener("pointermove", surPointeur, { passive: true });
    window.addEventListener("scroll", surDefilement, { passive: true });

    // Le rendu s'arrête dès que le hero n'est plus à l'écran : aucun calcul inutile pendant la lecture du site.
    const observateur = new IntersectionObserver(([entree]) => setVisible(entree.isIntersecting), { threshold: 0 });
    if (conteneur.current) observateur.observe(conteneur.current);

    return () => {
      window.removeEventListener("pointermove", surPointeur);
      window.removeEventListener("scroll", surDefilement);
      observateur.disconnect();
    };
  }, []);

  return (
    <div ref={conteneur} className="h-full w-full" aria-hidden>
      <Canvas
        dpr={dpr}
        frameloop={visible ? "always" : "never"}
        camera={{ position: [0, 0, 6.4], fov: 38 }}
        gl={{ antialias: true, alpha: true, powerPreference: "high-performance" }}
      >
        {/* Si l'appareil peine à tenir la cadence, la résolution baisse d'elle-même. */}
        <PerformanceMonitor onDecline={() => setDpr(1)} />
        <ambientLight intensity={0.2} />
        <directionalLight position={[4, 5, 3]} intensity={1.6} color="#fff1dc" />
        <Ruban entrees={entrees} />
        <Environment resolution={256} frames={1}>
          <Lightformer form="rect" intensity={5} position={[0, 4, 3]} scale={[9, 2.2, 1]} color="#fff4e2" />
          <Lightformer form="rect" intensity={2.4} position={[-5, 0.5, 2]} scale={[2, 7, 1]} color="#d8b98a" />
          <Lightformer form="rect" intensity={1.6} position={[5, -1.5, 1]} scale={[2, 6, 1]} color="#8fa3b8" />
          <Lightformer form="ring" intensity={2} position={[0, -4, -2]} scale={5} color="#a58a62" />
        </Environment>
      </Canvas>
    </div>
  );
}
