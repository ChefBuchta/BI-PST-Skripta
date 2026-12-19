# Cvičný test 5

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Kde se ztratil lístek?

Lístek byl před hledáním se stejnou pravděpodobností v jedné ze tří zásuvek.<br>
První zásuvku jsme prohledali jednou a lístek nenašli.<br>
Pokud tam lístek je, při jednom hledání ho najdeme s pravděpodobností 0,8.

**(a) 5 bodů.** Jaká je nyní pravděpodobnost, že lístek přesto leží v první zásuvce?

**(b) 5 bodů.** Kterou zásuvku zvolit pro druhý pokus se stejnou úspěšností, jsou-li hledání při daném umístění nezávislá?

??? proof "Řešení"
    **(a)**

    - Neúspěšné hledání má pravděpodobnost 0,2 při umístění v první zásuvce a 1 při umístění jinde.
    - Celková pravděpodobnost neúspěchu je (1/3) · 0,2 + (2/3) · 1 = 11/15.
    - Bayesova věta dává (1/3) · 0,2 /(11/15) = **1/11**.

    **(b)**

    - Zbylá pravděpodobnost 10/11 se symetricky dělí mezi druhou a třetí zásuvku.
    - Při další kontrole první zásuvky je šance na úspěch 0,8/11, u každé dosud neprohledané 0,8 · 5/11.
    - Zvolíme **druhou nebo třetí zásuvku**, obě dávají pravděpodobnost nálezu **4/11**.

    [Výklad ve skriptech · 2.1](../oddil-2-1.md)

## 2. Náhodná vzdálenost od středu

Poloha vozíku X je rovnoměrná na úsečce od −2 do 2 metrů.<br>
Označme Y = X².

**(a) 5 bodů.** Určete distribuční funkci Y na celé reálné ose.

**(b) 5 bodů.** Určete hustotu Y a medián.

??? proof "Řešení"
    **(a)**

    - Pro 0 ≤ y ≤ 4 má událost X² ≤ y tvar −√y ≤ X ≤ √y.
    - Poměr délky tohoto úseku k celé délce je **Fᵧ(y) = √y/2**.
    - Pod nulou je distribuční funkce 0 a od hodnoty 4 je 1.

    **(b)**

    - Derivováním uvnitř nosiče získáme **fᵧ(y) = 1/(4√y)** pro 0 < y < 4, jinde lze položit 0.
    - Medián m splňuje √m/2 = 1/2, tedy **m = 1 m²**.

    [Výklad ve skriptech · 3.4](../oddil-3-4.md)

## 3. Nulová korelace v kalibrační tabulce

X nabývá hodnot −1, 0 a 1 se stejnou pravděpodobností.<br>
Druhý údaj je Y = X².

**(a) 5 bodů.** Určete rozdělení Y a Cov(X,Y).

**(b) 5 bodů.** Ověřte nezávislost a určete rozdělení X při Y = 1.

??? proof "Řešení"
    **(a)**

    - P(Y = 0) = **1/3** a P(Y = 1) = **2/3**, protože obě krajní hodnoty X dávají stejný čtverec.
    - Symetrie dává E(X) = E(X³) = 0, takže Cov(X,Y) = E(X³) − E(X)E(X²) = **0**.

    **(b)**

    - P(X = 0, Y = 1) = 0, kdežto součin marginálních pravděpodobností je 2/9, proto jsou veličiny **závislé**.
    - Po podmínění na Y = 1 zbývají pouze hodnoty X = −1 a X = 1, obě s pravděpodobností **1/2**.

    [Výklad ve skriptech · 4.4](../oddil-4-4.md)

## 4. Rezervace času ve studiu

Studio musí postupně zpracovat 64 zvukových stop.<br>
Časy zpracování jsou nezávislé a stejně rozdělené se střední hodnotou 3 minuty a směrodatnou odchylkou 1,5 minuty.<br>
Pro normální aproximaci použijte Φ(1,5) ≈ 0,9332 a q₀,₉₉ ≈ 2,326 pro N(0,1).

**(a) 3 body.** Určete střední hodnotu a směrodatnou odchylku celkového času S.

**(b) 4 body.** Pomocí centrální limitní věty odhadněte pravděpodobnost překročení 210 minut.

