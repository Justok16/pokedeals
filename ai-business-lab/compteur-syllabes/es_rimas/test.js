/* Controles del diccionario de rimas: node es_rimas/test.js
   1. claves de rima esperadas; 2. pares que riman en consonante; 3. pares que no riman; 4. asonancias;
   5. seseo; 6. estrofas de dominio público con esquema de rima conocido; 7. la lista de palabras. */
"use strict";
var path = require("path");
var R = require(path.join(__dirname, "rimas.js"));
var total = 0, fallos = [];
function ok(cond, msg) { total++; if (!cond) fallos.push(msg); }
function pares(txt) { return txt.trim().split(/\s+/).map(function (p) { return p.split("/"); }); }

/* ---- 1. Claves: palabra -> división, tipo, terminación, clave consonante, clave asonante ---- */
var CLAVES = [
  ["corazón", "co-ra-zón", "aguda", "ón", "on", "o"],
  ["amor", "a-mor", "aguda", "or", "or", "o"],
  ["cielo", "cie-lo", "llana", "elo", "elo", "e-o"],
  ["puerta", "puer-ta", "llana", "erta", "erta", "e-a"],
  ["cuida", "cui-da", "llana", "ida", "ida", "i-a"],
  ["ruido", "rui-do", "llana", "ido", "ido", "i-o"],
  ["viuda", "viu-da", "llana", "uda", "uda", "u-a"],
  ["ciudad", "ciu-dad", "aguda", "ad", "ad", "a"],
  ["rey", "rey", "monosílaba", "ey", "ei", "e"],
  ["hoy", "hoy", "monosílaba", "oy", "oi", "o"],
  ["estoy", "es-toy", "aguda", "oy", "oi", "o"],
  ["paraguay", "pa-ra-guay", "aguda", "ay", "ai", "a"],
  ["buey", "buey", "monosílaba", "ey", "ei", "e"],
  ["rápidamente", "rá-pi-da-men-te", "llana", "ente", "ente", "e-e"],
  ["fácilmente", "fá-cil-men-te", "llana", "ente", "ente", "e-e"],
  ["demente", "de-men-te", "llana", "ente", "ente", "e-e"],
  ["guerra", "gue-rra", "llana", "erra", "erra", "e-a"],
  ["sigue", "si-gue", "llana", "igue", "ige", "i-e"],
  ["averigüe", "a-ve-ri-güe", "llana", "igüe", "igue", "i-e"],
  ["pingüino", "pin-güi-no", "llana", "ino", "ino", "i-o"],
  ["vergüenza", "ver-güen-za", "llana", "enza", "enza", "e-a"],
  ["queso", "que-so", "llana", "eso", "eso", "e-o"],
  ["quise", "qui-se", "llana", "ise", "ise", "i-e"],
  ["examen", "e-xa-men", "llana", "amen", "amen", "a-e"],
  ["sexo", "se-xo", "llana", "exo", "ekso", "e-o"],
  ["calle", "ca-lle", "llana", "alle", "aye", "a-e"],
  ["raye", "ra-ye", "llana", "aye", "aye", "a-e"],
  ["huevo", "hue-vo", "llana", "evo", "ebo", "e-o"],
  ["cebo", "ce-bo", "llana", "ebo", "ebo", "e-o"],
  ["búho", "bú-ho", "llana", "úho", "uo", "u-o"],
  ["prohíbe", "pro-hí-be", "llana", "íbe", "ibe", "i-e"],
  ["ahora", "a-ho-ra", "llana", "ora", "ora", "o-a"],
  ["zanahoria", "za-na-ho-ria", "llana", "oria", "oria", "o-a"],
  ["cáliz", "cá-liz", "llana", "áliz", "aliz", "a-e"],
  ["espíritu", "es-pí-ri-tu", "esdrújula", "íritu", "iritu", "i-o"],
  ["tribu", "tri-bu", "llana", "ibu", "ibu", "i-o"],
  ["gloria", "glo-ria", "llana", "oria", "oria", "o-a"],
  ["día", "dí-a", "llana", "ía", "ia", "i-a"],
  ["río", "rí-o", "llana", "ío", "io", "i-o"],
  ["rio", "rio", "monosílaba", "o", "o", "o"],
  ["cantáis", "can-táis", "aguda", "áis", "ais", "a"],
  ["robots", "ro-bots", "aguda", "ots", "ots", "o"],
  ["bíceps", "bí-ceps", "llana", "íceps", "izeps", "i-e"],
  ["país", "pa-ís", "aguda", "ís", "is", "i"],
  ["raíz", "ra-íz", "aguda", "íz", "iz", "i"],
  ["baúl", "ba-úl", "aguda", "úl", "ul", "u"],
  ["continúo", "con-ti-nú-o", "llana", "úo", "uo", "u-o"],
  ["continuo", "con-ti-nuo", "llana", "inuo", "inuo", "i-o"],
  ["continuó", "con-ti-nuó", "aguda", "ó", "o", "o"],
  ["héroe", "hé-ro-e", "esdrújula", "éroe", "eroe", "e-e"],
  ["aéreo", "a-é-re-o", "esdrújula", "éreo", "ereo", "e-o"],
  ["línea", "lí-ne-a", "esdrújula", "ínea", "inea", "i-a"],
  ["océano", "o-cé-a-no", "esdrújula", "éano", "eano", "e-o"],
  ["oído", "o-í-do", "llana", "ído", "ido", "i-o"],
  ["poeta", "po-e-ta", "llana", "eta", "eta", "e-a"],
  ["hacia", "ha-cia", "llana", "acia", "azia", "a-a"],
  ["hacía", "ha-cí-a", "llana", "ía", "ia", "i-a"],
  ["árbol", "ár-bol", "llana", "árbol", "arbol", "a-o"],
  ["azúcar", "a-zú-car", "llana", "úcar", "ukar", "u-a"],
  ["carácter", "ca-rác-ter", "llana", "ácter", "akter", "a-e"],
  ["caracteres", "ca-rac-te-res", "llana", "eres", "eres", "e-e"],
  ["régimen", "ré-gi-men", "esdrújula", "égimen", "ejimen", "e-e"],
  ["regímenes", "re-gí-me-nes", "esdrújula", "ímenes", "imenes", "i-e"],
  ["pájaro", "pá-ja-ro", "esdrújula", "ájaro", "ajaro", "a-o"],
  ["música", "mú-si-ca", "esdrújula", "úsica", "usika", "u-a"],
  ["dímelo", "dí-me-lo", "esdrújula", "ímelo", "imelo", "i-o"],
  ["cuéntamelo", "cuén-ta-me-lo", "sobresdrújula", "éntamelo", "entamelo", "e-o"],
  ["yo", "yo", "monosílaba", "o", "o", "o"],
  ["fe", "fe", "monosílaba", "e", "e", "e"],
  ["guion", "guion", "monosílaba", "on", "on", "o"],
  ["dios", "dios", "monosílaba", "os", "os", "o"],
  ["fue", "fue", "monosílaba", "e", "e", "e"],
  ["pie", "pie", "monosílaba", "e", "e", "e"],
  ["noche", "no-che", "llana", "oche", "oche", "o-e"],
  ["perro", "pe-rro", "llana", "erro", "erro", "e-o"],
  ["pero", "pe-ro", "llana", "ero", "ero", "e-o"],
  ["año", "a-ño", "llana", "año", "año", "a-o"],
  ["gente", "gen-te", "llana", "ente", "ente", "e-e"],
  ["coge", "co-ge", "llana", "oge", "oje", "o-e"],
  ["ruge", "ru-ge", "llana", "uge", "uje", "u-e"],
  ["agua", "a-gua", "llana", "agua", "agua", "a-a"],
  ["antiguo", "an-ti-guo", "llana", "iguo", "iguo", "i-o"],
  ["serie", "se-rie", "llana", "erie", "erie", "e-e"],
  ["azahar", "a-za-har", "aguda", "ar", "ar", "a"],
  ["reúne", "re-ú-ne", "llana", "úne", "une", "u-e"],
  ["ahí", "a-hí", "aguda", "í", "i", "i"],
  ["acción", "ac-ción", "aguda", "ón", "on", "o"],
  ["kiosco", "kios-co", "llana", "osco", "osko", "o-o"],
  ["méxico", "mé-xi-co", "esdrújula", "éxico", "ejiko", "e-o"],
  ["virrey", "vi-rrey", "aguda", "ey", "ei", "e"],
  ["reloj", "re-loj", "aguda", "oj", "oj", "o"],
  ["verdad", "ver-dad", "aguda", "ad", "ad", "a"],
  ["cantó", "can-tó", "aguda", "ó", "o", "o"],
  ["canto", "can-to", "llana", "anto", "anto", "a-o"]
];
CLAVES.forEach(function (c) {
  var a = R.analizar(c[0]);
  var got = [a.silabas.join("-"), a.tipo, a.terminacion, a.consonante, a.asonante].join(" | ");
  ok(got === c.slice(1).join(" | "), "clave " + c[0] + ": esperado " + c.slice(1).join(" | ") + ", obtenido " + got);
});

