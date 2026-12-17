<a class="source-page" id="strana-96" href="assets/BI-PST-Textbook.pdf#page=96">Strana 96</a>

# 5 Limitní věty {#section-5}

<p>Doposud jsme studovali <em>jednotlivé</em> náhodné <em>veličiny</em> <em>a</em> <em>vektory</em>. Nyní se zaměříme na chování <em>posloupností</em> náhodných veličin, které vznikly na základě opakovaného provádění experimentu. Naším cílem je studovat vlastnosti tohoto náhodného experimentu na základě jeho opakování.</p>

<p>Hlavní otázkou je, zda a jak se odhady vlastností experimentu zlepšují s nárůstem jeho opakování. Hlavními výsledky jsou zde zákon velkých čísel a centrální limitní věta, které popisují vlastnosti průměru napozorovaných hodnot, který slouží jako základní odhad střední hodnoty náhodné veličiny.</p>

## 5.1 Odhadování vlastností experimentu {#subsection-5-1}

<p>Experiment v tomto případě popisujeme pomocí rozdělení výsledné náhodné veličiny a sna&shy;žíme se odhadnout buď celé její rozdělení, nebo alespoň některé jeho parametry. Ze začátku se omezíme na odhady střední hodnoty, rozptylu a dalších momentů.</p>

<p>Odhadovat celé rozdělení je nepoměrně složitější, proto se mu budeme věnovat později. Použít můžeme empirické distribuční funkce, histogramu, jádrového odhadu hustoty, apod. Pokud známe typ rozdělení, stačí často odhadnout jeho parametry. Např. pro exponenciální rozdělení Exp(<em>λ</em>) odhadujeme parametr <em>λ</em>. V případě diskrétního rozdělení můžeme odhado&shy;vat pravděpodobnosti jeho jednotlivých hodnot jebo elemetárních jevů. Např. u hodu mincí obvykle stačí odhadnout P(Hlava). Některé z těchto postupů si popíšeme v druhé části kurzu a v magisterském studiu.</p>

### 5.1.1 Odhadování střední hodnoty {#subsubsection-5-1-1}

<p>Nejprve se budeme zabývat vlivem počtu opakování experimentu na intuitivně přirozený odhad střední hodnoty. Odvození tohoto odhadu si uvedeme později. Konkrétně nám jde především o (aritmetický) <em>průměr</em></p>

<div class="facsimile" style="width:23.986em" data-crop="96,235,1466,1020,1737" data-label-masks=""><img src="assets/sazba/p096-235-1466.webp" loading="lazy" width="785" height="271" alt=""><span class="transcript">n X ¯Xn = 1 Xi, n i=1 případně součet n X Sn = Xi, i=1</span></div>

<p>kde <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> jsou <em>nezávislé</em> náhodné <em>veličiny</em> se <em>stejným</em> <em>rozdělením</em>. Značení: <em>i.i.d.</em> – <em>in&shy;</em><em>dependent</em> <em>and</em> <em>identically</em> <em>distributed</em>. <em>Limitní</em> <em>věty</em> hovoří o chování <sup>¯</sup><em>X</em><sub><em>n</em></sub> případně <em>S</em><sub><em>n</em></sub> v limitě při <em>n</em> → ∞.</p>

## 5.2 Základní nerovnosti pro důkaz slabého zákona velkých čísel {#subsection-5-2}

### 5.2.1 Markovova nerovnost {#subsubsection-5-2-1}

<p>Nejprve si odvodíme první důležitou nerovnost:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 5.2</p>

<div class="facsimile" style="width:40.914em" data-crop="96,235,2107,1574,2269" data-label-masks="7,3,142,35"><img src="assets/sazba/p096-235-2107.webp" loading="lazy" width="1339" height="162" alt=""><span class="transcript">(– Markovova nerovnost). Nechť X je náhodná veličina s konečnou střední hodnotou. Potom platí P(|X| ≥a) ≤E |X| a pro každé a &gt; 0.</span></div>

<a class="source-page" id="strana-97" href="assets/BI-PST-Textbook.pdf#page=97">Strana 97</a>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="97,235,333,1574,568" data-label-masks="8,10,105,43"><img src="assets/sazba/p097-235-333.webp" loading="lazy" width="1339" height="235" alt=""><span class="transcript">Označme jev A = {|X| ≥a}. Potom (pro každé ω) platí |X| ≥a1A, kde 1A je indikátor jevu A. Aplikujeme střední hodnotu na obě strany této nerovnosti a dostaneme E |X| ≥a E(1A) = a P(A) = a P(|X| ≥a). Vydělením a dostáváme tvrzení věty.</span></div>

</details>

<p><strong>Markovova</strong> <strong>nerovnost</strong> <strong>–</strong> <strong>příklad</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 5.3</p>

<p>(– čekání na autobus)<strong>.</strong> <em>Nechť</em> <em>doba</em> <em>T</em> <em>čekání</em> <em>na</em> <em>autobus</em> <em>má</em> <em>exponenciální</em> <em>rozdě&shy;</em><em>lení</em> <em>se</em> <em>střední</em> <em>hodnotou</em> 3 <em>minuty.</em> <em>Najděte</em> <em>horní</em> <em>mez</em> <em>pro</em> <em>pravděpodobnost,</em> <em>že</em> <em>budeme</em> <em>čekat</em> <em>déle</em> <em>než</em> 10 <em>minut.</em> <em>Porovnejte</em> <em>odhad</em> <em>se</em> <em>skutečnou</em> <em>pravděpodobností.</em></p>

<p>Protože doba čekání <em>T</em> je nezáporná a tedy <em>T</em> = |<em>T</em>|, z Markovovy nerovnosti získáme</p>

<div class="facsimile" style="width:20.503em" data-crop="97,569,878,1240,968" data-label-masks=""><img src="assets/sazba/p097-569-878.webp" loading="lazy" width="671" height="90" alt=""><span class="transcript">P(T ≥10) = P(|T| ≥10) ≤E |T| 10 = 3 10 = 0.3.</span></div>

