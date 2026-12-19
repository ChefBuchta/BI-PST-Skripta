# Cvičný test 9

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Dvojí kontrola čárového kódu

Čtyři procenta štítků mají poškozený kód.<br>
Čtečka ohlásí problém u poškozeného kódu s pravděpodobností 0,9 a u nepoškozeného s pravděpodobností 0,05.<br>
Dvě čtení jsou při daném stavu kódu nezávislá.

**(a) 5 bodů.** Jaká je pravděpodobnost dvou hlášení problému na náhodném štítku?

**(b) 5 bodů.** Jaká je pravděpodobnost poškození po těchto dvou hlášeních?

??? proof "Řešení"
    **(a)**

    - Stav štítku zůstává mezi čteními stejný, takže nejdřív násobíme podmíněné pravděpodobnosti v každé větvi zvlášť.
    - P(dvě hlášení) = 0,04 · 0,9² + 0,96 · 0,05² = **0,0348**.

    **(b)**

    - Společná pravděpodobnost poškození a dvou hlášení je 0,04 · 0,81 = 0,0324.
    - Podíl mezi všemi dvojími hlášeními je 0,0324/0,0348 = **27/29 ≈ 93,1 %**.

    [Výklad ve skriptech · 2.1](../oddil-2-1.md)

## 2. Náhodná odměna za návštěvu

Při jedné návštěvě získá zákazník 0, 2 nebo 5 bodů s pravděpodobnostmi 0,5, 0,3 a 0,2.<br>
Celková sleva za dvě nezávislé návštěvy je trojnásobek součtu bodů v korunách.

**(a) 5 bodů.** Určete průměr a rozptyl bodů za jedinou návštěvu.

**(b) 5 bodů.** Určete střední hodnotu a směrodatnou odchylku slevy.

??? proof "Řešení"
    **(a)**

    - E(X) = 0,3 · 2 + 0,2 · 5 = **1,6 bodu**.
    - E(X²) = 0,3 · 4 + 0,2 · 25 = 6,2 a Var(X) = 6,2 − 1,6² = **3,64 bodu²**.

    **(b)**

    - Sleva je S = 3(X₁ + X₂), takže E(S) = 3 · 2 · 1,6 = **9,6 Kč**.
    - Vlivem nezávislosti je Var(S) = 3² · 2 · 3,64 = 65,52 Kč² a směrodatná odchylka je **8,09 Kč**.

    [Výklad ve skriptech · 3.6](../oddil-3-6.md)

## 3. První a poslední místo

Všech šest pořadí tří rozdílných finalistů je stejně pravděpodobných.<br>
X je umístění Adama a Y umístění Báry, přičemž 1 znamená první místo.

**(a) 5 bodů.** Určete pravděpodobnostní funkci dvojice (X,Y) a P(X < Y).

**(b) 5 bodů.** Určete E(Y | X = 1) a Cov(X,Y).

??? proof "Řešení"
    **(a)**

    - Každá dvojice různých míst určí i místo třetí osoby, takže **P(X = i,Y = j) = 1/6** pro různá i,j z množiny {1,2,3}, jinde 0.
    - Tři ze šesti dvojic mají i < j, proto **P(X < Y) = 1/2**.

    **(b)**

    - Při prvním místě Adama zbývá Báře druhé nebo třetí místo se stejnou pravděpodobností, tedy **E(Y | X = 1) = 2,5**.
    - Oba marginální průměry jsou 2 a součet součinů přes šest dvojic je 2 + 3 + 2 + 6 + 3 + 6 = 22.
    - Cov(X,Y) = 22/6 − 2 · 2 = **−1/3**.

    [Výklad ve skriptech · 4.1](../oddil-4-1.md)

## 4. Plánování přesnosti vážení

Nezávislá opakovaná měření mají stejnou neznámou střední hodnotu μ a známou směrodatnou odchylku 6 g.<br>
Pro normální aproximaci použijte q₀,₉₇₅ = 1,960 a Φ(1) ≈ 0,8413.

**(a) 5 bodů.** Kolik měření je podle CLV potřeba, aby se průměr od μ lišil nejvýše o 1 g s pravděpodobností přibližně 95 %?

**(b) 5 bodů.** Jaká je tato pravděpodobnost při pouhých 36 měřeních?