/* ---- 2. Pares que riman en consonante ---- */
var CONS = pares(`
amor/dolor corazón/canción cielo/pelo cielo/hielo puerta/muerta puerta/cierta vida/herida cuida/vida ruido/olvido
viuda/duda noche/coche luna/cuna mar/amar sol/español flor/calor día/alegría río/frío mío/vacío ley/rey hoy/soy
estoy/voy hay/ay cabo/lavo sabe/nave escriba/viva tubo/tuvo recibo/vivo hierba/sierva bello/vello nuevo/huevo
llevo/cebo caza/plaza cocer/hacer veces/peces luces/cruces lazo/abrazo pozo/gozo cereza/belleza cabeza/pereza
hace/nace paz/capaz luz/cruz vez/diez feliz/nariz voz/atroz calle/valle calle/raye pollo/apoyo halla/haya olla/hoya
rayo/caballo ella/estrella búho/dúo ahí/aquí prohíbe/escribe rehúsa/musa zanahoria/historia ahora/aurora
vehículo/ridículo bahía/día coge/escoge elige/dirige gente/mente cojo/ojo proteja/oveja dirija/hija ágil/frágil
coraje/viaje coraje/traje elige/exige ruge/empuje saque/ataque roca/boca rico/chico poquito/bonito kiosco/tosco
aquí/así sigue/persigue guerra/tierra pague/apague juegue/ruegue averigüe/santigüe agua/enagua antigua/ambigua
pingüino/camino vergüenza/comienza cigüeña/dueña lengua/mengua examen/gravamen sexo/anexo reflexión/canción fax/relax
conexión/acción sexto/texto cielo/suelo fuego/juego luego/ciego viento/siento siento/cuento piano/mano día/tía
baúl/azul oído/perdido leído/vestido poeta/cometa caer/ver reír/vivir río/lío continúo/actúo serie/intemperie
historia/gloria gloria/memoria agua/fragua ciudad/verdad cantáis/bailáis rey/buey causa/pausa reina/peina
europa/ropa sol/col mar/dar fe/sé té/café tú/menú menú/bambú pan/van van/están fin/jardín luz/andaluz ya/allá
allá/mamá dios/adiós adiós/dos fue/pie pie/café guion/canción vio/dio dio/yo ti/mí mí/aquí rápidamente/gente
fácilmente/mente lentamente/frente últimamente/siente mente/demente lógica/pedagógica pálido/válido válido/cálido
mágico/trágico último/penúltimo micrófono/saxófono sílaba/polisílaba américa/histérica cámara/recámara cerro/hierro
torre/corre sueño/dueño niña/piña españa/montaña mucho/escucho leche/eche ojos/rojos flores/amores robots/complots
playa/raya vaya/valla leyes/reyes oye/apoye hoyo/arroyo arroyo/pollo azahar/mar méxico/tejo
`).filter(function (p) { return p[0] !== "méxico"; });
CONS.forEach(function (p) {
  ok(R.rimanConsonante(p[0], p[1]), "deberían rimar en consonante: " + p.join(" / ") + " (" + R.claveConsonante(p[0]) + " ≠ " + R.claveConsonante(p[1]) + ")");
});

