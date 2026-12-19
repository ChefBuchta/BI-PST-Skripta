# Cvičný test 10

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Dvě barvy mozaiky

Do řady pokládáme náhodně tři modré a tři bílé dlaždice.<br>
Každá volba tří modrých pozic ze šesti je stejně pravděpodobná.

**(a) 5 bodů.** Jaká je pravděpodobnost, že se barvy budou po celé délce střídat?

**(b) 5 bodů.** Pokud je první dlaždice modrá, s jakou pravděpodobností jsou modré všechny tři za sebou?

??? proof "Řešení"
    **(a)**

    - Z C(6,3) = 20 možných barevných řad se střídají právě dvě, podle barvy první dlaždice.
    - Pravděpodobnost je **2/20 = 1/10**.

    **(b)**

    - Zbývající dvě modré pozice vybíráme z pěti, tedy máme deset stejně pravděpodobných možností.
    - Souvislá modrá trojice začínající první dlaždicí vyžaduje právě pozice 2 a 3.
    - Podmíněná pravděpodobnost je **1/10**.

    [Výklad ve skriptech · 1.2](../oddil-1-2.md)

## 2. Telefonáty během přestávky

Počet telefonátů během desetiminutové přestávky má Poissonovo rozdělení se střední hodnotou 2.

**(a) 5 bodů.** Určete pravděpodobnost alespoň dvou telefonátů.

**(b) 5 bodů.** Pokud víme, že alespoň jeden telefonát přišel, jaká je podmíněná pravděpodobnost právě dvou?

??? proof "Řešení"
    **(a)**

    - Snáze se počítá doplněk tvořený nula nebo jedním telefonátem.
    - P(N ≥ 2) = 1 − exp(−2)(1 + 2) = **1 − 3 exp(−2) ≈ 0,5940**.

    **(b)**

    - Událost N = 2 už obsahuje podmínku N ≥ 1, takže v čitateli stačí její nepodmíněná pravděpodobnost.
    - P(N = 2 | N ≥ 1) = (2² exp(−2)/2!)/(1 − exp(−2)) = **2/(exp(2) − 1) ≈ 0,3130**.

    [Výklad ve skriptech · 3.7](../oddil-3-7.md)

## 3. Čidlo a jeho kontrolní výstup

X a Z jsou nezávislé se středními hodnotami 5 a 0 a rozptyly 4 a 1.<br>
Kontrolní výstup má tvar Y = 2X + Z.

**(a) 5 bodů.** Spočtěte E(Y), Var(Y) a Cov(X,Y).

**(b) 5 bodů.** Najděte a tak, aby výstup Y − aX byl nekorelovaný s X, a rozhodněte, zda je pak i nezávislý.

??? proof "Řešení"
    **(a)**

    - Linearita dává **E(Y) = 2 · 5 + 0 = 10**.
    - Nezávislost X a Z ruší jejich kovarianci, takže **Var(Y) = 4 · 4 + 1 = 17**.
    - Cov(X,2X + Z) = 2 Var(X) + Cov(X,Z) = **8**.

    **(b)**

    - Cov(X,Y − aX) = 8 − 4a se rovná nule při **a = 2**.
    - Zbytek Y − 2X je přesně Z, který je podle zadání na X **nezávislý**.

    [Výklad ve skriptech · 4.4](../oddil-4-4.md)

## 4. Vzorek zaplnění skříněk

V osmi náhodných dnech bylo večer obsazeno 0, 1, 1, 2, 2, 2, 4 a 4 skříňky.<br>
Empirický p-kvantil definujte jako nejmenší x, kde Fₙ(x) ≥ p.

**(a) 5 bodů.** Určete empirické kvantily pro p = 0,25 a p = 0,875.

**(b) 5 bodů.** Určete Fₙ(2) a porovnejte výběrový průměr s výběrovým mediánem.

??? proof "Řešení"
    **(a)**

    - Hledáme pozorování na pozicích ⌈8 · 0,25⌉ = 2 a ⌈8 · 0,875⌉ = 7 v seřazeném souboru.
    - Pořadí dává **q₀,₂₅ = 1** a **q₀,₈₇₅ = 4**.

    **(b)**

    - Šest z osmi údajů je nejvýše 2, tedy **Fₙ(2) = 0,75**.
    - Průměr je 16/8 = **2** a obě prostřední hodnoty jsou rovněž 2, takže **medián je 2**.

    [Výklad ve skriptech · 6.3](../oddil-6-3.md)