<p>Střední hodnota exponenciálně rozdělené náhodné veličiny je E<em> T</em> = 1<em>/λ</em> = 3, tedy parametr <em>λ</em> je roven 1<em>/</em>3. Skutečná pravděpodobnost je pak</p>

<div class="facsimile" style="width:24.292em" data-crop="97,507,1077,1302,1207" data-label-masks=""><img src="assets/sazba/p097-507-1077.webp" loading="lazy" width="795" height="130" alt=""><span class="transcript">∞ Z −e−λti∞ 10 = e−1 3 ·10 .= 0.036. h 10 λe−λtdt = P(T ≥10) =</span></div>

<p>Vidíme, že Markovova nerovnost poskytuje snadný způsob získání horní meze pro pravděpo&shy;dobnost týkající se chvostu rozdělení.</p>

</div>

### 5.2.2 Čebyševova nerovnost {#subsubsection-5-2-2}

<p>Z Markovovy nerovnosti plyne Čebyševova nerovnost:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 5.4</p>

<p>(– Čebyševova nerovnost)<strong>.</strong> <em>Nechť</em><em> X</em> <em>je náhodná veličina s konečnou střední hodnotou</em> <em>a</em> <em>konečným</em> <em>rozptylem.</em> <em>Potom</em> <em>platí</em></p>

<div class="facsimile" style="width:21.114em" data-crop="97,559,1594,1250,1684" data-label-masks=""><img src="assets/sazba/p097-559-1594.webp" loading="lazy" width="691" height="90" alt=""><span class="transcript">P(|X −E X| ≥ϵ) ≤var X ϵ2 pro každé ϵ &gt; 0.</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="97,235,1732,1574,1911" data-label-masks="7,9,105,42"><img src="assets/sazba/p097-235-1732.webp" loading="lazy" width="1339" height="179" alt=""><span class="transcript">Buďto přímo, podobně jako pro Markovovu nerovnost (pro (X −E X)2), nebo dosa- zením (X −E X)2 místo X a ϵ2 místo a do Markovovy nerovnosti. Dostaneme P(|(X −E X)2| ≥ϵ2) ≤E |(X −E X)2| ϵ2 .</span></div>

<p>Protože |(<em>X</em> − E<em> X</em>)<sup>2</sup>| = (<em>X</em> −E<em> X</em>)<sup>2</sup> = |<em>X</em> − E<em> X</em>|<sup>2</sup> a kvadratická funkce je pro kladné hodnoty argumentu rostoucí, platí</p>

<div class="facsimile" style="width:15.553em" data-crop="97,650,1999,1159,2061" data-label-masks=""><img src="assets/sazba/p097-650-1999.webp" loading="lazy" width="509" height="62" alt=""><span class="transcript">|X −E X|2 ≥ϵ2 ⇔ |X −E X| ≥ϵ.</span></div>

<p>Výsledně dostáváme</p>

<div class="facsimile" style="width:26.614em" data-crop="97,702,2116,1573,2241" data-label-masks=""><img src="assets/sazba/p097-702-2116.webp" loading="lazy" width="871" height="125" alt=""><span class="transcript">P(|X −E X| ≥ϵ) ≤var X ϵ2 .</span></div>

</details>

<a class="source-page" id="strana-98" href="assets/BI-PST-Textbook.pdf#page=98">Strana 98</a>

<p><strong>Čebyševova</strong> <strong>nerovnost</strong> <strong>–</strong> <strong>příklad</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 5.5</p>

<p>(– čekání na autobus)<strong>.</strong> <em>Nechť</em> <em>doba</em> <em>T</em> <em>čekání</em> <em>na</em> <em>autobus</em> <em>má</em> <em>exponenciální</em> <em>roz&shy;</em><em>dělení</em> <em>se</em> <em>střední</em> <em>hodnotou</em> 3 <em>minuty.</em> <em>Pomocí</em> <em>Čebyševovy</em> <em>nerovnosti</em> <em>najděte</em> <em>horní</em> <em>mez</em> <em>pro</em> <em>pravděpodobnost,</em> <em>že</em> <em>budeme</em> <em>čekat</em> <em>déle</em> <em>než</em> 10 <em>minut.</em> <em>Porovnejte</em> <em>s</em> <em>výsledkem</em> <em>z</em> <em>Markovovy</em> <em>nerovnosti</em> <em>a</em> <em>se</em> <em>skutečnou</em> <em>pravděpodobností.</em> Protože <em>T</em> ∼ Exp(<em>λ</em>) s parametrem <em>λ</em> = 1<em>/</em>3, dostaneme E<em> T</em> = 1<em>/λ</em> = 3 a var<em> T</em> = 1<em>/λ</em><sup>2</sup> = 9<em>.</em> Z Čebyševovy nerovnosti pak</p>

<div class="facsimile" style="width:34.314em" data-crop="98,343,638,1466,728" data-label-masks=""><img src="assets/sazba/p098-343-638.webp" loading="lazy" width="1123" height="90" alt=""><span class="transcript">P(T ≥10) = P(T −E T ≥10 −3) ≤P(|T −E T| ≥7) ≤var T 72 = 9 49 .= 0.184.</span></div>

<p>Markovova nerovnost nám dala odhad P(<em>T</em> ≥ 10) ≤ 0<em>.</em>3, takže odhad pomocí Čebyševovy nerovnosti je o něco blíže skutečné pravděpodobnosti P(<em>T</em> ≥ 10) = 0<em>.</em>036.</p>

</div>

<p><strong>Pravděpodobnosti</strong> <strong>chování</strong> <strong>chvostu</strong> <strong>rozdělení</strong> <strong>–</strong> <strong>příklad</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 5.6</p>

