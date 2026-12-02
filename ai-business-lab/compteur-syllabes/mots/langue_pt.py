"""Português (Brasil) : textes des outils de mots, du compteur de mots et de caractères, de l'accueil et des mentions légales.

La forme est celle de textes.L["fr"] et de build_compte.L["fr"] ; mots/verif_langue.py pt le contrôle.
Les exemples d'anagrammes sont de vrais résultats de mots/listes/pt.txt (vérifiés avec mots/mots.js).
La liste compte 79 303 mots (mots/make_liste_pt.py) : les textes disent “ 79.000 ”.
"""

_MOTS = dict(
    lang="pt", locale="pt-BR", og="pt_BR", os="Todos", sur="Ferramenta gratuita · sem cadastro", aria_nav="Ferramentas",
    liste_nom="79.000 palavras", nom_liste="a lista de palavras",
    mot=["palavra", "palavras"], anagramme=["anagrama", "anagramas"],
    ui=dict(
        chargement="Carregando a lista de palavras…", consigne="Digite algumas letras para ver os resultados.",
        troisLettres="Digite pelo menos duas letras.", aucun="Nenhuma palavra encontrada. Tente com um curinga (?) ou com menos condições.",
        aucunExact="Nenhuma palavra usa exatamente estas {k} letras.", resume="{n} com as letras: {lettres}",
        exact="Anagramas: palavras de {k} letras, usando todas ({n})", deLettres="Palavras de {k} letras ({n})",
        voirTout="Ver as {n} palavras", erreur="Não foi possível carregar a lista de palavras. Verifique sua conexão.",
        reessayer="Tentar de novo", premiers="Palavras encontradas", resumeMotif="{n} combinam com a sua busca",
    ),
    champs=dict(
        lettres="Suas letras", lettres_ph="amor, a?c?e, palavra…",
        modele="Palavra conhecida (_ para uma letra desconhecida)", modele_ph="A_E__",
        mal="Letras na palavra, mas no lugar errado (na casa onde apareceram)", mal_ph="_R___",
        contient="Letras que a palavra contém", contient_ph="ET", exclut="Letras a descartar", exclut_ph="SLOM",
        debut="Começa com", fin="Termina com", exemple="Experimentar um exemplo", effacer="Limpar",
    ),
    exemples=dict(anagramme="amor", lettres="aeilmnrst", motif=dict(modele="C_R__", mal="__A__", contient="E", exclut="SLO")),
    pages=dict(
        anagramme=dict(
            chemin="/pt/anagrama", mode="anagramme",
            titre="Anagrama: descubra os anagramas de uma palavra",
            desc="Digite uma palavra ou algumas letras: os anagramas aparecem na hora, depois as palavras mais curtas. Curinga ?, 79.000 palavras. Grátis.",
            h1="Anagrama", chapo="Digite uma palavra ou algumas letras. Os anagramas aparecem na hora, seguidos das palavras mais curtas que dá para formar com as mesmas letras.",
            contenu="""<section>
<h2>Como funciona o buscador de anagramas</h2>
<p>Digite uma palavra ou uma sequência de letras. A ferramenta procura primeiro as palavras que usam <strong>todas</strong> as suas letras: são os anagramas. Depois mostra as palavras mais curtas que dá para formar com uma parte das letras, da mais longa à mais curta.</p>
<h3>O curinga</h3>
<p>Um ponto de interrogação vale por qualquer letra. Com <em class="ex">A?C?E</em>, você obtém as palavras de cinco letras que contêm A, C e E. Dá para usar até quatro curingas.</p>
<h3>Acentos e maiúsculas</h3>
<p>Eles são ignorados: “ação” e “ACAO” dão o mesmo resultado. As palavras aparecem com seus acentos. O “ç” é buscado como “c”.</p>
<h3>Alguns exemplos</h3>
<table>
<tr><th>Você digita</th><th>Anagramas</th></tr>
<tr><td><em class="ex">amor</em></td><td>ramo, mora, romã</td></tr>
<tr><td><em class="ex">sapo</em></td><td>sopa, posa, após</td></tr>
<tr><td><em class="ex">rosa</em></td><td>raso, soar, aros</td></tr>
<tr><td><em class="ex">carta</em></td><td>catar, tacar, traça</td></tr>
</table>
</section>
{liens_prog}""",
            faq=[("O que é um anagrama?", "Um anagrama é uma palavra formada ao trocar a ordem das letras de outra. “Ramo”, “mora” e “romã” são anagramas de “amor”."),
                 ("Que lista de palavras a ferramenta usa?", "Cerca de 79.000 palavras do português do Brasil, com suas formas (plurais, femininos, conjugações), ordenadas da mais comum à mais rara. Não é a lista oficial de nenhum jogo: uma palavra muito rara pode estar faltando."),
                 ("Como buscar com uma letra desconhecida?", "Digite um ponto de interrogação no lugar da letra, por exemplo A?C?E. Dá para usar até quatro."),
                 ("Os acentos importam?", "Não. A ferramenta ignora acentos, maiúsculas e espaços. Os resultados aparecem com seus acentos."),
                 ("Meu texto fica guardado?", "Não. O cálculo é feito no seu navegador. Suas letras não são enviadas a lugar nenhum.")]),
        lettres=dict(
            chemin="/pt/palavras-com-estas-letras", mode="lettres",
            titre="Palavras com estas letras: encontre todas as palavras possíveis",
            desc="Digite suas letras: todas as palavras que dá para formar aparecem, da mais longa à mais curta. Aceita curingas, 79.000 palavras. Grátis.",
            h1="Palavras com estas letras", chapo="Digite suas letras, as do seu jogo, por exemplo. Todas as palavras que dá para formar aparecem, da mais longa à mais curta.",
            contenu="""<section>
<h2>Encontrar as palavras de um conjunto de letras</h2>
<p>Digite as letras que você tem, em qualquer ordem. A ferramenta lista todas as palavras que se escrevem com algumas ou com todas essas letras, cada uma usada uma só vez.</p>
<p>As palavras mais longas ficam no alto. Em cada grupo, as palavras comuns vêm antes das raras.</p>
<h3>Com uma letra em branco</h3>
<p>Se uma das suas letras é desconhecida ou se você tem um curinga, digite um ponto de interrogação (<em class="ex">?</em>). Ele vale por qualquer letra, e dá para usar até quatro.</p>
<p class="note">Para o anagrama exato de uma palavra, use o <a href="/pt/anagrama">buscador de anagramas</a>.</p>
</section>
""",
            faq=[("Dá para usar uma letra mais de uma vez?", "Não. Cada letra só serve tantas vezes quanto você a digitou: se digitou só um “a”, as palavras terão apenas um."),
                 ("Como buscar com um curinga?", "Digite um ponto de interrogação. Ele vale por qualquer letra. Dá para usar até quatro."),
                 ("De onde vêm as palavras?", "De uma lista de cerca de 79.000 palavras do português do Brasil e de suas formas, ordenadas da mais comum à mais rara. Não é a lista oficial de nenhum jogo."),
                 ("Existem palavras de uma letra?", "Os resultados começam em duas letras."),
                 ("Meu texto fica guardado?", "Não. O cálculo é feito no seu navegador.")]),
        motif=dict(
            chemin="/pt/palavras-de-5-letras", mode="motif",
            titre="Palavras de 5 letras: ajuda para o Termo e o Wordle",
            desc="Para o Termo, o Wordle ou as palavras cruzadas: informe as letras certas, as fora do lugar e as descartadas, e veja as palavras possíveis. Grátis.",
            h1="Palavras de 5 letras", chapo="Para o Termo, o Wordle ou as palavras cruzadas: informe as letras que você conhece, as que estão no lugar errado e as que devem ser descartadas.",
            contenu="""<section>
<h2>Como preencher as casas</h2>
<table>
<tr><th>Casa</th><th>O que escrever</th></tr>
<tr><td class="n">Palavra conhecida</td><td>As letras no lugar certo, com um sublinhado para cada letra desconhecida: <em class="ex">A_E__</em>. O número de caracteres dá o tamanho da palavra: cinco para uma palavra de 5 letras.</td></tr>
<tr><td class="n">No lugar errado</td><td>Uma letra na casa onde ela apareceu em amarelo: <em class="ex">_R___</em> quer dizer “há um R, mas não na segunda posição”.</td></tr>
<tr><td class="n">Contém</td><td>As letras que estão na palavra, sem saber onde.</td></tr>
<tr><td class="n">Descartar</td><td>As letras que não estão na palavra.</td></tr>
</table>
<p>As palavras são ordenadas da mais comum à mais rara: as primeiras são as mais prováveis.</p>
<p class="note">Esta lista é ampla. Ela pode sugerir palavras que o Termo ou o Wordle não aceitam, e deixar de fora palavras que esses jogos aceitam.</p>
</section>
""",
            faq=[("Como achar uma palavra de 5 letras no Termo?", "Escreva a primeira letra conhecida e traços baixos para as outras, por exemplo P____. Depois acrescente as letras no lugar certo, no lugar errado e as descartadas, a cada tentativa."),
                 ("Dá para buscar uma palavra de outro tamanho?", "Dá. O tamanho é o do modelo: sete caracteres para uma palavra de sete letras. Sem modelo, use “Começa com” e “Termina com”."),
                 ("O que quer dizer “letra no lugar errado”?", "É uma letra que está na palavra, mas não onde você a colocou. Escreva-a nessa posição na casa “No lugar errado”."),
                 ("A ferramenta conhece todas as palavras do Termo ou do Wordle?", "Não. Ela usa uma lista de cerca de 79.000 palavras do português do Brasil e de suas formas. Algumas palavras podem faltar, e outras podem ser recusadas pelo jogo."),
                 ("Meu texto fica guardado?", "Não. O cálculo é feito no seu navegador.")]),
    ),
    prog=dict(
        prefixe="/pt/anagramas-de/", tool="/pt/anagrama",
        titre="Anagramas de {MOT}: {n} anagramas e palavras com estas letras",
        desc="Anagramas da palavra {mot}: {liste}. E as palavras mais curtas que dá para formar com as letras {LETTRES}.",
        h1="Anagramas de {MOT}",
        intro="A palavra “{mot}” tem {k} letras. Na nossa lista, ela tem {n_autres} com as mesmas letras: {liste}.",
        intro_un="A palavra “{mot}” tem {k} letras. Na nossa lista, ela tem um anagrama: {liste}.",
        tous="Todas as palavras formadas com as mesmas letras", courts="Palavras mais curtas com as letras de {MOT}",
        courts_intro="Com uma parte das letras de “{mot}” ({LETTRES}), dá para escrever também:",
        de_lettres="Palavras de {k} letras ({n})", essayer="Experimentar com outras letras", autres="Outros anagramas",
        autres_intro="Palavras do mesmo tamanho que têm anagramas:", fil="Anagrama", tool_nom="Buscador de anagramas",
        marqueur="{n} palavras de {k} letras",
    ),
    pied="Ferramentas gratuitas para brincar com as palavras: anagramas, letras e palavras com lacunas. O cálculo é feito no seu aparelho. Site criado pela <a href=\"https://dig16.fr/\">DIG16</a>.",
    attrib='Lista de palavras: FrequencyWords, Hunspell pt_BR (VERO) e Wikcionário, licença CC BY-SA 4.0. <a href="/mots/licence.txt">Detalhes</a>.',
    liens='<a href="/pt">Início</a> · {compteurs}{mots}<a href="/pt/aviso-legal">Aviso legal e privacidade</a>',
)