## 5. Kolik vydá dávkovač?

Výrobce deklaruje střední objem 200 ml.<br>
Z 25 nezávislých normálně rozdělených dávek vyšel průměr 198,5 ml a opravená směrodatná odchylka 4 ml.<br>
Pro Studentovo rozdělení s 24 stupni volnosti použijte kvantily q₀,₉₇₅ = 2,064 a q₀,₉₅ = 1,711.

**(a) 5 bodů.** Pomocí 95% intervalu na hladině 5 % prověřte, zda se střední objem liší od deklarace v libovolném směru.

**(b) 5 bodů.** Jak vyjde intervalový test při předem zvolené alternativě, že dávkovač vydává méně než 200 ml?

??? proof "Řešení"
    **(a)**

    - Odhad směrodatné chyby je 4/√25 = 0,8 ml.
    - Při H₀: μ = 200 proti μ ≠ 200 použijeme interval 198,5 ± 2,064 · 0,8 = **(196,849; 200,151) ml** po zaokrouhlení.
    - Deklarace 200 ml leží uvnitř, proto **H₀ nezamítáme**.

    **(b)**

    - Pro H₀: μ ≥ 200 proti H₁: μ < 200 použijeme na téže hladině jednostrannou horní mez.
    - Horní mez je 198,5 + 1,711 · 0,8 ≈ **199,869 ml**, tedy celý interval leží pod 200.
    - **H₀ zamítáme**; při předem určeném směru připadá všech 5 % na jediný chvost.

    [Výklad ve skriptech · 8.2](../oddil-8-2.md)

## 6. Doba řezání podle délky řezu

V osmi nezávislých zakázkách sledujeme délku řezu x v metrech a čas y v minutách.<br>
Předpokládejte model Yᵢ = β₀ + β₁xᵢ + εᵢ s pevně danými délkami a nezávislými normálními chybami se střední hodnotou 0 a stejným neznámým rozptylem.<br>
Výběrové průměry jsou x̄ = 6 a ȳ = 18.<br>
Centrované součty jsou Sₓₓ = Σ(xᵢ − x̄)² = 40, Sᵧᵧ = Σ(yᵢ − ȳ)² = 120 a Sₓᵧ = Σ(xᵢ − x̄)(yᵢ − ȳ) = 60.<br>
Pro Studentovo rozdělení se šesti stupni volnosti použijte q₀,₉₇₅ ≈ 2,447.

**(a) 3 body.** Odhadněte regresní přímku času podle délky a interpretujte směrnici.

**(b) 2 body.** Jaký střední čas odhaduje model pro osmimetrový řez?

**(c) 5 bodů.** Sestrojte oboustranný 95% interval spolehlivosti pro směrnici a použijte ho k testu nulové směrnice proti oboustranné alternativě na hladině 5 %.

??? proof "Řešení"
    **(a)**

    - Protože odhadujeme čas podle délky, ve jmenovateli vzorce pro směrnici je součet čtverců odchylek délek.
    - Směrnice b₁ = Sₓᵧ/Sₓₓ = 60/40 = 1,5 znamená odhadované prodloužení středního času o 1,5 minuty na další metr.
    - Přímka prochází bodem (x̄,ȳ), takže b₀ = 18 − 1,5 · 6 = 9 a **ŷ = 9 + 1,5x**.

    **(b)**

    - Při x = 8 dostáváme **9 + 1,5 · 8 = 21 minut**.

    **(c)**

    - K nejistotě směrnice potřebujeme část kolísání časů, kterou přímka nevysvětlila.
    - Reziduální součet čtverců je SSE = Sᵧᵧ − b₁Sₓᵧ = 120 − 1,5 · 60 = 30.
    - Odhadli jsme dva koeficienty, takže reziduální rozptyl odhadneme jako 30/(8 − 2) = 5 min².
    - Směrodatná chyba směrnice je √(5/40) ≈ 0,354 min/m.
    - Oboustranný 95% interval je **1,5 ± 2,447 · √(5/40) ≈ (0,635; 2,365) min/m**.
    - Testujeme H₀: β₁ = 0 proti H₁: β₁ ≠ 0.
    - Nula v intervalu neleží, takže **H₀ zamítáme** a data podporují kladnou lineární závislost středního času na délce řezu.

    [Výklad ve skriptech · Regresní model](../oddil-10-2.md)