<p>(– čekání na autobus a na tramvaj)<strong>.</strong> Cestou domů musíme jednak čekat na autobus a pak na přestupu čekat na tramvaj. Čas<em> T</em><sub>1</sub> čekání na autobus se řídí exp. rozdělením se stř. hodnotou 3 minuty, čas <em>T</em><sub>2</sub> čekání na tramvaj se řídí exp. rozdělením se stř. hodnotou 2 minuty. Doby čekání jsou nezávislé. <em>Najděte</em> <em>horní</em> <em>mez</em> <em>pravděpodobnosti,</em> <em>že</em> <em>celková</em> <em>doba</em> <em>čekání,</em> <em>tedy</em> <em>T</em> =<em> T</em><sub>1</sub><sub> +</sub><em> T</em><sub>2</sub><em>,</em> <em>bude</em> <em>delší</em> <em>než</em> 15 <em>minut.</em> <em>Použijte</em> <em>Markovovu</em> <em>i</em> <em>Čebyševovu</em> <em>nerovnost</em> <em>a</em> <em>porovnejte</em> <em>odhady</em> <em>se</em> <em>skutečnou</em> <em>pravděpodobností.</em></p>

<p>Nejprve najdeme střední hodnotu a rozptyl <em>T</em><sub>1</sub>, <em>T</em><sub>2</sub> a <em>T</em>.</p>

<div class="facsimile" style="width:28.447em" data-crop="98,439,1264,1370,1381" data-label-masks=""><img src="assets/sazba/p098-439-1264.webp" loading="lazy" width="931" height="117" alt=""><span class="transcript">T1 ∼Exp(λ), E T1 = 1/λ = 3, λ = 1/3, var T1 = 1/λ2 = 9. T2 ∼Exp(µ), E T2 = 1/µ = 2, µ = 1/2, var T2 = 1/µ2 = 4.</span></div>

<p>Použitím linearity střední hodnoty a nezávislosti dob čekání získáme:</p>

<div class="facsimile" style="width:26.125em" data-crop="98,477,1452,1332,1575" data-label-masks=""><img src="assets/sazba/p098-477-1452.webp" loading="lazy" width="855" height="123" alt=""><span class="transcript">E T = E(T1 + T2) linearita = E T1 + E T2 = 3 + 2 = 5. var T = var(T1 + T2) nezávislost = var T1 + var T2 = 9 + 4 = 13.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 5.6</p>

<p>(– čekání na autobus a na tramvaj, pokračování)<strong>.</strong> Užitím Markovovy nerovnosti získáme:</p>

<div class="facsimile" style="width:21.542em" data-crop="98,552,1688,1257,1779" data-label-masks=""><img src="assets/sazba/p098-552-1688.webp" loading="lazy" width="705" height="91" alt=""><span class="transcript">P(T ≥15) = P(|T| ≥15) ≤E |T| 15 = 5 15 .= 0.333.</span></div>

<p>Z Čebyševovy nerovnosti pak</p>

<div class="facsimile" style="width:34.803em" data-crop="98,335,1860,1474,1951" data-label-masks=""><img src="assets/sazba/p098-335-1860.webp" loading="lazy" width="1139" height="91" alt=""><span class="transcript">P(T ≥15) = P(T −E T ≥15 −5) ≤P(|T −E T| ≥10) ≤var T 102 = 13 100 = 0.13.</span></div>

<p>Získat rozdělení součtu je složitější, než pracovat s rozdělením jedné náhodné veličiny. Užitím konvoluce získáme:</p>

<div class="facsimile" style="width:32.603em" data-crop="98,371,2034,1438,2164" data-label-masks=""><img src="assets/sazba/p098-371-2034.webp" loading="lazy" width="1067" height="130" alt=""><span class="transcript">∞ Z t Z 0 λe−λuµe−µ·(t−u)dudt = ... = µe−λ·15 −λe−µ·15 .= 0.019. P(T ≥15) = µ −λ 15</span></div>

<p>Horní meze získané pomocí nerovností jsou orientační, ale je snadné je spočítat, protože potřebujeme jen střední hodnoty a rozptyly.</p>

<a class="source-page" id="strana-99" href="assets/BI-PST-Textbook.pdf#page=99">Strana 99</a>

</div>

## 5.3 Zákony velkých čísel {#subsection-5-3}

### 5.3.1 Charakteristiky průměru náhodných veličin {#subsubsection-5-3-1}

<p>Spočtěme střední hodnotu a rozptyl průměru</p>

<div class="facsimile" style="width:7.058em" data-crop="99,789,519,1020,631" data-label-masks=""><img src="assets/sazba/p099-789-519.webp" loading="lazy" width="231" height="112" alt=""><span class="transcript">n X ¯Xn = 1 Xi, n i=1</span></div>

<p>kde <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> jsou <em>i.i.d.</em> náhodné veličiny s E<em> X</em><sub><em>i</em></sub> =<em> µ</em> a var<em> X</em><sub><em>i</em></sub> =<em> σ</em><sup>2</sup>.</p>

<p>• <em>Střední</em> <em>hodnota</em></p>

<div class="facsimile" style="width:25.025em" data-crop="99,536,777,1355,888" data-label-masks=""><img src="assets/sazba/p099-536-777.webp" loading="lazy" width="819" height="111" alt=""><span class="transcript">n X n X n X E Xi = nµ Xi = 1 Xi = 1 E ¯Xn = E 1 n = µ. n E n n i=1 i=1 i=1</span></div>

<p>• <em>Rozptyl</em></p>

<div class="facsimile" style="width:29.731em" data-crop="99,459,974,1432,1085" data-label-masks=""><img src="assets/sazba/p099-459-974.webp" loading="lazy" width="973" height="111" alt=""><span class="transcript">n X n X n X var Xi = nσ2 n2 = σ2 Xi = 1 Xi = 1 var ¯Xn = var 1 n . n2 var n2 n i=1 i=1 i=1</span></div>

