# Cvičný test 3

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Kontrola míst v sále

V sále je deset řad a právě tři mají poškozené osvětlení.<br>
Technik vybere rovnoměrně čtyři různé řady.

**(a) 5 bodů.** Jaká je pravděpodobnost, že najde právě dvě poškozené řady?

**(b) 5 bodů.** Jaká je pravděpodobnost, že najde alespoň jednu?

??? proof "Řešení"
    **(a)**

    - Všechny čtveřice mají stejnou pravděpodobnost a pořadí kontrol nehraje roli.
    - Vybereme dvě řady ze tří poškozených a dvě ze sedmi zbývajících.
    - P = C(3,2) · C(7,2)/C(10,4) = 63/210 = **0,30**.

    **(b)**

    - Výhodnější je spočítat doplněk, kdy všechny čtyři řady pocházejí ze sedmi nepoškozených.
    - P = 1 − C(7,4)/C(10,4) = 1 − 35/210 = **5/6**.

    [Výklad ve skriptech · 1.1](../oddil-1-1.md)

## 2. Čekání na uvolnění dráhy

Doba čekání X v minutách má hustotu f(x) = c(4 − x) na intervalu [0,4], jinde je hustota nulová.

**(a) 4 body.** Najděte c a určete distribuční funkci na celé reálné ose.

**(b) 3 body.** Kolik minut stačí vyhradit, má-li čekání v 75 % případů skončit do této doby?

**(c) 3 body.** Určete střední dobu čekání.

??? proof "Řešení"
    **(a)**

    - Celková plocha pod hustotou musí být 1.
    - Integrál výrazu 4 − x od 0 do 4 je 8, proto **c = 1/8**.
    - Pro 0 ≤ x ≤ 4 integrujeme hustotu od 0 do x a dostaneme **F(x) = x/2 − x²/16**.
    - Pro x < 0 platí F(x) = 0 a pro x > 4 platí F(x) = 1.

    **(b)**

    - Hledáme 75% kvantil, tedy řešení F(x) = 0,75 na nosiči.
    - Po úpravě vyjde (4 − x)² = 4 a podmínce 0 ≤ x ≤ 4 vyhovuje **x = 2 minuty**.

    **(c)**

    - Střední hodnotu počítáme vážením každé doby její hustotou.
    - E(X) = ∫₀⁴ x(4 − x)/8 dx = [x²/4 − x³/24]₀⁴ = **4/3 minuty**.
    - Výsledek leží pod středem intervalu, jak odpovídá hustotě zvýhodňující kratší čekání.

    [Výklad ve skriptech · Spojité náhodné veličiny](../oddil-3-3.md)

## 3. Dva senzory v jedné skříni

Dva senzory měří stejnou pevnou teplotu θ a jejich chyby X, Y mají nulové střední hodnoty.<br>
Platí Var(X) = 4, Var(Y) = 9 a Cov(X,Y) = 1 ve čtverečních stupních.

**(a) 5 bodů.** Určete korelaci a rozptyl chyby prostého průměru obou měření.

**(b) 5 bodů.** Jakou váhu w prvního senzoru zvolit, aby vážený průměr s vahami w a 1 − w měl nejmenší rozptyl?

??? proof "Řešení"
    **(a)**

    - Korelace je kovariance dělená součinem směrodatných odchylek, tedy **1/(2 · 3) = 1/6**.
    - Chyba průměru je (X + Y)/2 a její rozptyl je **(4 + 9 + 2 · 1)/4 = 3,75**.

    **(b)**

    - Obě chyby mají nulovou střední hodnotu, takže libovolná taková kombinace zachová střední hodnotu měření θ.
    - Rozptyl chyby je 4w² + 9(1 − w)² + 2w(1 − w) = 11w² − 16w + 9.
    - Kvadratická funkce je konvexní a derivace 22w − 16 mizí při **w = 8/11**, takže druhému senzoru připadne váha 3/11.

    [Výklad ve skriptech · 4.4](../oddil-4-4.md)

