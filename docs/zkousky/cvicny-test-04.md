# Cvičný test 4

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Dvě hlasování

Z účastníků semináře podpořilo návrh A 55 %, návrh B 45 % a oba návrhy 25 %.<br>
Vybereme náhodně jednoho účastníka.

**(a) 5 bodů.** S jakou pravděpodobností podpořil právě jeden návrh?

**(b) 5 bodů.** Jsou podpory návrhů nezávislé a jaká je pravděpodobnost podpory B mezi příznivci A?

??? proof "Řešení"
    **(a)**

    - Pouze A podpořilo 55 − 25 = 30 % a pouze B podpořilo 45 − 25 = 20 %.
    - Tyto možnosti se vylučují, takže výsledkem je **50 %**.

    **(b)**

    - Nezávislost by vyžadovala P(A ∩ B) = 0,55 · 0,45 = 0,2475.
    - Skutečný průnik má pravděpodobnost 0,25, takže při zadaných přesných podílech jsou jevy **závislé**.
    - Po omezení na příznivce A vyjde P(B | A) = 0,25/0,55 = **5/11**.

    [Výklad ve skriptech · 1.3](../oddil-1-3.md)

## 2. Životnost dvou součástek

Dvě nezávislé součástky mají exponenciální životnosti s intenzitami 0,02 a 0,03 za hodinu.<br>
Sériový přístroj se zastaví při první poruše.

**(a) 5 bodů.** Odvoďte pravděpodobnost, že přístroj poběží déle než t hodin, a jeho střední životnost.

**(b) 5 bodů.** Přístroj už běží deset hodin: s jakou pravděpodobností vydrží dalších pět?

??? proof "Řešení"
    **(a)**

    - Dobu t ≥ 0 musí překonat obě součástky.
    - Díky nezávislosti je P(T > t) = exp(−0,02t) exp(−0,03t) = **exp(−0,05t)**.
    - Minimum má exponenciální rozdělení s intenzitou 0,05, takže **E(T) = 20 hodin**.

    **(b)**

    - Hledáme P(T > 15 | T > 10) = P(T > 15)/P(T > 10).
    - Po zkrácení zbude exp(−0,05 · 5) = **0,7788**; exponenciální životnost nemá paměť.

    [Výklad ve skriptech · 3.8](../oddil-3-8.md)

## 3. Dva časy v záznamu

Časy prvního a druhého signálu v sekundách označíme X a Y.<br>
Sdružená hustota je f(x,y) = 1/2 pro 0 < x < y < 2 a nula jinde.

**(a) 4 body.** Určete obě marginální hustoty a rozhodněte o nezávislosti.

**(b) 3 body.** Najděte E(X | Y = y) pro 0 < y < 2.

**(c) 3 body.** Jaká je pravděpodobnost, že mezi signály uplyne více než půl sekundy?

??? proof "Řešení"
    **(a)**

    - Pro pevné x probíhá druhý čas od x do 2, takže **fₓ(x) = (2 − x)/2** na (0,2).
    - Pro pevné y probíhá první čas od 0 do y, takže **fᵧ(y) = y/2** na (0,2).
    - Mimo uvedený interval jsou obě marginální hustoty nulové.
    - V oblasti 0 < y < x < 2 je součin marginál kladný, ale sdružená hustota je nulová, proto **X a Y jsou závislé**.

    **(b)**

    - Podmíněnou hustotu dostaneme jako f(x,y)/fᵧ(y) = 1/y pro 0 < x < y.
    - To je rovnoměrné rozdělení na (0,y), jehož středem je **E(X | Y = y) = y/2**.

    **(c)**

    - Protože je hustota na trojúhelníku konstantní, můžeme použít poměr ploch.
    - Původní trojúhelník má odvěsny délky 2, zatímco oblast nad přímkou y = x + 0,5 má odvěsny délky 1,5.
    - P(Y − X > 0,5) = (1,5/2)² = **9/16**.

    [Výklad ve skriptech · Spojité náhodné vektory](../oddil-4-2.md)

## 4. Jak často se chyba opakuje?

Při každé nezávislé kontrole se stejnou pravděpodobností p zaznamenáme buď chybu, nebo úspěch.<br>
Po n kontrolách odhadujeme p podílem zaznamenaných chyb.

