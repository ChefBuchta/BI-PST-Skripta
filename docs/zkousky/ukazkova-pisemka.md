# Ukázková písemka

**17. prosince 2019** · 90 minut · 6 úloh po 10 bodech · k absolvování alespoň 30 bodů. [Původní zadání v PDF](../assets/BI-PST-Exam-sample.pdf)

## 1. Ranní běh

Spolubydlící chodívá ráno běhat, ne však každý den.<br>
Když je venku slunečno, jde určitě, když je zataženo, jde s pravděpodobností 50 % a když prší, jde s pravděpodobností 20 %.<br>
Z dlouhodobého sledování víme, že je v našem městě 30 % dní slunečno, 40 % zataženo a 30 % deštivo.

**(a)** Spočtěte dlouhodobý podíl dní, kdy jde spolubydlící běhat.

**(b)** Spolubydlící právě přišel z běhání, čímž nás probudil.<br>
Jaká je pravděpodobnost, že je venku slunečno?

??? proof "Řešení"
    - Větev stromu pro jeden typ počasí má dvě části: jak často takové ráno nastane a jak často při něm spolubydlící běží.
    - Když víme, že běžel, porovnáváme zastoupení těchto větví už jen mezi rány s během.
    - Pokusem je pozorování jednoho náhodně vybraného rána.
    - Elementární výsledek je dvojice (počasí, běh).
    - Ω = {slunečno, zataženo, déšť} × {běžel, neběžel}.
    - Jevy S, Z a D označují jednotlivé druhy počasí a tvoří rozklad Ω.
    - Jev B znamená, že spolubydlící běžel.

    **(a)**

    - Běh může nastat za každého ze tří druhů počasí.
    - Použijeme větu o úplné pravděpodobnosti.
    - P(B) = P(B | S)P(S) + P(B | Z)P(Z) + P(B | D)P(D).
    - P(B) = 1 · 0,30 + 0,50 · 0,40 + 0,20 · 0,30 = **0,56**.

    **(b)**

    - Teď už víme, že nastal B.
    - Ze všech rán připadá na slunečné ráno s během podíl 0,30 a na ráno s během podíl 0,56.
    - Bayesova věta dává P(S | B) = P(B | S)P(S)/P(B) = 0,30/0,56 = **15/28 ≈ 53,6 %**.

    [Rozklad pravděpodobnosti a Bayesova věta](../oddil-2-1.md#subsubsection-2-1-1)

## 2. Čekání na autobus

Předpokládejme, že doba čekání na autobus (v minutách) má spojité rozdělení s hustotou *f(x)* = *c/x*³ pro *x* ∈ [3, +∞) a *f(x)* = 0 jinak.

**(a)** Najděte konstantu *c* tak, aby *f* byla skutečně hustotou.

**(b)** Spočítejte střední dobu čekání na autobus.

**(c)** Najděte takovou hodnotu *t*, aby doba čekání na autobus byla menší než *t* s pravděpodobností 50 %.

??? proof "Řešení"
    - Hustota určuje pravděpodobnost plochou pod grafem, takže tutéž funkci v každé části integrujeme trochu jinak.
    - Pro normalizaci chceme celou plochu, pro střední dobu čekání vážíme hustotu časem a pro medián hledáme bod, kde jsme nasčítali polovinu plochy.
    - Ω = [3, ∞).
    - Výsledkem pozorování je doba čekání ω v minutách.
    - Náhodná veličina X(ω) = ω měří tuto dobu v minutách.

    **(a)**

    - Hustota musí být nezáporná a její integrál musí být jedna.
    - Na intervalu [3, ∞) vychází ∫₃<sup>∞</sup> c/x³ dx = [−c/(2x²)]₃<sup>∞</sup> = c/18.
    - Odtud **c = 18**, takže platí i nezápornost.

    **(b)**

    - E(X) = ∫₃<sup>∞</sup> x · (18/x³) dx = [−18/x]₃<sup>∞</sup> = **6 minut**.

    **(c)**

    - Hledáme medián.
    - Pro t ≥ 3 máme P(X &lt; t) = ∫₃ᵗ 18/x³ dx = 1 − 9/t².
    - Položením 1 − 9/t² = 1/2 dostaneme t² = 18.
    - V oboru dob čekání leží **t = √18 ≈ 4,24 minuty**.

    [Spojité náhodné veličiny a hustota](../oddil-3-3.md#subsection-3-3)

## 3. Momenty a korelace

Nechť X je náhodná veličina, pro kterou E(X) = 0, E(X²) = 1, E(X³) = 0, E(X⁴) = 3.<br>
Nechť Y = 1 + 3X + X².

**(a)** Najděte E Y a var Y.

**(b)** Najděte korelační koeficient X a Y, tedy ρ(X, Y).

??? proof "Řešení"
    - Y je polynom v X, a tak lze všechny potřebné střední hodnoty sestavit ze zadaných momentů.
    - Pro E(Y²) vznikne po umocnění člen X⁴, což vysvětluje, proč v zadání dostáváme i čtvrtý moment.

    **(a)**

    - Z linearity střední hodnoty dostaneme E(Y) = 1 + 3E(X) + E(X²) = **2**.
    - Pro rozptyl potřebujeme ještě druhý moment.
    - Roznásobíme druhou mocninu Y.
    - Y² = 1 + 6X + 11X² + 6X³ + X⁴.
    - Tedy E(Y²) = 1 + 0 + 11 + 0 + 3 = 15 a var Y = E(Y²) − E(Y)² = 15 − 4 = **11**.

    **(b)**

    - Součin XY = X + 3X² + X³ má střední hodnotu 3.
    - Kovariance je proto cov(X, Y) = E(XY) − E(X)E(Y) = 3.
    - Protože var X = 1 − 0² = 1, po vydělení oběma směrodatnými odchylkami dostaneme **ρ(X, Y) = 3/√11 ≈ 0,905**.

    [Kovariance a korelace](../oddil-4-4.md#subsection-4-4)

## 4. Průměr náhodných znamének

Automat generuje náhodnou posloupnost skládající se z čísel −1 a 1.<br>
Obě hodnoty jsou stejně pravděpodobné, výsledky generování jsou nezávislé.<br>
Zkoumáme průměr těchto hodnot.

**(a)** Určete střední hodnotu a rozptyl průměru n takto vygenerovaných čísel.

**(b)** Kolik čísel musíme vygenerovat, aby byl jejich průměr mezi −1/4 a 1/4 s pravděpodobností 80 %?<br>
Použijte CLV!

??? proof "Řešení"
    - Kladné a záporné výsledky se v průměru vyrovnávají, ale v krátké posloupnosti může jedno znaménko snadno převládnout.
    - Velikost tohoto kolísání zachycuje směrodatná odchylka průměru, která s počtem nezávislých znamének klesá jako 1/√n.
    - Ω = {−1, 1}ⁿ.
    - Každá posloupnost má díky nezávislosti pravděpodobnost 2<sup>−n</sup>.
    - Veličina Xᵢ je i-tý člen posloupnosti a X̄ₙ = (X₁ + ⋯ + Xₙ)/n.

    **(a)**

    - E(Xᵢ) = (−1 + 1)/2 = 0.
    - Jelikož Xᵢ² = 1, máme var Xᵢ = 1.
    - Linearita dává **E(X̄ₙ) = 0**.
    - Při sčítání nezávislých veličin se sčítají jejich rozptyly, tedy **var X̄ₙ = n/n² = 1/n**.

    **(b)**

    - Podle centrální limitní věty má √n · X̄ₙ přibližně rozdělení N(0, 1).
    - Označme jeho distribuční funkci Φ.
    - Pak P(|X̄ₙ| &lt; 1/4) ≈ 2Φ(√n/4) − 1.
    - Při středových 80 % zbývá v každém chvostu 10 %, takže √n/4 = Φ⁻¹(0,90) ≈ 1,2816.
    - Vychází n ≈ (4 · 1,2816)² ≈ 26,28.
    - Zaokrouhlením nahoru dostaneme podle požadované aproximace **27 čísel**.

    [Centrální limitní věta](../oddil-5-4.md#subsection-5-4)

## 5. Rozptyl délky trámů

Výrobní linka vyrábí dřevěné trámy o nominální (střední) délce 250 cm.<br>
Rozptyl jejich délky by neměl překročit 1 cm².<br>
Předpokládáme, že délky trámů jsou normálně rozdělené a nezávislé.<br>
Na základě výběru 16 trámů jsme spočítali výběrový průměr a rozptyl jako X̄ₙ = 253 a sₙ² = 2.

**(a)** Nalezněte 90% oboustranný interval spolehlivosti pro rozptyl délky trámů.

**(b)** Navrhněte a proveďte test, na základě kterého se rozhodneme, jestli je potřeba linku seřídit.<br>
Postupujte tak, aby pravděpodobnost chyby prvního druhu byla 5 %.<br>
Popište přesně jak a proč jste se rozhodli.<br>
Pro výpočty použijte vhodné zaokrouhlení.

??? proof "Řešení"
    - Úloha se ptá na proměnlivost délky jednotlivých trámů, proto pracujeme se čtverci odchylek naměřených délek od výběrového průměru.
    - Při rozhodování o seřízení zajímá výrobce překročení povolené variability, takže proti běžnému provozu svědčí pouze horní chvost.
    - Pro nezávislý výběr z normálního rozdělení má (n − 1)Sₙ²/σ² rozdělení χ² s n − 1 = 15 stupni volnosti.
    - Označme qₚ jeho dolní p-kvantil.
    - Pozorovaná hodnota čitatele je 15 · 2 = 30.

    **(a)**

    - Mezi q₀,₀₅ ≈ 7,261 a q₀,₉₅ ≈ 24,996 leží 90 % rozdělení.
    - Vyřešením nerovností pro σ² se pořadí kvantilů ve jmenovateli obrátí.
    - Interval je (30/24,996; 30/7,261) ≈ **(1,20; 4,13) cm²**.

    [Intervalové odhady](../oddil-8-1.md)

    **(b)**

    - Testujeme H₀: σ² ≤ 1 cm² proti Hₐ: σ² > 1 cm².
    - Velký výběrový rozptyl svědčí proti H₀.
    - Na hranici σ² = 1 cm² má statistika T = 15Sₙ²/(1 cm²) rozdělení χ² s 15 stupni volnosti.
    - Zamítáme pro T > 24,996.
    - Na hranici H₀ má tato oblast pravděpodobnost 5 %, pro menší σ² je pravděpodobnost zamítnutí menší.
    - Pozorujeme T = 30 > 24,996, tedy **zamítáme H₀ a doporučujeme linku seřídit**.
    - Stejný závěr dává jednostranná 95% dolní mez 30/24,996 ≈ 1,20 cm², která už překračuje přípustný rozptyl.

    [Testy o parametrech normálního rozdělení](../oddil-9-3.md#subsection-9-3)

## 6. Maximální věrohodnost

Nechť X₁, …, Xₙ je náhodný výběr z rozdělení s neznámým parametrem θ.

**(a)** Popište krok po kroku princip sestavení odhadu parametru θ metodou maximální věrohodnosti.

**(b)** Pomocí metody maximální věrohodnosti najděte odhad střední hodnoty θ normálního rozdělení N(θ, 1).

*Nápověda ze zadání.* Hustota N(μ, σ²) je pro x ∈ ℝ rovna f(x) = (1/√(2πσ²)) exp(−(x − μ)²/(2σ²)).

??? proof "Řešení"
    - Představ si dvě možné hodnoty θ a tutéž sadu naměřených dat: vyšší věrohodnost získá hodnota θ, při které model přiřadí těmto datům větší součin hustot.
    - U normálního modelu se známým rozptylem jde zároveň o hledání středu, kolem něhož je součet čtverců odchylek měření nejmenší.

    **(a)**

    - Určíme množinu přípustných parametrů Θ a zapíšeme hustotu f(x; θ), případně pravděpodobnostní funkci pro diskrétní data.
    - Pro pozorované hodnoty x₁, …, xₙ sestavíme díky nezávislosti věrohodnost L(θ) = ∏ᵢ f(xᵢ; θ).
    - Data jsou nyní pevná a měníme θ.
    - Hledáme maximum na Θ.
    - Pro kladnou věrohodnost můžeme maximalizovat ℓ(θ) = ln L(θ), protože logaritmus je rostoucí.
    - Uvnitř hladké části najdeme kandidáty z ℓ′(θ) = 0 a ověříme globální maximum včetně případných hranic.
    - Maximalizující hodnota je odhad pro pozorovaná data.
    - Nahrazením xᵢ náhodnými veličinami Xᵢ dostaneme odhadovou statistiku.

    **(b)**

    - Zde θ ∈ ℝ a rozptyl je známý a roven jedné.
    - Dosadíme normální hustotu do věrohodnostní funkce.
    - L(θ) = (2π)<sup>−n/2</sup> exp(−½ ∑ᵢ (xᵢ − θ)²).
    - Logaritmováním dostaneme ℓ(θ) = −(n/2) ln(2π) − ½ ∑ᵢ (xᵢ − θ)².
    - Derivace je ℓ′(θ) = ∑ᵢ (xᵢ − θ), takže jediným řešením ℓ′(θ) = 0 je θ = (∑ᵢ xᵢ)/n.
    - Druhá derivace ℓ″(θ) = −n je záporná pro každé θ.
    - Jde tedy o globální maximum a **odhadem střední hodnoty je výběrový průměr θ̂ = X̄ₙ**.

    [Metoda maximální věrohodnosti](../oddil-7-4.md#subsection-7-4)
