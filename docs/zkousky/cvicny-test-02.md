# Cvičný test 2

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Zpožděné zásilky

Ze všech zásilek přichází 60 % přes depo A, 30 % přes B a 10 % přes C.<br>
V depu A se zpozdí 5 % jeho zásilek, v depu B 10 % a v depu C 40 %.

**(a) 3 body.** S jakou pravděpodobností se náhodně vybraná zásilka zpozdí?

**(b) 4 body.** Zásilka se zpozdila.<br>
Jaká je pravděpodobnost, že šla přes depo C?

**(c) 3 body.** Jsou průchod depem A a zpoždění nezávislé jevy?

??? proof "Řešení"
    **(a)**

    - Depa tvoří rozklad všech zásilek, takže příspěvek každého depa získáme vynásobením jeho podílu četností zpoždění uvnitř depa.
    - P(Z) = 0,60 · 0,05 + 0,30 · 0,10 + 0,10 · 0,40 = **0,10**.

    **(b)**

    - Ze 100 zásilek očekáváme přibližně 10 zpožděných, z toho 4 z depa C.
    - Bayesova věta dává P(C | Z) = P(C ∩ Z)/P(Z) = 0,04/0,10 = **0,40**.

    **(c)**

    - Při nezávislosti by znalost depa A ponechala pravděpodobnost zpoždění na celkových 10 %.
    - Protože P(Z | A) = 0,05 a P(Z) = 0,10, jevy **jsou závislé**.

    [Výklad ve skriptech · Podmíněná pravděpodobnost](../oddil-2-1.md)

## 2. Účtování podle délky hovoru

Délka hovoru U je rovnoměrná na (0,10) minutách.<br>
Za hovor do dvou minut je cena C nulová, za hovor nad dvě až šest minut je cena 4 Kč a nad šest minut 9 Kč.

**(a) 5 bodů.** Určete rozdělení ceny a její distribuční funkci.

**(b) 5 bodů.** Určete očekávanou cenu a její směrodatnou odchylku.

??? proof "Řešení"
    **(a)**

    - Pravděpodobnosti jsou úměrné délkám tří intervalů: P(C = 0) = 0,2, P(C = 4) = 0,4 a P(C = 9) = 0,4.
    - F(c) postupně nabývá hodnot **0, 0,2, 0,6 a 1** na intervalech c < 0, 0 ≤ c < 4, 4 ≤ c < 9 a c ≥ 9.

    **(b)**

    - E(C) = 4 · 0,4 + 9 · 0,4 = **5,2 Kč**.
    - E(C²) = 16 · 0,4 + 81 · 0,4 = 38,8 Kč².
    - Směrodatná odchylka je √(38,8 − 5,2²) = **√11,76 ≈ 3,43 Kč**.

    [Výklad ve skriptech · 3.4](../oddil-3-4.md)

## 3. Součet dvou zpoždění

Zpoždění dvou navazujících operací X a Y jsou nezávislá a rovnoměrná na (0,1) minuty.<br>
Označme S = X + Y.

**(a) 5 bodů.** Odvoďte hustotu S.

**(b) 5 bodů.** Určete P(S > 1,5) a střední hodnotu S.

??? proof "Řešení"
    **(a)**

    - V konvoluci integrujeme součin dvou jednotkových hustot jen tam, kde zároveň 0 < x < 1 a 0 < s − x < 1.
    - Přípustné x leží mezi max(0,s − 1) a min(1,s), hodnotou integrálu je délka tohoto průniku.
    - Hustota je **s pro 0 < s ≤ 1, 2 − s pro 1 < s < 2 a nula jinde**.

    **(b)**

    - Pravoúhlý trojúhelník pod hustotou od 1,5 do 2 má základnu i výšku 0,5, tedy **P(S > 1,5) = 1/8**.
    - Linearita dává **E(S) = 1/2 + 1/2 = 1 minuta**.

    [Výklad ve skriptech · 4.3](../oddil-4-3.md)