## 4. Chybějící obálky

Každá z 200 zásilek obsahuje vratnou obálku nezávisle s pravděpodobností 0,8.<br>
Pro normální aproximaci použijte Φ(1,326) ≈ 0,9076.

**(a) 5 bodů.** Určete střední hodnotu a směrodatnou odchylku počtu zásilek bez obálky.

**(b) 5 bodů.** Odhadněte pravděpodobnost alespoň 48 chybějících obálek pomocí CLV s korekcí na spojitost.

??? proof "Řešení"
    **(a)**

    - Indikátor chybějící obálky má pravděpodobnost 0,2, takže součet K má rozdělení Bin(200,0,2).
    - E(K) = **40** a směrodatná odchylka je **√32 ≈ 5,657**.

    **(b)**

    - Sloupec pro počet 48 začíná při normální aproximaci na hranici 47,5.
    - Standardizovaná hranice je (47,5 − 40)/√32 ≈ 1,326.
    - Pravý chvost má přibližně pravděpodobnost **1 − 0,9076 = 0,0924**.

    [Výklad ve skriptech · 5.4](../oddil-5-4.md)

## 5. Rovnoměrnost dávkování

U 12 nezávislých normálně rozdělených dávek je opravený výběrový rozptyl 2,25 g².<br>
Za vyhovující se považuje rozptyl nejvýše 1 g².<br>
Pro rozdělení χ² s 11 stupni volnosti použijte q₀,₉₅ = 19,675.

**(a) 5 bodů.** Sestrojte dolní jednostrannou 95% mez pro rozptyl.

**(b) 5 bodů.** Otestujte na hladině 5 %, zda skutečný rozptyl překračuje přípustnou mez.

??? proof "Řešení"
    **(a)**

    - U normálního výběru má (n − 1)S²/σ² rozdělení χ² s 11 stupni volnosti.
    - Vyjádřením σ² z horní kvantilové meze pro tuto veličinu dostaneme dolní mez L = 11 · 2,25/19,675 ≈ **1,258 g²**.
    - Jednostranný interval pro σ² je **(1,258; +∞) g²**.

    **(b)**

    - H₀: σ² ≤ 1 porovnáme s alternativou σ² > 1.
    - Všechny hodnoty v intervalu jsou větší než jedna, proto **H₀ zamítáme**.
    - Pro směrodatnou odchylku tomu odpovídá dolní mez √1,258 ≈ 1,122 g.

    [Výklad ve skriptech · 8.3](../oddil-8-3.md)

## 6. Šířka intervalu měření

Pozorování 2, 4, 6 a 8 pocházejí z rovnoměrného rozdělení na [m − h,m + h] s neznámým středem m a neznámou pološířkou h > 0.<br>
Pro toto rozdělení platí E(X) = m a Var(X) = h²/3.

**(a) 5 bodů.** Odvoďte momentové odhady m a h z prvních dvou obecných momentů.

**(b) 5 bodů.** Vypočtěte oba odhady a odhadnuté krajní hodnoty.

??? proof "Řešení"
    **(a)**

    - První rovnice je m = x̄, druhá je m² + h²/3 = Σxᵢ²/n.
    - Odečtením čtverce první rovnice dostaneme **m̂ = x̄**, **ĥ = √(3 · (Σxᵢ²/n − x̄²))**.
    - Druhý výběrový moment zde dělíme n, protože napodobujeme populační očekávání X².

    **(b)**

    - x̄ = 5 a Σxᵢ²/n = (4 + 16 + 36 + 64)/4 = 30.
    - Odhady jsou **m̂ = 5** a **ĥ = √15 ≈ 3,873**.
    - Odhadnuté krajní hodnoty jsou přibližně **1,127 a 8,873**.

    [Výklad ve skriptech · 7.3](../oddil-7-3.md)