/* ---- 3. Pares que NO riman en consonante ---- */
var NO = pares(`
país/raíz casa/caza taza/pasa voz/dos vez/mes pozo/poso sigue/averigüe antiguo/testigo sexo/beso tiempo/ejemplo
continuo/ingenuo seis/reyes aire/baile yo/adiós rápidamente/rápido pájaro/cántaro música/única música/rústica
física/química rápido/ávido teléfono/micrófono canto/cantó ánimo/animo animo/animó papa/papá esta/está
término/termino hacia/hacía sabia/sabía seria/sería río/rio perro/pero carro/caro año/ano ojos/ojo luces/dulces
amor/mar cielo/cola casa/cosa busque/bosque magia/nostalgia quise/hice continúo/continuo continuo/continuó
gente/guante pena/peña cana/caña lava/lama coche/cohete rey/reyes hoy/hoyo corazón/corazones lápiz/feliz
árbol/sol azúcar/mar cantar/cántaro línea/linea héroe/roe
`);
NO.forEach(function (p) {
  ok(!R.rimanConsonante(p[0], p[1]), "no deberían rimar en consonante: " + p.join(" / ") + " (" + R.claveConsonante(p[0]) + ")");
});

/* ---- 4. Asonancias (riman en asonante, no en consonante) ---- */
var ASON = pares(`
casa/cama amor/canción cielo/tiempo vida/niña noche/flores mar/pan sol/voz luna/pluma fuego/sueño aire/madre
reina/pena gloria/rosa agua/casa pájaro/santo música/luna rápido/mano árbol/santo cáliz/madre espíritu/sitio
tribu/vino venus/cielo fácil/padre lápiz/calle débil/verde útil/dulce azúcar/luna ángel/hambre examen/calle
día/vida río/vino poeta/tierra cantáis/mar rey/café hoy/amor muerte/verde puerta/tierra ciudad/mar héroe/verde
línea/vida aéreo/cielo océano/cielo huérfano/cielo lágrima/casa dámelo/santo continuo/vino antiguo/amigo
lengua/mesa serie/verde especie/verde tenue/verde ingenuo/cielo perpetua/mesa aire/baile país/raíz casa/caza
pájaro/cántaro música/única juan/mar azul/tú olvidada/arpa
`);
ASON.forEach(function (p) {
  ok(R.rimanAsonante(p[0], p[1]) && !R.rimanConsonante(p[0], p[1]),
    "deberían rimar solo en asonante: " + p.join(" / ") + " (" + R.claveAsonante(p[0]) + " / " + R.claveAsonante(p[1]) + ")");
});
pares("casa/cosa amor/mar cielo/cola pájaro/pajarito luna/lana canto/cantó río/rio día/diana gloria/glorieta música/musical")
  .forEach(function (p) { ok(!R.rimanAsonante(p[0], p[1]), "no deberían rimar en asonante: " + p.join(" / ")); });