<p>Využili jsme linearitu střední hodnoty a vlastnosti rozptylu nezávislých náhodných veličin.</p>

### 5.3.2 Slabý zákon velkých čísel {#subsubsection-5-3-2}

<p>Dosadíme-li nyní <sup>¯</sup><em>X</em><sub><em>n</em></sub> do Čebyševovy nerovnosti, dostaneme <em>slabý</em> <em>zákon</em> <em>velkých</em> <em>čísel</em>:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 5.7</p>

<p>(– slabý zákon velkých čísel)<strong>.</strong> <em>Nechť</em> <em>X</em><sub>1</sub><em>, X</em><sub>2</sub><em>, . . .</em> <em>jsou</em> <em>i.i.d.</em> <em>náhodné</em> <em>veličiny</em> <em>s</em> <em>ko&shy;</em><em>nečnou</em> <em>střední</em> <em>hodnotou</em> E<em> X</em><sub><em>i</em></sub> = <em>µ</em> <em>a</em> <em>konečným</em> <em>rozptylem</em> <em>σ</em><sup>2</sup><em>.</em> <em>Potom</em> <sup>¯</sup><em>X</em><sub><em>n</em></sub> <em>konverguje</em> <em>k</em> <em>µ</em> v pravděpodobnosti<em>:</em></p>

<div class="facsimile" style="width:27.133em" data-crop="99,235,1441,1123,1573" data-label-masks=""><img src="assets/sazba/p099-235-1441.webp" loading="lazy" width="888" height="132" alt=""><span class="transcript">P−→µ pro n → ∞. ¯Xn To znamená, že pro každé ϵ &gt; 0 je lim n→∞P(| ¯Xn −µ| ≥ϵ) = 0.</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="99,235,1583,1573,1798" data-label-masks="7,11,105,43"><img src="assets/sazba/p099-235-1583.webp" loading="lazy" width="1338" height="215" alt=""><span class="transcript">Použijme Čebyševovu nerovnost pro aritmetický průměr ¯Xn: 0 ≤P(| ¯Xn −µ| ≥ϵ) = P(| ¯Xn −E ¯Xn| ≥ϵ) ≤var ¯Xn ϵ2 = σ2 nϵ2 →0 pro n → ∞. Z věty o limitě sevřené posloupnosti (věta o dvou strážnících) plyne tvrzení věty.</span></div>

</details>

### 5.3.3 Silný zákon velkých čísel {#subsubsection-5-3-3}

<div class="admonition theorem"><p class="admonition-title">Věta 5.8</p>

<p>(– silný zákon velkých čísel (SZVČ, SLLN))<strong>.</strong> <em>Nechť</em> <em>X</em><sub>1</sub><em>, X</em><sub>2</sub><em>, . . .</em> <em>jsou</em> <em>i.i.d.</em> <em>náhodné</em> <em>veličiny</em> <em>se</em> <em>střední</em> <em>hodnotou</em> E<em> X</em><sub><em>i</em></sub> =<em> µ</em> <em>(ne</em> <em>nutně</em> <em>konečnou).</em> <em>Potom</em> <sup>¯</sup><em>X</em><sub><em>n</em></sub> <em>konverguje</em> <em>k</em> <em>µ</em> skoro jistě <em>(s</em> <em>pravděpodobností</em> <em>1,</em> <em>almost</em> <em>surely):</em></p>

<div class="facsimile" style="width:40.914em" data-crop="99,235,2044,1574,2255" data-label-masks=""><img src="assets/sazba/p099-235-2044.webp" loading="lazy" width="1339" height="211" alt=""><span class="transcript">a.s. −−→µ pro n → ∞. ¯Xn To znamená, že množina ω ∈Ω, kde ¯Xn(ω) konverguje jako číselná posloupnost, má pravdě- podobnost 1: P({ω ∈Ω: ¯Xn(ω) →µ při n → ∞}) = 1.</span></div>

<a class="source-page" id="strana-100" href="assets/BI-PST-Textbook.pdf#page=100">Strana 100</a>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="100,235,341,1573,378" data-label-masks="8,2,105,35"><img src="assets/sazba/p100-235-341.webp" loading="lazy" width="1338" height="37" alt=""><span class="transcript">Komplikovanější, viz literatura.</span></div>

</details>

<p><em>V</em> <em>čem</em> <em>je</em> <em>tento</em> <em>zákon</em> <em>velkých</em> <em>čísel</em> ‘’<em>silnější</em> ‘’?</p>

<p>• Stačí aby existovala střední hodnota. Ta i rozptyl můžou být nekonečné.</p>

<p>• Konvergence skoro jistě <em>implikuje</em> konvergenci v pravděpodobnosti.</p>

<p><strong>Silný</strong> <strong>zákon</strong> <strong>velkých</strong> <strong>čísel</strong> <strong>–</strong> <strong>ilustrace</strong></p>

<div class="facsimile" style="width:41.617em" data-crop="100,424,698,1786,1276" data-label-masks=""><img src="assets/sazba/p100-424-698.webp" loading="lazy" width="1362" height="578" alt=""><span class="transcript">Aritmetick´y pr˚umˇer indik´ator˚u hlavy pˇri hodu minc´ı 1 0.8 ¯Xn 0.6 0.4 0 20 40 60 80 100 120 140 n</span></div>

<p><strong>Silný</strong> <strong>zákon</strong> <strong>velkých</strong> <strong>čísel</strong> <strong>–</strong> <strong>ilustrace</strong></p>

<div class="facsimile" style="width:31.931em" data-crop="100,382,1402,1427,1980" data-label-masks=""><img src="assets/sazba/p100-382-1402.webp" loading="lazy" width="1045" height="578" alt=""><span class="transcript">Aritmetick´y pr˚umˇer hodnot z Cauchyho rozdˇelen´ı s nedeﬁnovanou stˇredn´ı hodnotou 6 4 2 ¯Xn 0 −2 0 50 100 150 200 250 300 350 400 450 500 −4 n</span></div>

