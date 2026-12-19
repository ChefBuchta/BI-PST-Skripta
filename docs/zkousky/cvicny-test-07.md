# Cvičný test 7

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Dvě záložní čerpadla

Výpadek společného přívodu nastane během směny s pravděpodobností 0,02 a zastaví obě čerpadla.<br>
Při funkčním přívodu se každé zastaví nezávisle s pravděpodobností 0,1.

**(a) 5 bodů.** Jaká je pravděpodobnost, že se zastaví obě?

**(b) 5 bodů.** Jsou zastavení obou čerpadel nezávislá i bez informace o přívodu?

??? proof "Řešení"
    **(a)**

    - Rozlišíme výpadek přívodu a současné zastavení při funkčním přívodu.
    - Celkem dostáváme 0,02 + 0,98 · 0,1² = **0,0298**.

    **(b)**

    - Jedno čerpadlo se zastaví s pravděpodobností 0,02 + 0,98 · 0,1 = 0,118.
    - Součin marginálních pravděpodobností je 0,118² = 0,013924, což neodpovídá společné pravděpodobnosti.
    - Zastavení jsou tedy **závislá** kvůli společné příčině.

    [Výklad ve skriptech · 2.2](../oddil-2-2.md)

## 2. Přerušovaný déšť

S pravděpodobností 0,3 nezaprší vůbec a úhrn X je 0.<br>
Pokud zaprší, úhrn má rovnoměrné rozdělení na (0,10) milimetrech.

**(a) 5 bodů.** Napište distribuční funkci X a určete velikost jejího skoku v nule.

**(b) 5 bodů.** Spočtěte E(X) a P(X > 6).

??? proof "Řešení"
    **(a)**

    - Pro zápornou hranici je F(x) = 0.
    - V rozmezí 0 ≤ x < 10 přičítáme ke všem suchým dnům podíl deštivých dnů s úhrnem do x, tedy **F(x) = 0,3 + 0,07x**.
    - Pro x ≥ 10 je F(x) = 1 a skok v nule má velikost **0,3**.

    **(b)**

    - Ve vlhké větvi je průměr 5 mm, takže celkově E(X) = 0,3 · 0 + 0,7 · 5 = **3,5 mm**.
    - Nad šest milimetrů se dostane 4/10 deštivých dnů, tedy celkově 0,7 · 0,4 = **0,28**.

    [Výklad ve skriptech · 3.1](../oddil-3-1.md)

## 3. Doba přípravy a dokončení dávky

Pro 0 < x < y < 1 má vektor časů (X,Y) sdruženou hustotu f(x,y) = 3y, jinde nulovou.

**(a) 5 bodů.** Najděte marginální hustotu Y a podmíněnou hustotu X při Y = y.

**(b) 5 bodů.** Určete P(X < Y/2) a E(X).

??? proof "Řešení"
    **(a)**

    - Při pevném y integrujeme x od 0 do y, čímž dostaneme **fᵧ(y) = 3y²** pro 0 < y < 1, jinde 0.
    - Její integrál od 0 do 1 je 1, což zároveň ověřuje normalizaci modelu.
    - Podíl 3y/(3y²) dává **f(x | y) = 1/y** pro 0 < x < y a 0 jinde.

    **(b)**

    - V každém řezu je X rovnoměrné na (0,y), takže pravděpodobnost levé poloviny řezu je 1/2 a po zprůměrování zůstává **1/2**.
    - Podmíněný průměr je y/2 a nepodmíněný získáme jako ∫₀¹ (y/2) · 3y² dy = **3/8**.

    [Výklad ve skriptech · 4.2](../oddil-4-2.md)

## 4. Dvě směny balírny

První směna zabalí 64 balíků a druhá 36.<br>
Časy jednotlivých balíků jsou navzájem nezávislé a uvnitř každé směny stejně rozdělené.<br>
V první směně má čas průměr 2 a rozptyl 1, ve druhé průměr 3 a rozptyl 4, v minutách a minutách čtverečních.

**(a) 5 bodů.** Určete střední hodnotu a rozptyl součtu pracovních časů obou směn.