/* ---- 5. Seseo: con la opción, z y c suenan s ---- */
pares("casa/caza taza/pasa país/raíz voz/dos vez/mes pozo/poso abrazo/paso cabeza/mesa").forEach(function (p) {
  ok(R.rimanConsonante(p[0], p[1], true), "con seseo deberían rimar: " + p.join(" / "));
  ok(!R.rimanConsonante(p[0], p[1], false), "sin seseo no deberían rimar: " + p.join(" / "));
});

/* ---- 6. Estrofas de dominio público. Esquema: misma letra = misma rima; «-» = verso suelto ---- */
function esquema(versos, asonante) {
  var claves = versos.map(function (v) { return asonante ? R.claveAsonante(v) : R.claveConsonante(v); });
  var letras = {}, sig = 0, cuenta = {};
  claves.forEach(function (k) { cuenta[k] = (cuenta[k] || 0) + 1; });
  return claves.map(function (k) {
    if (cuenta[k] < 2) return "-";
    if (!(k in letras)) letras[k] = "abcdefgh"[sig++];
    return letras[k];
  }).join("");
}
var ESTROFAS = [
  ["Quevedo, «Amor constante más allá de la muerte» (soneto)", false, "abbaabbacdcdcd", [
    "Cerrar podrá mis ojos la postrera", "sombra que me llevare el blanco día,", "y podrá desatar esta alma mía", "hora a su afán ansioso lisonjera;",
    "mas no, de esotra parte, en la ribera,", "dejará la memoria, en donde ardía:", "nadar sabe mi llama la agua fría,", "y perder el respeto a ley severa.",
    "Alma a quien todo un dios prisión ha sido,", "venas que humor a tanto fuego han dado,", "medulas que han gloriosamente ardido,",
    "su cuerpo dejará, no su cuidado;", "serán ceniza, mas tendrá sentido;", "polvo serán, mas polvo enamorado."]],
  ["Quevedo, «Miré los muros de la patria mía»", false, "abba", [
    "Miré los muros de la patria mía,", "si un tiempo fuertes, ya desmoronados,", "de la carrera de la edad cansados,", "por quien caduca ya su valentía."]],
  ["Quevedo, «A una nariz» (b y v)", false, "abba", [
    "Érase un hombre a una nariz pegado,", "érase una nariz superlativa,", "érase una nariz sayón y escriba,", "érase un peje espada muy barbado."]],
  ["Garcilaso, soneto XXIII", false, "abbaabbacdedce", [
    "En tanto que de rosa y azucena", "se muestra la color en vuestro gesto,", "y que vuestro mirar ardiente, honesto,", "enciende al corazón y lo refrena;",
    "y en tanto que el cabello, que en la vena", "del oro se escogió, con vuelo presto,", "por el hermoso cuello blanco, enhiesto,", "el viento mueve, esparce y desordena:",
    "coged de vuestra alegre primavera", "el dulce fruto, antes que el tiempo airado", "cubra de nieve la hermosa cumbre;",
    "marchitará la rosa el viento helado,", "todo lo mudará la edad ligera", "por no hacer mudanza en su costumbre."]],
  ["Garcilaso, soneto X", false, "abba", [
    "¡Oh dulces prendas por mi mal halladas,", "dulces y alegres cuando Dios quería,", "juntas estáis en la memoria mía", "y con ella en mi muerte conjuradas!"]],
  ["Jorge Manrique, Coplas (I)", false, "abcabc", [
    "Recuerde el alma dormida,", "avive el seso y despierte", "contemplando", "cómo se pasa la vida,", "cómo se viene la muerte", "tan callando;"]],
  ["Jorge Manrique, Coplas (III)", false, "abcabc", [
    "Nuestras vidas son los ríos", "que van a dar en la mar,", "que es el morir;", "allí van los señoríos", "derechos a se acabar", "y consumir;"]],
  ["Fray Luis de León, «Vida retirada» (lira)", false, "ababb", [
    "¡Qué descansada vida", "la del que huye del mundanal ruido,", "y sigue la escondida", "senda, por donde han ido", "los pocos sabios que en el mundo han sido!"]],
  ["San Juan de la Cruz, «Noche oscura» (lira)", false, "ababb", [
    "En una noche oscura,", "con ansias, en amores inflamada,", "¡oh dichosa ventura!,", "salí sin ser notada,", "estando ya mi casa sosegada."]],
  ["Lope de Vega, «Soneto de repente»", false, "abba", [
    "Un soneto me manda hacer Violante,", "que en mi vida me he visto en tanto aprieto;", "catorce versos dicen que es soneto;", "burla burlando van los tres delante."]],
  ["Góngora, «Mientras por competir con tu cabello»", false, "abba", [
    "Mientras por competir con tu cabello,", "oro bruñido al sol relumbra en vano;", "mientras con menosprecio en medio el llano", "mira tu blanca frente el lilio bello;"]],
  ["Sor Juana Inés de la Cruz, redondilla", false, "abba", [
    "Hombres necios que acusáis", "a la mujer sin razón,", "sin ver que sois la ocasión", "de lo mismo que culpáis:"]],
  ["Espronceda, «Canción del pirata»", false, "-aa-", [
    "Con diez cañones por banda,", "viento en popa, a toda vela,", "no corta el mar, sino vuela", "un velero bergantín."]],
  ["Rubén Darío, «A Margarita Debayle»", false, "ababab", [
    "Margarita, está linda la mar,", "y el viento", "lleva esencia sutil de azahar;", "yo siento", "en el alma una alondra cantar:", "tu acento."]],
  ["Bécquer, rima LIII (asonancia en los pares)", true, "-a-a", [
    "Volverán las oscuras golondrinas", "en tu balcón sus nidos a colgar,", "y otra vez con el ala a sus cristales", "jugando llamarán."]],
  ["Bécquer, rima XXI (asonancia en los pares)", true, "-a-a", [
    "¿Qué es poesía?, dices mientras clavas", "en mi pupila tu pupila azul.", "¿Qué es poesía? ¿Y tú me lo preguntas?", "Poesía... eres tú."]],
  ["Bécquer, rima VII (asonancia en los pares)", true, "-a-a", [
    "Del salón en el ángulo oscuro,", "de su dueña tal vez olvidada,", "silenciosa y cubierta de polvo,", "veíase el arpa."]],
  ["Romance del prisionero (anónimo): los pares riman en o; mayo/enamorados y encañan/calandria coinciden por azar", true, "abcbcbab", [
    "Que por mayo era, por mayo,", "cuando hace la calor,", "cuando los trigos encañan", "y están los campos en flor,",
    "cuando canta la calandria", "y responde el ruiseñor,", "cuando los enamorados", "van a servir al amor;"]],
  ["Romance del conde Arnaldos (anónimo)", true, "-a-a-a-a", [
    "¡Quién hubiera tal ventura", "sobre las aguas del mar", "como hubo el conde Arnaldos", "la mañana de San Juan!",
    "Andando a buscar la caza", "para su falcón cebar,", "vio venir una galera", "que a tierra quiere llegar;"]],
  ["Romance de Abenámar (anónimo): los pares riman en í-a", true, "ab-bab-b", [
    "—¡Abenámar, Abenámar,", "moro de la morería,", "el día que tú naciste", "grandes señales había!",
    "Estaba la mar en calma,", "la luna estaba crecida;", "moro que en tal signo nace", "no debe decir mentira."]],
  ["Romance de Fontefrida (anónimo): los pares riman en o", true, "ababab", [
    "Fonte frida, fonte frida,", "fonte frida y con amor,", "do todas las avecicas", "van tomar consolación,", "si no es la tortolica", "que está viuda y con dolor."]]
];
ESTROFAS.forEach(function (e) {
  var got = esquema(e[3], e[1]);
  ok(got === e[2], "esquema de " + e[0] + ": esperado " + e[2] + ", obtenido " + got);
});