??? proof "Řešení"
    **(a)**

    - Směrodatná odchylka průměru je 6/√n a prostředních 95 % normálního rozdělení odpovídá hranicím ±1,960.
    - Požadujeme 1,960 · 6/√n ≤ 1, tedy n ≥ 138,30.
    - Odhadovaný potřebný počet je **139 měření**.

    **(b)**

    - Směrodatná odchylka průměru je tentokrát 1 g, takže hranice ±1 g odpovídají ±1 ve standardizované škále.
    - P(|X̄ − μ| ≤ 1) ≈ 2Φ(1) − 1 = **0,6826**.

    [Výklad ve skriptech · 5.4](../oddil-5-4.md)

## 5. Zrychlila se digitalizace archiválií?

Šest náhodně vybraných dokumentů prošlo starým i novým postupem.<br>
Rozdíly D = čas starého postupu − čas nového postupu byly 1, 2, 2, 3, 4 a 6 minut.<br>
Předpokládejte nezávislé, normálně rozdělené rozdíly mezi dokumenty.<br>
Pro Studentovo rozdělení s pěti stupni volnosti použijte q₀,₉₅ ≈ 2,015.

**(a) 3 body.** Vysvětlete volbu párového uspořádání a odhadněte střední úsporu času.

**(b) 4 body.** Sestrojte jednostranný 95% interval spolehlivosti, který dává dolní mez pro střední úsporu.

**(c) 3 body.** Pomocí tohoto intervalu otestujte na hladině 5 %, zda střední úspora přesahuje 1,5 minuty.

??? proof "Řešení"
    **(a)**

    - Každý dokument měříme dvakrát, takže rozdíl uvnitř páru zohledňuje, že některé dokumenty samy o sobě trvají déle.
    - Statistickou jednotkou je dokument a zpracováváme šest rozdílů.
    - Kladný rozdíl znamená zrychlení a průměrná pozorovaná úspora je **d̄ = 18/6 = 3 minuty**.

    **(b)**

    - Součet čtverců odchylek rozdílů od tří je 4 + 1 + 1 + 0 + 1 + 9 = 16.
    - Opravený rozptyl rozdílů je s² = 16/5 = 3,2 min² a směrodatná chyba průměru je √(3,2/6) ≈ 0,730 minuty.
    - Protože hledáme dolní mez a rozptyl odhadujeme, od průměru odečteme jednostranný Studentův kvantil krát směrodatnou chybu.
    - L = 3 − 2,015 · √(3,2/6) ≈ 1,528 minuty.
    - **Jednostranný interval je (1,528; +∞) minuty.**

    **(c)**

    - Pro střední úsporu μᴅ testujeme H₀: μᴅ ≤ 1,5 proti H₁: μᴅ > 1,5.
    - Celý 95% interval leží nad 1,5 minuty, takže s nulovou hypotézou nemá společnou hodnotu.
    - **H₀ zamítáme** a data podporují střední úsporu větší než 1,5 minuty.
    - Rozhodnutí je těsné, proto dolní mez před porovnáním nezaokrouhlujeme na desetiny.

    [Výklad ve skriptech · Párové problémy](../oddil-9-6.md)

## 6. Počet vad na různě dlouhých rolích

Počty vad na jednotlivých rolích jsou nezávislé a mají Poissonovo rozdělení s parametrem λl, kde l je délka role v metrech a λ > 0 intenzita vad na metr.<br>
Na rolích dlouhých 2, 3 a 5 metrů byly zjištěny postupně 0, 3 a 2 vady.

**(a) 5 bodů.** Odvoďte maximálně věrohodný odhad intenzity λ a dosaďte měření.

**(b) 5 bodů.** Ukažte nestrannost odhadu při pevných délkách a odhadněte pravděpodobnost bezzávadné čtyřmetrové role.

??? proof "Řešení"
    **(a)**

    - Součinem Poissonových pravděpodobností vznikne po vypuštění faktorů nezávislých na λ věrohodnost úměrná λ<sup>Σkᵢ</sup> exp(−λΣlᵢ).
    - Derivace log-věrohodnosti je Σkᵢ/λ − Σlᵢ a druhá derivace je při kladném celkovém počtu vad záporná.
    - Odhad je **λ̂ = Σkᵢ/Σlᵢ = 5/10 = 0,5 vady na metr**.

    **(b)**

    - E(ΣKᵢ)/Σlᵢ = (λΣlᵢ)/Σlᵢ = λ, takže odhad je **nestranný**.
    - Pro délku čtyři metry odhadneme parametr počtu vad jako 4λ̂ = 2.
    - Dosazením do pravděpodobnosti nuly vyjde **exp(−2) ≈ 0,1353**.

    [Výklad ve skriptech · 7.4](../oddil-7-4.md)