_COMPTEUR = dict(
    locale="pt-BR", og="pt_BR", os="Todos", sur="Ferramenta gratuita · sem cadastro", aria_nav="Ferramentas",
    mots="/pt/contador-de-palavras", car="/pt/contador-de-caracteres",
    zone="Seu texto", attente="Escreva ou cole seu texto aqui…",
    mot=["palavra", "palavras"], carac=["caractere", "caracteres"], phrase=["frase", "frases"], sans="sem espaços",
    tuiles=[("mots", "Palavras"), ("car", "Caracteres"), ("sans", "Sem espaços"), ("lettres", "Letras"), ("phrases", "Frases"),
            ("lignes", "Linhas"), ("parag", "Parágrafos"), ("lecture", "Leitura"), ("parole", "Em voz alta")],
    reperes="Referências de tamanho", sms="SMS (uma única mensagem)", sms_special="SMS com caracteres especiais",
    limites=[("280", "Publicação no X"), ("60", "Título de uma página no Google"), ("155", "Descrição de uma página no Google"), ("150", "Bio do Instagram")],
    exemple_btn="Experimentar um exemplo", copier="Copiar o texto", effacer="Limpar",
    copie="Texto copiado.", selection="Texto selecionado: copie-o.", rien="Não há nada para copiar.",
    exemple="Uma noite destas, vindo da cidade para o Engenho Novo, encontrei num trem da Central um rapaz aqui do bairro, que eu conheço de vista e de chapéu.",
    faq_titre="Perguntas frequentes", autres="Outras ferramentas",
    pied="Ferramentas gratuitas para contar palavras e caracteres em português. O cálculo é feito no seu aparelho. Site criado pela <a href=\"https://dig16.fr/\">DIG16</a>.",
    liens='<a href="/pt">Início</a> · {compteurs}<a href="/pt/aviso-legal">Aviso legal e privacidade</a>',
    cartes=[("/pt/anagrama", "Anagrama", "Todos os anagramas de uma palavra e as palavras com as suas letras."),
            ("/pt/palavras-com-estas-letras", "Palavras com estas letras", "Todas as palavras que dá para formar com as suas letras."),
            ("/pt/palavras-de-5-letras", "Palavras de 5 letras", "Ajuda para o Termo, o Wordle e as palavras cruzadas.")],
    carte_mots=("Contador de palavras", "Palavras, frases, parágrafos e tempo de leitura."),
    carte_car=("Contador de caracteres", "Caracteres com e sem espaços, letras e referências de tamanho."),
    pages=dict(
        mots=dict(
            titre="Contador de palavras online e grátis: palavras, caracteres e tempo de leitura",
            desc="Conte as palavras de um texto ao vivo: palavras, caracteres, frases, parágrafos e tempo de leitura. Grátis, sem cadastro, e nada é enviado.",
            h1="Contador de palavras", chapo="Escreva ou cole seu texto. O número de palavras aparece na hora, com os caracteres, as frases e o tempo de leitura.",
            contenu="""<section>
<h2>Como as palavras são contadas</h2>
<p>Uma palavra é uma sequência de caracteres sem espaço que contém pelo menos uma letra ou um número. É a regra dos processadores de texto.</p>
<table>
<tr><th>Exemplo</th><th>Conta</th><th>Por quê</th></tr>
<tr><td><em class="ex">guarda-chuva</em></td><td class="n">1 palavra</td><td>O hífen não separa.</td></tr>
<tr><td><em class="ex">gota d'água</em></td><td class="n">2 palavras</td><td>O apóstrofo não separa: “d'água” é uma só.</td></tr>
<tr><td><em class="ex">Sim - não</em></td><td class="n">2 palavras</td><td>Um sinal de pontuação sozinho não é uma palavra.</td></tr>
<tr><td><em class="ex">12 h 30</em></td><td class="n">3 palavras</td><td>Cada grupo separado por espaço conta.</td></tr>
</table>
<h2>Tempo de leitura e tempo de fala</h2>
<p>O tempo de leitura é calculado a 230 palavras por minuto, o ritmo de uma leitura silenciosa comum. O tempo em voz alta é calculado a 150 palavras por minuto, o ritmo de um discurso calmo.</p>
<p class="note">Um discurso de 5 minutos tem, portanto, cerca de 750 palavras. São referências: cada pessoa lê no seu ritmo.</p>
</section>
""",
            faq=[("Quantas palavras cabem numa página?", "Uma página A4 em Times 12 com espaçamento simples tem cerca de 500 palavras. Com espaçamento duplo, cerca de 250."),
                 ("“Gota d'água” conta como duas palavras ou três?", "Como duas. O contador segue a regra dos processadores de texto: o que separa as palavras é o espaço, não o apóstrofo nem o hífen."),
                 ("Os números contam como palavras?", "Contam. “2026” vale uma palavra, e “12 h 30” vale três."),
                 ("Como é calculado o tempo de leitura?", "Com base em 230 palavras por minuto para uma leitura silenciosa, e em 150 palavras por minuto para uma leitura em voz alta."),
                 ("Meu texto fica guardado?", "Não. O cálculo é feito no seu navegador. Seu texto não é enviado a lugar nenhum.")]),
        car=dict(
            titre="Contador de caracteres online: letras e caracteres, com ou sem espaços",
            desc="Conte os caracteres de um texto ao vivo, com e sem espaços, as letras e as palavras. Referências para SMS, publicação ou descrição. Grátis.",
            h1="Contador de caracteres", chapo="Escreva ou cole seu texto. O número de caracteres aparece na hora, com e sem espaços, e também o número de letras.",
            contenu="""<section>
<h2>Caracteres e letras: qual é a diferença</h2>
<table>
<tr><th>Contagem</th><th>O que é contado</th></tr>
<tr><td class="n">Caracteres</td><td>Tudo o que está escrito: letras, números, pontuação e espaços. Também se diz “caracteres com espaços”.</td></tr>
<tr><td class="n">Sem espaços</td><td>O mesmo, sem os espaços.</td></tr>
<tr><td class="n">Letras</td><td>Só as letras, com ou sem acento. Nem números, nem pontuação.</td></tr>
</table>
<p>Uma letra acentuada conta como um caractere, e um emoji também. As quebras de linha não são contadas.</p>
<h2>As referências de tamanho</h2>
<p>Abaixo do contador, medidores comparam seu texto com tamanhos comuns: um SMS, uma publicação no X, o título e a descrição de uma página como o Google os mostra, uma bio do Instagram.</p>
<p class="note">Um SMS tem 160 caracteres. Se ele contiver um caractere fora do alfabeto básico dos SMS, por exemplo “ã”, “ç” ou “ê”, ou um emoji, o limite cai para 70. O contador avisa. As letras “é” e “à” fazem parte do alfabeto básico.</p>
</section>
""",
            faq=[("Os espaços contam como caracteres?", "Contam na contagem de “caracteres” e não contam em “sem espaços”. Os dois números são mostrados."),
                 ("Qual é a diferença entre caractere e letra?", "Uma letra é um caractere, mas nem todo caractere é uma letra: espaços, números e sinais de pontuação também são caracteres. Na edição e na imprensa, mede-se um texto em “caracteres com espaços”."),
                 ("Quantos caracteres cabem num SMS?", "160 caracteres. Se a mensagem tiver um caractere fora do alfabeto básico, como “ã”, “ç”, “ê” ou um emoji, o limite passa a 70 caracteres."),
                 ("Como contar só as letras?", "Veja a casa “Letras”: ela não conta números, pontuação nem espaços."),
                 ("Meu texto fica guardado?", "Não. O cálculo é feito no seu navegador. Seu texto não é enviado a lugar nenhum.")])))

