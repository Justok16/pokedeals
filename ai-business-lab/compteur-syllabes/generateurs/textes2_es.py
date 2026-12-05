"""Textos de las cinco calculadoras (IMC, IVA, días entre fechas, edad, horas y minutos): español."""

TX = dict(
    ui=dict(
        imc=dict(
            unite_label="Unidades", unites=dict(metrique="Kilogramos y centímetros", imperial="Libras y pulgadas"),
            poids=dict(metrique="Peso (kg)", imperial="Peso (lb)"), taille=dict(metrique="Estatura (cm)", imperial="Estatura (pulgadas)"), u=dict(metrique="kg", imperial="lb"),
            cat_label="Categoría (OMS, adultos)", valeur_label="IMC",
            cat=["Delgadez severa", "Delgadez moderada", "Delgadez leve", "Peso normal", "Sobrepeso", "Obesidad de clase I", "Obesidad de clase II", "Obesidad de clase III"],
            plage="Para esta estatura, un peso normal (IMC de 18,5 a 24,9) corresponde a un peso de {a} a {b} {u}.",
            avert="Resultado orientativo, para adultos. No sustituye el consejo de un profesional de la salud.",
            vide="Escribe tu peso y tu estatura.",
            err=dict(nombres="Escribe números válidos, por ejemplo 70 y 175.", poids="El peso debe estar entre 20 y 400 kg (44 y 880 lb).", taille="La estatura debe estar entre 100 y 250 cm (39 y 98 pulgadas)."),
        ),
        tva=dict(
            sens_label="Sentido del cálculo", sens=dict(ht="De precio sin IVA a precio con IVA", ttc="De precio con IVA a precio sin IVA"), montant=dict(ht="Importe sin IVA", ttc="Importe con IVA"),
            taux="Tipo de IVA", taux_libre="Tipo (%)", autre="Otro tipo", l_ht="Sin IVA", l_tva="IVA", l_ttc="Con IVA",
            vide="Escribe el importe y el tipo.",
            err=dict(nombres="Escribe números válidos, por ejemplo 100 y 10.", taux="El tipo debe estar entre 0 y 100 %.", montant="El importe debe ser positivo y razonable."),
        ),
        jours=dict(
            d1="Fecha de inicio", d2="Fecha de fin", inclure="Contar también el día final", l_sem="En semanas", l_mois="En meses (aproximado)", l_ymd="En años, meses y días", l_ouvres="Días laborables",
            approx="unos {n} meses", ouvres_note="de lunes a viernes, sin descontar los festivos", inverse="Las fechas se han puesto en orden.",
            un=dict(an=["año", "años"], mois=["mes", "meses"], sem=["semana", "semanas"], jour=["día", "días"], ouvre=["día laborable", "días laborables"]),
            vide="Elige las dos fechas.", err=dict(dates="Una de las dos fechas no es válida."),
        ),
        age=dict(
            naissance="Fecha de nacimiento", ref="Fecha de referencia (hoy por defecto)", l_age="Edad", l_jours="Días desde el nacimiento", l_anniv="Próximo cumpleaños",
            anniv="{date}, dentro de {n}: cumples {age} años", aujourdhui="¡Hoy es tu cumpleaños! Cumples {age} años.",
            un=dict(an=["año", "años"], mois=["mes", "meses"], jour=["día", "días"]),
            vide="Elige la fecha de nacimiento.", err=dict(dates="Una de las dos fechas no es válida.", futur="La fecha de nacimiento es posterior a la fecha de referencia."),
        ),
        heures=dict(
            mode_label="Conversión", modes=dict(hm2dec="Horas y minutos a horas decimales", dec2hm="Horas decimales a horas y minutos", somme="Sumar duraciones"),
            h="Horas", m="Minutos", dec="Horas decimales", durees="Duraciones, una por línea", durees_ph="1h45\n2:30\n45min",
            p_hm2dec="{h} h {m} min = {d} h", p_dec2hm="{d} h = {h} h {m} min (redondeado al minuto)", p_somme="Suma de {n} duración(es): {d} h en horas decimales.",
            vide="Escribe una duración.",
            err=dict(nombres="Escribe números válidos y positivos.", minutes="Los minutos deben estar entre 0 y 59.", ligne="La línea {n} no se entiende: «{t}». Escribe por ejemplo 1h45, 1:45 o 45min.", vide="Escribe al menos una duración."),
        ),
    ),
    pages=dict(
        imc=dict(
            chemin="/es/calculadora-imc", nav="IMC",
            titre="Calculadora de IMC: índice de masa corporal y categorías de la OMS",
            desc="Calcula tu IMC a partir de tu peso y tu estatura y mira en qué categoría de la OMS para adultos queda. Resultado orientativo, gratis, no se envía nada.",
            h1="Calculadora de IMC",
            chapo="Escribe tu peso y tu estatura. El índice de masa corporal aparece con su categoría, de forma orientativa y solo para adultos.",
            carte="Índice de masa corporal y categoría de la OMS, para adultos.",
            sections=[dict(h2="La fórmula y las categorías", html="""<p>El IMC es el peso en kilogramos dividido entre el cuadrado de la estatura en metros: 70 kg con 1,75 m dan 70 ÷ 3,0625 = 22,9. La calculadora redondea el IMC a un decimal antes de elegir la categoría.</p>
<table>
<tr><th>IMC</th><th>Categoría de la OMS (adultos)</th></tr>
<tr><td class="n">menos de 16</td><td>Delgadez severa</td></tr>
<tr><td class="n">16 a 16,9</td><td>Delgadez moderada</td></tr>
<tr><td class="n">17 a 18,4</td><td>Delgadez leve</td></tr>
<tr><td class="n">18,5 a 24,9</td><td>Peso normal</td></tr>
<tr><td class="n">25 a 29,9</td><td>Sobrepeso</td></tr>
<tr><td class="n">30 a 34,9</td><td>Obesidad de clase I</td></tr>
<tr><td class="n">35 a 39,9</td><td>Obesidad de clase II</td></tr>
<tr><td class="n">40 o más</td><td>Obesidad de clase III</td></tr>
</table>"""),
                      dict(h2="Lo que el IMC no dice", html="""<p>El IMC no distingue la masa muscular de la grasa y no dice nada sobre dónde se acumula la grasa. No es adecuado para niños y adolescentes, cuyo desarrollo se evalúa con curvas específicas, ni durante el embarazo. Es una referencia para poblaciones, no un diagnóstico.</p>""")],
            note="Este resultado es orientativo y no sustituye el consejo de un médico ni de otro profesional de la salud. Esta herramienta no da consejos médicos y está pensada para adultos.",
            faq=[("¿Cómo se calcula el IMC?", "Se divide el peso en kilogramos entre la estatura en metros elevada al cuadrado. Para 70 kg y 1,75 m: 70 ÷ (1,75 × 1,75) = 22,9."),
                 ("¿Qué rango de IMC considera normal la OMS?", "De 18,5 a 24,9 en un adulto. Por debajo de 18,5 se habla de delgadez, desde 25 de sobrepeso y desde 30 de obesidad."),
                 ("¿Sirve el IMC para niños, deportistas o embarazadas?", "No, este cálculo está pensado para adultos. No separa músculo y grasa y no es adecuado para la infancia ni para el embarazo. Ante cualquier duda de salud, consulta a un profesional."),
                 ("¿Se guardan mi peso y mi estatura?", "No. El cálculo se hace en tu navegador; no se envía ni se conserva nada.")],
        ),
        tva=dict(
            chemin="/es/calculadora-iva", nav="IVA",
            titre="Calculadora de IVA online: añadir o quitar el IVA a un precio",
            desc="Pasa de un precio sin IVA a un precio con IVA y al revés: importe del IVA, con el tipo que elijas. Gratis, se calcula en tu navegador y no se envía nada.",
            h1="Calculadora de IVA",
            chapo="Elige el sentido del cálculo y escribe el importe y el tipo: aparecen el precio sin IVA, el IVA y el precio con IVA.",
            carte="Del precio sin IVA al precio con IVA, y al revés.",
            sections=[dict(h2="Las fórmulas", html="""<table>
<tr><th>Cálculo</th><th>Fórmula</th><th>Ejemplo al 10 %</th></tr>
<tr><td>Sin IVA a con IVA</td><td>base × (1 + tipo ÷ 100)</td><td><em class="ex">100 → 110</em></td></tr>
<tr><td>Con IVA a sin IVA</td><td>total ÷ (1 + tipo ÷ 100)</td><td><em class="ex">110 → 100</em></td></tr>
<tr><td>Importe del IVA</td><td>total − base</td><td><em class="ex">10</em></td></tr>
</table>
<p>Para hallar el precio sin IVA se divide entre 1,1; no se resta el 10 %: 110 − 10 % da 99, mientras que el precio sin IVA era 100.</p>"""),
                      dict(h2="El tipo y el redondeo", html="""<p>El tipo lo escribes tú, de 0 a 100 %. El tipo aplicable depende del país y del tipo de bien o servicio: esta herramienta no lo conoce, así que compruébalo antes de fiarte del resultado.</p>
<p>Los cálculos se hacen en céntimos: el IVA es la diferencia entre el precio con IVA y el precio sin IVA, ambos redondeados al céntimo.</p>""")],
            note="Herramienta de cálculo, no asesoramiento fiscal ni contable. En una factura, comprueba las reglas de tipo y de redondeo que se aplican a tu situación.",
            faq=[("¿Cómo añado el IVA a un precio?", "Multiplica el precio sin IVA por 1 más el tipo. Al 10 %, por 1,1: un artículo de 100 sin IVA cuesta 110, de los cuales 10 son IVA."),
                 ("¿Cómo quito el IVA de un precio que ya lo incluye?", "Divide el precio con IVA entre 1 más el tipo. Al 10 %, entre 1,1: 110 con IVA son 100 sin IVA. Restar el 10 % a 110 daría 99, que es incorrecto."),
                 ("¿Qué tipo de IVA debo usar?", "El que se aplique a tu bien o servicio en tu país. La herramienta no propone tipos: lo escribes tú. Si dudas, consulta a la administración tributaria o a un asesor."),
                 ("¿Se redondean los importes?", "Sí, al céntimo. El cálculo se hace en céntimos y el IVA es la diferencia entre los dos precios redondeados, de modo que base más IVA siempre es igual al total.")],
        ),
        jours=dict(
            chemin="/es/dias-entre-fechas", nav="Días entre fechas",
            titre="Días entre dos fechas: duración en semanas, meses y días laborables",
            desc="Cuenta los días entre dos fechas, en semanas, meses aproximados y días laborables (sin fines de semana, festivos sin descontar). Gratis, no se envía nada.",
            h1="Días entre dos fechas",
            chapo="Elige una fecha de inicio y una de fin: la duración aparece en días, semanas, meses y días laborables.",
            carte="Duración entre dos fechas en días, semanas, meses y días laborables.",
            sections=[dict(h2="Cómo se cuentan los días", html="""<p>Por defecto se cuenta el día de inicio y no el de fin: del 1 al 2 de enero hay 1 día. Marca «Contar también el día final» para obtener 2. Se tienen en cuenta los años bisiestos: del 1 de enero al 1 de marzo de 2024 hay 60 días.</p>
<table>
<tr><th>Resultado</th><th>Definición</th></tr>
<tr><td>Semanas</td><td>Los días entre 7, con los días sobrantes.</td></tr>
<tr><td>Meses (aproximado)</td><td>Los días entre 30,4375, la duración media de un mes.</td></tr>
<tr><td>Años, meses y días</td><td>Meses enteros del calendario y luego los días restantes (el 31 de enero más un mes da el final de febrero).</td></tr>
<tr><td>Días laborables</td><td>Los días de lunes a viernes.</td></tr>
</table>"""),
                      dict(h2="Días laborables y festivos", html="""<p>Los días laborables se cuentan de lunes a viernes. Los festivos no se descuentan: cambian según el país y la región, y a veces de un año a otro. Réstalos tú del resultado si hace falta.</p>""")],
            note="El cálculo sigue el calendario gregoriano. No usa zona horaria ni horario de verano: solo cuentan las fechas.",
            faq=[("¿Cómo calculo los días entre dos fechas?", "Elige la fecha de inicio y la de fin y el número de días aparece al instante. Se tienen en cuenta los años bisiestos."),
                 ("¿Se cuentan el día de inicio y el de fin?", "Por defecto se cuenta el de inicio y no el de fin. Marca «Contar también el día final» para contar los dos."),
                 ("¿Se descuentan los festivos de los días laborables?", "No. Solo se excluyen los fines de semana, porque los festivos varían según el país y la región. Réstalos tú del resultado."),
                 ("¿Qué pasa si la fecha de fin es anterior a la de inicio?", "La calculadora pone las fechas en orden y lo indica: la duración es la misma en ambos sentidos.")],
        ),
        age=dict(
            chemin="/es/calcular-edad", nav="Edad",
            titre="Calcular la edad: años, meses, días y próximo cumpleaños",
            desc="Escribe una fecha de nacimiento: la edad exacta en años, meses y días, los días vividos y el próximo cumpleaños. Gratis, la fecha no sale de tu navegador.",
            h1="Calcular la edad",
            chapo="Escribe la fecha de nacimiento. La edad aparece en años, meses y días, con el próximo cumpleaños.",
            carte="Edad exacta en años, meses y días, y próximo cumpleaños.",
            sections=[dict(h2="Cómo se calcula la edad", html="""<p>Se suman a la fecha de nacimiento años y meses enteros mientras no se supere la fecha de referencia, y luego se cuentan los días restantes. Si naciste el 15 de mayo de 1990, el 14 de mayo de 2026 tienes 35 años, 11 meses y 29 días, y el cumpleaños es al día siguiente.</p>
<p>La fecha de referencia es la de hoy, pero puedes cambiarla para conocer una edad en una fecha pasada o futura, por ejemplo el 1 de septiembre.</p>"""),
                      dict(h2="Nacidos un 29 de febrero", html="""<p>En los años que no son bisiestos, el cumpleaños de quien nació un 29 de febrero se coloca el 1 de marzo. Es una decisión de este sitio: la costumbre y las normas legales varían según el país y la situación.</p>""")],
            note="La edad calculada es una referencia práctica. Para un trámite oficial, las reglas de cálculo de la edad pueden ser distintas: consulta los textos que te afecten.",
            faq=[("¿Cómo calculo mi edad exacta?", "Escribe la fecha de nacimiento: la edad aparece en años, meses y días, junto con los días transcurridos desde el nacimiento."),
                 ("¿Cómo sé la edad en una fecha concreta?", "Cambia la fecha de referencia. Por defecto es la de hoy; pon por ejemplo el 1 de septiembre para saber la edad al empezar el curso."),
                 ("¿Cuándo es el cumpleaños de quien nació un 29 de febrero?", "Este sitio lo coloca el 29 de febrero en los años bisiestos y el 1 de marzo en los demás. Existen otras costumbres."),
                 ("¿Se guarda mi fecha de nacimiento?", "No. El cálculo se hace en tu navegador y la fecha no se envía ni se conserva.")],
        ),
        heures=dict(
            chemin="/es/convertidor-horas-minutos", nav="Horas y minutos",
            titre="Convertidor de horas y minutos a decimal: 1 h 45 = 1,75 h",
            desc="Convierte horas y minutos en horas decimales y al revés, y suma duraciones: 1 h 45 = 1,75 h. Gratis, útil para llevar el control del tiempo de trabajo.",
            h1="Convertidor de horas y minutos",
            chapo="Pasa de horas y minutos a horas decimales, y al revés, o suma una lista de duraciones.",
            carte="Horas y minutos a decimal, y suma de duraciones.",
            sections=[dict(h2="Las fórmulas", html="""<p>Horas decimales = horas + minutos ÷ 60. En sentido contrario, la parte decimal multiplicada por 60 da los minutos.</p>
<table>
<tr><th>Horas y minutos</th><th>Horas decimales</th></tr>
<tr><td>6 min</td><td class="n">0,1 h</td></tr>
<tr><td>15 min</td><td class="n">0,25 h</td></tr>
<tr><td>30 min</td><td class="n">0,5 h</td></tr>
<tr><td>45 min</td><td class="n">0,75 h</td></tr>
<tr><td>1 h 45</td><td class="n">1,75 h</td></tr>
<tr><td>7 h 30</td><td class="n">7,5 h</td></tr>
</table>
<p>Ojo: 1,30 h no es 1 h 30. Son 1 h 18, porque 0,30 × 60 = 18 minutos.</p>"""),
                      dict(h2="Sumar duraciones", html="""<p>Escribe una duración por línea: <em class="ex">1h45</em>, <em class="ex">1:45</em>, <em class="ex">45min</em> o <em class="ex">1:45:30</em>. Un número solo se rechaza, porque no se sabe si son horas o minutos. Los totales de más de 24 horas se muestran en horas.</p>""")],
            note="Las conversiones a horas y minutos se redondean al minuto más cercano. Para nóminas o facturación, aplica las reglas de redondeo que te correspondan.",
            faq=[("¿Cómo convierto 1 h 45 en horas decimales?", "Divide los minutos entre 60 y súmalos a las horas: 45 ÷ 60 = 0,75, así que 1 h 45 = 1,75 h."),
                 ("¿Cómo convierto 1,25 horas en horas y minutos?", "Multiplica la parte decimal por 60: 0,25 × 60 = 15. 1,25 h = 1 h 15."),
                 ("¿Cómo sumo horas, por ejemplo 7 h 30 y 8 h 15?", "Elige «Sumar duraciones» y escribe una duración por línea: 7h30 y 8h15 dan 15 h 45, o sea 15,75 h."),
                 ("¿Puede el total pasar de 24 horas?", "Sí. Un total de 25 h 10 se muestra tal cual, en horas. El convertidor no pasa las duraciones a días.")],
        ),
    ),
)
