<a class="source-page" id="strana-123" href="assets/BI-PST-Textbook.pdf#page=123">Strana 123</a>

# 8 Intervalové odhady {#section-8}

## 8.1 Intervaly spolehlivosti {#subsection-8-1}

<p>Místo bodového odhadu parametru <em>θ</em> nás může zajímat <em>interval</em>, ve kterém leží <em>skutečná</em> <em>hodnota</em> parametru s <em>danou</em> vysokou <em>pravděpodobností</em> 1 − <em>α</em>:</p>

<div class="admonition definition"><p class="admonition-title">Definice 8.1.</p>

<div class="facsimile" style="width:40.914em" data-crop="123,235,658,1574,832" data-label-masks="8,3,140,35 140,3,150,35 150,3,209,35"><img src="assets/sazba/p123-235-658.webp" loading="lazy" width="1339" height="174" alt=""><span class="transcript">Nechť X1, . . . , Xn je náhodný výběr z rozdělení určeného parametrem θ. Inter- val (L, U) s krajními body určenými statistikami L ≡L(X) ≡L(X1, . . . , Xn) a U ≡U(X) ≡ U(X1, . . . , Xn) splňující  = 1 −α L &lt; θ &lt; U P</span></div>

<p>se nazývá 100·(1−<em>α</em>)%<em> interval</em> <em>spolehlivosti</em>, případně<em> konfidenční</em> <em>interval</em>. Statistika<em> L</em> resp. <em>U</em> se nazývá <em>dolní</em> resp. <em>horní</em> mez intervalu spolehlivosti. Číslo (1 − <em>α</em>) se nazývá <em>hladina</em> <em>spolehlivosti</em>.</p>

</div>

<p><strong>Intervaly</strong> <strong>spolehlivosti</strong> <strong>–</strong> <strong>poznámky</strong></p>

<div class="facsimile" style="width:25.758em" data-crop="123,275,1138,1118,1234" data-label-masks=""><img src="assets/sazba/p123-275-1138.webp" loading="lazy" width="843" height="96" alt=""><span class="transcript">• Platí tedy  = 1 −α. θ ∈(L, U) P</span></div>

<div class="facsimile" style="width:24.903em" data-crop="123,275,1279,1090,1375" data-label-masks=""><img src="assets/sazba/p123-275-1279.webp" loading="lazy" width="815" height="96" alt=""><span class="transcript">• To znamená, že  = α. θ /∈(L, U) P</span></div>

<p>• Pro <em>oboustranný</em> (<em>symetrický</em>) interval spolehlivosti volíme <em>L</em> a <em>U</em> tak, aby platilo</p>

<div class="facsimile" style="width:15.858em" data-crop="123,686,1488,1205,1578" data-label-masks=""><img src="assets/sazba/p123-686-1488.webp" loading="lazy" width="519" height="90" alt=""><span class="transcript">2 a P(U &lt; θ) = α P(θ &lt; L) = α 2 .</span></div>

<p>• Nejčastěji se používají hodnoty <em>α</em> = 0<em>.</em>05 nebo <em>α</em> = 0<em>.</em>01, tj. hledáme 95% nebo 99% interval spolehlivosti.</p>

### 8.1.1 Jednostranné intervaly spolehlivosti {#subsubsection-8-1-1}

<p>Pokud nás zajímá jen dolní resp. horní mez, konstruujeme statistiky <em>L</em> resp. <em>U</em> tak, aby</p>

<div class="facsimile" style="width:30.831em" data-crop="123,235,1893,1244,2097" data-label-masks=""><img src="assets/sazba/p123-235-1893.webp" loading="lazy" width="1009" height="204" alt=""><span class="transcript"> = 1 −α resp. P  = 1 −α, L &lt; θ θ &lt; U P neboli  = α resp. P  = α. θ &lt; L U &lt; θ P</span></div>

<p>Interval (<em>L,</em> +∞) nazýváme <em>horní</em> <em>interval</em> <em>spolehlivosti</em>. Interval (−∞<em>, U</em>) nazýváme <em>dolní</em> <em>interval</em> <em>spolehlivosti</em>.</p>

<p>Hovoříme pak o <em>jednostranných</em> intervalech spolehlivosti.</p>

<a class="source-page" id="strana-124" href="assets/BI-PST-Textbook.pdf#page=124">Strana 124</a>

### 8.1.2 Obecný postup sestavení intervalů spolehlivosti {#subsubsection-8-1-2}

<p><strong>Postup</strong> <strong>sestavení</strong> <strong>intervalů</strong> <strong>spolehlivosti</strong></p>

<p>Existuje více možností, jak sestavit konfidenční intervaly, v závislosti na sledovaném roz&shy;dělení a významu parametrů. Budeme používat následující obecný postup:</p>

<p>• Najděme statistiku <em>H</em>(<em>θ</em>), která:</p>

<p><strong>–</strong> závisí na odhadovaném parametru <em>θ</em>,</p>

<p><strong>–</strong> závisí na náhodném výběru <em>X</em><sub>1</sub><em>, ..., X</em><sub><em>n</em></sub>,</p>

<p><strong>–</strong> má známé rozdělení.</p>

<p>• Nalezneme takové meze <em>h</em><sub><em>L</em></sub> a <em>h</em><sub><em>U</em></sub>, pro které</p>

<div class="facsimile" style="width:13.383em" data-crop="124,726,914,1164,990" data-label-masks=""><img src="assets/sazba/p124-726-914.webp" loading="lazy" width="438" height="76" alt=""><span class="transcript"> = 1 −α. hL &lt; H(θ) &lt; hU P</span></div>

<p>• Úpravou nerovností osamostatníme <em>θ</em> a získáme</p>