_LICENCE = """PORTUGUÊS DO BRASIL (/mots/pt.js)
  Fontes: FrequencyWords, de Hermit Dave (legendas do OpenSubtitles 2018, pasta content/2018/pt_br e content/2018/en/en_50k.txt),
  CC BY-SA 4.0, https://github.com/hermitdave/FrequencyWords, versão (commit) 525f9b560de45753a5ea01069454e72e9aa541c6 ;
  filtro ortográfico : dicionário Hunspell pt_BR do projeto VERO (Raimundo Santos Moura, versão 3.2, ortografia do Acordo de 1990), cópia de
  LibreOffice/dictionaries, versão (commit) 79195b017e6d70151337856c59e7d13d311d6630, licenciado sob a LGPL v3 e a Mozilla Public License ;
  ele serve apenas para decidir quais formas são mantidas ; segunda opinião : Wikcionário em inglês (seção “Portuguese”), extrato publicado por
  kaikki.org com wiktextract (arquivo de 30 de outubro de 2026), CC BY-SA 4.0 (e GFDL), usado apenas para descartar palavras duvidosas.
  Modificações: limpeza (nomes próprios, palavras estrangeiras e inglesas, abreviações, siglas, grafias anteriores a 1990 ou de Portugal,
  formas sem acento que repetem uma palavra acentuada, palavras grosseiras ou injuriosas), palavras de 2 a 15 letras, uma só forma de cada
  grafia, ordem da mais comum à mais rara segundo a frequência de FrequencyWords. O arquivo derivado é distribuído sob a licença CC BY-SA 4.0.
  Não é a lista oficial de nenhum jogo. Script de fabricação : mots/make_liste_pt.py.
"""