## 4. Kolísání průměrné spotřeby

Spotřeby za jednotlivé dny jsou nezávislé a stejně rozdělené s průměrem 50 a rozptylem 36.<br>
Tvar rozdělení neznáme.

**(a) 5 bodů.** Použijte Čebyševovu nerovnost k hornímu odhadu P(|X̄ − 50| ≥ 3) při n = 16 dnech.

**(b) 5 bodů.** Kolik dní podle téže nerovnosti stačí k záruce, že odchylka bude menší než 3 s pravděpodobností alespoň 0,95?

??? proof "Řešení"
    **(a)**

    - Rozptyl průměru je 36/16, protože v součtu se rozptyly nezávislých dní sčítají.
    - Čebyševova nerovnost dává P(|X̄ − 50| ≥ 3) ≤ (36/16)/3² = **1/4**.

    **(b)**

    - Horní mez pro opačný jev je pro obecné n rovna 36/(9n) = 4/n.
    - Z podmínky 4/n ≤ 0,05 dostaneme **n ≥ 80**.
    - Jde o postačující počet bez předpokladu normality, takže skutečný potřebný počet může být menší.

    [Výklad ve skriptech · 5.2](../oddil-5-2.md)

## 5. Spotřeba barvy po úpravě

U 16 nezávislých normálně rozdělených spotřeb barvy je průměr 47 ml a opravená směrodatná odchylka 6 ml.<br>
Výrobce chce doložit pokles střední spotřeby pod 50 ml.<br>
Pro Studentovo rozdělení s 15 stupni volnosti použijte q₀,₉₅ = 1,753.

**(a) 5 bodů.** Určete jednostrannou horní 95% mez pro střední spotřebu.

**(b) 5 bodů.** Rozhodněte na hladině 5 % pomocí tohoto intervalu a vysvětlete, proč nelze stejný výsledek vztáhnout na každý jednotlivý kus.

??? proof "Řešení"
    **(a)**

    - K doložení poklesu potřebujeme shora omezit všechny hodnoty μ slučitelné s měřeními.
    - Horní mez je U = 47 + 1,753 · 6/√16 = **49,630 ml** a interval je (−∞; U).

    **(b)**

    - Testujeme H₀: μ ≥ 50 proti H₁: μ < 50.
    - Horní mez leží pod 50, tedy interval nemá s H₀ společnou hodnotu a **H₀ zamítáme**.
    - Mez popisuje střední spotřebu celé výroby; jednotlivá spotřeba navíc kolísá kolem tohoto středu.

    [Výklad ve skriptech · 9.3](../oddil-9-3.md)

## 6. Intervaly mezi servisními požadavky

Pět nezávislých dob mezi požadavky má exponenciální rozdělení s hustotou λ exp(−λx) pro x ≥ 0, kde λ > 0.<br>
Pozorované doby jsou 1, 2, 2, 3 a 2 hodiny.

**(a) 5 bodů.** Odvoďte maximálně věrohodný odhad intenzity λ a vypočtěte jej.

**(b) 5 bodů.** Jak vyjde momentový odhad λ a jak odhadnete pravděpodobnost čekání delšího než tři hodiny?

??? proof "Řešení"
    **(a)**

    - Pro součet dob 10 hodin je log-věrohodnost ℓ(λ) = 5 ln λ − 10λ.
    - Z rovnice 5/λ − 10 = 0 vychází **λ̂ = 0,5 za hodinu**.
    - Druhá derivace −5/λ² je záporná pro každé λ > 0, takže kandidát je globální maximum.

    **(b)**

    - Střední čekací doba je 1/λ, takže rovnice 1/λ = x̄ = 2 dává stejný odhad **0,5 za hodinu**.
    - Dosazením do pravděpodobnosti přežití získáme **exp(−0,5 · 3) ≈ 0,2231**.

    [Výklad ve skriptech · 7.4](../oddil-7-4.md)
