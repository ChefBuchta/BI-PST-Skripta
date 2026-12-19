# Cvičný test 1

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Rozpis zkoušek světel

Technik vybere tři z osmi očíslovaných časových úseků pro zkoušku osvětlení.<br>
Každá trojice různých úseků má stejnou pravděpodobnost a úseky jsou seřazené v řadě od 1 do 8.

**(a) 4 body.** Jaká je pravděpodobnost, že budou vybrány první i poslední úsek?

**(b) 6 bodů.** Jaká je pravděpodobnost, že žádné dva vybrané úseky nebudou bezprostředně po sobě?

??? proof "Řešení"
    **(a)**

    - Výsledek pokusu je množina tří úseků, takže na pořadí při losování nezáleží.
    - Celkem je C(8,3) = 56 stejně pravděpodobných trojic.
    - Jsou-li krajní úseky pevně vybrané, zbývá zvolit jediný z šesti vnitřních úseků.
    - Pravděpodobnost je **6/56 = 3/28**.

    **(b)**

    - Označme vybrané úseky i < j < k a požadujme j ≥ i + 2 a k ≥ j + 2.
    - Odstraníme dvě povinné mezery převodem na trojici i, j − 1, k − 2.
    - Dostaneme tři různá rostoucí čísla od 1 do 6 a každou takovou trojici umíme přičtením mezer převést zpět.
    - Příznivých možností je proto C(6,3) = 20 a hledaná pravděpodobnost je **20/56 = 5/14**.

    [Výklad ve skriptech · Klasická pravděpodobnost](../oddil-1-1.md)

## 2. Počet opakování zkoušky

Každý pokus o seřízení nástroje uspěje nezávisle s pravděpodobností 0,4.<br>
X označuje pořadí prvního úspěšného pokusu.

**(a) 5 bodů.** Určete P(X = 3) a E(X).

**(b) 5 bodů.** Kolik pokusů máme povolit, aby šance alespoň jednoho úspěchu byla nejméně 95 %?

??? proof "Řešení"
    **(a)**

    - K prvnímu úspěchu ve třetím pokusu potřebujeme dva neúspěchy a potom úspěch.
    - P(X = 3) = 0,6² · 0,4 = **0,144**.
    - Pro geometrické rozdělení číslované od jedné je E(X) = 1/0,4 = **2,5 pokusu**.

    **(b)**

    - Bez úspěchu skončí všech k pokusů s pravděpodobností 0,6ᵏ.
    - Potřebujeme 0,6ᵏ ≤ 0,05; pro k = 5 je tato hodnota 0,07776 a pro k = 6 je 0,046656.
    - Nejmenší počet je **6 pokusů**.

    [Výklad ve skriptech · 3.7](../oddil-3-7.md)

## 3. Společné využití dvou učeben

Indikátory X a Y zaznamenávají obsazenost dvou učeben v náhodně vybrané hodině.<br>
Pravděpodobnosti stavů (0,0), (0,1), (1,0), (1,1) jsou 0,30, 0,15, 0,25 a 0,30.

**(a) 5 bodů.** Určete marginální pravděpodobnosti obsazení a P(Y = 1 | X = 1).

**(b) 5 bodů.** Určete kovarianci a vyložte její znaménko.

??? proof "Řešení"
    **(a)**

    - Součtem buněk s první souřadnicí 1 získáme P(X = 1) = **0,55** a obdobně P(Y = 1) = **0,45**.
    - Obě učebny jsou obsazené v 0,30 všech hodin, mezi hodinami s obsazenou první učebnou je jejich podíl **0,30/0,55 = 6/11**.

    **(b)**

    - Součin indikátorů je 1 právě při společném obsazení, takže E(XY) = 0,30.
    - Cov(X,Y) = 0,30 − 0,55 · 0,45 = **0,0525**.
    - Kladné znaménko říká, že společné obsazení nastává častěji, než by odpovídalo nezávislosti.

    [Výklad ve skriptech · 4.1](../oddil-4-1.md)

