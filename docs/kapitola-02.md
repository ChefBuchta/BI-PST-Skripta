<a class="source-page" id="strana-18" href="assets/BI-PST-Textbook.pdf#page=18">Strana 18</a>

# 2 Podmíněná pravděpodobnost a nezávislost {#section-2}

## 2.1 Podmíněná pravděpodobnost {#subsection-2-1}

<p>Jak se změní pravděpodobnost ve chvíli, kdy máme <em>částečnou informaci</em> o výsledku experi&shy;mentu?</p>

<div class="admonition example"><p class="admonition-title">Příklad 2.1.</p>

<p>Když hodíme vyváženou kostkou, bez další informace víme, že P(6) = 1<em>/</em>6. Pokud navíc víme, že padlo sudé číslo, je jasné, že P(6|sudé) = 1<em>/</em>3.</p>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 2.2.</p>

<p>Buďte <em>A</em> a <em>B</em> náhodné jevy, kde P(<em>B</em>)<em> &gt;</em> 0. <em>Podmíněnou pravděpodobnost</em> jevu <em>A</em> za podmínky, že nastal jev <em>B</em>, definujeme jako</p>

<div class="facsimile" style="width:9.747em" data-crop="18,745,993,1064,1084" data-label-masks=""><img src="assets/sazba/p018-745-993.webp" loading="lazy" width="319" height="91" alt=""><span class="transcript">P(A|B) = P(A ∩B) P(B) .</span></div>

<p>P(<em>A</em>|<em>B</em>) čteme jako: „pravděpodobnost <em>A</em> dáno <em>B</em>“, nebo</p>

<div class="facsimile" style="width:18.181em" data-crop="18,531,1230,1126,1276" data-label-masks=""><img src="assets/sazba/p018-531-1230.webp" loading="lazy" width="595" height="46" alt=""><span class="transcript">„ pravděpodobnost A za podmínky B “.</span></div>

</div>

<h3 class="topic-heading"><strong>Porozumění definici podmíněné pravděpodobnosti</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 2.3.</p>

<p>Uvažujme <em>rovnoměrné</em> rozdělení na množině Ω s <em>konečnou</em> velikostí. Velikostí zde myslíme např. počet prvků, délku, plochu, objem, dobu trvání, atp. Pravděpodobnost jevu <em>A</em> je pak definována relativní velikostí vzhledem k velikosti Ω, tedy poměrem</p>

<div class="facsimile" style="width:14.392em" data-crop="18,669,1720,1140,1766" data-label-masks=""><img src="assets/sazba/p018-669-1720.webp" loading="lazy" width="471" height="46" alt=""><span class="transcript">P(A) = velikost(A)/velikost(Ω).</span></div>

<p>Pokud víme, že určitě nastal jev <em>B</em>, zajímáme se pouze o výsledky, které patří do <em>B</em>. U jevu <em>A</em> proto nyní také uvažujeme pouze výsledky v <em>B</em>, takže se jedná o <em>A</em> ∩ <em>B</em>.</p>

<p>Pravděpodobnosti pak chápeme jako relativní velikost průniku vzhledem k velikosti <em>B</em>. Dostáváme</p>

<div class="facsimile" style="width:31.564em" data-crop="18,388,2081,1421,2172" data-label-masks=""><img src="assets/sazba/p018-388-2081.webp" loading="lazy" width="1033" height="91" alt=""><span class="transcript">P(A|B) = velikost(A ∩B) velikost(B) = velikost(A ∩B)/velikost(Ω) velikost(B)/velikost(Ω) = P(A ∩B) P(B) .</span></div>

</div>

<a class="source-page" id="strana-19" href="assets/BI-PST-Textbook.pdf#page=19">Strana 19</a>

<h3 class="topic-heading"><strong>Podmíněná pravděpodobnost – Vennův diagram</strong></h3>

<div class="facsimile" style="width:32.511em" data-crop="19,310,373,1374,869" data-label-masks=""><img src="assets/sazba/p019-310-373.webp" loading="lazy" width="1064" height="496" alt=""><span class="transcript">B A ⌦ P(A) = plocha(A) plocha(Ω) B A ⌦ P(A dáno B) = plocha(část A uvnitř B) plocha(B) P(A|B) = plocha(A ∩B) / plocha(Ω) / plocha(Ω) plocha(B)</span></div>

<div class="facsimile" style="width:28.325em" data-crop="19,344,911,1271,1023" data-label-masks=""><img src="assets/sazba/p019-344-911.webp" loading="lazy" width="927" height="112" alt=""><span class="transcript">P(A ∩B) = P(A|B) P(B) P(A|B) = P(A ∩B) P(B) P(A ∩B) = P(B|A) P(A)</span></div>

<div class="facsimile" style="width:19.769em" data-crop="19,581,1078,1228,1124" data-label-masks=""><img src="assets/sazba/p019-581-1078.webp" loading="lazy" width="647" height="46" alt=""><span class="transcript">P(průnik) = P(jev|podmínka) P(podmínka)</span></div>

<h3 class="topic-heading"><strong>Podmíněná pravděpodobnost – příklady</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 2.4 <span class="statement-name">(– dva hody kostkou)<strong>.</strong></span></p>