<div class="facsimile" style="width:10.786em" data-crop="124,769,1105,1122,1176" data-label-masks=""><img src="assets/sazba/p124-769-1105.webp" loading="lazy" width="353" height="71" alt=""><span class="transcript"> = 1 −α. L &lt; θ &lt; U P</span></div>

<p>Statistiku <em>H</em>(<em>θ</em>) často volíme s ohledem na rozdělení příslušného bodového odhadu <em>θ</em>, např. výběrového průměru pro střední hodnotu a výběrového rozptylu pro rozptyl.</p>

## 8.2 Intervaly spolehlivosti pro střední hodnotu {#subsection-8-2}

### 8.2.1 Při známém rozptylu {#subsubsection-8-2-1}

<div class="admonition theorem"><p class="admonition-title">Věta 8.2.</p>

<p><em>Uvažujme</em> <em>náhodný</em> <em>výběr</em> <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> <em>z</em> <em>normálního</em> <em>rozdělení</em> N(<em>µ, σ</em><sup>2</sup>) <em>a</em> <em>předpoklá&shy;</em><em>dejme,</em> <em>že</em> <em>známe</em> <em>rozptyl</em> <em>σ</em><sup>2</sup><em>.</em> <em>Oboustranný</em> 100 · (1 − <em>α</em>)% <em>interval</em> <em>spolehlivosti</em> <em>pro</em> <em>µ</em> <em>je</em></p>

<div class="facsimile" style="width:15.431em" data-crop="124,652,1635,1157,1725" data-label-masks=""><img src="assets/sazba/p124-652-1635.webp" loading="lazy" width="505" height="90" alt=""><span class="transcript">σ √n σ √n , ¯Xn + zα/2   ¯Xn −zα/2 ,</span></div>

<p><em>kde</em> <em>z</em><sub><em>α/</em></sub><sub>2</sub> = Φ<sup>−</sup><sup>1</sup>(1−<em>α/</em>2) <em>je</em> kritická hodnota <em>standardního</em> <em>normálního</em> <em>rozdělení,</em> <em>tj.</em> <em>číslo,</em> <em>pro</em> <em>které</em> <em>platí</em> P(<em>Z</em> <em>&gt; z</em><sub><em>α/</em></sub><sub>2</sub>) =<em> α/</em>2 <em>pro</em> <em>Z</em> ∼ N(0<em>,</em> 1)<em>.</em></p>

<p><em>Jednostranné</em> 100 · (1 − <em>α</em>)% <em>intervaly</em> <em>spolehlivosti</em> <em>pro</em> <em>µ</em> <em>jsou</em> <em>pak</em></p>

<div class="facsimile" style="width:22.397em" data-crop="124,538,1923,1271,2014" data-label-masks=""><img src="assets/sazba/p124-538-1923.webp" loading="lazy" width="733" height="91" alt=""><span class="transcript">σ √n , +∞ σ √n     ¯Xn −zα −∞, ¯Xn + zα a</span></div>

<p><em>při</em> <em>stejném</em> <em>značení.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.944em" data-crop="124,235,2129,1575,2256" data-label-masks="8,2,105,35"><img src="assets/sazba/p124-235-2129.webp" loading="lazy" width="1340" height="127" alt=""><span class="transcript">Nejprve ukážeme, že průměr i.i.d. náhodných veličin z normálního rozdělení má také normální rozdělení, ale s jinými parametry. Pro důkaz využijeme momentovou vytvořující funkci MX(s) = E[esX].</span></div>

<a class="source-page" id="strana-125" href="assets/BI-PST-Textbook.pdf#page=125">Strana 125</a>

<p>Momentová vytvořující funkce normálního rozdělení s parametry <em>µ</em> a <em>σ</em><sup>2</sup> je:</p>

<div class="facsimile" style="width:37.919em" data-crop="125,332,405,1573,887" data-label-masks=""><img src="assets/sazba/p125-332-405.webp" loading="lazy" width="1241" height="482" alt=""><span class="transcript">+∞ Z +∞ Z 2πσ2 e−(x−µ)2 2πσ2 e−x2−2xµ+µ2−2σ2sx 2σ2 dx esx · 1 √ 1 √ 2σ2 dx = MX(s) = E[esX] = −∞ −∞ +∞ Z 2πσ2 e−(x−(µ+σ2s)) 2+µ2−(µ+σ2s)2 1 √ 2σ2 dx = −∞ +∞ Z 2πσ2 e−(x−(µ+σ2s)) 2 1 √ = eµs−σ2s2 = eµs−σ2s2 2σ2 dx 2 2 −∞ | {z } 1</span></div>

</details>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.944em" data-crop="125,235,928,1575,1263" data-label-masks="8,2,105,35"><img src="assets/sazba/p125-235-928.webp" loading="lazy" width="1340" height="335" alt=""><span class="transcript">Momentová vytvořující funkce součtu nezávislých veličin je součinem jejich vytvořu- jících funkcí. Pro součet i.i.d. normáně rozdělených veličin tak: Msum(s) = E[esPn i=1 Xi] = E[esX1 · ... · esXn] nezávislost = E[esX1] · ... · E[esXn] n Y stejné rozdělení = (M(s))n Mi(s) = i=1 2 n eµs−σ2s2 = enµs−nσ2s2  2 . =</span></div>

<div class="facsimile" style="width:40.944em" data-crop="125,235,1305,1575,1387" data-label-masks=""><img src="assets/sazba/p125-235-1305.webp" loading="lazy" width="1340" height="82" alt=""><span class="transcript">Porovnáme-li s vytvořující funkcí jedné normálně rozdělené veličiny, vidíme, že vytvořující funkce součtu odpovídá normálnímu rozdělení N(nµ, nσ2).</span></div>

</details>