**(c) 3 body.** Kolik celých minut má studio rezervovat, aby podle stejné aproximace stihlo práci s pravděpodobností alespoň 99 %?

??? proof "Řešení"
    **(a)**

    - Celkový čas je součtem časů všech stop, proto E(S) = 64 · 3 = **192 minut**.
    - Díky nezávislosti se sčítají rozptyly, takže Var(S) = 64 · 1,5² = 144 min² a směrodatná odchylka je **12 minut**.

    **(b)**

    - CLV dovoluje aproximovat rozdělení (S − 192)/12 standardním normálním rozdělením.
    - Hranice 210 leží (210 − 192)/12 = 1,5 směrodatné odchylky nad průměrem.
    - Hledáme pravý chvost, tedy P(S > 210) ≈ 1 − Φ(1,5) ≈ **6,68 %**.

    **(c)**

    - Tentokrát známe pravděpodobnost a hledáme odpovídající čas, proto použijeme kvantil.
    - Hranice vychází 192 + 2,326 · 12 ≈ 219,91 minuty.
    - Zaokrouhlení nahoru dává **220 minut** podle požadované aproximace.

    [Výklad ve skriptech · Centrální limitní věta](../oddil-5-4.md)

## 5. Podíl včas odeslaných vyúčtování

Z 500 nezávisle vybraných vyúčtování bylo 465 odesláno včas.<br>
Pro velkovýběrový interval použijte normální aproximaci se směrodatnou chybou √(p̂(1 − p̂)/n) a q₀,₉₅ = 1,645.

**(a) 5 bodů.** Určete dolní jednostrannou přibližnou 95% mez pro podíl p.

**(b) 5 bodů.** Pomocí intervalu prověřte na hladině 5 % tvrzení, že včas odchází více než 90 % vyúčtování.

??? proof "Řešení"
    **(a)**

    - Odhad podílu je p̂ = 465/500 = 0,93 a ve výběru máme 465 úspěchů i 35 neúspěchů.
    - Směrodatná chyba je √(0,93 · 0,07/500) ≈ 0,01141.
    - Dolní mez vychází 0,93 − 1,645 · 0,01141 ≈ **0,9112**.

    **(b)**

    - H₀: p ≤ 0,90 a H₁: p > 0,90 vyžadují dolní mez.
    - Po omezení na přípustné parametry je interval přibližně (0,9112; 1], celý nad 0,90.
    - **H₀ zamítáme** v rámci požadované velkovýběrové aproximace.

    [Výklad ve skriptech · 9.4](../oddil-9-4.md)

## 6. Průměrná a jednotlivá doba obsluhy

V klasickém lineárním modelu s nezávislými normálními chybami stejného rozptylu odhadujeme čas obsluhy y v minutách podle počtu položek x.<br>
Z deseti měření vyšla přímka ŷ = 2 + 0,5x, reziduální směrodatná odchylka s = 1,5 minuty, x̄ = 8 a Σ(xᵢ − x̄)² = 90.<br>
Pro Studentovo rozdělení s osmi stupni volnosti použijte q₀,₉₇₅ = 2,306.

**(a) 5 bodů.** Určete 95% interval pro střední dobu obsluhy při osmi položkách.

**(b) 5 bodů.** Určete 95% predikční interval pro jednoho dalšího nezávislého zákazníka s osmi položkami a vysvětlete jeho šířku.

??? proof "Řešení"
    **(a)**

    - Odhad střední doby je 2 + 0,5 · 8 = 6 minut.
    - Protože předpovídáme při x = x̄, člen (x − x̄)²/Sₓₓ je nulový a směrodatná chyba odhadu průměru je s/√10.
    - Interval je 6 ± 2,306 · 1,5/√10 ≈ **(4,91; 7,09) minuty**.

    **(b)**

    - K nejistotě odhadu průměru přibývá náhodná chyba jednotlivého zákazníka.
    - Ve směrodatné chybě se proto přičte jednička pod odmocninu a interval je 6 ± 2,306 · 1,5√(1 + 1/10).
    - Výsledek **(2,37; 9,63) minuty** je širší, i když bodová předpověď je stejná.

    [Výklad ve skriptech · 10.2](../oddil-10-2.md)
