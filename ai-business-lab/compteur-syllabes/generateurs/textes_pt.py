"""Textos das cinco ferramentas (porcentagem, número aleatório, dados, senha, roleta): português do Brasil."""

TX = dict(
    pc="%",
    outils_titre="Ferramentas práticas",
    outils_intro="Cinco pequenas ferramentas gratuitas, sem cadastro. O cálculo e o sorteio são feitos no seu aparelho.",
    pied="Ferramentas gratuitas para calcular, sortear e gerar. Tudo é feito no seu aparelho e nada é enviado. Site criado pela <a href=\"https://dig16.fr/\">DIG16</a>.",
    ui=dict(
        commun=dict(copier="Copiar", copie="Copiado.", echec="Não foi possível copiar: selecione o texto e copie.", resultat="Resultado"),
        pct=dict(
            op="Cálculo",
            ops=dict(partDe="X% de Y", quel="X é quantos por cento de Y?", evolution="Variação de A para B",
                     appliquer="Aumentar ou diminuir Y em X%", retrouver="Descobrir o valor inicial", inverse="Desfazer um aumento ou uma redução"),
            sens_label="Sentido da variação", sens=dict(plus="Aumento", moins="Redução"),
            champs=dict(partDe=["Porcentagem (X)", "Valor (Y)"], quel=["Valor (X)", "Total (Y)"], evolution=["Valor inicial (A)", "Valor final (B)"],
                        appliquer=["Porcentagem (X)", "Valor inicial (Y)"], retrouver=["Porcentagem da variação (X)", "Valor após a variação (B)"],
                        inverse=["Porcentagem da variação (X)", ""]),
            phrases=dict(
                partDe="{a}{p} de {b} = {r}",
                quel="{a} é {r}{p} de {b}.",
                evolution=dict(haut="De {a} para {b}: aumento de {r}{p}.", bas="De {a} para {b}: redução de {r}{p}.", egal="{a} e {b} são iguais: não há variação."),
                appliquer=dict(plus="{b} aumentado em {a}{p} = {r}", moins="{b} reduzido em {a}{p} = {r}"),
                retrouver=dict(plus="Depois de um aumento de {a}{p} chega-se a {b}: o valor inicial era {r}.",
                               moins="Depois de uma redução de {a}{p} chega-se a {b}: o valor inicial era {r}."),
                inverse=dict(plus="Para desfazer um aumento de {a}{p}, é preciso uma redução de {r}{p}.", moins="Para desfazer uma redução de {a}{p}, é preciso um aumento de {r}{p}."),
            ),
            vide="Digite os números para ver o resultado.",
            err_nombre="Digite números válidos, por exemplo 12,5 ou 1.234.",
            err_zero_a="Cálculo impossível: não dá para medir uma variação a partir de 0.",
            err_zero_b="Cálculo impossível: o total não pode ser 0.",
            err_impossible="Cálculo impossível: uma redução de 100% (ou uma variação que leva o valor a 0) não pode ser desfeita.",
        ),
        nombre=dict(
            min="Mínimo", max="Máximo", quantite="Quantos números", decimales="Casas decimais", unique="Sem repetição", tri="Ordenar do menor para o maior",
            tirer="Sortear", copier="Copiar os números", attente="Defina os limites e aperte «Sortear».", somme="Soma: {s}",
            err=dict(nombres="Digite um mínimo e um máximo válidos, por exemplo 1 e 100.", quantite="Escolha entre 1 e 1.000 números.",
                     decimales="Escolha de 0 a 6 casas decimais.", intervalle="Nenhum número cabe nesse intervalo com essa quantidade de casas decimais.",
                     trop_grand="Intervalo grande demais: ele pode ter no máximo 4.294.967.296 valores possíveis.",
                     pas_assez="Sem repetição, só dá para sortear {n} número(s) entre esses limites: diminua a quantidade ou amplie o intervalo."),
        ),
        des=dict(
            nombre="Número de dados", faces="Faces por dado", autre="Outro…", faces_n="{f} faces", faces_perso="Número de faces (de 2 a 1.000)", lancer="Lançar",
            total="Total: {t}", plage="{n}d{f}: total possível de {min} a {max}.", attente="Escolha os dados e aperte «Lançar».",
            err=dict(nombre="Escolha entre 1 e 100 dados.", faces="Escolha entre 2 e 1.000 faces."),
        ),
        mdp=dict(
            longueur="Tamanho", familles="Caracteres a usar", min="Minúsculas (a-z)", maj="Maiúsculas (A-Z)", chi="Números (0-9)", sym="Símbolos (! @ # …)",
            amb="Evitar caracteres parecidos (I, l, 1, O, 0, o)", generer="Gerar outra senha", copier="Copiar a senha", champ="Senha gerada",
            entropie="Entropia: {b} bits", jeu="{k} caracteres possíveis", niveaux=["Força indicativa: fraca", "Força indicativa: média", "Força indicativa: boa", "Força indicativa: muito boa"],
            statut="Senha de {n} caracteres gerada.",
            err=dict(familles="Marque pelo menos um tipo de caractere.", longueur="Escolha um tamanho de {min} a 128 caracteres.", tirage="O sorteio falhou, tente de novo."),
        ),
        roue=dict(
            liste="Suas opções, uma por linha", exemple=["Pizza", "Sushi", "Hambúrguer", "Salada", "Feijoada", "Tapioca"], tourner="Girar a roleta",
            retirer="Tirar o vencedor da lista antes do próximo giro", gagnant="Vencedor: {nom}", tourne="A roleta está girando…",
            nombre="{n} opções", trop="Só as 100 primeiras linhas são usadas.", roue_label="Roleta com {n} partes: {liste}",
            err=dict(min="Escreva pelo menos duas opções, uma por linha."),
        ),
    ),
    pages=dict(
        pct=dict(
            chemin="/pt/calculadora-de-porcentagem", nav="Porcentagem",
            titre="Calculadora de porcentagem online: porcentagem de, variação, aumento",
            desc="Calcule uma porcentagem em segundos: X% de Y, variação entre dois valores, aumento, redução e valor inicial. Grátis, sem cadastro e sem enviar seus dados.",
            h1="Calculadora de porcentagem",
            chapo="Escolha o cálculo e digite os números. O resultado aparece na hora, com a frase que o explica.",
            carte="Porcentagem de um número, variação, aumento e redução.",
            sections=[dict(h2="Os seis cálculos e suas fórmulas", html="""<table>
<tr><th>Cálculo</th><th>Fórmula</th><th>Exemplo</th></tr>
<tr><td>X% de Y</td><td>Y × X ÷ 100</td><td><em class="ex">20% de 150 = 30</em></td></tr>
<tr><td>X é quantos por cento de Y</td><td>X ÷ Y × 100</td><td><em class="ex">30 é 20% de 150</em></td></tr>
<tr><td>Variação de A para B</td><td>(B − A) ÷ A × 100</td><td><em class="ex">de 80 para 100: +25%</em></td></tr>
<tr><td>Aumentar ou diminuir Y em X%</td><td>Y × (1 ± X ÷ 100)</td><td><em class="ex">100 + 20% = 120</em></td></tr>
<tr><td>Descobrir o valor inicial</td><td>B ÷ (1 ± X ÷ 100)</td><td><em class="ex">120 depois de +20%: 100</em></td></tr>
<tr><td>Desfazer um aumento ou uma redução</td><td>(1 ÷ (1 ± X ÷ 100) − 1) × 100</td><td><em class="ex">+25% → −20%</em></td></tr>
</table>
<p>Os números podem ser digitados com vírgula ou com ponto (12,5 ou 12.5), com ou sem separador de milhar (1.234,5). Um ponto isolado seguido de exatamente três dígitos é lido como separador de milhar: «1.234» vale 1234. Os resultados são arredondados em no máximo quatro casas decimais.</p>"""),
                      dict(h2="Por que +25% e depois −25% não leva de volta ao início", html="""<p>Uma porcentagem sempre se aplica ao valor que você tem naquele momento. 100 aumentado em 25% dá 125. Para voltar a 100, é preciso tirar 25 de 125, ou seja, 20% e não 25%. O sexto cálculo faz isso por você.</p>
<p>O mesmo raciocínio serve para descobrir um preço antes de um acréscimo ou de um imposto: um preço de 120 depois de um aumento de 20% valia 100 antes, e não 96.</p>""")],
            note="O cálculo é feito no seu navegador: os números que você digita não são enviados. As taxas (impostos, descontos, juros) são você quem informa: confira sempre a que vale no seu caso.",
            faq=[("Como calcular 20% de 150?", "Multiplique 150 por 20 e divida por 100: 150 × 20 ÷ 100 = 30. Na calculadora, escolha «X% de Y» e digite 20 e 150."),
                 ("Como calcular a porcentagem de aumento ou de redução entre dois preços?", "Escolha «Variação de A para B»: a fórmula é (B − A) ÷ A × 100. De 80 para 100, o aumento é de 25%. De 100 para 80, a redução é de 20%."),
                 ("Como descobrir o preço original depois de um desconto?", "Escolha «Descobrir o valor inicial», o sentido «Redução», o percentual do desconto e o preço final. Com um desconto de 20%, um preço de 80 vinha de 100. Confira sempre o percentual que vale no seu caso."),
                 ("O que acontece se o valor inicial for 0?", "Uma variação a partir de 0 não tem porcentagem, porque não dá para dividir por 0: a calculadora avisa em vez de mostrar um resultado errado. O mesmo vale para «quantos por cento de 0».")],
        ),
        nombre=dict(
            chemin="/pt/numero-aleatorio", nav="Número aleatório",
            titre="Número aleatório: gerador de números sorteados online",
            desc="Sorteie um ou mais números entre dois limites, com ou sem repetição, com casas decimais e em ordem se quiser. Grátis, com sorteio sem viés.",
            h1="Número aleatório",
            chapo="Informe um mínimo, um máximo e quantos números quer. O gerador pode sortear sem repetição, com casas decimais e ordenar o resultado.",
            carte="Um ou mais números entre dois limites, sem repetição se quiser.",
            sections=[dict(h2="Um sorteio justo", html="""<p>O acaso vem de <em class="ex">crypto.getRandomValues</em>, o gerador aleatório do navegador, e não de <em class="ex">Math.random</em>. Para que cada número tenha exatamente a mesma chance, o sorteio descarta os valores que distorceriam a distribuição (amostragem por rejeição): os números pequenos não ganham a leve vantagem que um simples resto de divisão daria.</p>
<p>Nenhum sorteio é guardado ou enviado: cada clique em «Sortear» é independente dos anteriores.</p>"""),
                      dict(h2="As opções", html="""<ul>
<li><strong>Sem repetição</strong>: cada número sai no máximo uma vez, como bolas tiradas de um saco. Aí não dá para pedir mais números do que cabem no intervalo.</li>
<li><strong>Casas decimais</strong>: de 0 a 6. Entre 0 e 1 com duas casas decimais há 101 valores possíveis (de 0,00 a 1,00), todos com a mesma chance.</li>
<li><strong>Ordenar</strong>: coloca os números em ordem crescente.</li>
</ul>
<p>Limites: de 1 a 1.000 números por sorteio e um intervalo de no máximo 4.294.967.296 valores.</p>""")],
            note="Este não é um sorteio oficial. Para uma promoção ou loteria sujeita a regras, siga as normas que se aplicam: esta ferramenta não as substitui.",
            faq=[("Esses números são mesmo aleatórios?", "Eles vêm do gerador criptográfico do navegador (crypto.getRandomValues), feito para não ser previsível. Nenhum histórico é guardado e nada é enviado."),
                 ("Como sortear seis números diferentes entre 1 e 49?", "Coloque 1 como mínimo, 49 como máximo, 6 como quantidade e marque «Sem repetição» e «Ordenar». É um sorteio para brincar: não muda suas chances em um jogo de azar."),
                 ("Dá para sortear números decimais?", "Dá, com até 6 casas decimais. Todos os valores possíveis têm a mesma chance: entre 0 e 1 com duas casas decimais, por exemplo, há 101."),
                 ("Por que a ferramenta recusa sortear sem repetição?", "Sem repetição, não dá para pedir mais números do que existem no intervalo: 10 números diferentes entre 1 e 6 é impossível. Amplie o intervalo ou diminua a quantidade.")],
        ),
        des=dict(
            chemin="/pt/lancar-dados", nav="Lançar dados",
            titre="Lançar dados online: de 1 a 100 dados, de 2 a 1.000 faces",
            desc="Lance um ou vários dados online: d4, d6, d8, d10, d12, d20, d100 ou o número de faces que quiser. Mostra o total e todas as faces têm a mesma chance. Grátis.",
            h1="Lançar dados",
            chapo="Escolha quantos dados e quantas faces e lance. Cada face tem exatamente a mesma chance de sair.",
            carte="Até 100 dados, de 2 a 1.000 faces, com o total.",
            sections=[dict(h2="A notação dos dados", html="""<p>Escreve-se <em class="ex">2d6</em> para dois dados de seis faces e <em class="ex">d20</em> para um dado de vinte faces. A notação vem dos jogos de RPG e aparece em muitos jogos de tabuleiro.</p>
<p>Com dois dados de seis faces, o total vai de 2 a 12. O 7 é o mais frequente: 6 combinações em 36, ou seja, uma chance em 6. O 2 e o 12 saem em apenas uma combinação em 36 cada um.</p>"""),
                      dict(h2="Dados justos", html="""<p>Cada dado é sorteado com o gerador aleatório do navegador (<em class="ex">crypto.getRandomValues</em>), por um método que evita qualquer viés: todas as faces têm a mesma probabilidade. Os lançamentos são independentes: tirar um 6 não aumenta nem diminui a chance de tirar outro 6 no lançamento seguinte.</p>""")],
            note="Os dados servem para jogos de tabuleiro, RPG e pequenas escolhas do dia a dia. Não são um dispositivo de jogo de azar certificado.",
            faq=[("Os dados são viciados?", "Não. Cada face é sorteada com o gerador criptográfico do navegador, sem viés: todas têm a mesma probabilidade. Nada é guardado nem enviado."),
                 ("Como lançar 2d6?", "Coloque 2 dados e escolha 6 faces. O total aparece junto com o resultado de cada dado."),
                 ("Posso lançar um dado de 20 ou de 100 faces?", "Pode: d4, d6, d8, d10, d12, d20 e d100 estão disponíveis, e «Outro» permite escolher de 2 a 1.000 faces. Você pode lançar até 100 dados de uma vez."),
                 ("Por que às vezes sai o mesmo número várias vezes seguidas?", "Porque o acaso não tem memória: cada lançamento é independente. Com um dado de seis faces, dois resultados iguais em sequência acontecem uma vez em seis.")],
        ),
        mdp=dict(
            chemin="/pt/gerador-de-senhas", nav="Senha",
            titre="Gerador de senhas aleatórias: até 128 caracteres",
            desc="Crie uma senha aleatória de 4 a 128 caracteres, com a entropia calculada. Ela é gerada no seu navegador: nunca é enviada nem guardada. Grátis.",
            h1="Gerador de senhas",
            chapo="Defina o tamanho e os tipos de caracteres. A senha é criada no seu navegador: não é enviada nem guardada.",
            carte="Uma senha aleatória, criada no seu navegador.",
            sections=[dict(h2="Como ela é feita", html="""<p>Cada caractere é sorteado com <em class="ex">crypto.getRandomValues</em>, o gerador do navegador feito para segurança, por um método que dá a todos os caracteres a mesma chance. Se você marcar vários tipos, o gerador recomeça até que todos estejam presentes, e assim todas as senhas válidas são equiprováveis.</p>
<p>A senha não é enviada, não é guardada e não vai para um cookie. Ela some quando você sai da página ou a recarrega: copie antes.</p>"""),
                      dict(h2="O que significa entropia?", html="""<p>A entropia mede a imprevisibilidade em bits. Um sorteio entre 2<sup>n</sup> possibilidades equiprováveis vale n bits: cada bit a mais dobra o número de possibilidades. Para uma senha de L caracteres sorteados entre N, são cerca de L × log<sub>2</sub>(N) bits. O valor mostrado leva em conta a exigência de que todos os tipos marcados apareçam.</p>
<p>Ela só faz sentido para uma senha sorteada ao acaso, como estas, e não para uma que você mesmo inventa. A classificação de «fraca» a «muito boa» é uma referência indicativa escolhida por este site (menos de 40 bits, de 40 a 60, de 60 a 80, 80 ou mais), não uma garantia.</p>"""),
                      dict(h2="Alguns bons hábitos", html="""<ul>
<li>Uma senha diferente para cada conta, guardada por um gerenciador de senhas.</li>
<li>O tamanho conta mais que os símbolos: cada caractere a mais aumenta a entropia.</li>
<li>A verificação em duas etapas, quando existe, protege também se uma senha vazar.</li>
</ul>""")],
            note="Esta ferramenta não protege contra um aparelho infectado nem contra um site que guarda mal as senhas: ela só entrega uma senha difícil de adivinhar.",
            faq=[("Minha senha é enviada ou guardada?", "Não. Ela é criada no seu navegador e não é transmitida a nenhum servidor. Também não é guardada: se você fechar ou recarregar a página, ela some."),
                 ("Que tamanho escolher?", "Quanto maior, maior a entropia: com os quatro tipos de caracteres, 16 caracteres dão cerca de 102 bits. Se um site impõe um tamanho máximo ou recusa certos símbolos, ajuste o tamanho e desmarque o tipo em questão."),
                 ("Para que serve a opção «evitar caracteres parecidos»?", "Ela tira I, l, 1, O, 0, o e alguns sinais semelhantes, fáceis de confundir quando se copia uma senha à mão. O conjunto de caracteres fica menor e a entropia cai um pouco: acrescente um ou dois caracteres."),
                 ("O acaso usado é adequado para senhas?", "É: o gerador criptográfico do navegador (crypto.getRandomValues) foi feito para esse uso, ao contrário do Math.random, que não foi projetado para segurança.")],
        ),
        roue=dict(
            chemin="/pt/roleta", nav="Roleta",
            titre="Roleta da sorte: sorteio de nomes de uma lista, online",
            desc="Escreva seus nomes ou opções, um por linha, e gire a roleta: um vencedor é sorteado de forma justa. Grátis, sem cadastro e sem enviar nada.",
            h1="Roleta da sorte",
            chapo="Escreva um nome ou uma opção por linha e gire a roleta. O vencedor é a parte que para sob o marcador, no alto.",
            carte="Sorteio em uma lista de 2 a 100 nomes ou opções.",
            sections=[dict(h2="Como a roleta escolhe", html="""<p>O vencedor é sorteado primeiro, com o gerador aleatório do navegador (<em class="ex">crypto.getRandomValues</em>), de forma justa: cada linha tem a mesma chance, qualquer que seja o tamanho do texto. A animação é calculada depois para que a roleta pare exatamente nesse vencedor, e o nome anunciado é o do sorteio.</p>"""),
                      dict(h2="Usando a roleta", html="""<ul>
<li>De 2 a 100 linhas, uma por opção. Linhas em branco são ignoradas.</li>
<li>Uma linha escrita duas vezes conta duas vezes: tem o dobro da chance.</li>
<li>«Tirar o vencedor da lista» permite sortear vários vencedores sem repetir: no giro seguinte, o vencedor anterior é retirado.</li>
<li>Se o seu aparelho pede para reduzir as animações, a roleta mostra o resultado sem girar.</li>
</ul>""")],
            note="A roleta serve para escolher um restaurante, montar times ou decidir entre amigos. Ela não substitui um sorteio acompanhado oficialmente e não serve para loterias ou promoções sujeitas a regras.",
            faq=[("A roleta é viciada?", "Não. O resultado é decidido por um sorteio justo antes de a roleta girar; ela só o mostra. Não há memória dos sorteios anteriores nem ajuste escondido."),
                 ("Quantas opções a roleta aceita?", "De 2 a 100, uma por linha. Linhas em branco são ignoradas e, acima de 100, só as 100 primeiras linhas contam."),
                 ("Como sortear vários vencedores sem que o mesmo saia duas vezes?", "Marque «Tirar o vencedor da lista». No giro seguinte, o vencedor anterior sai da lista e a roleta é redesenhada com as demais opções."),
                 ("Posso usar para um sorteio em rede social?", "Entre amigos, na sala de aula ou para decidir algo, sim. Uma promoção pública ou uma loteria segue regras legais que uma ferramenta online não substitui: informe-se sobre as que se aplicam.")],
        ),
    ),
)