<div class="facsimile" style="width:26.644em" data-crop="125,455,1409,1327,1436" data-label-masks=""><img src="assets/sazba/p125-455-1409.webp" loading="lazy" width="872" height="27" alt=""><span class="transcript">n   !   ! µ, nσ2 µ, σ2</span></div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="125,235,1435,1574,1635" data-label-masks="8,11,105,44"><img src="assets/sazba/p125-235-1435.webp" loading="lazy" width="1339" height="200" alt=""><span class="transcript">Xi ∼N(nµ, nσ2) a proto ¯Xn ∼N X  Tedy = N . Tudíž po prove- n2 n i=1 dení standardizace je ¯Xn −µ σ/√n ∼N(0, 1). Z =</span></div>

<p>Z definice <em>kritické</em> <em>hodnoty</em> <em>z</em><sub><em>α/</em></sub><sub>2</sub>: P(<em>Z</em> <em>&gt;</em> <em>z</em><sub><em>α/</em></sub><sub>2</sub>) = <em>α/</em>2 plyne, že P(<em>Z</em> <em>&lt;</em> <em>z</em><sub><em>α/</em></sub><sub>2</sub>) = 1 − P(<em>Z</em> <em>&gt;</em> <em>z</em><sub><em>α/</em></sub><sub>2</sub>) = 1 − <em>α/</em>2<em>.</em> To znamená, že</p>

<div class="facsimile" style="width:39.906em" data-crop="125,252,1760,1558,1813" data-label-masks=""><img src="assets/sazba/p125-252-1760.webp" loading="lazy" width="1306" height="53" alt=""><span class="transcript">P(z1−α/2 &lt; Z &lt; zα/2) = P(Z &lt; zα/2) −P(Z &lt; z1−α/2) = 1 −α/2 −(1 −1 + α/2) = 1 −α.</span></div>

<p>Ze symetrie N(0<em>,</em> 1) plyne <em>z</em><sub>1</sub><sub>−</sub><sub><em>α/</em></sub><sub>2</sub> = −<em>z</em><sub><em>α/</em></sub><sub>2</sub>. Po dosazení dostaneme</p>

<div class="facsimile" style="width:39.997em" data-crop="125,264,1908,1573,2241" data-label-masks=""><img src="assets/sazba/p125-264-1908.webp" loading="lazy" width="1309" height="333" alt=""><span class="transcript">¯Xn −µ σ/√n &lt; zα/2   ! 1 −α = P(z1−α/2 &lt; Z &lt; zα/2) = P −zα/2 &lt; σ √n &lt; ¯Xn −µ &lt; zα/2 σ √n σ √n &gt; µ −¯Xn &gt; −zα/2 σ √n     −zα/2 zα/2 = P = P σ √n &lt; µ −¯Xn &lt; zα/2 σ √n σ √n &lt; µ &lt; ¯Xn + zα/2 σ √n     ¯Xn −zα/2 −zα/2 . = P = P</span></div>

</details>

<a class="source-page" id="strana-126" href="assets/BI-PST-Textbook.pdf#page=126">Strana 126</a>

<p><strong>Poznámky</strong> <strong>a</strong> <strong>shrnutí</strong></p>

<div class="facsimile" style="width:23.192em" data-crop="126,530,399,1289,1013" data-label-masks=""><img src="assets/sazba/p126-530-399.webp" loading="lazy" width="759" height="614" alt=""><span class="transcript">¯ Xn−µ σ/√n ∼N(0, 1) Z = Oboustrann´y 1 −α α/2 α/2 0 zα/2 −zα/2 = z1−α/2 Jednostrann´y 1 −α α 0 zα −∞</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 8.3</p>

<p>(– IQ žáků 8.třídy)<strong>.</strong> IQ žáků osmé třídy se řídí normálním rozdělením N(<em>µ, σ</em><sup>2</sup>) s rozptylem <em>σ</em><sup>2</sup> = 9 známým ze zkušenosti. <em>Chceme</em> <em>získat</em> <em>oboustranný</em> <em>intervalový</em> <em>odhad</em> <em>pro</em> <em>střední</em> <em>hodnotu</em> <em>IQ</em> <em>o</em> <em>spolehlivosti</em> 95%<em>.</em> Testů se zůčastnilo 16 žáků, naměřili jsme tyto hodnoty:</p>

<div class="facsimile" style="width:40.914em" data-crop="126,235,1158,1574,1367" data-label-masks=""><img src="assets/sazba/p126-235-1158.webp" loading="lazy" width="1339" height="209" alt=""><span class="transcript">111, 116, 105, 111, 110, 114, 108, 106, 112, 108, 112, 111, 105, 111, 108, 110. √ Pro intervalový odhad potřebujeme výběrový průměr ¯Xn .= 109.9, směrodatnou odchylku σ = σ2 = 3 a příslušnou kritickou hodnotu. Protože spolehlivost intervalu má být 95%, máme 1 −α = 0.95 ⇔ α = 0.05 ⇔ α/2 = 0.025.</span></div>

<p>Kritickou hodnotu získáme z tabulek jako</p>

<div class="facsimile" style="width:14.269em" data-crop="126,671,1430,1138,1495" data-label-masks=""><img src="assets/sazba/p126-671-1430.webp" loading="lazy" width="467" height="65" alt=""><span class="transcript">zα/2 = z0.025 = Φ−1(0.975) .= 1.96.</span></div>

<p>95% oboustranný interval spolehlivosti pak je</p>

<div class="facsimile" style="width:26.675em" data-crop="126,468,1586,1341,1756" data-label-masks=""><img src="assets/sazba/p126-468-1586.webp" loading="lazy" width="873" height="170" alt=""><span class="transcript">  σ √n , ¯Xn + zα/2 σ √n ¯Xn −zα/2 (L, U) =   109.9 −1.96 3 √ 16 , 109.9 + 1.96 3 √ .= (108.4, 111.3). .= 16</span></div>