_ACCUEIL = dict(
    chemin="/pt",
    titre="Syllabeo: ferramentas de palavras em português",
    desc="Ferramentas gratuitas para brincar com as palavras: anagrama, palavras com estas letras, palavras de 5 letras, contador de palavras e de caracteres.",
    h1="Ferramentas de palavras",
    chapo="Anagramas, palavras com as suas letras, ajuda para o Termo e contadores de palavras e de caracteres, em português do Brasil.",
    contenu="""<section>
<p>O Syllabeo reúne ferramentas simples para quem gosta de palavras: achar o anagrama de um nome, descobrir o que dá para escrever com um conjunto de letras, resolver um Termo ou contar as palavras e os caracteres de um texto.</p>
<p>Tudo é gratuito, sem cadastro e sem anúncios. O cálculo é feito no seu navegador: nada do que você digita é enviado.</p>
</section>
<section>
<h2>As ferramentas</h2>
<div class="cartes">
<a href="/pt/anagrama"><strong>Anagrama</strong><span>Todos os anagramas de uma palavra e as palavras com as suas letras.</span></a>
<a href="/pt/palavras-com-estas-letras"><strong>Palavras com estas letras</strong><span>Todas as palavras que dá para formar com as suas letras, da mais longa à mais curta.</span></a>
<a href="/pt/palavras-de-5-letras"><strong>Palavras de 5 letras</strong><span>Ajuda para o Termo, o Wordle e as palavras cruzadas.</span></a>
<a href="/pt/contador-de-palavras"><strong>Contador de palavras</strong><span>Palavras, frases, parágrafos e tempo de leitura.</span></a>
<a href="/pt/contador-de-caracteres"><strong>Contador de caracteres</strong><span>Caracteres com e sem espaços, letras e referências de tamanho.</span></a>
</div>
</section>
""",
)