## 4. Délka výrobní směny

Na dokončení zakázky je třeba 100 nezávislých stejně rozdělených operací.<br>
Jedna trvá v průměru 4 minuty se směrodatnou odchylkou 2 minuty.<br>
Použijte Φ(2) ≈ 0,97725 a q₀,₉₅ ≈ 1,645 pro standardní normální rozdělení.

**(a) 5 bodů.** Jaká je podle CLV pravděpodobnost, že celkový čas přesáhne 440 minut?

**(b) 5 bodů.** Jakou rezervu nad očekávaný čas máme přidat pro přibližně 95% šanci dokončení?

??? proof "Řešení"
    **(a)**

    - Součet má průměr 400 minut a směrodatnou odchylku √100 · 2 = 20 minut.
    - Hranice odpovídá z = (440 − 400)/20 = 2.
    - Pravděpodobnost překročení je přibližně **1 − Φ(2) = 0,02275**.

    **(b)**

    - Horní kvantil celkového času odhadneme posunem průměru o 1,645 směrodatné odchylky.
    - Rezerva vychází **32,9 minuty**, při plánování na celé minuty přidáme **33 minut**.

    [Výklad ve skriptech · 5.4](../oddil-5-4.md)

## 5. Kalibrace délkového snímače

Chyby snímače jsou nezávislé s normálním rozdělením a známou směrodatnou odchylkou 4 mm.<br>
Průměr z 64 měření je 1,2 mm.<br>
Použijte q₀,₉₇₅ = 1,960 pro N(0,1).

**(a) 5 bodů.** Sestrojte oboustranný 95% interval pro střední chybu.

**(b) 5 bodů.** Pomocí intervalu na hladině 5 % otestujte hypotézu, že snímač nemá systematickou chybu.

??? proof "Řešení"
    **(a)**

    - Při známé směrodatné odchylce činí směrodatná chyba průměru 4/√64 = 0,5 mm.
    - Rezerva na každou stranu je 1,960 · 0,5 = 0,98 mm.
    - Interval pro μ je **(0,22; 2,18) mm**.

    **(b)**

    - H₀: μ = 0 a H₁: μ ≠ 0 vyžadují oboustranný interval.
    - Nula v intervalu neleží, takže **H₀ zamítáme**.
    - Obě meze jsou kladné, což ukazuje na kladnou střední chybu.

    [Výklad ve skriptech · 9.3](../oddil-9-3.md)

## 6. Kalibrační přímka váhy

Pro šest závaží byly změřeny hmotnosti x v gramech a výstupy čidla y v dílcích.<br>
Platí x̄ = 5, ȳ = 11 a centrované součty Sₓₓ = Σ(xᵢ − x̄)² = 20, Sᵧᵧ = Σ(yᵢ − ȳ)² = 50 a Sₓᵧ = Σ(xᵢ − x̄)(yᵢ − ȳ) = 30.

**(a) 5 bodů.** Odhadněte regresní přímku y podle x a výstup pro hmotnost 7 g.

**(b) 5 bodů.** Určete korelační koeficient a podíl variability y vysvětlený přímkou.

??? proof "Řešení"
    **(a)**

    - Metoda nejmenších čtverců dává směrnici 30/20 = 1,5 dílku na gram.
    - Přímka prochází bodem (5,11), takže absolutní člen je 11 − 1,5 · 5 = 3,5.
    - Odhad je **ŷ = 3,5 + 1,5x**, pro 7 g tedy **14 dílků**.

    **(b)**

    - Korelace je 30/√(20 · 50) ≈ **0,949**, takže větší hmotnosti mají obvykle větší výstup.
    - V jednoduché lineární regresi s absolutním členem je R² = r² = **0,90**.
    - Přímka tak vysvětluje 90 % pozorovaného součtu čtverců odchylek výstupu od průměru.

    [Výklad ve skriptech · 10.2](../oddil-10-2.md)
