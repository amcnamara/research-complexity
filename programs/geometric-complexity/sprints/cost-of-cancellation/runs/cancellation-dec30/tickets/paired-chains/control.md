# All threshold products on disjoint pairs

**Signed · author construction.** Use the projection and edge of [payment-cuts, Sections 1–2](../payment-cuts/chains.md#1-one-projection-before-any-prices) at `d6ccfbb2e904e947e8e6b5252310d4389e23e07e`. Enlarge the projection by every cross product of two anchors in each matched pair of chains. For the same block structure, write $m$ for the number of data labels per block and $`p_c,q_c`$ for the anchor and item counts of chain $c$, so $`m=\sum_c(p_c+q_c)`$. A matching $`\mathcal P`$ is fixed before any prices. Unmatched singletons are allowed. Put

```math
 T=\sum_{\{c,d\}\in\mathcal P}p_c p_d,\qquad M=\binom B2 m,\qquad
 D=n(n+1)/2.
```

For the block sizes below, there is one exact signed graph, using one physical binary maximum per paid comparison, with

```math
 G=O(D\log n+MT),\qquad \min_{\mathrm{orders}}\max_k\mathrm{rank}\,P_k\le D      \qquad (1)
```

for large $n$, uniformly over compatible loads chosen once on all visible columns. The order works for all real boundary prices, including simultaneous refinements with conflicting length choices. Thus $`T=O(m\log n)`$ suffices for counting cost. This includes an equal-size range with order $`D\log n`$ bits of trace information and an unequal-size range with the full leading $`(1-o(1))D\log_2 n`$ bits. The **original equal-size choice** of the parent lies above this sufficient range. The peak estimate in (1) still holds there, at the larger cost.

## 1. The price space and the test

Use the parent's exposed prefix face, with its two endpoints and their independent prices $`e_0,e_1`$. A mode $`\alpha=(r,i,s)`$ selects one data bit $i$ in earlier block $r$ and allows a payload in later block $s$. Keep exactly the previous mode indicators, selector–anchor and selector–item readings, and the single aggregate of anchor–item products within each chain of a payload block. All base readings extend by zero on the endpoints. The added readings for a matched pair $`e=\{c,d\}`$ in block $s$ are

```math
 W_{seab}=U_{sca}U_{sdb},\qquad 1\le a\le p_c,\quad 1\le b\le p_d .
```

Each is an original raw product in the base chart. In a selector block it vanishes because at most one data bit is set. In a payload it indicates that both lengths reach their respective thresholds. Its price $`w_{seab}`$ is **shared by every selector** of this payload. Put

```math
 C_{se}(t,u)=\sum_{a\le t,\ b\le u} w_{seab}.                           \qquad (2)
```

The boundary row and column at index zero are zero. Interior entries are arbitrary and independent by taking the two successive differences to recover $w$. Use the entries of $C$ as free linear price coordinates. One copy of the entire matrix per block and pair suffices, even if all alternatives use it. There are $`(B-1)T`$ additional prices, while the number of incidences with modes is $MT$.

Keep the interpretation of $`\sigma,r,x,\mu`$ as mode, private anchor, private item and shared aggregate prices. For each chain form

```math
 A_{\alpha c}(t)=\sum_{j=1}^{q_c}[x_{\alpha cj}+t\mu_{sc}]_+,\qquad
 L_{\alpha c}(t)=\sum_{a\le t}r_{\alpha ca}+A_{\alpha c}(t).
```

A matched pair now contributes

```math
 f_{\alpha e}=\max_{0\le t\le p_c,\ 0\le u\le p_d}
     \{L_{\alpha c}(t)+L_{\alpha d}(u)+C_{se}(t,u)\}.                 \qquad (3)
```

An unmatched chain contributes its maximum over one length. Let $F$ maximize the mode offset plus the sum of all its contributions over the modes. With $`E=\max(e_0,e_1)`$ the scalar is $`\max(E,F)`$. Indeed at fixed lengths each item can be chosen independently and all pairs are disjoint. Every zero item coefficient allows either bit and every maximizing length tuple remains a winner. This is a support identity on **all** real chart prices.

At the parent's tagged rows take $`C=0`$, $`\mu=2`$, $`x_j=1-2\lambda_j`$ with $`\lambda_j\in[p_c]`$, $`r_a=A(a-1)-A(a)`$ and all offsets and endpoint prices zero. Every previous word has the same score. At a winning length $t$ the item equals $`\mathbf1\{t\ge\lambda_j\}`$. All lengths and modes tie. One may separate coincident items inside their strict tag gaps and retune the anchors. The same words still win.

Every matched table can be priced simultaneously arbitrarily near this tie by scaling down a common set of perturbations. The four-word test from [the parent's first missing refinement](../payment-cuts/result.md#the-first-refinement-lost-by-the-projection) now gives one on its own added coordinate and zero on the others. The four winners change just the two lengths between consecutive values. Their alternating difference kills every single-chain reading. Thus these are $`(B-1)T`$ independent directions already on a single tagged face. All mixed prices are **joint**, so a change of one entry in (2) affects every mode with the same payload. A strict test demanding unrelated matrices per selector would concern a different observation.

## 2. The graph and its split

For each mode and chain compute all length values by [the parent's sorted threshold calculation, (12)](../payment-cuts/chains.md#3-one-graph-including-all-ties). For completeness sort the item prices together with markers $`-t\mu`$. At each sorted key $v$ evaluate the sum of positive differences $`g(v)=\sum_y[y-v]_+`$ over all keys by affine suffix sums. In an ascending comparison of $`a,b`$ save $`H=[a-b]_+`$. Return the two values $`A'\ge B'`$ of $g$ at its sorted outputs to the original wires as $`B'+R,A'-R`$ where $`R=[A'-B'-LH]_+`$ and $L$ is the list size. This works even at equality because $g$ is nonincreasing and $L$-Lipschitz. Subtract the known marker contribution at each marker, a linear combination of $`[\mu]_+`$ and $`[-\mu]_+`$. This gives $`A_{\alpha c}(t)`$ in $`O((p_c+q_c)\log(2+p_c+q_c))`$ comparisons by [Ajtai, Komlós and Szemerédi, abstract](https://link.springer.com/article/10.1007/BF02579338).

For (3) take a running binary maximum of the $`(p_c+1)(p_d+1)`$ scalar scores. We also use a variant grouping disjoint pairs of scores first and then taking a running maximum of the results and the singletons. Both use exactly $`p_c p_d+p_c+p_d`$ labels per mode and pair. They require no order assumptions on the table. An alternative eliminates one length first, using $`(p_c+1)p_d+p_c`$ labels. The same charge holds in the opposite direction. All affine terms, including bypasses into any late score, are free in this model. The modes are reduced by running maxima. Thus the counting bound of (1) follows from $`Mm=O(D)`$. The direct implementation itself pays at least $MT$.

Use the final orientation $`F+[E-F]_+`$ with the endpoint gate separate. In the normalized split of [payment-cuts, Section 1](../payment-cuts/cuts.md#1-the-graph-and-the-loads), write $`F=P_F-N_F`$ with direct linear term $`l_F`$. Then the actual negative support is

```math
                   h_Q=P_F+N_F-l_F=F+2N_F-l_F .                         \qquad (4)
```

The negative part of the last hinge contributes $`P_F-l_F`$. This uses exactly the shared comparison labels of the signed graph. By raising the endpoints equally every negative vertex is visible. By homogeneity they are visible arbitrarily near the common tie at the origin. The same tests can be lifted near the original joining direction using the base chart and affine section of the parent. This realizes the projected support, which does not have the other raw product directions of the original hull.

Distinct tagged faces of the base remain distinct negative faces since the base is a summand up to translation in (4). Equal sum faces imply equal summand faces by testing each maximizing pair at both prices. Each array is recovered by first entry of each item, so the number of bits of trace information is at least

```math
                         M\sum_c q_c\log_2 p_c.                         \qquad (5)
```

At a generic price retaining a tagged base face, its difference span equals that of the negative trace. One inclusion uses the summand. For the other, avoid the finite proper hyperplanes of negative vertex differences outside the base span within the relative interior of the base normal cone. Thus the independent mixed directions above coexist with the simultaneous anchor and copied item readings. The same face count lower bounds scalar work after redesign up to a loss $`O(D\log\log n)`$ at counting size, by the branch-cone argument of [the parent, Section 4](../payment-cuts/chains.md#4-trace-recovery-and-the-optimized-peak). This last application counts target faces, without requiring another split to have the same traces.

## 3. A single order for all simultaneous prices

Process one mode at a time, one matched pair or singleton at a time. Compute its length lists and then finish its maximum, adding to a running sum. In the grouped version one can produce each group just before using it in the running maximum. Retain only the previous mode maximum, the partial sum and the current lists and local intermediates. The endpoint gate comes last before the final hinge.

To justify the rank assertion, let $X$ be the raw price matrix and $N$ the strictly triangular coefficients on earlier hinges after affine expansion. For each cut with processed indices $I$ and remaining indices $J$, [the parent's identity (2)](../payment-cuts/cuts.md#1-the-graph-and-the-loads) gives

```math
 \mathrm{rank}\,P_k\le 1+\mathrm{rank}\,X+\mathrm{rank}\,N_{J,I}.
```

It telescopes the actual losses with one common first-slot load vector per column, including any compatible fractions at ties. With future hinges treated as independent variables, all dependence on processed hinges factors through the listed live signals. Raw prices, including all shared tables, need no transmission through nonlinear gates. Thus the crossing rank is $`O(m\log n+1)`$ even if (3) has many more comparisons. For the parameters below, the chart price count is

```math
 d=2+M(1+m)+(B-1)(h+T),\qquad D-d=\Omega(D/\log n)
```

with $h$ chains per block. Here $`Bm=n-O_A(\log^4 n)`$ and $`Mm=(1-1/B)(Bm)^2/2`$. Even in the original large equal case $`(B-1)T=O_A(n^2/\log^6 n)`$. The margin absorbs $`O(m\log n+1)`$, proving (1). If representing the chart on ambient prices, the price pairing in the identity factors through the same $d$ coordinates. On the other hand the final rank is at least $`M\sum_c q_c`$ on canonical arrays when all $`p_c\ge2`$. At zero lengths changing one item leaves every added product and aggregate zero. By (4) differences of columns span the item directions, and the corresponding item prices vary independently across arrays. Thus the optimized peak is $`(1+o(1))D`$ in the examples.

## 4. Which sizes actually fit?

Use binary logs, $`\ell=\lceil\log n\rceil`$, $`B=\ell`$ and $`h=\Theta_A(\ell^3)`$ as in the parent, rounding to an even number if necessary. Take its

```math
 z=\left\lfloor\frac{n-2-B(2+\lceil\log(n+1)\rceil)}{Bh}\right\rfloor
       =\Theta_A(n/\ell^4),\qquad m=hz.
```

In each case match all chains. In the first two cases use size $z$ in each chain, with the non-anchor bits being items.

* **Parent's equal lengths.** With $`p=\lfloor z/\ell\rfloor`$ every pair has $`p^2`$ products. Then $`MT=\Theta_A(n^3/\ell^6)`$. This exceeds the requested budget by $`\Theta_A(n/\ell^7)`$. The upper bound alone cannot decide this case.
* **Equal lengths at counting size.** With $`p=\lfloor\sqrt{z\ell}\rfloor`$ the grouped and ungrouped graphs cost $`\Theta(D\log n)`$. They retain $`\Theta(n\log n)`$ independent mixed directions on each tagged face. Equation (5) gives at least $`\tfrac12 D\log_2 n-O_A(D\log\log n)`$ bits. In general the direct graph fits exactly for $`p^2=O(z\ell)`$ in this equal-size regime.
* **Full leading count at counting size.** Within each pair of total size $`2z`$ use a short partner with $`\ell^2`$ anchors and $`\ell^2`$ items. Give the remaining labels to the long partner, using $`\lfloor z/\ell\rfloor`$ anchors. The short partner has growing lengths and independently tagged items. Every long–short product is present. Now $`T=\Theta(m\ell)`$, $`MT=\Theta(D\log n)`$, and $`(B-1)T=\Theta(n\log n)`$. All but an $`O_A(1/\ell)`$ fraction of the data labels are long-chain items. Hence (5) reaches $`D\log_2 n-O_A(D\log\log n)`$.

One can also **preserve every old chain literally** by adding a short partner of these sizes for each old chain. This uses $`2Bh\ell^2=O_A(\ell^6)`$ extra binary labels. Keep exactly the old selectors and old counts. Make each new bit $y$ payload-only by the zero penalty $`(1-b_s)y`$ with payload flag $`b_s`$, and impose the same prefix condition on the short anchors. The product readings with the old selector label are still legal. The old face is recovered by setting the new bits to zero. All original tags extend independently, with unchanged scores there. Replace $m$ by $`m+2h\ell^2`$ in the chain work and the chart dimension term, keeping $M$ unchanged and counting both sets of chains. The added prices are $`o(D/\log n)`$. This gives the same estimates at asymptotically unchanged ambient size. It pairs old chains to new ones, leaving the case of every product between two old long chains as a separate question.