_LEGAL = dict(
    chemin="/pt/aviso-legal",
    titre="Aviso legal e privacidade – Syllabeo: ferramentas de palavras",
    desc="Aviso legal, hospedagem, proteção de dados e fontes das listas de palavras do Syllabeo.",
    h1="Aviso legal e privacidade",
    chapo="Última atualização: 1º de dezembro de 2026.",
    contenu="""<section>
<h2>1. Editor</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, empresário individual (França)<br>13 rue Boitant, 16700 Ruffec, França<br>SIREN: 131 256 091, RCS Angoulême<br>Telefone: +33 6 87 91 02 14<br>E-mail: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Responsável pelo conteúdo: Maximilien BOIREAU</p>
<h2>2. Hospedagem</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, EUA<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Seus dados</h2>
<p>O texto que você digita nas ferramentas é processado apenas no seu navegador. Ele não é enviado, não é guardado e ninguém o lê.</p>
<p>O site não tem contas de usuário, formulários, publicidade. Uma medição de audiência sem cookies (Cloudflare Web Analytics) conta as visitas e os tempos de carregamento das páginas; segundo a Cloudflare, ela não acompanha as pessoas entre sites nem as identifica por impressão digital. O site não grava nenhum cookie.</p>
<p><strong>Registros técnicos do servidor.</strong> Ao abrir as páginas, a Cloudflare, que hospeda o site, trata dados técnicos de conexão (endereço IP, data e hora, página solicitada, informações do navegador) para entregar o site e protegê-lo contra abusos. A finalidade é apenas o funcionamento e a segurança do serviço. O controlador é a DIG16 (dados acima, com o contato para os titulares); a Cloudflare atua como operadora. A DIG16 não usa esses dados para identificar visitantes nem para publicidade. A Cloudflare define por quanto tempo guarda seus registros técnicos, conforme a sua <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">política de privacidade</a>.</p>
<p><strong>Uso compartilhado e transferência.</strong> Esses dados são compartilhados apenas com a Cloudflare, Inc., empresa sediada nos Estados Unidos, para prestar o serviço de hospedagem. Os detalhes da transferência internacional estão descritos pela própria Cloudflare em sua política de privacidade.</p>
<p><strong>Seus direitos (LGPD, art. 18).</strong> Você pode pedir, a qualquer momento: a confirmação de que há tratamento; o acesso aos dados; a correção de dados incompletos, inexatos ou desatualizados; a anonimização, o bloqueio ou a eliminação de dados desnecessários, excessivos ou tratados em desconformidade com a lei; a portabilidade; e a informação sobre com quem os dados são compartilhados. Escreva para <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. A DIG16 não guarda por conta própria os dados de conexão dos visitantes; informações sobre esses registros só podem ser dadas pela Cloudflare. Você também pode peticionar contra o controlador perante a Autoridade Nacional de Proteção de Dados (ANPD).</p>
<h2>4. Limites das ferramentas</h2>
<p>As listas de palavras não são listas oficiais de nenhum jogo. A lista usada nas ferramentas de palavras tem cerca de 79.000 palavras do português do Brasil e de suas formas: uma palavra muito rara pode faltar, e o Termo, o Wordle ou outro jogo podem aceitar ou recusar palavras diferentes. As contagens de palavras, caracteres e tempo de leitura são feitas automaticamente e servem de referência.</p>
<h2>5. Fonte dos dados</h2>
<p>A lista de palavras em português foi montada a partir de três fontes: as frequências do <a href="https://github.com/hermitdave/FrequencyWords" rel="nofollow">FrequencyWords</a>, de Hermit Dave (legendas do OpenSubtitles 2018, licença CC BY-SA 4.0); o dicionário ortográfico Hunspell pt_BR do projeto VERO, de Raimundo Santos Moura (licenças LGPL v3 e Mozilla Public License), que serve apenas para decidir quais formas são mantidas; e o <a href="https://en.wiktionary.org/" rel="nofollow">Wikcionário</a>, por meio do extrato de <a href="https://kaikki.org/" rel="nofollow">kaikki.org</a> (licença CC BY-SA 4.0), usado como segunda opinião. O arquivo da lista, que foi modificado, é distribuído sob a licença CC BY-SA 4.0: <a href="/mots/licence.txt">leia as fontes, as versões e as modificações</a>.</p>
<h2>6. Propriedade intelectual</h2>
<p>O código do site e seus textos pertencem à DIG16. As listas de palavras seguem as licenças citadas acima. Qualquer reprodução dos textos sem autorização é proibida.</p>
</section>""",
)