/* ---- 7. La lista de palabras y la búsqueda ---- */
var D = require(path.join(__dirname, "rimas_dict.js"));
var N = R.cargar(D);
ok(N === D.n && N >= 40000 && N <= 90000, "número de palabras fuera de lo previsto: " + N);
ok(new Set(D.p.split(" ")).size === N, "hay palabras repetidas en la lista");
ok(/^[a-záéíóúüñ ]+$/.test(D.p), "la lista contiene caracteres inesperados");
function todas(r, clave) { var o = []; r[clave].forEach(function (g) { o = o.concat(g.palabras); }); return o; }
var BUSQUEDAS = {   // palabra -> rimas consonantes que deben salir
  "amor": ["dolor", "calor", "flor", "señor", "temor"], "corazón": ["canción", "razón", "pasión", "ilusión"],
  "cielo": ["pelo", "hielo", "suelo", "vuelo", "abuelo"], "vida": ["herida", "salida", "querida", "cuida"],
  "noche": ["coche", "derroche", "reproche"], "luna": ["cuna", "fortuna", "ninguna"], "mar": ["amar", "cantar", "lugar"],
  "sueño": ["dueño", "pequeño", "empeño"], "calle": ["valle", "detalle", "talle"], "nuevo": ["huevo", "llevo", "debo"],
  "plaza": ["caza", "taza", "amenaza"], "rápidamente": ["gente", "mente", "frente", "lentamente"],
  "guerra": ["tierra", "sierra", "perra"], "rey": ["ley", "buey"], "día": ["alegría", "tía", "poesía", "había"],
  "mágico": ["trágico"], "ojos": ["rojos", "enojos"], "mujer": ["ser", "querer", "placer"], "tú": ["menú", "bambú"],
  "verdad": ["ciudad", "libertad", "edad", "soledad"]
};
Object.keys(BUSQUEDAS).forEach(function (w) {
  var r = R.buscar(w), c = todas(r, "consonantes"), a = todas(r, "asonantes");
  BUSQUEDAS[w].forEach(function (x) { ok(c.indexOf(x) !== -1, "«" + x + "» debería salir entre las rimas consonantes de «" + w + "»"); });
  ok(c.indexOf(w) === -1 && a.indexOf(w) === -1, "«" + w + "» no debe rimar consigo misma");
  ok(c.every(function (x) { return R.rimanConsonante(w, x); }), "rima consonante falsa para " + w);
  ok(a.every(function (x) { return R.rimanAsonante(w, x) && !R.rimanConsonante(w, x); }), "rima asonante falsa para " + w);
  ok(r.consonantes.every(function (g, i) { return !i || g.n > r.consonantes[i - 1].n; }), "grupos de sílabas desordenados para " + w);
  ok(r.totalConsonantes === c.length && r.totalAsonantes === a.length, "totales incoherentes para " + w);
});
ok(R.buscar("amor").consonantes[1].palabras[0] === "favor" || R.buscar("amor").consonantes[1].palabras.indexOf("señor") < 5, "las rimas más corrientes de «amor» deben ir primero");
var inv = R.buscar("zarandajón");
ok(inv && !inv.enLista && todas(inv, "consonantes").indexOf("corazón") !== -1, "una palabra fuera de la lista debe dar rimas por su terminación");
var term = R.buscar("-ente");
ok(term && todas(term, "consonantes").indexOf("gente") !== -1, "una terminación («-ente») debe dar rimas");
ok(todas(R.buscar("casa", { seseo: true }), "consonantes").indexOf("caza") !== -1, "con seseo, «caza» rima con «casa»");
ok(todas(R.buscar("casa"), "consonantes").indexOf("caza") === -1, "sin seseo, «caza» no rima con «casa»");
ok(todas(R.buscar("casa"), "asonantes").indexOf("caza") !== -1, "sin seseo, «caza» es asonante de «casa»");
ok(R.buscar("") === null && R.analizar("123") === null, "entrada vacía");
ok(R.buscar("Tu dulce CORAZÓN").analisis.palabra === "corazón", "de un verso se toma la última palabra");
var esd = R.buscar("pájaro").asonantes.filter(function (g) { return g.n === 3; })[0];
ok(esd && R.analizar(esd.palabras[0]).tipo === "esdrújula" && esd.palabras.indexOf("hermano") !== -1, "en cada grupo, las asonantes de una esdrújula empiezan por esdrújulas");

console.log(total + " controles, " + fallos.length + " fallos");
if (fallos.length) { fallos.forEach(function (f) { console.log("  FALLO: " + f); }); process.exit(1); }
