"""Textos de las cinco herramientas (porcentaje, número aleatorio, dados, contraseña, ruleta): español."""

TX = dict(
    pc=" %",
    outils_titre="Herramientas prácticas",
    outils_intro="Cinco herramientas gratuitas y sin registro. El cálculo y el sorteo se hacen en tu dispositivo.",
    pied="Herramientas gratuitas para calcular, sortear y generar. Todo se hace en tu dispositivo y no se envía nada. Sitio creado por <a href=\"https://dig16.fr/\">DIG16</a>.",
    ui=dict(
        commun=dict(copier="Copiar", copie="Copiado.", echec="No se pudo copiar: selecciona el texto y cópialo.", resultat="Resultado"),
        pct=dict(
            op="Cálculo",
            ops=dict(partDe="X % de Y", quel="¿Qué porcentaje de Y es X?", evolution="Variación de A a B",
                     appliquer="Aumentar o reducir Y un X %", retrouver="Recuperar el valor inicial", inverse="Deshacer un aumento o una bajada"),
            sens_label="Sentido de la variación", sens=dict(plus="Aumento", moins="Bajada"),
            champs=dict(partDe=["Porcentaje (X)", "Valor (Y)"], quel=["Valor (X)", "Total (Y)"], evolution=["Valor inicial (A)", "Valor final (B)"],
                        appliquer=["Porcentaje (X)", "Valor inicial (Y)"], retrouver=["Porcentaje de la variación (X)", "Valor tras la variación (B)"],
                        inverse=["Porcentaje de la variación (X)", ""]),
            phrases=dict(
                partDe="{a}{p} de {b} = {r}",
                quel="{a} es el {r}{p} de {b}.",
                evolution=dict(haut="De {a} a {b}: aumento del {r}{p}.", bas="De {a} a {b}: bajada del {r}{p}.", egal="{a} y {b} son iguales: no hay variación."),
                appliquer=dict(plus="{b} aumentado un {a}{p} = {r}", moins="{b} reducido un {a}{p} = {r}"),
                retrouver=dict(plus="Tras un aumento del {a}{p} se llega a {b}: el valor inicial era {r}.",
                               moins="Tras una bajada del {a}{p} se llega a {b}: el valor inicial era {r}."),
                inverse=dict(plus="Para deshacer un aumento del {a}{p} hace falta una bajada del {r}{p}.", moins="Para deshacer una bajada del {a}{p} hace falta un aumento del {r}{p}."),
            ),
            vide="Escribe los números para ver el resultado.",
            err_nombre="Escribe números válidos, por ejemplo 12,5 o 1.234.",
            err_zero_a="No se puede calcular: no se puede medir una variación a partir de 0.",
            err_zero_b="No se puede calcular: el total no puede ser 0.",
            err_impossible="No se puede calcular: una bajada del 100 % (o una variación que deja el valor en 0) no se puede deshacer.",
        ),
        nombre=dict(
            min="Mínimo", max="Máximo", quantite="Cuántos números", decimales="Decimales", unique="Sin repetidos", tri="Ordenar de menor a mayor",
            tirer="Sortear", copier="Copiar los números", attente="Elige los límites y pulsa «Sortear».", somme="Suma: {s}",
            err=dict(nombres="Escribe un mínimo y un máximo válidos, por ejemplo 1 y 100.", quantite="Elige entre 1 y 1.000 números.",
                     decimales="Elige de 0 a 6 decimales.", intervalle="Ningún número cabe en este intervalo con ese número de decimales.",
                     trop_grand="Intervalo demasiado grande: puede contener como máximo 4.294.967.296 valores posibles.",
                     pas_assez="Sin repetidos solo se pueden sortear {n} número(s) entre estos límites: reduce la cantidad o amplía el intervalo."),
        ),
        des=dict(
            nombre="Número de dados", faces="Caras por dado", autre="Otro…", faces_n="{f} caras", faces_perso="Número de caras (de 2 a 1.000)", lancer="Lanzar",
            total="Total: {t}", plage="{n}d{f}: total posible de {min} a {max}.", attente="Elige los dados y pulsa «Lanzar».",
            err=dict(nombre="Elige entre 1 y 100 dados.", faces="Elige entre 2 y 1.000 caras."),
        ),
        mdp=dict(
            longueur="Longitud", familles="Caracteres que usar", min="Minúsculas (a-z)", maj="Mayúsculas (A-Z)", chi="Números (0-9)", sym="Símbolos (! @ # …)",
            amb="Evitar caracteres que se confunden (I, l, 1, O, 0, o)", generer="Generar otra contraseña", copier="Copiar la contraseña", champ="Contraseña generada",
            entropie="Entropía: {b} bits", jeu="{k} caracteres posibles", niveaux=["Robustez orientativa: baja", "Robustez orientativa: media", "Robustez orientativa: buena", "Robustez orientativa: muy buena"],
            statut="Contraseña de {n} caracteres generada.",
            err=dict(familles="Marca al menos un tipo de caracteres.", longueur="Elige una longitud de {min} a 128 caracteres.", tirage="El sorteo ha fallado, inténtalo de nuevo."),
        ),
        roue=dict(
            liste="Tus opciones, una por línea", exemple=["Paella", "Tortilla", "Croquetas", "Ensalada", "Gazpacho", "Tacos"], tourner="Girar la ruleta",
            retirer="Quitar al ganador de la lista antes del siguiente giro", gagnant="Ganador: {nom}", tourne="La ruleta está girando…",
            nombre="{n} opciones", trop="Solo se usan las 100 primeras líneas.", roue_label="Ruleta de {n} sectores: {liste}",
            err=dict(min="Escribe al menos dos opciones, una por línea."),
        ),
    ),
    pages=dict(
        pct=dict(
            chemin="/es/calculadora-de-porcentajes", nav="Porcentaje",
            titre="Calculadora de porcentajes online: porcentaje de, variación, aumento",
            desc="Calcula un porcentaje al instante: X % de Y, variación entre dos valores, aumento, bajada y valor inicial. Gratis, sin registro y sin enviar tus datos.",
            h1="Calculadora de porcentajes",
            chapo="Elige el cálculo y escribe los números. El resultado aparece enseguida, con la frase que lo explica.",
            carte="Porcentaje de un número, variación, aumento y bajada.",
            sections=[dict(h2="Los seis cálculos y sus fórmulas", html="""<table>
<tr><th>Cálculo</th><th>Fórmula</th><th>Ejemplo</th></tr>
<tr><td>X % de Y</td><td>Y × X ÷ 100</td><td><em class="ex">20 % de 150 = 30</em></td></tr>
<tr><td>Qué porcentaje de Y es X</td><td>X ÷ Y × 100</td><td><em class="ex">30 es el 20 % de 150</em></td></tr>
<tr><td>Variación de A a B</td><td>(B − A) ÷ A × 100</td><td><em class="ex">de 80 a 100: +25 %</em></td></tr>
<tr><td>Aumentar o reducir Y un X %</td><td>Y × (1 ± X ÷ 100)</td><td><em class="ex">100 + 20 % = 120</em></td></tr>
<tr><td>Recuperar el valor inicial</td><td>B ÷ (1 ± X ÷ 100)</td><td><em class="ex">120 tras +20 %: 100</em></td></tr>
<tr><td>Deshacer un aumento o una bajada</td><td>(1 ÷ (1 ± X ÷ 100) − 1) × 100</td><td><em class="ex">+25 % → −20 %</em></td></tr>
</table>
<p>Los números se pueden escribir con coma o con punto (12,5 o 12.5), con o sin separador de miles (1.234,5). Los resultados se redondean a cuatro decimales como máximo.</p>"""),
                      dict(h2="Por qué +25 % y luego −25 % no devuelve al punto de partida", html="""<p>Un porcentaje siempre se aplica al valor que se tiene en ese momento. 100 aumentado un 25 % da 125. Para volver a 100 hay que quitar 25 de 125, es decir, un 20 % y no un 25 %. El sexto cálculo lo hace por ti.</p>
<p>El mismo razonamiento sirve para recuperar un precio antes de un recargo o de un impuesto: un precio de 120 tras un aumento del 20 % valía 100 antes, no 96.</p>""")],
            note="El cálculo se hace en tu navegador: los números que escribes no se envían a ningún sitio. Los porcentajes (impuestos, descuentos, intereses) los introduces tú: comprueba siempre el que corresponde a tu caso.",
            faq=[("¿Cómo se calcula el 20 % de 150?", "Multiplica 150 por 20 y divide entre 100: 150 × 20 ÷ 100 = 30. En la calculadora, elige «X % de Y» y escribe 20 y 150."),
                 ("¿Cómo se calcula el porcentaje de aumento o de bajada entre dos precios?", "Elige «Variación de A a B»: la fórmula es (B − A) ÷ A × 100. De 80 a 100 el aumento es del 25 %. De 100 a 80 la bajada es del 20 %."),
                 ("¿Cómo se obtiene el precio sin impuestos a partir de un precio con impuestos incluidos?", "Elige «Recuperar el valor inicial», el sentido «Aumento», el tipo del impuesto y el precio con impuestos. Con un impuesto del 20 %, un precio de 120 corresponde a 100 antes de impuestos. El tipo que debes usar depende de tu caso."),
                 ("¿Qué pasa si el valor inicial es 0?", "Una variación a partir de 0 no tiene porcentaje, porque no se puede dividir entre 0: la calculadora lo avisa en lugar de mostrar un resultado falso. Lo mismo ocurre con «qué porcentaje de 0».")],
        ),
        nombre=dict(
            chemin="/es/numero-aleatorio", nav="Número aleatorio",
            titre="Número aleatorio: generador de números al azar online",
            desc="Genera uno o varios números al azar entre dos límites, con o sin repetidos, con decimales y ordenados si quieres. Gratis y con un sorteo sin sesgo.",
            h1="Número aleatorio",
            chapo="Indica un mínimo, un máximo y cuántos números quieres. Puede sortear sin repetidos, con decimales y ordenar el resultado.",
            carte="Uno o varios números entre dos límites, sin repetidos si quieres.",
            sections=[dict(h2="Un sorteo equitativo", html="""<p>El azar viene de <em class="ex">crypto.getRandomValues</em>, el generador aleatorio del navegador, y no de <em class="ex">Math.random</em>. Para que cada número tenga exactamente la misma probabilidad, el sorteo descarta los valores que desequilibrarían el reparto (muestreo por rechazo): los números pequeños no tienen la ligera ventaja que da un simple resto de división.</p>
<p>Ningún sorteo se guarda ni se envía: cada clic en «Sortear» es independiente de los anteriores.</p>"""),
                      dict(h2="Las opciones", html="""<ul>
<li><strong>Sin repetidos</strong>: cada número sale como máximo una vez, como bolas sacadas de una bolsa. Entonces no se pueden pedir más números de los que caben en el intervalo.</li>
<li><strong>Decimales</strong>: de 0 a 6. Entre 0 y 1 con dos decimales hay 101 valores posibles (de 0,00 a 1,00), todos con la misma probabilidad.</li>
<li><strong>Ordenar</strong>: coloca los números de menor a mayor.</li>
</ul>
<p>Límites: de 1 a 1.000 números por sorteo y un intervalo de como máximo 4.294.967.296 valores.</p>""")],
            note="No es un sorteo oficial. Para un concurso o una lotería sujetos a normativa, sigue las reglas que correspondan: esta herramienta no las sustituye.",
            faq=[("¿Estos números son realmente aleatorios?", "Vienen del generador criptográfico del navegador (crypto.getRandomValues), pensado para que no sea predecible. No se guarda ningún historial y no se envía nada."),
                 ("¿Cómo saco seis números distintos entre 1 y 49?", "Pon 1 de mínimo, 49 de máximo, 6 de cantidad y marca «Sin repetidos» y «Ordenar». Es un sorteo para divertirse: no cambia tus probabilidades en un juego de azar."),
                 ("¿Se pueden sortear números decimales?", "Sí, hasta 6 decimales. Todos los valores posibles tienen la misma probabilidad: entre 0 y 1 con dos decimales, por ejemplo, hay 101."),
                 ("¿Por qué la herramienta no deja sortear sin repetidos?", "Sin repetidos no se pueden pedir más números de los que hay en el intervalo: 10 números distintos entre 1 y 6 es imposible. Amplía el intervalo o reduce la cantidad.")],
        ),
        des=dict(
            chemin="/es/lanzar-dados", nav="Lanzar dados",
            titre="Lanzar dados online: de 1 a 100 dados, de 2 a 1.000 caras",
            desc="Lanza uno o varios dados online: d4, d6, d8, d10, d12, d20, d100 o el número de caras que quieras. Muestra el total; todas las caras son equiprobables. Gratis.",
            h1="Lanzar dados",
            chapo="Elige cuántos dados y cuántas caras, y lanza. Cada cara tiene exactamente la misma probabilidad de salir.",
            carte="Hasta 100 dados, de 2 a 1.000 caras, con el total.",
            sections=[dict(h2="La notación de los dados", html="""<p>Se escribe <em class="ex">2d6</em> para dos dados de seis caras y <em class="ex">d20</em> para un dado de veinte caras. Esta notación viene de los juegos de rol y aparece en muchos juegos de mesa.</p>
<p>Con dos dados de seis caras, el total va de 2 a 12. El 7 es el más frecuente: 6 combinaciones de 36, es decir, una probabilidad de 1 entre 6. El 2 y el 12 salen solo en una combinación de 36 cada uno.</p>"""),
                      dict(h2="Dados equitativos", html="""<p>Cada dado se saca con el generador aleatorio del navegador (<em class="ex">crypto.getRandomValues</em>), con un método que evita cualquier sesgo: todas las caras tienen la misma probabilidad. Los lanzamientos son independientes: sacar un 6 no aumenta ni reduce la probabilidad de sacar otro 6 en el siguiente.</p>""")],
            note="Los dados están pensados para juegos de mesa, juegos de rol y pequeñas decisiones cotidianas. No son un dispositivo de juego de azar certificado.",
            faq=[("¿Están trucados los dados?", "No. Cada cara se saca con el generador criptográfico del navegador, sin sesgo: todas tienen la misma probabilidad. No se guarda ni se envía nada."),
                 ("¿Cómo lanzo 2d6?", "Pon 2 dados y elige 6 caras. El total aparece junto con el resultado de cada dado."),
                 ("¿Puedo lanzar un dado de 20 o de 100 caras?", "Sí: se ofrecen d4, d6, d8, d10, d12, d20 y d100, y «Otro» permite elegir de 2 a 1.000 caras. Puedes lanzar hasta 100 dados a la vez."),
                 ("¿Por qué a veces sale el mismo número varias veces seguidas?", "Porque el azar no tiene memoria: cada lanzamiento es independiente. Con un dado de seis caras, dos resultados iguales seguidos ocurren una vez de cada seis.")],
        ),
        mdp=dict(
            chemin="/es/generador-de-contrasenas", nav="Contraseña",
            titre="Generador de contraseñas aleatorias: hasta 128 caracteres",
            desc="Crea una contraseña aleatoria de 4 a 128 caracteres, con su entropía calculada. Se genera en tu navegador: nunca se envía ni se guarda. Gratis.",
            h1="Generador de contraseñas",
            chapo="Ajusta la longitud y los tipos de caracteres. La contraseña se crea en tu navegador: no se envía ni se guarda.",
            carte="Una contraseña aleatoria, creada en tu navegador.",
            sections=[dict(h2="Cómo se fabrica", html="""<p>Cada carácter se saca al azar con <em class="ex">crypto.getRandomValues</em>, el generador del navegador pensado para la seguridad, con un método que da a todos los caracteres la misma probabilidad. Si marcas varios tipos, el generador vuelve a empezar hasta que todos estén presentes, de modo que todas las contraseñas válidas son equiprobables.</p>
<p>La contraseña no se envía, no se guarda y no se pone en una cookie. Desaparece al salir de la página o recargarla: cópiala antes.</p>"""),
                      dict(h2="¿Qué significa la entropía?", html="""<p>La entropía mide la impredecibilidad en bits. Un sorteo entre 2<sup>n</sup> posibilidades equiprobables vale n bits: cada bit más duplica el número de posibilidades. Para una contraseña de L caracteres sacados de N, son aproximadamente L × log<sub>2</sub>(N) bits. El valor mostrado tiene en cuenta que deben aparecer todos los tipos marcados.</p>
<p>Solo tiene sentido para una contraseña sacada al azar, como estas, no para una que te inventes. La etiqueta de «baja» a «muy buena» es una referencia orientativa elegida por este sitio (menos de 40 bits, de 40 a 60, de 60 a 80, 80 o más), no una garantía.</p>"""),
                      dict(h2="Algunos buenos hábitos", html="""<ul>
<li>Una contraseña distinta para cada cuenta, recordada por un gestor de contraseñas.</li>
<li>La longitud importa más que los símbolos: cada carácter añadido aumenta la entropía.</li>
<li>La verificación en dos pasos, cuando existe, protege también si una contraseña se filtra.</li>
</ul>""")],
            note="Esta herramienta no te protege de un dispositivo infectado ni de un sitio web que guarda mal las contraseñas: solo te da una contraseña difícil de adivinar.",
            faq=[("¿Se envía o se guarda mi contraseña?", "No. Se crea en tu navegador y no se transmite a ningún servidor. Tampoco se guarda: si cierras o recargas la página, desaparece."),
                 ("¿Qué longitud elijo?", "Cuanto más larga, mayor entropía: con los cuatro tipos de caracteres, 16 caracteres dan unos 102 bits. Si un sitio impone una longitud máxima o rechaza ciertos símbolos, ajusta la longitud y desmarca el tipo correspondiente."),
                 ("¿Para qué sirve «evitar caracteres que se confunden»?", "Quita I, l, 1, O, 0, o y algunos signos parecidos, fáciles de confundir al copiar una contraseña a mano. El conjunto de caracteres es menor y la entropía baja un poco: añade uno o dos caracteres."),
                 ("¿El azar utilizado es adecuado para contraseñas?", "Sí: el generador criptográfico del navegador (crypto.getRandomValues) está hecho para este uso, a diferencia de Math.random, que no está diseñado para la seguridad.")],
        ),
        roue=dict(
            chemin="/es/ruleta", nav="Ruleta",
            titre="Ruleta de la suerte: sorteo entre los nombres de una lista, online",
            desc="Escribe tus nombres u opciones, uno por línea, y gira la ruleta: se sortea un ganador de forma equitativa. Gratis, sin registro y sin enviar nada.",
            h1="Ruleta de la suerte",
            chapo="Escribe un nombre u opción por línea y gira la ruleta. El ganador es la parte que se detiene bajo la marca de arriba.",
            carte="Sorteo entre una lista de 2 a 100 nombres u opciones.",
            sections=[dict(h2="Cómo elige la ruleta", html="""<p>El ganador se sortea primero, con el generador aleatorio del navegador (<em class="ex">crypto.getRandomValues</em>), de forma equitativa: cada línea tiene la misma probabilidad, sea cual sea la longitud de su texto. Después se calcula la animación para que la ruleta se detenga exactamente en ese ganador, y el nombre anunciado es el del sorteo.</p>"""),
                      dict(h2="Usar la ruleta", html="""<ul>
<li>De 2 a 100 líneas, una por opción. Las líneas vacías se ignoran.</li>
<li>Una línea escrita dos veces cuenta dos veces: tiene el doble de probabilidad.</li>
<li>«Quitar al ganador de la lista» permite sortear varios ganadores sin repetir: en el siguiente giro se retira al ganador anterior.</li>
<li>Si tu dispositivo pide reducir las animaciones, la ruleta da el resultado sin girar.</li>
</ul>""")],
            note="La ruleta sirve para elegir un restaurante, formar equipos o decidir entre amigos. No sustituye a un sorteo supervisado y no es adecuada para loterías ni concursos sujetos a normativa.",
            faq=[("¿Está trucada la ruleta?", "No. El resultado lo decide un sorteo equitativo antes de que la ruleta gire; ella solo lo muestra. No hay memoria de sorteos anteriores ni ajustes ocultos."),
                 ("¿Cuántas opciones admite la ruleta?", "De 2 a 100, una por línea. Las líneas vacías se ignoran y, a partir de 100, solo cuentan las 100 primeras líneas."),
                 ("¿Cómo sorteo varios ganadores sin que salga el mismo dos veces?", "Marca «Quitar al ganador de la lista». En el siguiente giro se retira de la lista al ganador anterior y la ruleta se dibuja de nuevo con las demás opciones."),
                 ("¿Puedo usarla para un sorteo en redes sociales?", "Entre amigos, en clase o para decidir algo, sí. Un sorteo público o una lotería se rigen por normas legales que una herramienta online no sustituye: infórmate de las que se aplican.")],
        ),
    ),
)
