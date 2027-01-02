"""Texts of the five calculators (BMI, VAT, days between dates, age, hours and minutes): English."""

TX = dict(
    ui=dict(
        imc=dict(
            unite_label="Units", unites=dict(metrique="Kilograms and centimetres", imperial="Pounds and inches"),
            poids=dict(metrique="Weight (kg)", imperial="Weight (lb)"), taille=dict(metrique="Height (cm)", imperial="Height (inches)"), u=dict(metrique="kg", imperial="lb"),
            cat_label="Category (WHO, adults)", valeur_label="BMI",
            cat=["Severe thinness", "Moderate thinness", "Mild thinness", "Normal weight", "Overweight", "Obesity class I", "Obesity class II", "Obesity class III"],
            plage="For this height, normal weight (BMI 18.5 to 24.9) corresponds to a weight of {a} to {b} {u}.",
            avert="Indicative result, for adults. It is no substitute for the advice of a health professional.",
            vide="Enter your weight and height.",
            err=dict(nombres="Enter valid numbers, for example 70 and 175.", poids="Weight must be between 20 and 400 kg (44 and 880 lb).", taille="Height must be between 100 and 250 cm (39 and 98 inches)."),
        ),
        tva=dict(
            sens_label="Direction", sens=dict(ht="Price before VAT to price with VAT", ttc="Price with VAT to price before VAT"), montant=dict(ht="Amount before VAT (net)", ttc="Amount with VAT (gross)"),
            taux="VAT rate", taux_libre="Rate (%)", autre="Other rate", l_ht="Before VAT (net)", l_tva="VAT", l_ttc="With VAT (gross)",
            vide="Enter the amount and the rate.",
            err=dict(nombres="Enter valid numbers, for example 100 and 10.", taux="The rate must be between 0 and 100%.", montant="The amount must be positive and reasonable."),
        ),
        jours=dict(
            d1="Start date", d2="End date", inclure="Count the end day too", l_sem="In weeks", l_mois="In months (approximate)", l_ymd="In years, months and days", l_ouvres="Working days",
            approx="about {n} months", ouvres_note="Monday to Friday, public holidays not deducted", inverse="The dates were put back in order.",
            un=dict(an=["year", "years"], mois=["month", "months"], sem=["week", "weeks"], jour=["day", "days"], ouvre=["working day", "working days"]),
            vide="Choose both dates.", err=dict(dates="One of the two dates is not valid."),
        ),
        age=dict(
            naissance="Date of birth", ref="Reference date (today by default)", l_age="Age", l_jours="Days since birth", l_anniv="Next birthday",
            anniv="{date}, in {n}: turning {age}", aujourdhui="Birthday today: {age} years old!",
            un=dict(an=["year", "years"], mois=["month", "months"], jour=["day", "days"]),
            vide="Choose the date of birth.", err=dict(dates="One of the two dates is not valid.", futur="The date of birth is after the reference date."),
        ),
        heures=dict(
            mode_label="Conversion", modes=dict(hm2dec="Hours and minutes to decimal hours", dec2hm="Decimal hours to hours and minutes", somme="Add durations"),
            h="Hours", m="Minutes", dec="Decimal hours", durees="Durations, one per line", durees_ph="1h45\n2:30\n45min",
            p_hm2dec="{h} h {m} min = {d} h", p_dec2hm="{d} h = {h} h {m} min (rounded to the minute)", p_somme="{n} duration(s) added: {d} h in decimal hours.",
            vide="Enter a duration.",
            err=dict(nombres="Enter valid, positive numbers.", minutes="Minutes must be between 0 and 59.", ligne="Line {n} is unreadable: “{t}”. Write for example 1h45, 1:45 or 45min.", vide="Enter at least one duration."),
        ),
    ),
    pages=dict(
        imc=dict(
            chemin="/en/bmi-calculator", nav="BMI",
            titre="BMI Calculator: Body Mass Index and WHO Categories for Adults",
            desc="Work out your BMI from your weight and height and see where it falls in the WHO categories for adults. Indicative result, free, nothing is sent.",
            h1="BMI Calculator",
            chapo="Enter your weight and height. Your body mass index appears with its category, as an indication and for adults only.",
            carte="Body mass index and WHO category, for adults.",
            sections=[dict(h2="The formula and the categories", html="""<p>BMI is weight in kilograms divided by the square of height in metres: 70 kg at 1.75 m gives 70 ÷ 3.0625 = 22.9. The calculator rounds the BMI to one decimal place before choosing the category.</p>
<table>
<tr><th>BMI</th><th>WHO category (adults)</th></tr>
<tr><td class="n">under 16</td><td>Severe thinness</td></tr>
<tr><td class="n">16 to 16.9</td><td>Moderate thinness</td></tr>
<tr><td class="n">17 to 18.4</td><td>Mild thinness</td></tr>
<tr><td class="n">18.5 to 24.9</td><td>Normal weight</td></tr>
<tr><td class="n">25 to 29.9</td><td>Overweight</td></tr>
<tr><td class="n">30 to 34.9</td><td>Obesity class I</td></tr>
<tr><td class="n">35 to 39.9</td><td>Obesity class II</td></tr>
<tr><td class="n">40 and over</td><td>Obesity class III</td></tr>
</table>"""),
                      dict(h2="What BMI does not tell you", html="""<p>BMI does not tell muscle from fat and says nothing about where fat is carried. It is not suitable for children and teenagers, whose growth is assessed with specific charts, nor during pregnancy. It is a population guide, not a diagnosis.</p>""")],
            note="This result is indicative and is no substitute for the advice of a doctor or another health professional. This tool gives no medical advice and is meant for adults.",
            faq=[("How is BMI calculated?", "Divide weight in kilograms by height in metres, squared. For 70 kg and 1.75 m: 70 ÷ (1.75 × 1.75) = 22.9."),
                 ("What BMI range does the WHO call normal?", "From 18.5 to 24.9 for an adult. Below 18.5 is thinness, from 25 is overweight and from 30 is obesity."),
                 ("Is BMI suitable for children, athletes or pregnant women?", "No, this calculation is meant for adults. It does not separate muscle from fat, and it is not suited to childhood or pregnancy. For any health question, ask a professional."),
                 ("Are my weight and height stored?", "No. The calculation runs in your browser; nothing is sent or kept.")],
        ),
        tva=dict(
            chemin="/en/vat-calculator", nav="VAT",
            titre="VAT Calculator Online: Add or Remove VAT From a Price",
            desc="Go from a price before VAT to a price with VAT and back: the VAT amount, with the rate of your choice. Free, calculated in your browser, nothing is sent.",
            h1="VAT Calculator",
            chapo="Choose the direction, enter the amount and the rate: the price before VAT, the VAT and the price with VAT appear.",
            carte="From the price before VAT to the price with VAT, and back.",
            sections=[dict(h2="The formulas", html="""<table>
<tr><th>Calculation</th><th>Formula</th><th>Example at 10%</th></tr>
<tr><td>Net to gross</td><td>net × (1 + rate ÷ 100)</td><td><em class="ex">100 → 110</em></td></tr>
<tr><td>Gross to net</td><td>gross ÷ (1 + rate ÷ 100)</td><td><em class="ex">110 → 100</em></td></tr>
<tr><td>VAT amount</td><td>gross − net</td><td><em class="ex">10</em></td></tr>
</table>
<p>To find the price before VAT you divide by 1.1, you do not take off 10%: 110 − 10% gives 99, while the price before VAT was 100.</p>"""),
                      dict(h2="The rate and the rounding", html="""<p>You enter the rate yourself, from 0 to 100%. The rate that applies depends on the country and on the kind of goods or service: this tool does not know it, so check it before you rely on the result.</p>
<p>Calculations are made in cents: the VAT amount is the difference between the gross and net prices, each rounded to the cent.</p>""")],
            note="A calculation tool, not tax or accounting advice. On an invoice, check the rate and rounding rules that apply to your situation.",
            faq=[("How do I add VAT to a price?", "Multiply the price before VAT by 1 plus the rate. At 10%, multiply by 1.1: an item at 100 before VAT costs 110, of which 10 is VAT."),
                 ("How do I remove VAT from a price that includes it?", "Divide the gross price by 1 plus the rate. At 10%, divide by 1.1: 110 including VAT is 100 before VAT. Taking 10% off 110 would give 99, which is wrong."),
                 ("Which VAT rate should I use?", "The one that applies to your goods or service in your country. The tool does not suggest rates: you enter it. If in doubt, ask the tax authority or an accountant."),
                 ("Are the amounts rounded?", "Yes, to the cent. The calculation is done in cents, and the VAT is the difference between the two rounded prices, so net plus VAT always equals gross.")],
        ),
        jours=dict(
            chemin="/en/days-between-dates", nav="Days between dates",
            titre="Days Between Two Dates: Duration in Weeks, Months and Working Days",
            desc="Count the days between two dates, in weeks, approximate months and working days (weekends left out, public holidays not deducted). Free, nothing is sent.",
            h1="Days Between Two Dates",
            chapo="Pick a start date and an end date: the duration appears in days, weeks, months and working days.",
            carte="Duration between two dates in days, weeks, months and working days.",
            sections=[dict(h2="How days are counted", html="""<p>By default the start day is counted and the end day is not: from 1 to 2 January there is 1 day. Tick “Count the end day too” to get 2. Leap years are taken into account: from 1 January to 1 March 2024 there are 60 days.</p>
<table>
<tr><th>Result</th><th>Definition</th></tr>
<tr><td>Weeks</td><td>The days divided by 7, with the days left over.</td></tr>
<tr><td>Months (approximate)</td><td>The days divided by 30.4375, the average length of a month.</td></tr>
<tr><td>Years, months and days</td><td>Whole calendar months, then the remaining days (31 January plus one month gives the end of February).</td></tr>
<tr><td>Working days</td><td>The days from Monday to Friday.</td></tr>
</table>"""),
                      dict(h2="Working days and public holidays", html="""<p>Working days are counted from Monday to Friday. Public holidays are not deducted: they differ from one country and region to another, and sometimes from year to year. Take them off the result yourself if needed.</p>""")],
            note="The calculation follows the Gregorian calendar. It uses no time zone and no daylight saving time: only the dates matter.",
            faq=[("How do I count the days between two dates?", "Pick the start date and the end date and the number of days appears at once. Leap years are taken into account."),
                 ("Are the start day and the end day counted?", "By default the start day counts and the end day does not. Tick “Count the end day too” to count both."),
                 ("Are public holidays taken off the working days?", "No. Only weekends are left out, because public holidays vary by country and region. Take them off the result yourself."),
                 ("What if the end date is before the start date?", "The calculator puts the dates back in order and says so: the duration is the same in both directions.")],
        ),
        age=dict(
            chemin="/en/age-calculator", nav="Age",
            titre="Age Calculator: Years, Months, Days and Next Birthday",
            desc="Enter a date of birth: your exact age in years, months and days, the days lived and the next birthday. Free, the date stays in your browser.",
            h1="Age Calculator",
            chapo="Enter the date of birth. The age appears in years, months and days, with the next birthday.",
            carte="Exact age in years, months and days, and the next birthday.",
            sections=[dict(h2="How age is calculated", html="""<p>We add whole years and months to the date of birth as long as we do not pass the reference date, then count the remaining days. Born on 15 May 1990, on 14 May 2026 you are 35 years, 11 months and 29 days old, and the birthday is the next day.</p>
<p>The reference date is today, but you can change it to find an age on a past or future date, for example on 1 September.</p>"""),
                      dict(h2="Born on 29 February", html="""<p>In years that are not leap years, the birthday of someone born on 29 February is placed on 1 March. That is a choice made by this site: custom and legal rules vary by country and situation.</p>""")],
            note="The calculated age is a practical guide. For an official procedure, the rules for calculating age may differ: refer to the texts that concern you.",
            faq=[("How do I work out my exact age?", "Enter the date of birth: the age appears in years, months and days, with the number of days since birth."),
                 ("How do I find the age on a particular date?", "Change the reference date. It is today's date by default; put 1 September, for instance, to see the age at the start of the school year."),
                 ("When is the birthday of someone born on 29 February?", "This site puts it on 29 February in leap years and on 1 March in other years. Other customs exist."),
                 ("Is my date of birth stored?", "No. The calculation runs in your browser and the date is neither sent nor kept.")],
        ),
        heures=dict(
            chemin="/en/hours-minutes-converter", nav="Hours and minutes",
            titre="Hours and Minutes to Decimal Converter: 1 h 45 = 1.75 h",
            desc="Convert hours and minutes to decimal hours and back, and add durations: 1 h 45 = 1.75 h. Free, handy for tracking working time.",
            h1="Hours and Minutes Converter",
            chapo="Go from hours and minutes to decimal hours, and back, or add up a list of durations.",
            carte="Hours and minutes to decimal, and adding durations.",
            sections=[dict(h2="The formulas", html="""<p>Decimal hours = hours + minutes ÷ 60. The other way round, the decimal part multiplied by 60 gives the minutes.</p>
<table>
<tr><th>Hours and minutes</th><th>Decimal hours</th></tr>
<tr><td>6 min</td><td class="n">0.1 h</td></tr>
<tr><td>15 min</td><td class="n">0.25 h</td></tr>
<tr><td>30 min</td><td class="n">0.5 h</td></tr>
<tr><td>45 min</td><td class="n">0.75 h</td></tr>
<tr><td>1 h 45</td><td class="n">1.75 h</td></tr>
<tr><td>7 h 30</td><td class="n">7.5 h</td></tr>
</table>
<p>Watch out: 1.30 h is not 1 h 30. It is 1 h 18, because 0.30 × 60 = 18 minutes.</p>"""),
                      dict(h2="Adding durations", html="""<p>Write one duration per line: <em class="ex">1h45</em>, <em class="ex">1:45</em>, <em class="ex">45min</em> or <em class="ex">1:45:30</em>. A bare number is refused, because there is no telling whether it is hours or minutes. Totals above 24 hours are shown in hours.</p>""")],
            note="Conversions to hours and minutes are rounded to the nearest minute. For payroll or invoicing, apply the rounding rules that concern you.",
            faq=[("How do I convert 1 h 45 to decimal hours?", "Divide the minutes by 60 and add them to the hours: 45 ÷ 60 = 0.75, so 1 h 45 = 1.75 h."),
                 ("How do I convert 1.25 hours to hours and minutes?", "Multiply the decimal part by 60: 0.25 × 60 = 15. 1.25 h = 1 h 15."),
                 ("How do I add hours, for example 7 h 30 and 8 h 15?", "Choose “Add durations” and write one duration per line: 7h30 and 8h15 give 15 h 45, or 15.75 h."),
                 ("Can the total go beyond 24 hours?", "Yes. A total of 25 h 10 is shown as it is, in hours. The converter does not turn durations into days.")],
        ),
    ),
)
