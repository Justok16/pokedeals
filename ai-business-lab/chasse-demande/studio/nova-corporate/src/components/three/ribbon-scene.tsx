"use client";

import { useMemo, useRef } from "react";
import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Environment, Lightformer } from "@react-three/drei";
import * as THREE from "three";

/**
 * Le ruban de bronze : une bande de métal brossé qui suit une courbe fermée et se vrille sur elle-même.
 * La géométrie est calculée ici (aucun fichier 3D à télécharger), l'éclairage vient de panneaux lumineux
 * définis dans la scène (aucune image HDR chargée depuis un serveur tiers).
 */
function rubanGeometrie(segments = 420, largeur = 0.62, tours = 3) {
  const positions: number[] = [];
  const uvs: number[] = [];
  const indices: number[] = [];
  const p = new THREE.Vector3();
  const suivant = new THREE.Vector3();
  const tangente = new THREE.Vector3();
  const normale = new THREE.Vector3();
  const binormale = new THREE.Vector3();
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
    const dir = normale
      .clone()
      .multiplyScalar(Math.cos(vrille))
      .add(binormale.clone().multiplyScalar(Math.sin(vrille)));
    const demi = largeur / 2;
    positions.push(p.x + dir.x * demi, p.y + dir.y * demi, p.z + dir.z * demi);
    positions.push(p.x - dir.x * demi, p.y - dir.y * demi, p.z - dir.z * demi);
    uvs.push(t, 0, t, 1);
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

function Ruban() {
  const groupe = useRef<THREE.Group>(null);
  const geometrie = useMemo(() => rubanGeometrie(), []);
  // Sur un écran étroit (téléphone tenu droit), le ruban est réduit pour rester entier dans le cadre.
  const largeurVue = useThree((etat) => etat.viewport.width);
  const echelle = Math.min(1, largeurVue / 6.2);

  useFrame((etat, delta) => {
    const g = groupe.current;
    if (!g) return;
    // Rotation lente et continue, plus une légère réponse au pointeur (ou au doigt).
    g.rotation.y += delta * 0.12;
    const cibleX = etat.pointer.y * 0.25;
    const cibleZ = -etat.pointer.x * 0.18;
    g.rotation.x += (cibleX - g.rotation.x) * 0.04;
    g.rotation.z += (cibleZ - g.rotation.z) * 0.04;
  });

  return (
    <group ref={groupe} rotation={[0.25, 0.6, -0.08]} scale={echelle}>
      <mesh geometry={geometrie}>
        <meshStandardMaterial color="#b3946a" metalness={1} roughness={0.28} side={THREE.DoubleSide} envMapIntensity={1.25} />
      </mesh>
    </group>
  );
}

export default function RibbonScene() {
  return (
    <Canvas
      dpr={[1, 1.5]}
      camera={{ position: [0, 0, 6.4], fov: 38 }}
      gl={{ antialias: true, alpha: true, powerPreference: "high-performance" }}
      aria-hidden
    >
      <ambientLight intensity={0.25} />
      <directionalLight position={[4, 5, 3]} intensity={1.6} color="#fff1dc" />
      <Ruban />
      <Environment resolution={256}>
        <Lightformer form="rect" intensity={5} position={[0, 4, 3]} scale={[9, 2.2, 1]} color="#fff4e2" />
        <Lightformer form="rect" intensity={2.4} position={[-5, 0.5, 2]} scale={[2, 7, 1]} color="#d8b98a" />
        <Lightformer form="rect" intensity={1.6} position={[5, -1.5, 1]} scale={[2, 6, 1]} color="#8fa3b8" />
        <Lightformer form="ring" intensity={2} position={[0, -4, -2]} scale={5} color="#a58a62" />
      </Environment>
    </Canvas>
  );
}