<p>Uvažujme dva hody vyváženou kostkou. Jaká je P(součet<em> &gt;</em> 6 | první = 3)? Odpověď je jistě 1<em>/</em>2: hodnota při druhém hodu musí být 4, 5 nebo 6. Formálně: Ω = {1<em>,</em> 2<em>,</em> 3<em>,</em> 4<em>,</em> 5<em>,</em> 6}<sup>2</sup>, P(<em>A</em>) = |<em>A</em>|<em>/</em>36 pro každou <em>A</em> ⊂ Ω.</p>

<div class="facsimile" style="width:29.150em" data-crop="19,286,1433,1240,1619" data-label-masks=""><img src="assets/sazba/p019-286-1433.webp" loading="lazy" width="954" height="186" alt=""><span class="transcript">Nechť B = {(3, ω2) : 1 ≤ω2 ≤6}, A = {(ω1, ω2) : ω1 + ω2 &gt; 6}. Pak |A∩B| P(A|B) = P(A ∩B) 36 = |A ∩B| |B| = 3 36 |B| 6. P(B) =</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 2.5 <span class="statement-name">(– rodina se dvěma dětmi)<strong>.</strong></span></p>

<p>Trochu těžší příklad: Předpokládejme, že děti se rodí rovnoměrně a nezávisle. V rodině jsou dvě děti. Jaká je P(oba chlapci|alespoň jeden je chlapec)?</p>

<div class="facsimile" style="width:38.775em" data-crop="19,286,1709,1555,2067" data-label-masks=""><img src="assets/sazba/p019-286-1709.webp" loading="lazy" width="1269" height="358" alt=""><span class="transcript">Ω = {DD, DH, HD, HH}. P(HH|DH ∪HD ∪HH) = P(HH ∩(DH ∪HD ∪HH)) P(DH ∪HD ∪HH) = P(HH) P(DH ∪HD ∪HH) = 1/4 3/4 = 1 3. Častý omyl: P(HH|starší je hoch) = P(HH|HH ∪HD) = P(HH ∩(HH ∪HD)) P(HH ∪HD) = 1 2.</span></div>

</div>

<h3 class="topic-heading"><strong>Vlastnosti podmíněné pravděpodobnosti</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Lemma 2.6.</p>

<p><em>Nechť pro jev B platí</em> P(<em>B</em>) <em>&gt;</em> 0<em>. Podmíněná pravděpodobnost</em> P(·|<em>B</em>) <em>je také pravděpodobnostní mírou, tj.</em> P(·|<em>B</em>) ∈ [0<em>,</em> 1] <em>a splňuje axiomy pravděpodobnostní míry.</em></p>

</div>