**(a) 5 bodů.** Určete střední hodnotu a rozptyl odhadu a vysvětlete jeho konzistenci.

**(b) 5 bodů.** Kolik kontrol podle Čebyševovy nerovnosti stačí, aby chyba odhadu byla menší než 0,1 s pravděpodobností alespoň 90 % pro každé p?

??? proof "Řešení"
    **(a)**

    - Podíl je průměrem n indikátorů, proto **E(p̂) = p** a **Var(p̂) = p(1 − p)/n**.
    - Pro každou pevnou toleranci ε > 0 je pravděpodobnost odchylky alespoň ε podle Čebyševa nejvýše p(1 − p)/(nε²).
    - Tato mez jde k nule, čímž je prokázána **konvergence v pravděpodobnosti k p**.

    **(b)**

    - Největší možný součin p(1 − p) je 1/4, nastává při p = 1/2.
    - Požadujeme 1/(4n · 0,1²) ≤ 0,1, odkud vychází **n ≥ 250**.

    [Výklad ve skriptech · 5.3](../oddil-5-3.md)

## 5. Liší se výdrž dvou materiálů?

Dvě nezávislé skupiny po deseti výrobcích mají normálně rozdělené výdrže se stejným neznámým rozptylem.<br>
Materiál A má průměr 42 hodin a materiál B 39 hodin.<br>
Opravené výběrové rozptyly jsou 9 a 16 h².<br>
Pro Studentovo rozdělení s 18 stupni volnosti použijte q₀,₉₅ = 1,734.

**(a) 5 bodů.** Vypočtěte sdružený odhad rozptylu a dolní jednostrannou 95% mez pro rozdíl μₐ − μᵦ.

**(b) 5 bodů.** Podporují data na hladině 5 % tvrzení o delší střední výdrži A a podporují též zlepšení o více než jednu hodinu?

??? proof "Řešení"
    **(a)**

    - Součet čtverců odchylek obou skupin je 9 · 9 + 9 · 16 a celkem zbývá 18 stupňů volnosti.
    - Sdružený rozptyl je **12,5 h²** a směrodatná chyba rozdílu je √(12,5 · (1/10 + 1/10)) = √2,5 h.
    - Dolní mez je 3 − 1,734√2,5 ≈ **0,258 h**.

    **(b)**

    - Pro H₀: μₐ − μᵦ ≤ 0 leží celý interval (0,258; +∞) nad nulou, takže **H₀ zamítáme** ve prospěch delší výdrže A.
    - Při H₀: μₐ − μᵦ ≤ 1 se interval s nulovou hypotézou překrývá.
    - **Zlepšení o více než jednu hodinu neprokážeme**, ačkoli bodový odhad rozdílu je 3 h.

    [Výklad ve skriptech · 9.6](../oddil-9-6.md)

## 6. Dva odhady stejné veličiny

Dva přístroje dávají nezávislé nestranné odhady A a B téže hodnoty θ.<br>
Jejich rozptyly jsou 1 a 4.<br>
Z naměřených hodnot a = 12 a b = 15 chceme sestavit odhad T = wA + (1 − w)B.

**(a) 5 bodů.** Pro která w je T nestranný a jak závisí jeho rozptyl na w?

**(b) 5 bodů.** Najděte nejpřesnější takový odhad podle rozptylu a porovnejte jej s prostým průměrem.

??? proof "Řešení"
    **(a)**

    - Z linearity E(T) = wθ + (1 − w)θ = θ, takže nestrannost platí **pro každé w**.
    - Díky nezávislosti se ve směsi rozptylů neuplatní kovariance a dostaneme **Var(T) = w² + 4(1 − w)²**.

    **(b)**

    - Derivace rozptylu 10w − 8 mizí při **w = 0,8** a druhá derivace je kladná.
    - Naměřený odhad je **0,8 · 12 + 0,2 · 15 = 12,6** a jeho rozptyl je **0,8**.
    - Prostý průměr má rozptyl (1 + 4)/4 = 1,25, takže větší váha přesnějšího přístroje zde pomáhá.

    [Výklad ve skriptech · 7.2](../oddil-7-2.md)