</div>

<p><strong>Intervalové</strong> <strong>odhady</strong> <strong>založené</strong> <strong>na</strong> <strong>CLV</strong></p>

<p>Pro získání intervalů spolehlivosti pro střední hodnotu jsme použili faktu, že standardizovaný výběrový průměr má pro <em>X</em><sub><em>i</em></sub> ∼ N(<em>µ, σ</em><sup>2</sup>) standardní normální rozdělení:</p>

<div class="facsimile" style="width:8.372em" data-crop="126,769,1949,1043,2048" data-label-masks=""><img src="assets/sazba/p126-769-1949.webp" loading="lazy" width="274" height="99" alt=""><span class="transcript">¯Xn −µ σ/√n ∼N(0, 1).</span></div>

<p>Centrální limitní věta nám říká, že výběrový průměr veličin z libovolného rozdělení se střední hodnotou <em>µ</em> a konečným rozptylem <em>σ</em><sup>2</sup> konverguje k normálnímu rozdělení:</p>

<div class="facsimile" style="width:9.625em" data-crop="126,748,2162,1063,2261" data-label-masks=""><img src="assets/sazba/p126-748-2162.webp" loading="lazy" width="315" height="99" alt=""><span class="transcript">¯Xn −µ σ/√n n→∞ −→N(0, 1).</span></div>

<a class="source-page" id="strana-127" href="assets/BI-PST-Textbook.pdf#page=127">Strana 127</a>

<p>Toho využijeme pro konstrukci konfidenčních intervalů pro jiná než normální rozdělení.</p>

<div class="facsimile" style="width:40.914em" data-crop="127,235,381,1574,552" data-label-masks=""><img src="assets/sazba/p127-235-381.webp" loading="lazy" width="1339" height="171" alt=""><span class="transcript">V důsledku centrální limitní věty můžeme pro velké n stejné intervaly spolehlivosti použít přibližně i pro náhodný výběr z libovolného rozdělení. Uvažujme náhodný výběr X1, . . . , Xn z rozdělení s E Xi = µ a var Xi = σ2 a předpoklá- dejme, že známe rozptyl σ2.</span></div>

<p><em>Oboustranný</em> 100 · (1 − <em>α</em>)% <em>interval</em> <em>spolehlivosti</em> pro <em>µ</em> můžeme při dostatečně velkém <em>n</em> určit stejně, jako pro výběr z normálního rozdělení:</p>

<div class="facsimile" style="width:15.431em" data-crop="127,652,665,1157,756" data-label-masks=""><img src="assets/sazba/p127-652-665.webp" loading="lazy" width="505" height="91" alt=""><span class="transcript">σ √n , ¯Xn + zα/2 σ √n   ¯Xn −zα/2 ,</span></div>

<p>kde <em>z</em><sub><em>α/</em></sub><sub>2</sub> je kritická hodnota N(0<em>,</em> 1). Jednostranné intervaly analogicky.</p>

<p>• <em>Přibližná</em> spolehlivost intervalu je pak 1 − <em>α</em>.</p>

<p>• Dostatečný rozsah výběru obvykle znamená <em>n</em> = 30 či <em>n</em> = 50. V případě rozdělení výrazně odlišných od normálního (více vrcholů hustoty, šikmost) musí často být<em> n</em> ještě vyšší.</p>

<p><strong>Odhad</strong> <strong>střední</strong> <strong>hodnoty</strong> <strong>pro</strong> <strong>jiné</strong> <strong>než</strong> <strong>normální</strong> <strong>rozdělení</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 8.4</p>

<p>(– volební účast)<strong>.</strong> Provedli jsme průzkum z cílem zjistit předpokládanou volební účast. Z 400 respondentů 240 odpovědělo, že volit půjde, zbytek že nepůjde.</p>

<p><em>Odhadněme</em> <em>volební</em> <em>účast</em> <em>a</em> <em>sestavme</em> <em>příslušný</em> 95% <em>konfidenční</em> <em>interval.</em> Odpovědi si můžeme představit jako Bernoulliho náhodné veličiny:</p>