LANGUE = dict(
    code="pt", nom="Português (Brasil)", etiquette="Idioma", faq_titre="Perguntas frequentes", autres_titre="Outras ferramentas",
    home_nom="Syllabeo: ferramentas de palavras",
    borne="As palavras estão ordenadas das mais comuns às mais raras.",
    liens_titre="Anagramas de palavras comuns",
    liens_intro="Uma página por palavra: todos os seus anagramas e as palavras mais curtas com as mesmas letras.",
    aide_joker="Um ponto de interrogação (?) vale por uma letra desconhecida: A?C?E. No máximo quatro curingas. Acentos e maiúsculas são ignorados.",
    mots=_MOTS,
    compteur=_COMPTEUR,
    nav=[("/pt/anagrama", "Anagrama"), ("/pt/palavras-de-5-letras", "5 letras"), ("/pt/contador-de-palavras", "Palavras"),
         ("/pt/contador-de-caracteres", "Caracteres")],
    pied_compteurs=('<a href="/pt/contador-de-palavras">Contador de palavras</a> · <a href="/pt/contador-de-caracteres">Contador de caracteres</a> · '
                    '<a href="/pt/anagrama">Anagrama</a> · <a href="/pt/palavras-com-estas-letras">Palavras com estas letras</a> · '
                    '<a href="/pt/palavras-de-5-letras">Palavras de 5 letras</a> · '),
    carte_compteur=("/pt/contador-de-palavras", "Contador de palavras", "Palavras, caracteres, frases e tempo de leitura."),
    carte_anagramme=("/pt/anagrama", "Anagrama", "Todos os anagramas de uma palavra e as palavras com as suas letras."),
    accueil=_ACCUEIL,
    legal=_LEGAL,
    licence=_LICENCE,
)
