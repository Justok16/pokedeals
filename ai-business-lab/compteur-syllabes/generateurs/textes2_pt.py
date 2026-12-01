"""Textos das cinco calculadoras (IMC, imposto, dias entre datas, idade, horas e minutos): português do Brasil."""

TX = dict(
    ui=dict(
        imc=dict(
            unite_label="Unidades", unites=dict(metrique="Quilogramas e centímetros", imperial="Libras e polegadas"),
            poids=dict(metrique="Peso (kg)", imperial="Peso (lb)"), taille=dict(metrique="Altura (cm)", imperial="Altura (polegadas)"), u=dict(metrique="kg", imperial="lb"),
            cat_label="Categoria (OMS, adultos)", valeur_label="IMC",
            cat=["Magreza grave", "Magreza moderada", "Magreza leve", "Peso normal", "Sobrepeso", "Obesidade grau I", "Obesidade grau II", "Obesidade grau III"],
            plage="Para essa altura, o peso normal (IMC de 18,5 a 24,9) corresponde a um peso de {a} a {b} {u}.",
            avert="Resultado indicativo, para adultos. Não substitui a orientação de um profissional de saúde.",
            vide="Digite seu peso e sua altura.",
            err=dict(nombres="Digite números válidos, por exemplo 70 e 175.", poids="O peso deve estar entre 20 e 400 kg (44 e 880 lb).", taille="A altura deve estar entre 100 e 250 cm (39 e 98 polegadas)."),
        ),
        tva=dict(
            sens_label="Sentido do cálculo", sens=dict(ht="Preço sem imposto para preço com imposto", ttc="Preço com imposto para preço sem imposto"), montant=dict(ht="Valor sem imposto", ttc="Valor com imposto"),
            taux="Alíquota do imposto", taux_libre="Alíquota (%)", autre="Outra alíquota", l_ht="Sem imposto", l_tva="Imposto", l_ttc="Com imposto",
            vide="Digite o valor e a alíquota.",
            err=dict(nombres="Digite números válidos, por exemplo 100 e 10.", taux="A alíquota deve estar entre 0 e 100%.", montant="O valor deve ser positivo e razoável."),
        ),
        jours=dict(
            d1="Data inicial", d2="Data final", inclure="Contar também o dia final", l_sem="Em semanas", l_mois="Em meses (aproximado)", l_ymd="Em anos, meses e dias", l_ouvres="Dias úteis",
            approx="cerca de {n} meses", ouvres_note="de segunda a sexta, feriados não descontados", inverse="As datas foram colocadas em ordem.",
            un=dict(an=["ano", "anos"], mois=["mês", "meses"], sem=["semana", "semanas"], jour=["dia", "dias"], ouvre=["dia útil", "dias úteis"]),
            vide="Escolha as duas datas.", err=dict(dates="Uma das duas datas não é válida."),
        ),
        age=dict(
            naissance="Data de nascimento", ref="Data de referência (hoje por padrão)", l_age="Idade", l_jours="Dias desde o nascimento", l_anniv="Próximo aniversário",
            anniv="{date}, em {n}: {age} anos", aujourdhui="Aniversário hoje: {age} anos!",
            un=dict(an=["ano", "anos"], mois=["mês", "meses"], jour=["dia", "dias"]),
            vide="Escolha a data de nascimento.", err=dict(dates="Uma das duas datas não é válida.", futur="A data de nascimento é posterior à data de referência."),
        ),
        heures=dict(
            mode_label="Conversão", modes=dict(hm2dec="Horas e minutos para horas decimais", dec2hm="Horas decimais para horas e minutos", somme="Somar durações"),
            h="Horas", m="Minutos", dec="Horas decimais", durees="Durações, uma por linha", durees_ph="1h45\n2:30\n45min",
            p_hm2dec="{h} h {m} min = {d} h", p_dec2hm="{d} h = {h} h {m} min (arredondado para o minuto mais próximo)", p_somme="{n} duração(ões) somada(s): {d} h em horas decimais.",
            vide="Digite uma duração.",
            err=dict(nombres="Digite números válidos e positivos.", minutes="Os minutos devem estar entre 0 e 59.", ligne="A linha {n} não pôde ser lida: “{t}”. Escreva por exemplo 1h45, 1:45 ou 45min.", vide="Digite pelo menos uma duração."),
        ),
    ),
    pages=dict(
        imc=dict(
            chemin="/pt/calculadora-imc", nav="IMC",
            titre="Calculadora de IMC: índice de massa corporal e categorias da OMS",
            desc="Calcule seu IMC a partir do peso e da altura e veja em qual categoria da OMS para adultos ele cai. Resultado indicativo, grátis, nada é enviado.",
            h1="Calculadora de IMC",
            chapo="Digite seu peso e sua altura. O índice de massa corporal aparece com sua categoria, como indicação e só para adultos.",
            carte="Índice de massa corporal e categoria da OMS, para adultos.",
            sections=[dict(h2="A fórmula e as categorias", html="""<p>O IMC é o peso em quilogramas dividido pelo quadrado da altura em metros: 70 kg com 1,75 m dão 70 ÷ 3,0625 = 22,9. A calculadora arredonda o IMC para uma casa decimal antes de escolher a categoria.</p>
<table>
<tr><th>IMC</th><th>Categoria da OMS (adultos)</th></tr>
<tr><td class="n">menos de 16</td><td>Magreza grave</td></tr>
<tr><td class="n">16 a 16,9</td><td>Magreza moderada</td></tr>
<tr><td class="n">17 a 18,4</td><td>Magreza leve</td></tr>
<tr><td class="n">18,5 a 24,9</td><td>Peso normal</td></tr>
<tr><td class="n">25 a 29,9</td><td>Sobrepeso</td></tr>
<tr><td class="n">30 a 34,9</td><td>Obesidade grau I</td></tr>
<tr><td class="n">35 a 39,9</td><td>Obesidade grau II</td></tr>
<tr><td class="n">40 ou mais</td><td>Obesidade grau III</td></tr>
</table>"""),
                      dict(h2="O que o IMC não diz", html="""<p>O IMC não distingue massa muscular de gordura e não diz nada sobre onde a gordura está distribuída. Não é adequado para crianças e adolescentes, cujo crescimento é avaliado com curvas específicas, nem durante a gravidez. É uma referência para populações, não um diagnóstico.</p>""")],
            note="Este resultado é indicativo e não substitui a orientação de um médico ou de outro profissional de saúde. A ferramenta não dá conselhos médicos e é voltada a adultos.",
            faq=[("Como se calcula o IMC?", "Divide-se o peso em quilogramas pela altura em metros elevada ao quadrado. Para 70 kg e 1,75 m: 70 ÷ (1,75 × 1,75) = 22,9."),
                 ("Qual faixa de IMC a OMS considera normal?", "De 18,5 a 24,9 para um adulto. Abaixo de 18,5 fala-se em magreza, a partir de 25 em sobrepeso e a partir de 30 em obesidade."),
                 ("O IMC serve para crianças, atletas ou gestantes?", "Não, o cálculo é voltado a adultos. Ele não separa músculo de gordura e não é adequado à infância nem à gravidez. Para qualquer dúvida de saúde, procure um profissional."),
                 ("Meu peso e minha altura ficam guardados?", "Não. O cálculo é feito no seu navegador; nada é enviado nem guardado.")],
        ),
        tva=dict(
            chemin="/pt/calculadora-de-imposto", nav="Imposto",
            titre="Calculadora de imposto online: somar ou retirar o imposto de um preço",
            desc="Passe de um preço sem imposto para um com imposto, e vice-versa, com a alíquota que você escolher. Grátis, calculado no navegador, nada é enviado.",
            h1="Calculadora de imposto",
            chapo="Escolha o sentido do cálculo e digite o valor e a alíquota: aparecem o preço sem imposto, o imposto e o preço com imposto.",
            carte="Do preço sem imposto ao preço com imposto, e vice-versa.",
            sections=[dict(h2="As fórmulas", html="""<table>
<tr><th>Cálculo</th><th>Fórmula</th><th>Exemplo a 10%</th></tr>
<tr><td>Sem imposto para com imposto</td><td>base × (1 + alíquota ÷ 100)</td><td><em class="ex">100 → 110</em></td></tr>
<tr><td>Com imposto para sem imposto</td><td>total ÷ (1 + alíquota ÷ 100)</td><td><em class="ex">110 → 100</em></td></tr>
<tr><td>Valor do imposto</td><td>total − base</td><td><em class="ex">10</em></td></tr>
</table>
<p>Para achar o preço sem imposto, divide-se por 1,1; não se tira 10%: 110 − 10% dá 99, mas o preço sem imposto era 100.</p>"""),
                      dict(h2="A alíquota e o arredondamento", html="""<p>A alíquota é você quem digita, de 0 a 100%. A que vale depende do país e do tipo de bem ou serviço: a ferramenta não a conhece, então confira antes de confiar no resultado.</p>
<p>Atenção: esta calculadora soma a alíquota ao preço sem imposto (preço × (1 + alíquota)). Alguns impostos brasileiros, como o ICMS e o ISS, são calculados “por dentro”, isto é, a alíquota já faz parte do preço final. Confira como o imposto do seu caso é calculado.</p>
<p>Os cálculos são feitos em centavos: o imposto é a diferença entre o preço com imposto e o preço sem imposto, ambos arredondados ao centavo.</p>""")],
            note="Ferramenta de cálculo, não é consultoria fiscal nem contábil. Em uma nota ou fatura, confira as regras de alíquota e de arredondamento que valem para a sua situação.",
            faq=[("Como somo o imposto a um preço?", "Multiplique o preço sem imposto por 1 mais a alíquota. A 10%, por 1,1: um item de 100 sem imposto custa 110, dos quais 10 são imposto."),
                 ("Como retiro o imposto de um preço que já o inclui?", "Divida o preço com imposto por 1 mais a alíquota. A 10%, por 1,1: 110 com imposto são 100 sem imposto. Tirar 10% de 110 daria 99, o que está errado."),
                 ("Qual alíquota de imposto devo usar?", "A que vale para o seu bem ou serviço no seu país. A ferramenta não sugere alíquotas: você as digita. Em caso de dúvida, consulte o órgão fiscal ou um contador."),
                 ("Os valores são arredondados?", "Sim, ao centavo. O cálculo é feito em centavos e o imposto é a diferença entre os dois preços arredondados, de modo que base mais imposto sempre é igual ao total.")],
        ),
        jours=dict(
            chemin="/pt/dias-entre-datas", nav="Dias entre datas",
            titre="Dias entre duas datas: duração em semanas, meses e dias úteis",
            desc="Conte os dias entre duas datas, em semanas, meses aproximados e dias úteis (sem fins de semana, feriados não descontados). Grátis, nada é enviado.",
            h1="Dias entre duas datas",
            chapo="Escolha uma data inicial e uma data final: a duração aparece em dias, semanas, meses e dias úteis.",
            carte="Duração entre duas datas em dias, semanas, meses e dias úteis.",
            sections=[dict(h2="Como os dias são contados", html="""<p>Por padrão, o dia inicial conta e o dia final não: de 1º a 2 de janeiro há 1 dia. Marque “Contar também o dia final” para obter 2. Os anos bissextos são considerados: de 1º de janeiro a 1º de março de 2024 há 60 dias.</p>
<table>
<tr><th>Resultado</th><th>Definição</th></tr>
<tr><td>Semanas</td><td>Os dias divididos por 7, com os dias que sobram.</td></tr>
<tr><td>Meses (aproximado)</td><td>Os dias divididos por 30,4375, a duração média de um mês.</td></tr>
<tr><td>Anos, meses e dias</td><td>Meses inteiros do calendário e depois os dias restantes (31 de janeiro mais um mês dá o fim de fevereiro).</td></tr>
<tr><td>Dias úteis</td><td>Os dias de segunda a sexta.</td></tr>
</table>"""),
                      dict(h2="Dias úteis e feriados", html="""<p>Os dias úteis são contados de segunda a sexta. Os feriados não são descontados: mudam de um país e de uma região para outro, e às vezes de um ano para outro. Tire-os você mesmo do resultado, se precisar.</p>""")],
            note="O cálculo segue o calendário gregoriano. Não usa fuso horário nem horário de verão: só as datas contam.",
            faq=[("Como calcular os dias entre duas datas?", "Escolha a data inicial e a data final e o número de dias aparece na hora. Os anos bissextos são considerados."),
                 ("O dia inicial e o dia final são contados?", "Por padrão, o dia inicial conta e o final não. Marque “Contar também o dia final” para contar os dois."),
                 ("Os feriados são descontados dos dias úteis?", "Não. Só os fins de semana ficam de fora, porque os feriados variam conforme o país e a região. Tire-os você mesmo do resultado."),
                 ("E se a data final for anterior à inicial?", "A calculadora coloca as datas em ordem e avisa: a duração é a mesma nos dois sentidos.")],
        ),
        age=dict(
            chemin="/pt/calcular-idade", nav="Idade",
            titre="Calcular a idade: anos, meses, dias e próximo aniversário",
            desc="Digite uma data de nascimento: a idade exata em anos, meses e dias, os dias vividos e o próximo aniversário. Grátis, a data fica no seu navegador.",
            h1="Calcular a idade",
            chapo="Digite a data de nascimento. A idade aparece em anos, meses e dias, com o próximo aniversário.",
            carte="Idade exata em anos, meses e dias, e próximo aniversário.",
            sections=[dict(h2="Como a idade é calculada", html="""<p>Somam-se à data de nascimento anos e meses inteiros enquanto não se passa da data de referência, e depois contam-se os dias restantes. Quem nasceu em 15 de maio de 1990 tem, em 14 de maio de 2026, 35 anos, 11 meses e 29 dias, e o aniversário é no dia seguinte.</p>
<p>A data de referência é a de hoje, mas você pode mudá-la para saber a idade em uma data passada ou futura, por exemplo em 1º de setembro.</p>"""),
                      dict(h2="Nascidos em 29 de fevereiro", html="""<p>Nos anos que não são bissextos, o aniversário de quem nasceu em 29 de fevereiro é colocado em 1º de março. É uma escolha deste site: o costume e as regras jurídicas variam conforme o país e a situação.</p>""")],
            note="A idade calculada é uma referência prática. Para um procedimento oficial, as regras de cálculo da idade podem ser diferentes: consulte os textos que se aplicam a você.",
            faq=[("Como calcular minha idade exata?", "Digite a data de nascimento: a idade aparece em anos, meses e dias, com os dias passados desde o nascimento."),
                 ("Como saber a idade em uma data específica?", "Mude a data de referência. Por padrão ela é a de hoje; coloque, por exemplo, 1º de setembro para saber a idade no início do ano letivo."),
                 ("Quando é o aniversário de quem nasceu em 29 de fevereiro?", "Este site o coloca em 29 de fevereiro nos anos bissextos e em 1º de março nos outros anos. Existem outros costumes."),
                 ("Minha data de nascimento fica guardada?", "Não. O cálculo é feito no seu navegador e a data não é enviada nem guardada.")],
        ),
        heures=dict(
            chemin="/pt/conversor-horas-minutos", nav="Horas e minutos",
            titre="Conversor de horas e minutos para decimal: 1 h 45 = 1,75 h",
            desc="Converta horas e minutos em horas decimais e vice-versa, e some durações: 1 h 45 = 1,75 h. Grátis, útil para controlar o tempo de trabalho.",
            h1="Conversor de horas e minutos",
            chapo="Passe de horas e minutos para horas decimais, e vice-versa, ou some uma lista de durações.",
            carte="Horas e minutos em decimal, e soma de durações.",
            sections=[dict(h2="As fórmulas", html="""<p>Horas decimais = horas + minutos ÷ 60. No sentido contrário, a parte decimal multiplicada por 60 dá os minutos.</p>
<table>
<tr><th>Horas e minutos</th><th>Horas decimais</th></tr>
<tr><td>6 min</td><td class="n">0,1 h</td></tr>
<tr><td>15 min</td><td class="n">0,25 h</td></tr>
<tr><td>30 min</td><td class="n">0,5 h</td></tr>
<tr><td>45 min</td><td class="n">0,75 h</td></tr>
<tr><td>1 h 45</td><td class="n">1,75 h</td></tr>
<tr><td>7 h 30</td><td class="n">7,5 h</td></tr>
</table>
<p>Atenção: 1,30 h não é 1 h 30. É 1 h 18, porque 0,30 × 60 = 18 minutos.</p>"""),
                      dict(h2="Somar durações", html="""<p>Escreva uma duração por linha: <em class="ex">1h45</em>, <em class="ex">1:45</em>, <em class="ex">45min</em> ou <em class="ex">1:45:30</em>. Um número sozinho é recusado, porque não dá para saber se são horas ou minutos. Totais acima de 24 horas são mostrados em horas.</p>""")],
            note="As conversões para horas e minutos são arredondadas ao minuto mais próximo. Para folha de pagamento ou cobrança, aplique as regras de arredondamento que valem para você.",
            faq=[("Como converter 1 h 45 em horas decimais?", "Divida os minutos por 60 e some às horas: 45 ÷ 60 = 0,75, então 1 h 45 = 1,75 h."),
                 ("Como converter 1,25 hora em horas e minutos?", "Multiplique a parte decimal por 60: 0,25 × 60 = 15. 1,25 h = 1 h 15."),
                 ("Como somar horas, por exemplo 7 h 30 e 8 h 15?", "Escolha “Somar durações” e escreva uma duração por linha: 7h30 e 8h15 dão 15 h 45, ou seja, 15,75 h."),
                 ("O total pode passar de 24 horas?", "Pode. Um total de 25 h 10 é mostrado como está, em horas. O conversor não transforma durações em dias.")],
        ),
    ),
)