<div class="facsimile" style="width:23.558em" data-crop="127,517,1418,1288,1513" data-label-masks=""><img src="assets/sazba/p127-517-1418.webp" loading="lazy" width="771" height="95" alt=""><span class="transcript">( 1 pokud i-tý respondent řekl, že půjde volit 0 pokud i-tý respondent řekl, že nepůjde volit. Xi =</span></div>

<p>Víme, že pak</p>

<div class="facsimile" style="width:17.325em" data-crop="127,621,1571,1188,1630" data-label-masks=""><img src="assets/sazba/p127-621-1571.webp" loading="lazy" width="567" height="59" alt=""><span class="transcript">µ = E Xi = p, σ2 = var Xi = p(1 −p).</span></div>

<p>Pravděpodobnost <em>p</em>, že náhodný člověk půjde volit, je střední hodnotou rozdělení. Odhadneme ji výběrovým průměrem:</p>

<div class="facsimile" style="width:14.392em" data-crop="127,669,1758,1140,1864" data-label-masks=""><img src="assets/sazba/p127-669-1758.webp" loading="lazy" width="471" height="106" alt=""><span class="transcript">n X ˆpn = 1 Xi = 240 400 = 6 10 = 60%. n i=1</span></div>

<p>Rozptyl pak můžeme odhadnout jako</p>

<div class="facsimile" style="width:14.147em" data-crop="127,673,1949,1136,2033" data-label-masks=""><img src="assets/sazba/p127-673-1949.webp" loading="lazy" width="463" height="84" alt=""><span class="transcript">n = ˆpn(1 −ˆpn) = 6 10 · 4 10 = 24 100. ˆσ2</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 8.4</p>

<p>(– volební účast, pokračování)<strong>.</strong> Přibližný interval spolehlivosti pro <em>µ</em> můžeme sestavit na základě CLV i pro Bernoulliho rozdělení jako</p>

<div class="facsimile" style="width:19.403em" data-crop="127,587,2171,1222,2261" data-label-masks=""><img src="assets/sazba/p127-587-2171.webp" loading="lazy" width="635" height="90" alt=""><span class="transcript">σ √n , ¯Xn + zα/2 σ √n   ¯Xn −zα/2 (L, U) = .</span></div>

<a class="source-page" id="strana-128" href="assets/BI-PST-Textbook.pdf#page=128">Strana 128</a>

<div class="facsimile" style="width:40.914em" data-crop="128,235,323,1574,710" data-label-masks=""><img src="assets/sazba/p128-235-323.webp" loading="lazy" width="1339" height="387" alt=""><span class="transcript">Rozptyl σ2 neznáme, ale můžeme jej za cenu určité ztráty přesnosti nahradit odhadem ˆσ2 n = ˆpn(1 −ˆpn). Přibližný konfidenční interval pak bude   ! p p ˆpn(1 −ˆpn) √n , ˆpn + zα/2 ˆpn(1 −ˆpn) √n ˆpn −zα/2 (L, U) =   ! p p 24/100 √ 24/100 √ 6 10 −1.96 400 , 6 10 + 1.96 = 400 = (0.552, 0.648) .</span></div>

<p>Tedy s přibližně 95% spolehlivostí můžeme říct, že k volbám půjde něco mezi 55<em>.</em>2% a 64<em>.</em>8% obyvatel.</p>

</div>

### 8.2.2 Při neznámém rozptylu {#subsubsection-8-2-2}

<p>Často ale rozptyl <em>σ</em><sup>2</sup> neznáme a máme k dispozici jen pozorovaná data.</p>

<p>V minulém příkladě jsme rozptyl odhadli za cenu ztráty přesnosti.</p>

<p>Nabízí se, neznámý rozptyl odhadnout pomocí výběrového rozptylu:</p>

<div class="facsimile" style="width:12.008em" data-crop="128,708,1229,1101,1341" data-label-masks=""><img src="assets/sazba/p128-708-1229.webp" loading="lazy" width="393" height="112" alt=""><span class="transcript">n X n = 1 n −1 (Xi −¯Xn)2. s2 i=1</span></div>

<p>Prozkoumáme, jak intervaly spolehlivosti příslušně upravit, aby jejich přesnost byla právě 1 − <em>α</em>.</p>

<p><strong>Chí-kvadrát</strong> <strong>a</strong> <strong>Studentovo</strong> <strong>rozdělení</strong></p>

<p>Použijeme následující dvě rozdělení, jejichž kritické hodnoty lze najít v tabulkách:</p>

<div class="admonition definition"><p class="admonition-title">Definice 8.5.</p>

<p>Uvažujme náhodný výběr <em>Y</em><sub>1</sub><em>, . . . , Y</em><sub><em>n</em></sub> z normálního rozdělení N(0<em>,</em> 1). Pak ří&shy;káme, že náhodná veličina</p>

<div class="facsimile" style="width:5.317em" data-crop="128,817,1729,991,1840" data-label-masks=""><img src="assets/sazba/p128-817-1729.webp" loading="lazy" width="174" height="111" alt=""><span class="transcript">n X Y 2 Y = i i=1</span></div>

<p>má chí-kvadrát <em>(</em><em>χ</em><sup>2</sup><em>)</em> <em>rozdělení</em> <em>s</em> <em>n</em> <em>stupni</em> <em>volnosti</em>.</p>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 8.6.</p>

<div class="facsimile" style="width:40.914em" data-crop="128,235,1943,1574,2176" data-label-masks="7,9,140,42 140,9,155,42 155,9,213,42"><img src="assets/sazba/p128-235-1943.webp" loading="lazy" width="1339" height="233" alt=""><span class="transcript">Uvažujme náhodný výběr Y1, . . . , Yn z N(0, 1), veličinu Y = Pn i=1 Y 2 i a s ní nezávislou veličinu Z, také z N(0, 1). Pak říkáme, že náhodná veličina T = Z q Y n</span></div>

<p>má Studentovo t-<em>rozdělení</em> <em>s</em> <em>n</em> <em>stupni</em> <em>volnosti</em>.</p>

<a class="source-page" id="strana-129" href="assets/BI-PST-Textbook.pdf#page=129">Strana 129</a>

</div>

<div class="facsimile" style="width:28.936em" data-crop="129,235,341,1182,546" data-label-masks=""><img src="assets/sazba/p129-235-341.webp" loading="lazy" width="947" height="205" alt=""><span class="transcript">Chí-kvadrát rozdělení a výběrový rozptyl Odhadneme neznámý rozptyl σ2 pomocí výběrového rozptylu n X n = 1 n −1 (Xi −¯Xn)2. s2 i=1</span></div>

<p>Rozdělení výběrového rozptylu souvisí s chí-kvadrát rozdělením:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 8.7.</p>

<p><em>Uvažujme</em> <em>náhodný</em> <em>výběr</em> <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> <em>z</em> <em>normálního</em> <em>rozdělení</em> N(<em>µ, σ</em><sup>2</sup>)<em>.</em> <em>Potom</em></p>

<div class="facsimile" style="width:4.614em" data-crop="129,829,684,980,779" data-label-masks=""><img src="assets/sazba/p129-829-684.webp" loading="lazy" width="151" height="95" alt=""><span class="transcript">(n −1)s2 n σ2</span></div>

<p><em>má</em> chí-kvadrát <em>rozdělení</em> <em>s</em> <em>n</em> − 1 <em>stupni</em> <em>volnosti.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="129,235,853,1573,891" data-label-masks="8,3,105,36"><img src="assets/sazba/p129-235-853.webp" loading="lazy" width="1338" height="38" alt=""><span class="transcript">Viz literatura.</span></div>

</details>

<p><strong>Studentovo</strong> <strong>t-rozdělení</strong> <strong>a</strong> <strong>výběrový</strong> <strong>průměr</strong></p>

<div class="facsimile" style="width:39.356em" data-crop="129,286,971,1574,1038" data-label-masks=""><img src="assets/sazba/p129-286-971.webp" loading="lazy" width="1288" height="67" alt=""><span class="transcript">q s2n souvisí s t-rozdělením: Rozdělení výběrového průměru se σ odhadnutým pomocí sn =</span></div>

<div class="admonition theorem"><p class="admonition-title">Věta 8.8.</p>

<p><em>Uvažujme</em> <em>náhodný</em> <em>výběr</em> <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> <em>z</em> <em>normálního</em> <em>rozdělení</em> N(<em>µ, σ</em><sup>2</sup>)<em>.</em> <em>Potom</em></p>

<div class="facsimile" style="width:5.867em" data-crop="129,807,1114,999,1215" data-label-masks=""><img src="assets/sazba/p129-807-1114.webp" loading="lazy" width="192" height="101" alt=""><span class="transcript">¯Xn −µ sn/√n T =</span></div>

<p><em>má</em> Studentovo t-<em>rozdělení</em> <em>s</em> <em>n</em> − 1 <em>stupni</em> <em>volnosti</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="129,235,1295,1574,1649" data-label-masks="8,3,105,35"><img src="assets/sazba/p129-235-1295.webp" loading="lazy" width="1339" height="354" alt=""><span class="transcript">Můžeme přepsat T jako: ¯ Xn−µ ¯Xn −µ p σ/√n r T = . s2n/n = (n−1)s2n σ2(n−1) Čitatel má standardní normální rozdělení N(0, 1), ve jmenovateli máme odmocninu z χ2 n−1 vyděleného n −1. Rozdělení ¯Xn a s2 n jsou nezávislá (viz literatura), tedy celý zlomek má skutečně rozdělení tn−1.</span></div>

</details>

<div class="facsimile" style="width:40.914em" data-crop="129,235,1668,1574,1779" data-label-masks=""><img src="assets/sazba/p129-235-1668.webp" loading="lazy" width="1339" height="111" alt=""><span class="transcript">q s2n. Standardizace ¯Xn s použitím sn vede na Studentovo t-rozdělení. Neznáme-li rozptyl, odhadneme hodnotu σ odmocninou z výběrového rozptylu sn =</span></div>

<div class="admonition theorem"><p class="admonition-title">Věta 8.9.</p>

<div class="facsimile" style="width:40.914em" data-crop="129,235,1789,1574,2191" data-label-masks="8,9,153,42"><img src="assets/sazba/p129-235-1789.webp" loading="lazy" width="1339" height="402" alt=""><span class="transcript">Uvažujme náhodný výběr X1, . . . , Xn z normálního rozdělení N(µ, σ2). Oboustranný 100 · (1 −α)% interval spolehlivosti pro µ je  sn √n , ¯Xn + tα/2,n−1 sn √n  ¯Xn −tα/2,n−1 , kde tα/2,n−1 je kritická hodnota Studentova t-rozdělení s n −1 stupni volnosti. Jednostranné 100 · (1 −α)% intervaly spolehlivosti pro µ jsou pak  sn √n , +∞ sn √n    ¯Xn −tα,n−1 −∞, ¯Xn + tα,n−1 a</span></div>

<p><em>při</em> <em>stejném</em> <em>značení.</em></p>

<a class="source-page" id="strana-130" href="assets/BI-PST-Textbook.pdf#page=130">Strana 130</a>

</div>

<p><strong>Poznámky</strong> <strong>a</strong> <strong>shrnutí</strong></p>

<div class="facsimile" style="width:40.914em" data-crop="130,235,399,1574,566" data-label-masks=""><img src="assets/sazba/p130-235-399.webp" loading="lazy" width="1339" height="167" alt=""><span class="transcript">V důsledku centrální limitní věty můžeme pro velké n stejné intervaly spolehlivosti použít přibližně i pro náhodný výběr z libovolného rozdělení. Uvažujme náhodný výběr X1, . . . , Xn z rozdělení s E Xi = µ a var Xi = σ2 a předpoklá- dejme, že neznáme rozptyl σ2.</span></div>

<p><em>Oboustranný</em> 100 · (1 − <em>α</em>)% <em>interval</em> <em>spolehlivosti</em> pro <em>µ</em> můžeme při dostatečně velkém <em>n</em> určit stejně, jako pro výběr z normálního rozdělení:</p>

<div class="facsimile" style="width:18.547em" data-crop="130,601,665,1208,755" data-label-masks=""><img src="assets/sazba/p130-601-665.webp" loading="lazy" width="607" height="90" alt=""><span class="transcript">sn √n , ¯Xn + tα/2,n−1 sn √n   ¯Xn −tα/2,n−1 ,</span></div>

<p>kde <em>t</em><sub><em>α/</em></sub><sub>2</sub><sub><em>,n</em></sub><sub>−</sub><sub>1</sub> je kritická hodnota <em>Studentova</em> <em>t-rozdělení</em> <em>s</em> <em>n-1</em> <em>stupni</em> <em>volnosti</em>. Jednostranné intervaly analogicky.</p>

<p>• <em>Přibližná</em> spolehlivost intervalu je pak 1 − <em>α</em>.</p>

<p>• Dostatečný rozsah výběru obvykle znamená <em>n</em> = 30 či <em>n</em> = 50. V případě rozdělení výrazně odlišných od normálního (více vrcholů hustoty, šikmost) musí často být<em> n</em> ještě vyšší.</p>

<div class="facsimile" style="width:25.025em" data-crop="130,495,1113,1314,2179" data-label-masks=""><img src="assets/sazba/p130-495-1113.webp" loading="lazy" width="819" height="1066" alt=""><span class="transcript">¯ Xn−µ sn/√n ∼tn−1 T = Oboustrann´y 1 −α α/2 α/2 0 tα/2,n−1 −tα/2,n−1 Jednostrann´y 1 −α α 0 tα,n−1 −∞ 1 −α α/2 α/2 zα/2 −zα/2 0 tα/2,n−1 −tα/2,n−1</span></div>

<p>• Intervaly spolehlivosti <em>µ</em> pro neznámé <em>σ</em><sup>2</sup> jsou širší než pro známé <em>σ</em><sup>2</sup>.</p>

<a class="source-page" id="strana-131" href="assets/BI-PST-Textbook.pdf#page=131">Strana 131</a>

<p>• V limitě <em>n</em> → +∞ obě rozdělení (a tedy i kritické hodnoty) splývají.</p>

<div class="admonition example"><p class="admonition-title">Příklad 8.10</p>

<p>(– hmotnost kaprů)<strong>.</strong> Hmotnosti kaprů při výlovu rybníka jsou náhodné veličiny s normálním rozdělením N(<em>µ, σ</em><sup>2</sup>). Z deseti vylovených kaprů jsme zjistili:</p>

<div class="facsimile" style="width:21.786em" data-crop="131,548,517,1261,629" data-label-masks=""><img src="assets/sazba/p131-548-517.webp" loading="lazy" width="713" height="112" alt=""><span class="transcript">10 X 10 X i = 208.70 kg2. X2 Xi = 45.65 kg a i=1 i=1</span></div>

<p><em>Najděme</em> <em>bodové</em> <em>odhady</em> <em>pro</em> <em>střední</em> <em>hodnotu</em> <em>µ</em> <em>a</em> <em>rozptyl</em> <em>σ</em><sup>2</sup><em>.</em> Bodové odhady:</p>

<div class="facsimile" style="width:25.392em" data-crop="131,275,749,1106,1089" data-label-masks=""><img src="assets/sazba/p131-275-749.webp" loading="lazy" width="831" height="340" alt=""><span class="transcript">10 X Xi = 45.65 • ¯X10 = 1 10 10 = 4.565 kg. i=1 n X  n X • s2 n = 1 n −1 (Xi −¯Xn)2 = 1 n −1 i −n( ¯Xn)2. X2 i=1 i=1 • s2 10 = 1 9  208.7 −10 · (4.565)2 = 0.0342 kg2.</span></div>

<p><strong>Odhad</strong> <em>µ</em> <strong>a</strong> <em>σ</em><sup>2</sup> <strong>normálního</strong> <strong>rozdělení</strong> <strong>–</strong> <strong>příklad</strong></p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 8.10</p>

<p>(– hmotnost kaprů, pokračování)<strong>.</strong> <em>Najděme</em> <em>oboustranný</em> <em>90%</em> <em>konfidenční</em> <em>in&shy;</em><em>terval</em> <em>pro</em> <em>µ</em><em>.</em></p>

<div class="facsimile" style="width:33.519em" data-crop="131,270,1283,1367,1411" data-label-masks=""><img src="assets/sazba/p131-270-1283.webp" loading="lazy" width="1097" height="128" alt=""><span class="transcript">¯X10 = 4.565 kg sn √n sn √n , ¯Xn + tα/2,n−1   ¯Xn −tα/2,n−1 s2 10 = 0.0342 kg2 √ √</span></div>

</div>

<div class="facsimile" style="width:34.253em" data-crop="131,235,1410,1356,1662" data-label-masks=""><img src="assets/sazba/p131-235-1410.webp" loading="lazy" width="1121" height="252" alt=""><span class="transcript">!   0.0342 √ 0.0342 √ α = 10% = 0.1 4.565 −1.833 10 , 4.565 + 1.833 10 t0.05,9 = 1.833 Oboustranný 90% konfidenční interval pro µ je tedy (4.458, 4.672) kg.</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 8.10</p>

<div class="facsimile" style="width:40.914em" data-crop="131,235,1697,1574,1973" data-label-masks="8,3,129,35 129,3,139,35 139,3,206,35"><img src="assets/sazba/p131-235-1697.webp" loading="lazy" width="1339" height="276" alt=""><span class="transcript">(– hmotnost kaprů, pokračování). Najděme dolní 90% konfidenční interval pro µ.  sn √n  ¯X10 = 4.565 kg −∞, ¯Xn + tα,n−1 s2 10 = 0.0342 kg2 √   ! 0.0342 √ −∞, 4.565 + 1.383 α = 10% = 0.1 10</span></div>

<p><em>t</em><sub>0</sub><sub><em>.</em></sub><sub>1</sub><sub><em>,</em></sub><sub>9</sub> = 1<em>.</em>383 Dolní 90% konfidenční interval pro <em>µ</em> je tedy</p>

<div class="facsimile" style="width:7.547em" data-crop="131,781,2089,1028,2136" data-label-masks=""><img src="assets/sazba/p131-781-2089.webp" loading="lazy" width="247" height="47" alt=""><span class="transcript">(−∞, 4.646) kg.</span></div>

<p>Pokud by nám například prodejce tvrdil, že střední váha kaprů je 4<em>.</em>8 kg, můžeme s 90% jisto&shy;tou říct, že nemá pravdu. Takové úvahy jsou základem<em> testování hypotéz</em>, viz příští přednášku.</p>

<a class="source-page" id="strana-132" href="assets/BI-PST-Textbook.pdf#page=132">Strana 132</a>

</div>

## 8.3 Intervaly spolehlivosti pro rozptyl {#subsection-8-3}

<div class="admonition theorem"><p class="admonition-title">Věta 8.11.</p>

<p><em>Uvažujme</em> <em>náhodný</em> <em>výběr</em> <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> <em>z</em> <em>normálního</em> <em>rozdělení</em> N(<em>µ, σ</em><sup>2</sup>)<em>.</em> <em>Obou&shy;</em><em>stranný</em> 100 · (1 − <em>α</em>)% <em>interval</em> <em>spolehlivosti</em> <em>pro</em> <em>rozptyl</em> <em>σ</em><sup>2</sup> <em>je</em></p>

<div class="facsimile" style="width:40.914em" data-crop="132,235,508,1574,929" data-label-masks=""><img src="assets/sazba/p132-235-508.webp" loading="lazy" width="1339" height="421" alt=""><span class="transcript">! (n −1)s2 , (n −1)s2 n χ2 n χ2 , α/2,n−1 1−α/2,n−1 α/2,n−1 je kritická hodnota rozdělení χ2 s n −1 stupni volnosti, tj. P(X &gt; χ2 kde χ2 α/2,n−1) = α/2 pokud X ∼χ2 n−1. Jednostranné 100 · (1 −α)% intervaly spolehlivosti pro σ2 jsou pak   !   ! (n −1)s2 0 , (n −1)s2 n χ2 n χ2 , +∞ . a α,n−1 1−α,n−1 ✓Platí pouze pro normální rozdělení!</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="132,235,954,1574,1254" data-label-masks="7,3,105,35"><img src="assets/sazba/p132-235-954.webp" loading="lazy" width="1339" height="300" alt=""><span class="transcript">Víme, že (n −1)s2 n σ2 má chí-kvadrát rozdělení χ2 n−1. Konfidenční interval sestavíme pomocí odpovídajících kritic- kých hodnot:   ! 1−α/2,n−1 &lt; (n −1)s2 n σ2 &lt; χ2 χ2 = 1 −α. P α/2,n−1</span></div>

<p>Vynásobením všech členů<em> σ</em><sup>2</sup> a vydělením nerovností kritickými hodnotami osamostatníme<em> σ</em><sup>2</sup></p>

<div class="facsimile" style="width:40.883em" data-crop="132,235,1315,1573,1489" data-label-masks=""><img src="assets/sazba/p132-235-1315.webp" loading="lazy" width="1338" height="174" alt=""><span class="transcript">a získáme:   ! (n −1)s2 &lt; σ2 &lt; (n −1)s2 n χ2 n χ2 = 1 −α. P α/2,n−1 1−α/2,n−1</span></div>

</details>

<div class="facsimile" style="width:25.056em" data-crop="132,539,1519,1359,2168" data-label-masks=""><img src="assets/sazba/p132-539-1519.webp" loading="lazy" width="820" height="649" alt=""><span class="transcript">(n−1)s2 n σ2 ∼χ2 n−1 α/2 1 −α α/2 0 χ2 1−α/2,n−1 χ2 α/2,n−1 (n−1)s2 α,n−1 ⇒ (n−1)s2 n σ2 &lt; χ2 α,n−1 &lt; σ2 n χ2 1 −α α 0 χ2 α,n−1</span></div>

<a class="source-page" id="strana-133" href="assets/BI-PST-Textbook.pdf#page=133">Strana 133</a>

<p><strong>Odhad</strong> <em>µ</em> <strong>a</strong> <em>σ</em><sup>2</sup> <strong>z</strong> <strong>normálního</strong> <strong>rozdělení</strong> <strong>–</strong> <strong>příklad</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 8.12</p>

<div class="facsimile" style="width:40.914em" data-crop="133,235,408,1574,800" data-label-masks="8,3,129,35 129,3,142,35 142,3,209,35"><img src="assets/sazba/p133-235-408.webp" loading="lazy" width="1339" height="392" alt=""><span class="transcript">(– hmotnost kaprů, pokračování). Najděme oboustranný 90% konfidenční in- terval pro rozptyl hmotnosti kaprů v rybníce σ2:   ! , (n −1)s2 (n −1)s2 s2 10 = 0.0342 kg2 n χ2 n χ2 α/2,n−1 1−α/2,n−1 α = 10% = 0.1 9 · 0.0342 16.919 , 9 · 0.0342  χ2 0.05,9 = 16.919 3.325 0.95,9 = 3.325 Oboustranný 90% konfidenční interval pro σ2 je tedy χ2 (0.0182, 0.0926) kg2.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 8.12</p>

<p>(– hmotnost kaprů, pokračování)<strong>.</strong> <em>Najděme</em> <em>horní</em> <em>jednostranný</em> <em>90%</em> <em>konfi&shy;</em><em>denční</em> <em>interval</em> <em>pro</em> <em>rozptyl</em> <em>hmotnosti</em> <em>kaprů</em> <em>v</em> <em>rybníce</em> <em>σ</em><sup>2</sup><em>:</em></p>

<div class="facsimile" style="width:34.589em" data-crop="133,235,937,1367,1236" data-label-masks=""><img src="assets/sazba/p133-235-937.webp" loading="lazy" width="1132" height="299" alt=""><span class="transcript">! (n −1)s2 10 = 0.0342 kg2 s2 n χ2 , +∞ α,n−1 α = 10% = 0.1 9 · 0.0342  14.684 , +∞ 0.1,9 = 14.684 Horní jednostranný 90% konfidenční interval pro σ2 je tedy χ2 (0.0210, +∞) kg2.</span></div>

<p>Pokud by nám například prodejce tvrdil, že rozptyl váhy kaprů je 0<em>.</em>01 kg<sup>2</sup>, tedy že směro&shy;datná odchylka je 100 gramů, můžeme s 90% jistotou říct, že nemá pravdu.</p>

</div>