<div class="facsimile" style="width:40.914em" data-crop="100,235,2034,1574,2269" data-label-masks=""><img src="assets/sazba/p100-235-2034.webp" loading="lazy" width="1339" height="235" alt=""><span class="transcript">Charakteristiky součtu náhodných veličin Připomeňme si, že pro aritmetický průměr ¯Xn i.i.d. náhodných veličin se střední hodnotou E Xi = µ a rozptylem var Xi = σ2 máme E ¯Xn = µ, var ¯Xn = σ2 n .</span></div>

<a class="source-page" id="strana-101" href="assets/BI-PST-Textbook.pdf#page=101">Strana 101</a>

<p>Najděme nyní charakteristiky součtu:</p>

<div class="facsimile" style="width:32.542em" data-crop="101,275,403,1340,848" data-label-masks=""><img src="assets/sazba/p101-275-403.webp" loading="lazy" width="1065" height="445" alt=""><span class="transcript">n X Sn = Xi. i=1 • Střední hodnota n X n X n X linearita = E Sn = E Xi E Xi = µ = nµ. i=1 i=1 i=1 • Rozptyl n X n X n X σ2 = nσ2. nezávislost = var Sn = var Xi var Xi = i=1 i=1 i=1</span></div>

<p>Alternativně tyto vlastnosti získáme, když si uvědomíme, že <em>S</em><sub><em>n</em></sub> = <em>n</em> · <sup>¯</sup><em>X</em><sub><em>n</em></sub> a aplikujeme střední hodnotu a rozptyl.</p>

## 5.4 Centrální limitní věta {#subsection-5-4}

<p>V zákonech velkých čísel se hovoří o konvergenci průměru ke střední hodnotě. Tedy <em>průměr</em> pro velká <em>n</em> <em>představuje</em> <em>dobrý</em> <em>odhad</em> střední hodnoty. Což koresponduje s tím, že střední hodnotu lze chápat jako ideální průměr nekonečného množství pokusů.</p>

<p>Jak je to ale s přesností tohoto odhadu? Jaké rozdělení mají jeho chyby? To souvisí s rozdělením průměru, případně součtu, jako náhodné veličiny. <em>Centrální</em> <em>limitní</em> <em>věta</em> (CLV) říká, že za jistých podmínek lze toto rozdělení aproximovat <em>normálním</em> rozdělením.</p>

<p><strong>Rozdělení</strong> <strong>součtu</strong> <strong>hodů</strong> <strong>kostkou</strong></p>

<p>Rozdělení hodnot jednoho hodu kostkou (simulace).</p>

<div class="facsimile" style="width:30.006em" data-crop="101,367,1528,1349,2234" data-label-masks=""><img src="assets/sazba/p101-367-1528.webp" loading="lazy" width="982" height="706" alt=""><span class="transcript">0.00 0.05 0.10 0.15 probability 1 2 3 4 5 6 result</span></div>

<a class="source-page" id="strana-102" href="assets/BI-PST-Textbook.pdf#page=102">Strana 102</a>

<p><strong>Rozdělení</strong> <strong>součtu</strong> <strong>hodů</strong> <strong>kostkou</strong></p>

<p>Rozdělení součtu hodnot hodu dvěma kostkami (simulace).</p>

<div class="facsimile" style="width:30.006em" data-crop="102,367,481,1349,1187" data-label-masks=""><img src="assets/sazba/p102-367-481.webp" loading="lazy" width="982" height="706" alt=""><span class="transcript">0.00 0.05 0.10 0.15 probability 2 4 6 8 10 12 result</span></div>

<p><strong>Rozdělení</strong> <strong>součtu</strong> <strong>hodů</strong> <strong>kostkou</strong></p>

<p>Rozdělení součtu hodnot hodu čtyřmi kostkami (simulace).</p>

<div class="facsimile" style="width:30.983em" data-crop="102,367,1389,1381,2095" data-label-masks=""><img src="assets/sazba/p102-367-1389.webp" loading="lazy" width="1014" height="706" alt=""><span class="transcript">0.00 0.02 0.04 0.06 0.08 0.10 probability 5 10 15 20 25 result</span></div>

<a class="source-page" id="strana-103" href="assets/BI-PST-Textbook.pdf#page=103">Strana 103</a>

<p><strong>Rozdělení</strong> <strong>součtu</strong> <strong>hodů</strong> <strong>kostkou</strong></p>

<p>Rozdělení součtu hodnot hodu deseti kostkami (simulace).</p>

<div class="facsimile" style="width:30.158em" data-crop="103,367,476,1354,1182" data-label-masks=""><img src="assets/sazba/p103-367-476.webp" loading="lazy" width="987" height="706" alt=""><span class="transcript">0.00 0.02 0.04 0.06 probability 10 20 30 40 50 60 result</span></div>

### 5.4.1 Konvergence v distribuci {#subsubsection-5-4-1}

<p>K formulaci tvrzení CLV potřebujeme zavést pojem konvergence v distribuci:</p>

<div class="admonition definition"><p class="admonition-title">Definice 5.9.</p>

<p>Nechť <em>X</em><sub>1</sub><em>, X</em><sub>2</sub><em>, . . .</em> je posloupnost náhodných veličin s distribučními funkcemi <em>F</em><sub><em>X</em></sub><sub>1</sub><em>, F</em><sub><em>X</em></sub><sub>2</sub><em>, . . .</em> a<em> X</em> je náhodná veličina s distribuční funkcí<em> F</em><sub><em>X</em></sub>. Říkáme, že veličiny<em> X</em><sub><em>i</em></sub> konver&shy;gují k <em>X</em> <em>v</em> <em>distribuci</em>,</p>

