/* Prepara los datos de las páginas estáticas «rimas con X»: node es_rimas/make_paginas.js
   Lee rimas_dict.js, calcula las rimas con rimas.js y escribe paginas.json (lo usa build_rimas.py).
   Una sola página por terminación (amor y dolor darían la misma lista) y solo si hay al menos 15 rimas consonantes. */
"use strict";
var fs = require("fs"), path = require("path");
var R = require(path.join(__dirname, "rimas.js"));
R.cargar(require(path.join(__dirname, "rimas_dict.js")));

var MIN_CONSONANTES = 15, MAX_PAGINAS = 320, POR_GRUPO_C = 60, POR_GRUPO_A = 24;
// Las páginas añadidas por frecuencia (después de las candidatas elegidas a mano) llevan listas algo más cortas.
var POR_GRUPO_C_AUTO = 40, POR_GRUPO_A_AUTO = 16, MAX_RANGO_AUTO = 12000;
// Palabras corrientes en poemas y canciones, por orden de preferencia cuando dos comparten terminación.
var CANDIDATAS = (
  "amor corazón vida cielo alma noche luna sol mar tiempo día sueño beso ojos mujer verdad amigo camino fuego tierra " +
  "viento rosa luz estrella mirada locura tristeza esperanza olvido llanto feliz ti yo tú él todo mundo gente mañana mano " +
  "casa calle paz dios madre hijo niño amiga bonita linda cara boca muerte dinero trabajo fiesta poema palabra silencio " +
  "secreto mentira lejos frío nieve invierno primavera otoño rojo blanco oro plata cama puerta viaje barco playa montaña " +
  "loco tonto duro grande nuevo viejo bien mal más menos mucho sentir corazones amores besos sueños días manos cosas " +
  "estrellas pena celos duda miedo ganas triste solo sola juntos ahora historia muerto vivo enamorado abrazo regalo foto " +
  "moda ropa café pan salud escuela equipo rico país argentina años perro gato caballo rey hoy azul verso reina " +
  "recuerdo familia campo carta sed maestro cerca verde nunca siempre agua música lágrimas labios cuerpo sangre dulce " +
  "hermano pasión canción flor dolor destino alegría soledad libertad ayer amar querer soñar llorar cantar bailar " +
  "contigo conmigo quiero momento victoria gloria perdón adiós calor verano hermosa bella nada pelo piel suerte fuerte " +
  "pequeño mejor peor poco lento luego memoria querida cariño mensaje vino cerveza comida doctor juego banco bandera " +
  "navidad abuela bebé guerra ciudad cine isla llama herida brisa risa prisa nube lluvia aire ave nido rama hoja jardín " +
  "sombra espejo cristal huella paso ruta puente torre castillo espada escudo ángel diablo infierno gloria cruz santo " +
  "milagro promesa deseo placer dolor gozo calma furia rabia ira orgullo honor valor fuerza poder ley justicia pueblo patria"
).split(" ");
var ESPECIAL = { "ñ": "n", "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u" };
function slug(w) { return w.replace(/[ñáéíóúü]/g, function (c) { return ESPECIAL[c]; }); }

var vistas = {}, slugs = {}, paginas = [], descartadas = [];
function probar(w, auto) {
  if (paginas.length >= MAX_PAGINAS) return;
  var r = R.buscar(w), a = r.analisis, s = slug(w);
  if (vistas[a.consonante] || slugs[s]) return;
  if (!r.enLista || r.totalConsonantes < MIN_CONSONANTES) { if (!auto) descartadas.push(w + " (" + r.totalConsonantes + ")"); return; }
  vistas[a.consonante] = true; slugs[s] = true;
  var pc = auto ? POR_GRUPO_C_AUTO : POR_GRUPO_C, pa = auto ? POR_GRUPO_A_AUTO : POR_GRUPO_A;
  paginas.push({
    palabra: w, slug: s, silabas: a.silabas, tonica: a.tonica, tipo: a.tipo, terminacion: a.terminacion,
    asonante: a.asonante, totalConsonantes: r.totalConsonantes, totalAsonantes: r.totalAsonantes,
    consonantes: r.consonantes.map(function (g) { return { n: g.n, total: g.palabras.length, palabras: g.palabras.slice(0, pc) }; }),
    asonantes: r.asonantes.map(function (g) { return { n: g.n, total: g.palabras.length, palabras: g.palabras.slice(0, pa) }; })
  });
}
CANDIDATAS.forEach(function (w) { probar(w, false); });
// Después, las palabras más corrientes de la lista de frecuencia (mots/listes/es.txt), siempre una sola por terminación
// y solo con al menos 15 rimas consonantes. Sin palabras malsonantes (lista cerrada de syllabes_mots/exclus.json).
var manuales = paginas.length;
var excluidas = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "syllabes_mots", "exclus.json"), "utf8")).es;
fs.readFileSync(path.join(__dirname, "..", "mots", "listes", "es.txt"), "utf8").split(/\s+/).slice(0, MAX_RANGO_AUTO).forEach(function (w) {
  if (!/^[a-zñáéíóúü]{3,}$/.test(w) || /[kw]/.test(w) || excluidas.indexOf(w) !== -1) return;
  probar(w, true);
});
// Palabras sin rima consonante en la lista, citadas en el texto de la página principal (se comprueban al generar).
var DIFICILES = ["árbol", "lápiz", "cárcel", "césped", "fútbol", "huésped", "mármol", "azúcar", "néctar", "álbum", "ángel", "cadáver", "pájaro", "lámpara", "sábado", "príncipe", "héroe", "tigre", "pobre", "hambre", "siempre", "nunca"];
var dificiles = {};
DIFICILES.forEach(function (w) {
  var r = R.buscar(w), as = [];
  r.asonantes.forEach(function (g) { as = as.concat(g.palabras.slice(0, 4)); });
  dificiles[w] = { consonantes: r.totalConsonantes, asonante: r.analisis.asonante, ejemplos: as.slice(0, 8) };
});
var salida = { total: R.total, generado: "make_paginas.js", paginas: paginas, dificiles: dificiles };
fs.writeFileSync(path.join(__dirname, "paginas.json"), JSON.stringify(salida, null, 0) + "\n");
console.log(manuales + " páginas de la lista manual, " + (paginas.length - manuales) + " por frecuencia");
console.log(paginas.length + " páginas; sin página (menos de " + MIN_CONSONANTES + " rimas consonantes): " + descartadas.join(", "));
console.log(paginas.map(function (p) { return p.slug + ":" + p.totalConsonantes; }).join(" "));
console.log(JSON.stringify(dificiles));