**(b) 5 bodů.** Odhadněte pomocí CLV pravděpodobnost, že součet pracovních časů překročí 250 minut, je-li Φ(0,971) ≈ 0,8342.

??? proof "Řešení"
    **(a)**

    - Průměry součtů za směny jsou 64 · 2 = 128 a 36 · 3 = 108 minut.
    - E(S) = **236 minut** a rozptyly se sčítají na **64 · 1 + 36 · 4 = 208 min²**.

    **(b)**

    - Každý směnový součet aproximujeme podle CLV normálním rozdělením a sečteme tyto nezávislé aproximace.
    - Standardizace dává (250 − 236)/√208 ≈ 0,971.
    - Pro překročení dostaneme přibližně **0,1658**.

    [Výklad ve skriptech · 5.4](../oddil-5-4.md)

## 5. Je nová linka stabilnější?

U 16 nezávislých normálně rozdělených časů zpracování nové linky byl zjištěn opravený rozptyl 0,81 s².<br>
Historická referenční hodnota rozptylu je pevně dána jako 2 s².<br>
Pro rozdělení χ² s 15 stupni volnosti použijte q₀,₀₅ = 7,261.

**(a) 5 bodů.** Najděte jednostrannou horní 95% mez pro rozptyl nové linky.

**(b) 5 bodů.** Pomocí intervalu rozhodněte na hladině 5 %, zda se rozptyl snížil, a uveďte horní mez pro směrodatnou odchylku.

??? proof "Řešení"
    **(a)**

    - Z veličiny 15S²/σ² s rozdělením χ² získáme při řešení pro σ² horní mez dělením dolním kvantilem.
    - U = 15 · 0,81/7,261 ≈ **1,673 s²**.
    - Při kladném rozptylu dostáváme jednostranný interval (0; 1,673) s².

    **(b)**

    - Pro H₀: σ² ≥ 2 proti H₁: σ² < 2 je celý interval pod hodnotou 2, proto **H₀ zamítáme**.
    - Odmocnina zachovává pořadí kladných hodnot, takže horní mez pro σ je **√1,673 ≈ 1,294 s**.

    [Výklad ve skriptech · 8.3](../oddil-8-3.md)

## 6. Horní mez náhodné prodlevy

Pět nezávislých měření z rovnoměrného rozdělení Unif(0, θ) dalo prodlevy 2, 3, 4, 5 a 6 milisekund.<br>
Parametr θ > 0 je neznámý a pro výpočet věrohodnosti použijte hustotu 1/θ na uzavřeném intervalu [0,θ].

**(a) 4 body.** Odvoďte momentový odhad θ a dosaďte měření.

**(b) 4 body.** Odvoďte maximálně věrohodný odhad θ a dosaďte měření.

**(c) 2 body.** Pro obecný rozsah n platí E(max Xᵢ) = nθ/(n + 1).<br>
Jak pomocí tohoto vztahu opravíte vychýlení výběrového maxima?

??? proof "Řešení"
    **(a)**

    - U rovnoměrného rozdělení leží střed v polovině intervalu, tedy E(X) = θ/2.
    - Momentová metoda nahradí populační moment výběrovým průměrem x̄ = 20/5 = 4.
    - Z rovnice θ/2 = x̄ vyjde **θ̂ = 2x̄ = 8 ms**.

    **(b)**

    - Pro θ menší než největší měření je věrohodnost nula, protože model takové měření nepřipouští.
    - Pro θ ≥ max xᵢ je součin pěti hustot roven θ⁻⁵ a s rostoucím θ klesá.
    - Maximum tedy leží na levém kraji přípustné oblasti a **θ̂ = max xᵢ = 6 ms**.

    **(c)**

    - Výběrové maximum podhodnocuje horní mez v průměru faktorem n/(n + 1).
    - Po vynásobení převráceným faktorem dostáváme nestranný odhad **((n + 1)/n) max Xᵢ**, zde **7,2 ms**.
    - Nestrannost popisuje průměr při opakovaném výběru, takže se tři odhady v jednom souboru mohou lišit.

    [Výklad ve skriptech · Momentová metoda](../oddil-7-3.md) · [Maximální věrohodnost](../oddil-7-4.md)