<div class="facsimile" style="width:12.375em" data-crop="103,702,1481,1107,1541" data-label-masks=""><img src="assets/sazba/p103-702-1481.webp" loading="lazy" width="405" height="60" alt=""><span class="transcript">D −→X pro n → ∞, Xn</span></div>

<p>jestliže</p>

<div class="facsimile" style="width:9.869em" data-crop="103,743,1590,1066,1652" data-label-masks=""><img src="assets/sazba/p103-743-1590.webp" loading="lazy" width="323" height="62" alt=""><span class="transcript">lim n→∞FXn(x) = FX(x)</span></div>

<p>ve všech bodech spojitosti distribuční funkce <em>F</em><sub><em>X</em></sub>.</p>

<p>V případě, že <em>X</em> má spojité rozdělení, můžeme pro <em>velká</em> <em>n</em> uvažovat:</p>

<p>• P(<em>X</em><sub><em>n</em></sub> ≤ <em>x</em>) =<em> F</em><sub><em>X</em></sub><sub><em>n</em></sub>(<em>x</em>) ≈ <em>F</em><sub><em>X</em></sub>(<em>x</em>) = P(<em>X</em> ≤ <em>x</em>),</p>

<p>• P(<em>X</em><sub><em>n</em></sub> <em>&gt; x</em>) = 1 − <em>F</em><sub><em>X</em></sub><sub><em>n</em></sub>(<em>x</em>) ≈ 1 − <em>F</em><sub><em>X</em></sub>(<em>x</em>) = P(<em>X</em> <em>&gt; x</em>),</p>

<p>• P(<em>a &lt; X</em><sub><em>n</em></sub> ≤ <em>b</em>) =<em> F</em><sub><em>X</em></sub><sub><em>n</em></sub>(<em>b</em>) − <em>F</em><sub><em>X</em></sub><sub><em>n</em></sub>(<em>a</em>) ≈ <em>F</em><sub><em>X</em></sub>(<em>b</em>) − <em>F</em><sub><em>X</em></sub>(<em>a</em>) = P(<em>a &lt; X</em> ≤ <em>b</em>).</p>

</div>

### 5.4.2 Centrální limitní věta {#subsubsection-5-4-2}

<div class="admonition theorem"><p class="admonition-title">Věta 5.10</p>

<div class="facsimile" style="width:40.914em" data-crop="103,235,2061,1574,2261" data-label-masks="8,2,85,35 85,2,97,35 97,2,164,35"><img src="assets/sazba/p103-235-2061.webp" loading="lazy" width="1339" height="200" alt=""><span class="transcript">(– Centrální limitní věta (CLV, CLT)). Nechť X1, X2, . . . je posloupnost i.i.d. ná- hodných veličin s konečnou střední hodnotou E Xi = µ a konečným rozptylem var Xi = σ2 &gt; 0. Potom ¯Xn −µ σ/√n D −→N(0, 1) pro n → ∞.</span></div>

<a class="source-page" id="strana-104" href="assets/BI-PST-Textbook.pdf#page=104">Strana 104</a>

<div class="facsimile" style="width:27.531em" data-crop="104,286,337,1187,461" data-label-masks=""><img src="assets/sazba/p104-286-337.webp" loading="lazy" width="901" height="124" alt=""><span class="transcript">Podobně Sn −nµ D −→N(0, 1) pro n → ∞. σ√n</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="104,235,491,1573,528" data-label-masks="8,2,105,35"><img src="assets/sazba/p104-235-491.webp" loading="lazy" width="1338" height="37" alt=""><span class="transcript">Viz doporučená literatura.</span></div>

</details>

<p>Symbolem N(0<em>,</em> 1) zde pro stručnost značíme náhodnou veličinu se<em> standardním normálním</em> <em>rozdělením</em>.</p>

<p>Připomeňme, že pro součet a průměr náhodných veličin je</p>

<div class="facsimile" style="width:16.897em" data-crop="104,628,735,1181,884" data-label-masks=""><img src="assets/sazba/p104-628-735.webp" loading="lazy" width="553" height="149" alt=""><span class="transcript">E Sn = n · µ, E ¯Xn = µ, var Sn = n · σ2, var ¯Xn = σ2/n.</span></div>

<p>Centrální limitní věta říká, že když vezmeme <em>standardizovaný</em> <em>průměr</em> nebo <em>standardizovaný</em> <em>součet</em> náhodných veličin</p>

<div class="facsimile" style="width:40.914em" data-crop="104,235,1016,1574,1400" data-label-masks=""><img src="assets/sazba/p104-235-1016.webp" loading="lazy" width="1339" height="384" alt=""><span class="transcript">¯Xn −E ¯Xn q Zn = Sn −E Sn √var Sn = var ¯Xn ¯Xn −µ p = Sn −nµ √ σ2/n , nσ2 = výsledná náhodná veličina konverguje ke standardnímu normálnímu rozdělení. Pro všechna z ∈R tak: P(Zn ≤z) n→∞ −→P(Z ≤z) = Φ(z).</span></div>

<p>To nám umožňuje snadno odhadovat chování součtů a průměrů náhodných veličin. Větu lze využít bez ohledu na rozdělení sčítaných či průměrovaných veličin, tedy i když je zcela neznámé. Přesnost aproximace pak závisí na počtu zkoumaných veličin a na vzdálenosti jejich rozdělení od normálního rozdělení. <em>CLV</em> nám umožňuje vyjádřit pravděpodobnosti typu P( <sup>¯</sup><em>X</em><sub><em>n</em></sub> <em>&lt;</em> <em>x</em>), P( <sup>¯</sup><em>X</em><sub><em>n</em></sub> <em>&gt;</em> <em>x</em>) apod. pomocí distribuční funkce Φ <em>standardního</em> <em>normálního</em> rozdělení,</p>