<a class="source-page" id="strana-20" href="assets/BI-PST-Textbook.pdf#page=20">Strana 20</a>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="20,235,341,1574,927" data-label-masks="8,2,105,35"><img src="assets/sazba/p020-235-341.webp" loading="lazy" width="1339" height="586" alt=""><span class="transcript">Máme dokázat následující: i) P(·|B) : F →R, ii) nezápornost: pro každé A ∈ F platí P(A|B) ≥0, iii) normalizace: P(Ω|B) = 1, P(Ω|B) = P(Ω∩B) P(B) = P(B) P(B) = 1 iv) σ−aditivita: když A1, A2, . . . ∈ F jsou vzájemně disjunktní jevy (Ai ∩Aj = ∅pro ∀i, j : i̸ = j), pak  ∞ [ ∞ X = P ((S∞ P(B) = P (S∞ ! i=1 Ai) ∩B) i=1 (Ai ∩B))  B P(Ai|B). Ai P P(B) = i=1 i=1</span></div>

</details>

<h3 class="topic-heading"><strong>Další vlastnosti podmíněné pravděpodobnosti</strong></h3>

<p>Podmíněná pravděpodobnost splňuje též všechny další vlastnosti pravděpodobnosti:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> jestliže <em>A</em><sub>1</sub> a <em>A</em><sub>2</sub> jsou vzájemně disjunktní, pak P(<em>A</em><sub>1</sub><sub> ∪</sub> <em>A</em><sub>2</sub>|<em>B</em>) = P(<em>A</em><sub>1</sub>|<em>B</em>) + P(<em>A</em><sub>2</sub>|<em>B</em>)</li>
</ul>

<div class="facsimile" style="width:25.056em" data-crop="20,275,1156,1095,1270" data-label-masks=""><img src="assets/sazba/p020-275-1156.webp" loading="lazy" width="820" height="114" alt=""><span class="transcript">• P(A1 ∪A2|B) = P(A1|B) + P(A2|B) −P(A1 ∩A2|B) • P(Ac|B) = 1 −P(A|B)</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> atd.</li>
</ul>

<div class="admonition note"><p class="admonition-title">Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> pravděpodobnost P(<em>A</em>|<em>B</em>) „žije“ na <em>B</em>: když <em>A</em> ∩ <em>B</em> = ∅, pak P(<em>A</em>|<em>B</em>) = 0</li>
</ul>

<div class="facsimile" style="width:25.178em" data-crop="20,275,1491,1099,1582" data-label-masks=""><img src="assets/sazba/p020-275-1491.webp" loading="lazy" width="824" height="91" alt=""><span class="transcript">• P(A ∩B|B) = P(A ∩B ∩B) P(B) = P(A ∩B) P(B) = P(A|B).</span></div>

</div>

### 2.1.1 Rozklad pravděpodobnosti a Bayesova věta {#subsubsection-2-1-1}

<h4 class="topic-heading"><strong>Úplný rozklad pravděpodobnosti</strong></h4>

<p>Ω =<em> B</em><sub>1</sub><sub> ∪</sub> <em>B</em><sub>2</sub><sub> ∪</sub> <em>B</em><sub>3</sub> (disjunktní rozklad)</p>

<div class="facsimile" style="width:16.164em" data-crop="20,640,1792,1169,2062" data-label-masks=""><img src="assets/sazba/p020-640-1792.webp" loading="lazy" width="529" height="270" alt=""><span class="transcript">B1 B2 B3 A A ∩B2 A ∩B1 A ∩B3</span></div>

<p>Připomenutí:</p>

<div class="facsimile" style="width:10.725em" data-crop="20,285,2148,636,2262" data-label-masks=""><img src="assets/sazba/p020-285-2148.webp" loading="lazy" width="351" height="114" alt=""><span class="transcript">P(A|Bi) = P(A ∩Bi) P(Bi)</span></div>

<a class="source-page" id="strana-21" href="assets/BI-PST-Textbook.pdf#page=21">Strana 21</a>

<div class="facsimile" style="width:26.706em" data-crop="21,285,329,1159,659" data-label-masks=""><img src="assets/sazba/p021-285-329.webp" loading="lazy" width="874" height="330" alt=""><span class="transcript">P(A ∩Bi) = P(A|Bi) P(Bi) A = A ∩Ω = A ∩(B1 ∪B2 ∪B3) A = (A ∩B1) ∪(A ∩B2) ∪(A ∩B3) P(A) = P(A ∩B1) + P(A ∩B2) + P(A ∩B3) P(A) = P(A|B1) P(B1) + P(A|B2) P(B2) + P(A|B3) P(B3)</span></div>

<h4 class="topic-heading"><strong>Úplný rozklad pravděpodobnosti v příkladu</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 2.7 <span class="statement-name">(– poruchovost diod)<strong>.</strong></span></p>

<p>Ve výprodeji jsme výhodně koupili krabici diod, namí&shy;chaných ze dvou značek. Podstatná část diod je vadná. Víme, že</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> 40% diod je z ČR, 60% je dovezených,</li>
<li><span class="item-marker" aria-hidden="true">•</span> 10% domácích diod je vadných,</li>
<li><span class="item-marker" aria-hidden="true">•</span> 20% dovezených diod je vadných.</li>
</ul>

<p><em>Určete pravděpodobnost, že náhodně vybraná dioda bude vadná.</em> Údaje o chybovosti představují <em>podmíněné pravděpodobnosti</em>:</p>

<div class="facsimile" style="width:35.811em" data-crop="21,286,1120,1458,1210" data-label-masks=""><img src="assets/sazba/p021-286-1120.webp" loading="lazy" width="1172" height="90" alt=""><span class="transcript">P(cz) = 0.4, P(dovoz) = 0.6, P(vadná|cz) = 0.1, P(vadná|dovoz) = 0.2. Vadné diody rozdělíme podle původu:</span></div>

<p>P(vadná) = P(vadná ∩ cz) + P(vadná ∩ dovoz)<em>.</em> Pravděpodobnosti průniku přepíšeme pomocí podmíněných: P(vadná) = P(vadná|cz) · P(cz) + P(vadná|dovoz) · P(dovoz)</p>

<div class="facsimile" style="width:22.000em" data-crop="21,824,1341,1544,1388" data-label-masks=""><img src="assets/sazba/p021-824-1341.webp" loading="lazy" width="720" height="47" alt=""><span class="transcript">= 0.1 · 0.4 + 0.2 · 0.6 = 0.04 + 0.12 = 0.16 = 16%.</span></div>

</div>

<h4 class="topic-heading"><strong>Bayesova věta (prohození jevu a podmínky)</strong></h4>

<p><em>Pozorujeme jev A a ptáme se, jaká je pravděpodobnost, že nastala možnost B</em><sub><em>j</em></sub><em>.</em></p>

<p>Ω =<em> B</em><sub>1</sub><sub> ∪</sub> <em>B</em><sub>2</sub><sub> ∪</sub> <em>B</em><sub>3</sub> (disjunktní rozklad)</p>

<div class="facsimile" style="width:29.639em" data-crop="21,285,1563,1255,2262" data-label-masks=""><img src="assets/sazba/p021-285-1563.webp" loading="lazy" width="970" height="699" alt=""><span class="transcript">B1 B2 B3 A A ∩B2 A ∩B1 A ∩B3 Připomenutí: P(A ∩Bj) = P(A|Bj) P(Bj) P(A) = P(A|B1) P(B1) + P(A|B2) P(B2) + P(A|B3) P(B3) P(A ∩Bj) P(Bj|A) = P(A) P(Bj|A) = P(A|Bj) P(Bj) P(A|B1) P(B1) + P(A|B2) P(B2) + P(A|B3) P(B3)</span></div>

<a class="source-page" id="strana-22" href="assets/BI-PST-Textbook.pdf#page=22">Strana 22</a>

<h4 class="topic-heading"><strong>Bayesova věta v příkladu</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 2.8 <span class="statement-name">(– poruchovost diod, pokračování)<strong>.</strong></span></p>

<p>Z krabice jsme vybrali diodu a zjistili jsme, že je vadná.</p>

<p><em>Jaká je pravděpodobnost, že byla z dovozu?</em> Hledáme opačně podmíněnou pravděpodob&shy;nost, než máme na vstupu. Z definice podmíněné pravděpodobnosti:</p>

<div class="facsimile" style="width:40.944em" data-crop="22,235,566,1575,909" data-label-masks=""><img src="assets/sazba/p022-235-566.webp" loading="lazy" width="1340" height="343" alt=""><span class="transcript">P(dovoz|vadná) = P(dovoz ∩vadná) P(vadná) . Jmenovatel jsme už našli dříve, čitatel rozepíšeme pomocí opačně podmíněných pravdě- podobností: P(dovoz|vadná) = P(vadná|dovoz) P(dovoz) P(vadná|cz) P(cz) + P(vadná|dovoz) P(dovoz) = 0.2 · 0.6 0.1 · 0.4 + 0.2 · 0.6 = 0.12 0.16 = 12 16 = 75%.</span></div>

</div>

<h4 class="topic-heading"><strong>Bayesova věta – shrnutí</strong></h4>

<div class="facsimile" style="width:40.914em" data-crop="22,235,976,1574,1117" data-label-masks=""><img src="assets/sazba/p022-235-976.webp" loading="lazy" width="1339" height="141" alt=""><span class="transcript">Soubor vzájemně disjunktních náhodných jevů B1, B2, . . . Bn se nazývá rozkladem množiny n [ Bi. (Disjunktní: pro každé i̸ = j platí Bi ∩Bj = ∅.) Ω, jestliže Ω = i=1</span></div>

<div class="admonition theorem"><p class="admonition-title">Věta 2.9 <span class="statement-name">(o úplném rozkladu pravděpodobnosti)<strong>.</strong></span></p>

<p><em>Nechť B</em><sub>1</sub><em>, B</em><sub>2</sub><em>, . . . , B</em><sub><em>n</em></sub> <em>je rozklad</em> Ω <em>takový, že</em> ∀<em>i</em> : P(<em>B</em><sub><em>i</em></sub>)<em> &gt;</em> 0<em>. Potom pro každý jev A platí</em></p>

<div class="facsimile" style="width:12.069em" data-crop="22,707,1205,1102,1316" data-label-masks=""><img src="assets/sazba/p022-707-1205.webp" loading="lazy" width="395" height="111" alt=""><span class="transcript">n X P(A|Bi) P(Bi). P(A) = i=1</span></div>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 2.10 <span class="statement-name">(Bayesova)<strong>.</strong></span></p>

<p><em>Nechť B</em><sub>1</sub><em>, B</em><sub>2</sub><em>, . . . , B</em><sub><em>n</em></sub> <em>je rozklad</em> Ω <em>takový, že</em> ∀<em>i</em> : P(<em>B</em><sub><em>i</em></sub>) <em>&gt;</em> 0 <em>a nechť A je náhodný jev kde</em> P(<em>A</em>)<em> &gt;</em> 0<em>. Potom platí</em></p>

<div class="facsimile" style="width:26.217em" data-crop="22,286,1411,1144,1552" data-label-masks=""><img src="assets/sazba/p022-286-1411.webp" loading="lazy" width="858" height="141" alt=""><span class="transcript">P(Bj|A) = P(A|Bj) P(Bj) Pn i=1 P(A|Bi) P(Bi). ✓lze dokázat i pro n = ∞.</span></div>

</div>

<h4 class="topic-heading"><strong>Bayesova věta v příkladu</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 2.11 <span class="statement-name">(– spamový filtr)<strong>.</strong></span></p>

<p>Z analýzy našeho účtu elektronické pošty jsme zjistili, že</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> 30% dosud přijatých zpráv byl spam (nevyžádaná pošta).</li>
<li><span class="item-marker" aria-hidden="true">•</span> V 70% spamových zpráv se vyskytuje slovo „kopie“.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Z legitimních zpráv je slovo „kopie“ obsaženo pouze v 10%.</li>
</ul>

<div class="facsimile" style="width:40.914em" data-crop="22,235,1875,1574,2266" data-label-masks=""><img src="assets/sazba/p022-235-1875.webp" loading="lazy" width="1339" height="391" alt=""><span class="transcript">Určete pravděpodobnost, že zpráva obsahující slovo „ kopie “ je spam – P(S|K). S množina spamových zpráv, Sc = Ω\ S množina legitimních zpráv. K množina zpráv obsahujících slovo „ kopie “, Kc neobsahujících slovo „ kopie “. P(S) = 0.3, P(Sc) = 0.7, P(K|S) = 0.7, P(K|Sc) = 0.1 P(S|K) = P(K|S) P(S) P(K|S) P(S) + P(K|Sc) P(Sc) = = 0.7 · 0.3 0.7 · 0.3 + 0.1 · 0.7 = 21 28 = 0.75.</span></div>

</div>

<a class="source-page" id="strana-23" href="assets/BI-PST-Textbook.pdf#page=23">Strana 23</a>

### 2.1.2 Pravděpodobnostní stromy {#subsubsection-2-1-2}

<p>Pravděpodobnostní stromy slouží k vizualizaci podmíněné pravděpodobnosti. Nejprve si odvo&shy;díme užitečný vztah – rozšíření vzorce pro průnik dvou jevů, který jsme již odvodili z definice podmíněné pravděpodobnosti:</p>

<div class="facsimile" style="width:11.947em" data-crop="23,709,556,1100,602" data-label-masks=""><img src="assets/sazba/p023-709-556.webp" loading="lazy" width="391" height="46" alt=""><span class="transcript">P(A ∩B) = P(A|B) P(B)</span></div>

<p>Pro tři jevy podobně platí:</p>

<div class="facsimile" style="width:19.403em" data-crop="23,587,706,1222,753" data-label-masks=""><img src="assets/sazba/p023-587-706.webp" loading="lazy" width="635" height="47" alt=""><span class="transcript">P(A ∩B ∩C) = P(A) P(B|A) P(C|A ∩B)</span></div>

<details class="proof"><summary>Důkaz</summary>

<p>– stačí přímo dosadit dle definice podmíněné pravděpodobnosti do pravé strany:</p>

<div class="facsimile" style="width:26.675em" data-crop="23,467,850,1340,990" data-label-masks=""><img src="assets/sazba/p023-467-850.webp" loading="lazy" width="873" height="140" alt=""><span class="transcript">P(A) P(B|A) P(C|A ∩B) = P(A) P(B ∩A) P(C ∩A ∩B) P(A ∩B) = P(A ∩B ∩C). P(A)</span></div>

</details>

<div class="admonition theorem"><p class="admonition-title">Lemma 2.12 <span class="statement-name">(– Multiplikativní zákon)<strong>.</strong></span></p>

<p><em>Pro jevy A</em><sub>1</sub><em>, . . . , A</em><sub><em>n</em></sub> <em>splňující</em> P(<em>A</em><sub>1</sub><sub> ∩ · · · ∩</sub> <em>A</em><sub><em>n</em></sub>)<em> &gt;</em> 0 <em>platí:</em></p>

<div class="facsimile" style="width:38.928em" data-crop="23,270,1144,1544,1244" data-label-masks=""><img src="assets/sazba/p023-270-1144.webp" loading="lazy" width="1274" height="100" alt=""><span class="transcript">P(A1 ∩ · · · ∩An) = P(A1) P(A2|A1) P(A3|A1 ∩A2) . . . P(An|A1 ∩ · · · ∩An−1).</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="23,235,1273,1574,1553" data-label-masks="7,3,105,36"><img src="assets/sazba/p023-235-1273.webp" loading="lazy" width="1339" height="280" alt=""><span class="transcript">Postupně aplikujeme vztah P(A∩B) = P(A) P(B|A) plynoucí z definice podmíněné pravděpodobnosti. P(A1 ∩ · · · ∩An) = P(A1 ∩ · · · ∩An−1) P(An|A1 ∩ · · · ∩An−1) = P(A1 ∩ · · · ∩An−2) P(An−1|A1 ∩ · · · ∩An−2) P(An|A1 ∩ · · · ∩An−1) = . . . .</span></div>

</details>

<div class="admonition example"><p class="admonition-title">Příklad – spamový filtr</p>

<div class="facsimile" style="width:33.183em" data-crop="23,318,1645,1404,2191" data-label-masks=""><img src="assets/sazba/p023-318-1645.webp" loading="lazy" width="1086" height="546" alt=""><span class="transcript">S ∩K P(S ∩K) = 0.3 · 0.7 = 0.21 Kopie (K) P(K|S) = 0.7 S Bez kopie (Kc) Spam (S) P(Kc|S) = 0.3 P(S) = 0.3 S ∩Kc P(S ∩Kc) = 0.3 · 0.3 = 0.09 Ω Legitimní (Sc) Sc ∩K P(Sc ∩K) = 0.7 · 0.1 = 0.07 P(Sc) = 0.7 Kopie (K) P(K|Sc) = 0.1 Sc Bez kopie (Kc) P(Kc|Sc) = 0.9 Sc ∩Kc P(Sc ∩Kc) = 0.7 · 0.9 = 0.63</span></div>

<a class="source-page" id="strana-24" href="assets/BI-PST-Textbook.pdf#page=24">Strana 24</a>

<div class="facsimile" style="width:19.953em" data-crop="24,297,379,950,513" data-label-masks=""><img src="assets/sazba/p024-297-379.webp" loading="lazy" width="653" height="134" alt=""><span class="transcript">P(S ∩K) = 0.21 0.21 + 0.07 = 0.75. P(S|K) = P(K)</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 2.13 <span class="statement-name">(– multiplikativní zákon)<strong>.</strong></span></p>

<p>Taháme z balíčku 52 karet bez vracení. Jaká je pravděpodobnost, že ze tří po sobě tažených karet není žádná srdcová?</p>

<div class="facsimile" style="width:33.458em" data-crop="24,286,621,1381,1193" data-label-masks=""><img src="assets/sazba/p024-286-621.webp" loading="lazy" width="1095" height="572" alt=""><span class="transcript">Ai = {i-tá karta není srdcová}, i = 1, 2, 3. P(A1 ∩A2 ∩A3) = P(A1) P(A2|A1) P(A3|A1 ∩A2) = 39 52 · 38 51 · 37 50 .= 41.4% Ilustrace výpočtu pomocí stromu podmíněných pravděpodobností: • 39 52 · 38 51 · 37 50 • P (A1 ∩A2 ∩A3) P (A3|A1 ∩A2) 37/50 A3 • • P (Ac 3|A1 ∩A2) 13/50 P (A2|A1) 38/51 A2 P (A1 ∩A2 ∩Ac 39 52 · 38 51 · 13 50 • • • • 3) P (Ac 2|A1) 13/51 P (A1) 39/52 A1 • • • • 13/52 P (Ac 1) • •</span></div>

<p>Pravděpodobnost daného vrcholu stromu je součinem přislušných hodnot po dráze vychá&shy;zející z kořene.</p>

</div>

<h4 class="topic-heading"><strong>Monty Hall</strong></h4>

<p>Moderátor ukáže soutěžícímu troje zavřené dveře: za jedněmi z nich je nové luxusní auto, za zbývajícími dvěma starý kozel. Soutěžící si má vybrat které otevřít. Vybere si, třeba, dveře #1.</p>

<p>Moderátor však otevře jiné, řekněme #2, a ukáže, že za nimi je kozel. A zeptá se soutě&shy;žícího: „Chcete změnit svou volbu a vybrat si místo dveří #1 dveře #3?“</p>

<p><em>Co byste odpověděli vy?</em> Jaká je teď pravděpodobnost, že auto je za dveřmi #1 a jaká, že je za dveřmi #3? <em>Správná odpověď je, ano, změňte svou volbu!</em> Pravděpodobnosti jsou 1<em>/</em>3 (původní volba) a 2<em>/</em>3 (změněná volba). Důležité: vše platí za předpokladu, že moderátor je rozhodnut otevřít dveře s kozlem. Řešení pomocí doplňku složitého jevu:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Hra, kdy si necháme původně vybrané dveře:</li>
</ul>

<div class="facsimile" style="width:25.881em" data-crop="24,521,1920,1368,2010" data-label-masks=""><img src="assets/sazba/p024-521-1920.webp" loading="lazy" width="847" height="90" alt=""><span class="transcript">P(výhra) = P(auto je za p ‌uvodně vybranými dveřmi) = 1 3</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Hra, kdy změníme původní volbu:</li>
</ul>

<div class="facsimile" style="width:27.561em" data-crop="24,493,2101,1395,2269" data-label-masks=""><img src="assets/sazba/p024-493-2101.webp" loading="lazy" width="902" height="168" alt=""><span class="transcript">P(prohra) = P(auto je za původně vybranými dveřmi) = 1 3 P(výhra) = 1 −P(prohra) = 2 3</span></div>

<a class="source-page" id="strana-25" href="assets/BI-PST-Textbook.pdf#page=25">Strana 25</a>

<p>Poučení:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> U složitého jevu se zamysleme nad jeho doplňkem.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Pokud veříme, že si po získání nové informace změnou nem ‌užeme uškodit, stojí za úvahu provést změnu i bez výpočtu.</li>
<li><span class="item-marker" aria-hidden="true">•</span> POZOR: Podmíněná pravděpodobnost nemusí být vyšší než nepodmíněná!</li>
</ul>

<h4 class="topic-heading"><strong>Správná interpretace podmíněné pravděpodobnosti</strong></h4>

<p>Za chybným výkladem informací často stojí nesprávné porozumění podmíněným pravdě&shy;podobnostem:</p>

<div class="admonition example"><p class="admonition-title">Příklad 2.14 <span class="statement-name">(– nehody pod vlivem)<strong>.</strong></span></p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Zjistili jsme, že zhruba 10% smrtelných dopravních nehod je způsobeno řidiči pod vlivem alkoholu (43 z 421 úmrtí na silnicích v ČR v roce 2025 dle <a href="https://policie.gov.cz/documents/202512informace?disposition=attachment">policejní</a> <a href="https://policie.gov.cz/documents/202512informace?disposition=attachment">ročenky</a>).</li>
<li><span class="item-marker" aria-hidden="true">•</span> To ale znamená, že 90% smrtelných nehod je způsobeno střízlivými řidiči!</li>
<li><span class="item-marker" aria-hidden="true">•</span> Máme se tedy mít na pozoru před střízlivými řidiči?</li>
</ul>

<p>Jistě, že ne. Musíme se mít na pozoru před podmíněnými pravděpodobnostmi. Získaný údaj nám říká, že ze všech nehod, podíl těch, co jsou způsobeny opilými řidiči, je 10%. Tedy</p>

<div class="facsimile" style="width:40.944em" data-crop="25,235,1218,1575,1608" data-label-masks=""><img src="assets/sazba/p025-235-1218.webp" loading="lazy" width="1340" height="390" alt=""><span class="transcript">P(opilý|nehoda) = 0.1. Snažíme se zjistit opačně podmíněnou pravděpodobnost P(nehoda|opilý). Jiná studie zjistila, že méně než 1% osob řídí pod vlivem alkoholu. Pravděpodobnost nehody je složité určit, ale jsme schopni spočítat, o kolik je větší pravděpodobnost zavinění nehody opilým řidičem oproti střízlivému: P(nehoda|opilý) P(nehoda|střízlivý) = P(nehoda ∩opilý)/ P(opilý) P(nehoda ∩střízlivý)/ P(střízlivý) = P(opilý|nehoda) · P(nehoda)/ P(opilý) P(střízlivý|nehoda) · P(nehoda)/ P(střízlivý) = 0.1/0.01 0.9/0.99 = 11.</span></div>

<p>Tedy u řidičů pod vlivem alkoholu je alespoň 11x vyšší pravděpodobnost, že způsobí smrtelnou dopravní nehodu.</p>

</div>

## 2.2 Nezávislost náhodných jevů {#subsection-2-2}

<p>Intuitivně:<em> A</em> a<em> B</em> jsou nezávislé, pokud pravděpodobnost jevu<em> A</em> není ovlivněná informací, že <em>B</em> nastalo, P(<em>A</em>|<em>B</em>) = P(<em>A</em>), a naopak, P(<em>B</em>|<em>A</em>) = P(<em>B</em>).</p>

<div class="admonition definition"><p class="admonition-title">Definice 2.15.</p>

<p>Náhodné jevy <em>A</em> a <em>B</em> se nazývají <em>nezávislé</em>, pokud</p>

<div class="facsimile" style="width:11.153em" data-crop="25,722,1964,1087,2010" data-label-masks=""><img src="assets/sazba/p025-722-1964.webp" loading="lazy" width="365" height="46" alt=""><span class="transcript">P(A ∩B) = P(A) P(B).</span></div>

<p>Obecně, soubor jevů {<em>A</em><sub><em>i</em></sub><sub> :</sub> <em>i</em> ∈ <em>I</em>} se nazývá <em>nezávislý</em>, jestliže</p>

<div class="facsimile" style="width:10.603em" data-crop="25,731,2088,1078,2197" data-label-masks=""><img src="assets/sazba/p025-731-2088.webp" loading="lazy" width="347" height="109" alt=""><span class="transcript">\ ! Y Ai P(Ai) P = i∈J i∈J</span></div>

<p>pro všechny neprázdné konečné podmnožiny <em>J</em> indexové množiny <em>I</em>.</p>

</div>

<a class="source-page" id="strana-26" href="assets/BI-PST-Textbook.pdf#page=26">Strana 26</a>

<div class="admonition example"><p class="admonition-title">Příklad 2.16</p>

<div class="facsimile" style="width:40.914em" data-crop="26,235,341,1574,423" data-label-masks="8,2,129,35 129,2,144,35 144,2,211,35"><img src="assets/sazba/p026-235-341.webp" loading="lazy" width="1339" height="82" alt=""><span class="transcript">(– hod kostkou). Uvažujme jev A: padne sudé číslo a jev B: padne číslo menší než 3.</span></div>

<p><em>Jsou jevy A a B nezávislé?</em></p>

<div class="facsimile" style="width:22.092em" data-crop="26,543,503,1266,675" data-label-masks=""><img src="assets/sazba/p026-543-503.webp" loading="lazy" width="723" height="172" alt=""><span class="transcript">A = {2, 4, 6}, B = {1, 2}, A ∩B = {2} 6 a P(A) P(B) = 3 6 · 2 6 = 1 6. P(A ∩B) = 1</span></div>

<p>Tudíž jevy <em>A</em> a <em>B jsou nezávislé</em>.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 2.17</p>

<div class="facsimile" style="width:40.853em" data-crop="26,235,772,1572,1067" data-label-masks="8,3,129,35 129,3,141,35 141,3,208,35"><img src="assets/sazba/p026-235-772.webp" loading="lazy" width="1337" height="295" alt=""><span class="transcript">(– hod kostkou). Uvažujme jev A: padne sudé číslo a jev B: padne šestka. Jsou jevy A a B nezávislé? A = {2, 4, 6}, B = {6}, A ∩B = {6} 6 a P(A) P(B) = 3 6 · 1 6 = 1 12. P(A ∩B) = 1</span></div>

<p>Tudíž jevy <em>A</em> a <em>B nejsou nezávislé</em>.</p>

</div>

<h3 class="topic-heading"><strong>Vztah nezávislosti a podmíněné pravděpodobnosti</strong></h3>

<p>Nechť <em>A</em> a <em>B</em> jsou nezávislé a P(<em>B</em>)<em> &gt;</em> 0. Potom zřejmě</p>

<div class="facsimile" style="width:19.769em" data-crop="26,581,1311,1228,1402" data-label-masks=""><img src="assets/sazba/p026-581-1311.webp" loading="lazy" width="647" height="91" alt=""><span class="transcript">P(A|B) = P(A ∩B) P(B) = P(A) P(B) P(B) = P(A).</span></div>

<p>Pro <em>A</em> a <em>B</em> nezávislé nám znalost <em>B</em> nepřinese žádnou informaci o <em>A</em>.</p>

<div class="admonition theorem"><p class="admonition-title">Věta 2.18.</p>

<p><em>Jsou-li jevy A a B nezávislé, pak i A a B</em><sup><em>c</em></sup> <em>(A</em><sup><em>c</em></sup> <em>a B; A</em><sup><em>c</em></sup> <em>a B</em><sup><em>c</em></sup><em>) jsou nezávislé.</em></p>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 2.19.</p>

<p><em>Je-li</em> (<em>A</em><sub><em>i</em></sub>)<sub><em>i</em></sub><sub>∈</sub><sub><em>I</em></sub> <em>soubor nezávislých jevů, pak pro libovolnou konečnou podmnožinu</em> ∅̸ =<em> J</em> ⊂ <em>I, je</em></p>

<div class="facsimile" style="width:15.675em" data-crop="26,648,1688,1161,1741" data-label-masks=""><img src="assets/sazba/p026-648-1688.webp" loading="lazy" width="513" height="53" alt=""><span class="transcript">P(∩i∈JAi| ∩i∈I\J Ai) = P(∩i∈JAi).</span></div>

</div>

<h3 class="topic-heading"><strong>Nezávislé vs. neslučitelné jevy</strong></h3>

<p><em>Častým omylem je nesprávně pokládat jevy A a B za nezávislé, pokud A</em> ∩ <em>B</em> = ∅<em>.</em></p>

<p>Ve skutečnosti ale neslučitelné jevy<em> A</em> a<em> B</em> mohou být nezávislé, jen pokud P(<em>A</em>) = 0 nebo P(<em>B</em>) = 0.</p>

<p>Když<em> A</em> a<em> B</em> jsou neslučitelné s nenulovými pravděpodobnostmi, tak pokud víme, že nastal jev <em>B</em>, je jasné, že jev <em>A</em> nastat nemůže.</p>

<p>Zatímco neslučitelnost je množinový pojem, nezávislost je pojem pravděpodobnostní.</p>

<a class="source-page" id="strana-27" href="assets/BI-PST-Textbook.pdf#page=27">Strana 27</a>

<h3 class="topic-heading"><strong>Podmíněná nezávislost</strong></h3>

<div class="admonition definition"><p class="admonition-title">Definice 2.20.</p>

<div class="facsimile" style="width:40.914em" data-crop="27,235,408,1574,564" data-label-masks="8,3,140,35 140,3,150,35 150,3,227,35"><img src="assets/sazba/p027-235-408.webp" loading="lazy" width="1339" height="156" alt=""><span class="transcript">Nechť (Ω, F, P) je pravděpodobnostní prostor a C je náhodný jev s P(C) &gt; 0. Náhodné jevy A a B se nazývají podmíněně nezávislé za podmínky C, pokud P(A ∩B|C) = P(A|C) P(B|C).</span></div>

<p>Připomenutí:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Q</em>(<em>A</em>) = P(<em>A</em>|<em>C</em>) je pravděpodobnostní míra.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Podmíněná nezávislost je tedy nezávislost vzhledem k pravděpodobnostní míře <em>Q</em>.</li>
</ul>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 2.21</p>

<div class="facsimile" style="width:40.944em" data-crop="27,235,798,1575,1075" data-label-masks="7,3,204,36"><img src="assets/sazba/p027-235-798.webp" loading="lazy" width="1340" height="277" alt=""><span class="transcript">(– hod sedmistěnnou kostkou). Hodíme sedmistěnnou kostkou, kde jsou všechny strany stejně pravděpodobné. Uvažujme: Jev A: padne sudé číslo. Jev B: padne číslo menší než 3. Jsou jevy A a B nezávislé? A = {2, 4, 6}, B = {1, 2}, A ∩B = {2} 7 a P(A) · P(B) = 3 7 · 2 7 = 6 49. P(A ∩B) = 1</span></div>

<p>Tudíž jevy <em>A</em> a <em>B nejsou nezávislé</em>.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 2.22 <span class="statement-name">(– hod sedmistěnnou kostkou + podmínka)<strong>.</strong></span></p>

<p>Uvažujme navíc jev <em>C</em>: padne nejvýš šestka. <em>Jsou jevy A a B podmíněně nezávislé při daném C?</em></p>

<div class="facsimile" style="width:24.567em" data-crop="27,501,1222,1305,1413" data-label-masks=""><img src="assets/sazba/p027-501-1222.webp" loading="lazy" width="804" height="191" alt=""><span class="transcript">P(A ∩B|C) = P(A ∩B ∩C) P(C) = P({2}) P({1, ...6}) = 1/7 6/7 = 1 6 P(A|C) · P(B|C) = 3/7 6/7 · 2/7 6/7 = 1 6.</span></div>

<p>Tudíž jevy <em>A</em> a <em>B jsou podmíněně nezávislé</em> při daném <em>C</em>.</p>

</div>
