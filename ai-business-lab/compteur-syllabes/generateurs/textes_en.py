"""Texts of the five tools (percentage, random number, dice, password, wheel): English."""

TX = dict(
    pc="%",
    outils_titre="Handy tools",
    outils_intro="Five small free tools, no sign-up. The calculation and the draw happen on your device.",
    pied="Free tools to calculate, draw and generate. Everything happens on your device and nothing is sent. Site made by <a href=\"https://dig16.fr/\">DIG16</a>.",
    ui=dict(
        commun=dict(copier="Copy", copie="Copied.", echec="Could not copy: select the text and copy it.", resultat="Result"),
        pct=dict(
            op="Calculation",
            ops=dict(partDe="X% of Y", quel="X is what percent of Y?", evolution="Change from A to B",
                     appliquer="Increase or decrease Y by X%", retrouver="Find the original value", inverse="Undo an increase or a decrease"),
            sens_label="Direction of the change", sens=dict(plus="Increase", moins="Decrease"),
            champs=dict(partDe=["Percentage (X)", "Value (Y)"], quel=["Value (X)", "Total (Y)"], evolution=["Starting value (A)", "Final value (B)"],
                        appliquer=["Percentage (X)", "Starting value (Y)"], retrouver=["Percentage of the change (X)", "Value after the change (B)"],
                        inverse=["Percentage of the change (X)", ""]),
            phrases=dict(
                partDe="{a}{p} of {b} = {r}",
                quel="{a} is {r}{p} of {b}.",
                evolution=dict(haut="From {a} to {b}: an increase of {r}{p}.", bas="From {a} to {b}: a decrease of {r}{p}.", egal="{a} and {b} are equal: there is no change."),
                appliquer=dict(plus="{b} increased by {a}{p} = {r}", moins="{b} decreased by {a}{p} = {r}"),
                retrouver=dict(plus="After an increase of {a}{p} you reach {b}: the starting value was {r}.",
                               moins="After a decrease of {a}{p} you reach {b}: the starting value was {r}."),
                inverse=dict(plus="To undo an increase of {a}{p}, you need a decrease of {r}{p}.", moins="To undo a decrease of {a}{p}, you need an increase of {r}{p}."),
            ),
            vide="Enter the numbers to see the result.",
            err_nombre="Enter valid numbers, for example 12.5 or 1,234.",
            err_zero_a="Cannot calculate: a change cannot be measured from 0.",
            err_zero_b="Cannot calculate: the total cannot be 0.",
            err_impossible="Cannot calculate: a 100% decrease (or any change that brings the value to 0) cannot be reversed.",
        ),
        nombre=dict(
            min="Minimum", max="Maximum", quantite="How many numbers", decimales="Decimal places", unique="No duplicates", tri="Sort from smallest to largest",
            tirer="Draw", copier="Copy the numbers", attente="Set the limits, then press “Draw”.", somme="Sum: {s}",
            err=dict(nombres="Enter a valid minimum and maximum, for example 1 and 100.", quantite="Choose between 1 and 1,000 numbers.",
                     decimales="Choose from 0 to 6 decimal places.", intervalle="No number fits in this range with this many decimal places.",
                     trop_grand="Range too large: it can hold at most 4,294,967,296 possible values.",
                     pas_assez="Without duplicates you can only draw {n} number(s) between these limits: lower the quantity or widen the range."),
        ),
        des=dict(
            nombre="Number of dice", faces="Sides per die", autre="Other…", faces_n="{f} sides", faces_perso="Number of sides (2 to 1,000)", lancer="Roll",
            total="Total: {t}", plage="{n}d{f}: possible total from {min} to {max}.", attente="Choose your dice, then press “Roll”.",
            err=dict(nombre="Choose between 1 and 100 dice.", faces="Choose between 2 and 1,000 sides."),
        ),
        mdp=dict(
            longueur="Length", familles="Characters to use", min="Lowercase (a-z)", maj="Uppercase (A-Z)", chi="Digits (0-9)", sym="Symbols (! @ # …)",
            amb="Avoid look-alike characters (I, l, 1, O, 0, o)", generer="Generate another password", copier="Copy the password", champ="Generated password",
            entropie="Entropy: {b} bits", jeu="{k} possible characters", niveaux=["Indicative strength: weak", "Indicative strength: fair", "Indicative strength: good", "Indicative strength: very good"],
            statut="Password of {n} characters generated.",
            err=dict(familles="Tick at least one type of character.", longueur="Choose a length from {min} to 128 characters.", tirage="The draw failed, please try again."),
        ),
        roue=dict(
            liste="Your choices, one per line", exemple=["Pizza", "Sushi", "Burger", "Salad", "Tacos", "Pancakes"], tourner="Spin the wheel",
            retirer="Remove the winner from the list before the next spin", gagnant="Winner: {nom}", tourne="The wheel is spinning…",
            nombre="{n} choices", trop="Only the first 100 lines are used.", roue_label="Wheel with {n} segments: {liste}",
            err=dict(min="Write at least two choices, one per line."),
        ),
    ),
    pages=dict(
        pct=dict(
            chemin="/en/percentage-calculator", nav="Percentage",
            titre="Percentage Calculator Online: Percent Of, Change, Increase, Decrease",
            desc="Work out a percentage in seconds: X% of Y, the change between two values, an increase, a decrease, or the original value. Free, no sign-up, nothing is sent.",
            h1="Percentage Calculator",
            chapo="Pick the calculation and enter the numbers. The result appears straight away, with a sentence that explains it.",
            carte="Percent of a number, change, increase and decrease.",
            sections=[dict(h2="The six calculations and their formulas", html="""<table>
<tr><th>Calculation</th><th>Formula</th><th>Example</th></tr>
<tr><td>X% of Y</td><td>Y × X ÷ 100</td><td><em class="ex">20% of 150 = 30</em></td></tr>
<tr><td>X is what percent of Y</td><td>X ÷ Y × 100</td><td><em class="ex">30 is 20% of 150</em></td></tr>
<tr><td>Change from A to B</td><td>(B − A) ÷ A × 100</td><td><em class="ex">80 to 100: +25%</em></td></tr>
<tr><td>Increase or decrease Y by X%</td><td>Y × (1 ± X ÷ 100)</td><td><em class="ex">100 + 20% = 120</em></td></tr>
<tr><td>Find the original value</td><td>B ÷ (1 ± X ÷ 100)</td><td><em class="ex">120 after +20%: 100</em></td></tr>
<tr><td>Undo an increase or a decrease</td><td>(1 ÷ (1 ± X ÷ 100) − 1) × 100</td><td><em class="ex">+25% → −20%</em></td></tr>
</table>
<p>Numbers can be typed with a point or a comma (12.5 or 12,5), with or without separators for thousands (1,234.5). Results are rounded to at most four decimal places.</p>"""),
                      dict(h2="Why +25% then −25% does not take you back", html="""<p>A percentage always applies to the value you have at that moment. 100 increased by 25% gives 125. To get back to 100 you have to remove 25 from 125, which is 20%, not 25%. The sixth calculation does this for you.</p>
<p>The same reasoning finds an original price after a markup or a tax: a price of 120 after a 20% increase was 100 before, not 96.</p>""")],
            note="The calculation runs in your browser: the numbers you type are not sent anywhere. Rates (tax, discount, interest) are for you to enter: always check the one that applies to your case.",
            faq=[("How do I calculate 20% of 150?", "Multiply 150 by 20, then divide by 100: 150 × 20 ÷ 100 = 30. In the calculator, choose “X% of Y” and enter 20 and 150."),
                 ("How do I find the percentage increase or decrease between two prices?", "Choose “Change from A to B”. The formula is (B − A) ÷ A × 100. From 80 to 100 the increase is 25%. From 100 to 80 the decrease is 20%."),
                 ("How do I find the price before tax from a price that includes tax?", "Choose “Find the original value”, the direction “Increase”, the tax rate and the price with tax. With a 20% tax, a price of 120 comes from 100 before tax. The rate to use depends on your case."),
                 ("What happens if the starting value is 0?", "A change from 0 has no percentage, because you cannot divide by 0. The calculator says so instead of showing a wrong result. The same goes for “what percent of 0”.")],
        ),
        nombre=dict(
            chemin="/en/random-number-generator", nav="Random number",
            titre="Random Number Generator Online: Pick Numbers Between Two Limits",
            desc="Draw one or several random numbers between two limits, with or without duplicates, with decimals, sorted if you like. Free, and the draw is unbiased.",
            h1="Random Number Generator",
            chapo="Enter a minimum, a maximum and how many numbers you want. It can draw without duplicates, with decimals, and sort the result.",
            carte="One or more numbers between two limits, without duplicates if you like.",
            sections=[dict(h2="A fair draw", html="""<p>The randomness comes from <em class="ex">crypto.getRandomValues</em>, the browser's random generator, not from <em class="ex">Math.random</em>. So that every number has exactly the same chance, the draw discards values that would skew the distribution (rejection sampling). Small numbers get no slight advantage, as they would with a plain remainder of a division.</p>
<p>No draw is stored or sent: each click on “Draw” is independent of the previous ones.</p>"""),
                      dict(h2="The options", html="""<ul>
<li><strong>No duplicates</strong>: each number comes up at most once, like balls drawn from a bag. You cannot then ask for more numbers than the range contains.</li>
<li><strong>Decimal places</strong>: from 0 to 6. Between 0 and 1 with two decimal places there are 101 possible values (0.00 to 1.00), all equally likely.</li>
<li><strong>Sort</strong>: puts the numbers in ascending order.</li>
</ul>
<p>Limits: 1 to 1,000 numbers per draw, and a range of at most 4,294,967,296 values.</p>""")],
            note="This is not an official draw. For a prize draw or a lottery covered by regulations, follow the rules that apply: this tool is no substitute.",
            faq=[("Are these numbers really random?", "They come from the browser's cryptographic generator (crypto.getRandomValues), which is designed not to be predictable. No history is kept and nothing is sent."),
                 ("How do I draw six different numbers between 1 and 49?", "Set the minimum to 1, the maximum to 49, the quantity to 6, then tick “No duplicates” and “Sort”. It is a draw for fun: it does not change your chances in a game of chance."),
                 ("Can I draw decimal numbers?", "Yes, up to 6 decimal places. Every possible value is equally likely: between 0 and 1 with two decimal places, for instance, there are 101 of them."),
                 ("Why does the tool refuse to draw without duplicates?", "Without duplicates you cannot ask for more numbers than the range holds: 10 different numbers between 1 and 6 is impossible. Widen the range or lower the quantity.")],
        ),
        des=dict(
            chemin="/en/dice-roller", nav="Dice roller",
            titre="Dice Roller Online: Roll 1 to 100 Dice With 2 to 1,000 Sides",
            desc="Roll one or more dice online: d4, d6, d8, d10, d12, d20, d100 or any number of sides. The total is shown, every face is equally likely, and it is free.",
            h1="Dice Roller",
            chapo="Choose how many dice and how many sides, then roll. Every side has exactly the same chance of coming up.",
            carte="Up to 100 dice with 2 to 1,000 sides, with the total.",
            sections=[dict(h2="Dice notation", html="""<p>We write <em class="ex">2d6</em> for two six-sided dice and <em class="ex">d20</em> for one twenty-sided die. The notation comes from role-playing games and appears in many board games.</p>
<p>With two six-sided dice the total runs from 2 to 12. A 7 is the most common: 6 combinations out of 36, or one chance in 6. A 2 and a 12 each come up in only one combination out of 36.</p>"""),
                      dict(h2="Fair dice", html="""<p>Each die is drawn with the browser's random generator (<em class="ex">crypto.getRandomValues</em>), using a method that avoids any bias: every side has the same probability. Rolls are independent: getting a 6 neither raises nor lowers the chance of another 6 on the next roll.</p>""")],
            note="The dice are meant for board games, role-playing games and small everyday choices. They are not a certified gambling device.",
            faq=[("Are the dice loaded?", "No. Each side is drawn with the browser's cryptographic generator, without bias: all sides have the same probability. Nothing is stored or sent."),
                 ("How do I roll 2d6?", "Set 2 dice and choose 6 sides. The total is shown along with each die."),
                 ("Can I roll a 20-sided or a 100-sided die?", "Yes: d4, d6, d8, d10, d12, d20 and d100 are offered, and “Other” lets you pick from 2 to 1,000 sides. You can roll up to 100 dice at once."),
                 ("Why do I sometimes get the same number several times in a row?", "Because chance has no memory: every roll is independent. With a six-sided die, two identical rolls in a row happen one time in six.")],
        ),
        mdp=dict(
            chemin="/en/password-generator", nav="Password",
            titre="Random Password Generator: Up to 128 Characters, Made in Your Browser",
            desc="Create a random password of 4 to 128 characters, with its entropy calculated. It is generated in your browser: never sent, never stored. Free.",
            h1="Password Generator",
            chapo="Set the length and the types of characters. The password is created in your browser: it is neither sent nor stored.",
            carte="A random password, created in your browser.",
            sections=[dict(h2="How it is made", html="""<p>Each character is drawn at random with <em class="ex">crypto.getRandomValues</em>, the browser's security-grade generator, using a method that gives every character the same chance. If you tick several types, the generator starts again until each one is present, so all valid passwords are equally likely.</p>
<p>The password is not sent, not stored and not put in a cookie. It disappears when you leave or reload the page: copy it first.</p>"""),
                      dict(h2="What does entropy mean?", html="""<p>Entropy measures unpredictability in bits. A draw among 2<sup>n</sup> equally likely possibilities is worth n bits: each extra bit doubles the number of possibilities. For a password of L characters drawn from N, that is roughly L × log<sub>2</sub>(N) bits. The value shown takes into account the rule that every ticked type must appear.</p>
<p>It only makes sense for a password drawn at random, like these, not for one you make up yourself. The label from “weak” to “very good” is an indicative guide chosen by this site (under 40 bits, 40 to 60, 60 to 80, 80 and above), not a guarantee.</p>"""),
                      dict(h2="A few good habits", html="""<ul>
<li>A different password for every account, remembered by a password manager.</li>
<li>Length matters more than symbols: every added character increases the entropy.</li>
<li>Two-factor authentication, where it exists, also protects you if a password leaks.</li>
</ul>""")],
            note="This tool cannot protect you from an infected device or from a website that stores passwords badly: it only gives you a password that is hard to guess.",
            faq=[("Is my password sent or stored?", "No. It is created in your browser and sent to no server. It is not stored either: close or reload the page and it is gone."),
                 ("What length should I choose?", "The longer, the higher the entropy: with all four types of characters, 16 characters give about 102 bits. If a site sets a maximum length or rejects certain symbols, adjust the length and untick the type concerned."),
                 ("What does “avoid look-alike characters” do?", "It removes I, l, 1, O, 0, o and a few similar signs, which are easy to confuse when you copy a password by hand. The character set is smaller, so the entropy is a little lower: add a character or two."),
                 ("Is the randomness good enough for passwords?", "Yes: the browser's cryptographic generator (crypto.getRandomValues) is made for this, unlike Math.random, which is not designed for security.")],
        ),
        roue=dict(
            chemin="/en/spinning-wheel", nav="Spinning wheel",
            titre="Spinning Wheel: Random Name Picker and Prize Wheel Online",
            desc="Write your names or choices, one per line, and spin the wheel: a winner is drawn at random, fairly. Free, no sign-up, nothing is sent.",
            h1="Spinning Wheel",
            chapo="Write one name or choice per line, then spin the wheel. The winner is the segment that stops under the marker at the top.",
            carte="Random draw from a list of 2 to 100 names or choices.",
            sections=[dict(h2="How the wheel chooses", html="""<p>The winner is drawn first, with the browser's random generator (<em class="ex">crypto.getRandomValues</em>), fairly: every line has the same chance, whatever the length of its text. The animation is then worked out so that the wheel stops exactly on that winner, and the name announced is the one from the draw.</p>"""),
                      dict(h2="Using the wheel", html="""<ul>
<li>From 2 to 100 lines, one per choice. Empty lines are ignored.</li>
<li>A line written twice counts twice: it has twice the chance.</li>
<li>“Remove the winner from the list” lets you draw several winners with no repeats: on the next spin, the previous winner is taken out.</li>
<li>If your device asks to reduce animations, the wheel gives the result without spinning.</li>
</ul>""")],
            note="The wheel is for picking a restaurant, naming a team or settling things between friends. It is no substitute for a supervised draw and is not suitable for lotteries or prize draws covered by regulations.",
            faq=[("Is the wheel rigged?", "No. The result is decided by a fair draw before the wheel turns; the wheel only shows it. There is no memory of previous draws and no hidden setting."),
                 ("How many choices does the wheel accept?", "From 2 to 100, one per line. Empty lines are ignored, and beyond 100 only the first 100 lines count."),
                 ("How do I draw several winners without the same one twice?", "Tick “Remove the winner from the list”. On the next spin the previous winner is taken out of the list and the wheel is redrawn with the others."),
                 ("Can I use it for a giveaway?", "Among friends, in class or to decide something, yes. A public giveaway or a lottery follows legal rules that an online tool does not replace: find out which ones apply.")],
        ),
    ),
)