<div class="facsimile" style="width:16.653em" data-crop="104,632,1707,1177,1754" data-label-masks=""><img src="assets/sazba/p104-632-1707.webp" loading="lazy" width="545" height="47" alt=""><span class="transcript">Φ(z) = P(Z ≤z) pro Z ∼N(0, 1).</span></div>

<p>Výhodou je, že <em>hodnoty</em> Φ jsou <em>tabelovány</em>.</p>

<p>Jiné varianty téhož tvrzení:</p>

<div class="facsimile" style="width:17.294em" data-crop="104,275,1949,841,2255" data-label-masks=""><img src="assets/sazba/p104-275-1949.webp" loading="lazy" width="566" height="306" alt=""><span class="transcript">• ¯Xn −µ √n D −→N(0, 1), σ   ! µ, σ2 • ¯Xn approx. ∼ N pro velká n, n • Sn approx. ∼ N(nµ, nσ2) pro velká n.</span></div>

<a class="source-page" id="strana-105" href="assets/BI-PST-Textbook.pdf#page=105">Strana 105</a>

<p><strong>Centrální</strong> <strong>limitní</strong> <strong>věta</strong> <strong>–</strong> <strong>ilustrace</strong></p>

<div class="facsimile" style="width:28.081em" data-crop="105,491,409,1410,937" data-label-masks=""><img src="assets/sazba/p105-491-409.webp" loading="lazy" width="919" height="528" alt=""><span class="transcript">Odhad hustoty aritmetick´eho pr˚umˇeru n hod˚u minc´ı (1000 realizac´ı) 0.5 0.4 n = 10 0.3 fXn 0.2 0.1 −4 −3 −2 −1 0 1 2 3 4 0 Xn</span></div>

<p><strong>Centrální</strong> <strong>limitní</strong> <strong>věta</strong> <strong>–</strong> <strong>ilustrace</strong></p>

<div class="facsimile" style="width:28.172em" data-crop="105,491,1061,1413,1589" data-label-masks=""><img src="assets/sazba/p105-491-1061.webp" loading="lazy" width="922" height="528" alt=""><span class="transcript">Odhad hustoty aritmetick´eho pr˚umˇeru n hod˚u minc´ı (1000 realizac´ı) 0.5 0.4 n = 50 0.3 fXn 0.2 0.1 −4 −3 −2 −1 0 1 2 3 4 0 Xn</span></div>

<p><strong>Centrální</strong> <strong>limitní</strong> <strong>věta</strong> <strong>–</strong> <strong>ilustrace</strong></p>

<div class="facsimile" style="width:27.806em" data-crop="105,491,1713,1401,2242" data-label-masks=""><img src="assets/sazba/p105-491-1713.webp" loading="lazy" width="910" height="529" alt=""><span class="transcript">Odhad hustoty aritmetick´eho pr˚umˇeru n hod˚u minc´ı (1000 realizac´ı) 0.5 0.4 n = 100 0.3 fXn 0.2 0.1 −4 −3 −2 −1 0 1 2 3 4 0 Xn</span></div>

<a class="source-page" id="strana-106" href="assets/BI-PST-Textbook.pdf#page=106">Strana 106</a>

<p><strong>Centrální</strong> <strong>limitní</strong> <strong>věta</strong> <strong>–</strong> <strong>příklad</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 5.11</p>

<p>(– CLV vs. Markovova a Čebyševova nerovnost)<strong>.</strong> Pomocí nákladního výtahu s nosností 600 kg potřebujeme vyvézt 25 balíků. Balíky jsou nezávislé, se střední váhou 20 kg a směrodatnou odchylkou 8 kg. <em>Jaká</em> <em>je</em> <em>pravděpodobnost,</em> <em>že</em> <em>výtah</em> <em>přetížíme?</em> <em>Použijte</em> <em>Mar&shy;</em><em>kovovu</em> <em>a</em> <em>Čebyševovu</em> <em>nerovnost</em> <em>i</em> <em>CLV.</em></p>

<p>Nechť <em>X</em><sub><em>i</em></sub> je váha i-tého balíku. Pak</p>

<div class="facsimile" style="width:35.383em" data-crop="106,235,603,1393,788" data-label-masks=""><img src="assets/sazba/p106-235-603.webp" loading="lazy" width="1158" height="185" alt=""><span class="transcript">E Xi = µ = 20 a var Xi = σ2 = 82 = 64. Celková váha všech n = 25 balíků Sn = Pn i=1 Xi má střední hodnotu a rozptyl E Sn = nµ = 25 · 20 = 500 a var Sn = nσ2 = 25 · 64 = 1600.</span></div>

</div>

<p><strong>Centrální</strong> <strong>limitní</strong> <strong>věta</strong> <strong>–</strong> <strong>příklad</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 5.11</p>

<p>(– CLV vs. Markovova a Čebyševova nerovnost, pokračování)<strong>.</strong> Váhy balíků jsou jistě nezáporné, tedy z Markovovy nerovnosti získáme:</p>

<div class="facsimile" style="width:23.742em" data-crop="106,516,987,1293,1077" data-label-masks=""><img src="assets/sazba/p106-516-987.webp" loading="lazy" width="777" height="90" alt=""><span class="transcript">P(Sn ≥600) = P(|Sn| ≥600) ≤E |Sn| 600 = 500 600 .= 0.83.</span></div>

<p>Užitím Čebyševovy nerovnosti:</p>

<div class="facsimile" style="width:30.953em" data-crop="106,398,1142,1411,1232" data-label-masks=""><img src="assets/sazba/p106-398-1142.webp" loading="lazy" width="1013" height="90" alt=""><span class="transcript">P(Sn ≥600) ≤P(|Sn −E Sn| ≥600 −500) ≤var Sn 1002 = 1600 10000 = 0.16.</span></div>

<p>Z CLV pak:</p>

<div class="facsimile" style="width:29.975em" data-crop="106,414,1311,1395,1487" data-label-masks=""><img src="assets/sazba/p106-414-1311.webp" loading="lazy" width="981" height="176" alt=""><span class="transcript">≤600 −500 √ Sn −E Sn √var Sn  P(Sn &gt; 600) = 1 −P(Sn ≤600) = 1 −P 1600 Zn ≤100   = 1 −P ≈1 −Φ(2.5) = 0.0062. 40</span></div>

<p>Mohli jsme použít nerovnosti a centrální limitní větu, i když jsme neznali skutečné rozdělení vah balíků.</p>

</div>

<p><strong>Moivre-Laplaceova</strong> <strong>CLV</strong></p>

<p>Centrální limitní věta byla odvozena prvně pro Binomické rozdělení, tedy pro rozdělení počtu zdarů v <em>n</em> pokusech. Pokud provedeme <em>n</em> nezávislých pokusů za stejných podmínek, přičemž v každém pokusu může nastat zdar s pravděpodobností <em>p</em> ∈ (0<em>,</em> 1) a počet zdarů označíme jako <em>X</em>, je <em>X</em> ∼ Binom(<em>n, p</em>) s pravděpodobnostmi</p>

<div class="facsimile" style="width:13.903em" data-crop="106,677,1835,1132,1932" data-label-masks=""><img src="assets/sazba/p106-677-1835.webp" loading="lazy" width="455" height="97" alt=""><span class="transcript">! n k pk(1 −p)n−k. P(X = k) =</span></div>

<p>Střední hodnota je pak E<em> X</em> =<em> np</em> a rozptyl var<em> X</em> =<em> np</em>(1 − <em>p</em>)<em>.</em> Označme</p>

<div class="facsimile" style="width:36.758em" data-crop="106,235,2003,1438,2261" data-label-masks=""><img src="assets/sazba/p106-235-2003.webp" loading="lazy" width="1203" height="258" alt=""><span class="transcript">( 1 v i-tém pokusu zdar, 0 v i-tém pokusu nezdar. Xi = Součet Sn = Pn i=1 Xi značí opět počet zdarů v n pokusech, tedy totéž, co X. Tedy Sn −np p n→∞ −→N(0, 1). np(1 −p)</span></div>

<a class="source-page" id="strana-107" href="assets/BI-PST-Textbook.pdf#page=107">Strana 107</a>

<p><strong>Rozdělení</strong> <strong>hodů</strong> <strong>mincí</strong></p>

<p>Rozdělení počtů hlav v pěti hodech mincí (simulace).</p>

<div class="facsimile" style="width:26.492em" data-crop="107,434,460,1301,984" data-label-masks=""><img src="assets/sazba/p107-434-460.webp" loading="lazy" width="867" height="524" alt=""><span class="transcript">0.00 0.05 0.10 0.15 0.20 0.25 0.30 probability 0 1 2 3 4 5 result</span></div>

<p>Rozdělení počtů hlav v deseti hodech mincí (simulace).</p>

<div class="facsimile" style="width:26.492em" data-crop="107,434,1079,1301,1626" data-label-masks=""><img src="assets/sazba/p107-434-1079.webp" loading="lazy" width="867" height="547" alt=""><span class="transcript">0.00 0.05 0.10 0.15 0.20 0.25 probability 0 2 4 6 8 10 result</span></div>

<p>Rozdělení počtů hlav ve sto hodech mincí (simulace).</p>

<div class="facsimile" style="width:26.828em" data-crop="107,434,1729,1312,2269" data-label-masks=""><img src="assets/sazba/p107-434-1729.webp" loading="lazy" width="878" height="540" alt=""><span class="transcript">0.00 0.02 0.04 0.06 0.08 probability 0 20 40 60 80 100 result</span></div>

<a class="source-page" id="strana-108" href="assets/BI-PST-Textbook.pdf#page=108">Strana 108</a>

<div class="admonition example"><p class="admonition-title">Příklad 5.12.</p>

<p><em>S</em> <em>jakou</em> <em>pravděpodobností</em> <em>z</em> <em>1000</em> <em>nezávislých</em> <em>hodů</em> <em>vyváženou</em> <em>mincí</em> <em>padne</em> <em>hlava</em> <em>více</em> <em>než</em> <em>525</em> <em>krát?</em></p>

<p>Nechť <em>X</em><sub><em>i</em></sub> je indikátorová veličina, značící, zda v i-tém hodu padla Hlava (<em>X</em><sub><em>i</em></sub> = 1), nebo ne (<em>X</em><sub><em>i</em></sub> = 0). Součet takových veličin pak dá počet hlav v <em>n</em> hodech a má binomické rozdělení Binom(<em>n, p</em>) s parametry<em> n</em> = 1000 a<em> p</em> = 1<em>/</em>2. Výpočet pravděpodobnosti přímo by byl složitý.</p>

<p>Místo pravděpodobností z binomického rozdělení použijeme CLV. Pro hod mincí je E<em> X</em><sub><em>i</em></sub> = <em>p</em> = 1<em>/</em>2 a var<em> X</em><sub><em>i</em></sub> =<em> p</em>(1−<em>p</em>) = 1<em>/</em>4. Pro součet pak E<em> S</em><sub><em>n</em></sub> =<em> np</em> = 500 a var<em> S</em><sub><em>n</em></sub> =<em> np</em>(1−<em>p</em>) = 250. Dostáváme</p>

<div class="facsimile" style="width:38.928em" data-crop="108,270,800,1544,998" data-label-masks=""><img src="assets/sazba/p108-270-800.webp" loading="lazy" width="1274" height="198" alt=""><span class="transcript">1000 X ! S1000 −500 √ 250 &gt; 25 √  = P(S1000 −500 &gt; 525 −500) = P Xi &gt; 525 P = 250 i=1  5 √ S1000 −500 √ 250 ≤ 5 √   = 1 −P ≈1 −Φ = 1 −Φ(1.58) = 0.0571. 10 10</span></div>

</div>
