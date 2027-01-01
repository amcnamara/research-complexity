# Counting cost for small pair deviations and for masks identified by a pair

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct objectives and costs](../../../../TRANSFER.md#1-the-actual-table) · author result, 1 January 2027.

Fix $`0\le\epsilon\lt1/3`$. Use the **union** of the following two restrictions of the continuum of mask laws. Write $`p_i,w_{ij}`$ for the actual one-label and pair probabilities, $`a_i=\min(p_i,1-p_i)`$, $`d=\binom k2`$ and $`k=3r`$.

1. All singleton marginals may vary. Require $`|w_{ij}-p_i p_j|\le\epsilon a_i a_j`$ on every pair.
2. Draw the graph with edges of positive pair probability. For each supported mask $A$ require some pair inside it belonging to **no other** clique of size $r$ in that graph. No bound on the smallest positive weight is needed.

Include also **all segments** from either family toward any law whose mode $01$ losses on every selected set $V$ are at least $`\rho(1+|V|)^2`$ for a fixed $`0\lt\rho\le1`$. The uniform law is such an endpoint with $`\rho=1/384`$. The mixing weight may approach zero. This also covers arbitrary laws with a fixed positive uniform admixture, by using them as endpoints with a correspondingly smaller fixed $`\rho`$.

There is one body $Q$ and one finite $`L\ge1`$ on this union with

```math
 \mathrm{xc}(LQ)=O(d\log d),\qquad c(S_L)=O\big(d/(\rho(1-3\epsilon))\big).
```

Here $c$ allows excess, but charges **every losing entry** as well as every tie. Rank-one products are on the entire row versus paired-column table on the specified domain. The same upper bound holds on its contact cost. On the original second family alone the contact equality is exact using at most $d$ terms. On the first with its segments the lift costs just $`2k`$ inequalities. All constants are independent of the mixtures. This does not cover arbitrary laws or give an unrestricted bound on $B$.

## One real body

Add a cube with vertex scores $`\sum_{i\in H}(p_i-1/2)`$ for every subset $H$ and the permutahedron with scores $`\sum_e b_e w_e`$ for every permutation $b$ of $`1,\dots,d`$ on pairs. Use the ambient slots for singletons, constant and negative pair readings. Each vertex of the sum gets a fixed decomposition into summand vertices. Its deficit $T$ is the sum of their nonnegative deficits. For any winning vertex $H$ includes every label above half and excludes every label below half. At equality either choice works. Larger positive pair entries receive higher ranks than smaller ones.

For the lift cost use [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), [journal DOI](https://doi.org/10.1007/s10107-014-0757-1). This gives two inequalities per comparator of a sorting network, with the $`O(d\log d)`$ size bound on page 3. The product of the lifts projects to the sum. The [segment comparison](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-segment-faces.md) at `189f0447bdac871b8c875db718fc30d9c6a9bb68` uses the same pair ordering. The extra cube permits a uniform comparison for varying marginals.

## A sharp estimate for quadratic losses

For any list of probabilities $`p_i`$ on the selected labels let $`\mu=\sum p_i`$, $`B=\sum_{i\lt j}p_ip_j`$ and $`D_0=\sum_{i\lt j} a_i a_j`$. For independent hits of count $N$ write

```math
 g(j)=(j-1)(j-2)/2,\qquad G=\mathbb E\,g(N)=1-\mu+B .
```

Then $`D_0\le3G`$. The difference is affine separately in every parameter on either side of half. It suffices to test $`0,1/2,1`$. With one or more certain hits, $`g(N)`$ dominates the pair count among the fair hits. With just $t$ fair coins and no certain hit,

```math
 G=(t^2-5t+8)/8,\qquad D_0=t(t-1)/8,\qquad
 3G-D_0=(t-3)(t-4)/4\ge0.
```

Thus three and four fair coins are sharp. When all parameters are at most half we also have $`G\ge1/4`$ by $`(t-2)(t-3)\ge0`$ in the same corner test. This comparison of moments does not assume the independent law has fixed cardinality.

On the first family, the actual loss $M$ of a mode $01$ word differs from $G$ by at most $`\epsilon D_0`$. Hence

```math
 (1-3\epsilon)G\le M\le (1+3\epsilon)G .
```

Modes $00,11$ are just sums of actual selected pair entries. Mode $10$ adds the selected singleton entries. Those modes have their own exact nonnegative products, also on losing columns.

## Shared nonnegative products for the threshold cube

Fix a word in mode $01$. At a winning column put $h$ equal to the number of selected labels in $H$. Use $`v,s,F`$ for the low selected labels' versions of $`\mu,B,G`$. Define the following nonnegative function $R$ of the row and column. The same formula defines it at losers too.

| $h$ | $R$ | Independent loss $G$ |
|---|---|---|
| $0$ | $1+s$ | $F$ |
| $1$, high label $i$ | $`1-p_i+s`$ | $`(1-p_i)F+p_i s`$ |
| $2$, high labels $i,j$ | $`u+s+v`$ | $`uF+(1-u)s+p_ip_j v`$, $`u=(1-p_i)(1-p_j)`$ |
| $`\ge3`$ | $1+B$ | $`1-\mu+B`$ |

The middle identities condition on the number of high hits. In the first line $`s\le3F`$ and $`F\ge1/4`$. In the next two lines $`1/4\le F\le1+s`$ and each high probability is at least half. In the last line the first three high labels all hit with probability at least $`1/8`$, giving $`G\ge1/8`$. If $`\mu\ge4`$ then $`G\ge g(\mu)\ge3\mu/4`$ by variance. Otherwise $`\mu\lt4`$. These bounds give $`G\le R\le33G`$ throughout the winning region.

These are $`O(d)`$ shared products. Use rows $`1,p_i,1-p_i,p_i p_j,(1-p_i)(1-p_j)`$ and nonnegative column selectors. The choice of case sees just the word and vertex. Set $`\alpha=(1-3\epsilon)/33`$, $`C=(1+3\epsilon)/\alpha`$ and $`W=\alpha R`$. On contacts this gives $`W\le M\le C W`$.

For **every** losing column first clamp each singleton on the wrong side of half to half. Their total change is the cube deficit $`T_c`$. At the clamped vector $`G\le R\le33G`$ holds by the preceding argument, which uses only the probability box. With fixed column both functions change by at most $`(k+1)T_c`$ because the absolute slope in any one coordinate is at most $k+1$. Use the moment comparison at the actual vector. This gives

```math
 W\le M+34(k+1)T_c,\qquad M\le C W+4(k+1)T_c .
```

Indeed $`R\le33G+34(k+1)T_c`$ and $`G\le R+2(k+1)T_c`$. Use the exact payments for the other modes as $W$. No limit from a grid enters this argument.

## Shared products for a graph of positive pairs

For each support mask choose one witnessing edge $e$. The witnesses are distinct. In row position $e$ put the mass of its mask, setting unused positions to zero. At a column with permutation $b$, associate to $e$ an $r$-mask containing it that maximizes the **minimum rank of its pairs**, breaking ties by a fixed order on masks. Use that mask's word loss as column coefficient. Only existence of these finite nonnegative column factors is charged.

If $A$ has mass $m$ at its witness, every one of its edges has probability at least $m$. Every alternative mask there contains a zero edge. At a win the column therefore uses exactly $A$, even through arbitrary ties elsewhere. If any other mask is used, a zero edge has higher rank than some edge of $A$. Interchanging those ranks gains at least $m$, so $`m\le T`$. Every pure loss lies in $`[0,k^2]`$. For the sum $W$ of the $d$ products this proves

```math
 |M-W|\le d k^2 T .
```

In particular, a vanishingly small mask does not require a diverging scale.

**Full payments for the union.** Choose a row's applicable case once, using disjoint product lists zeroed on the other rows. Take $`L=\max\{34(k+1),d k^2\}`$. Throughout, $`W\le S_L`$ and $`M\le C W+LT`$. Each product in $W$ is dominated individually by $`S_L`$. Give these products weight $C$ and each term of a width-$`\mathrm{xc}(Q)`$ decomposition of $LT$ weight two, using [the lift slack identity](../../../../TRANSFER.md#1-the-actual-table). They cover $`S_L`$ at the stated cost. This step does not count a separate dictionary for each winner.

## All segments to a background with a positive lower bound

Put $`s=|V|`$ and $`N=(s+1)^2`$. The uniform loss in mode $01$ is

```math
 1-\frac s3+\binom s2\frac{r-1}{3(3r-1)}
 \ge\frac{s^2-9s+24}{24}\ge\frac{N}{384}
```

for $`r\ge3`$, the last step by the negative discriminant of $`15s^2-146s+383`$. For a row write $`\lambda=(1-t)\lambda_*+t\nu`$ with $`\lambda_*`$ from either earlier family and $`M_\nu\ge\rho N`$ on these words. Pick one representation per row. Maintain the exact products with the **actual** pair and singleton entries on the other modes. In mode $01$ use $W$ from the earlier construction evaluated on $`\lambda_*`$ and multiplied by $1-t$. This changes only row factors. Use the actual vertex throughout.

For the first family the sum of discrepancies from the threshold choice on the **selected** labels for $`\lambda_*`$ is at most $`T_c+st`$, since a singleton moves by at most $t$. Apply the clamping proof with $s+1$ in place of $k+1$ and use $`M_\nu\le N`$ to obtain

```math
 W\le M+34(k+1)T+34tN,\qquad
 M\le C W+4(k+1)T+5tN.
```

For the second family a mistaken mask of scaled mass $m$ has every one of its true edges at actual frequency at least $m$. Some edge of the identified mask is absent at $`\lambda_*`$ and has actual frequency at most $t$. The same interchange gives $`m\le T+t`$ even when the latter edge has the larger frequency. Each **individual** product in $W$ is therefore at most $`M+NT+tN`$. Correct identifications already pay their own contributions. Summing the possibly missing masses over at most $d$ mistakes gives

```math
 M\le W+dNT+(d+1)tN.
```

In both cases $`M\ge\rho tN`$. Use the same body with $`L=\max\{34(k+1),d(k+1)^2\}`$. Divide each mode $01$ product by $`1+34/\rho`$ to make it individually dominated by $`S_L`$ and give it weight $`C(1+34/\rho)`$. Add **one** dominated product $`\rho tN`$ on those words with weight $`(d+5)/\rho`$, and pay the terms of $LT$ twice as before. This pays all entries even though the unscaled aggregate of the mistaken products could be large. A single fixed scale works for all the segments and their endpoints, including changes and ties of the negative winner.

## Scope and adverse examples

* Every segment satisfies the second promise. Its positive graph is the union of two cliques with no edges between their exclusive parts, so a pair using an exclusive label identifies its endpoint. The same promise covers any family with one private label per mask, since such a label has exactly $r-1$ neighbors. Compare [DESCENT on grids](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-descent/private-labels.md) at `abb900ed47f5547cba61e619585c1980a80d116f`. That result pays equality even on losers under its grid condition.
* For quadratic support take a common core of size $r-4$ and two disjoint banks of $`\lfloor(2r+4)/4\rfloor`$ disjoint label pairs each. Each mask adds one whole pair from each bank. An edge joining its two choices has just that one possible clique because different choices within a bank have no edges between them. No two masks differ by just one exchange, and each nonempty presence or absence test passes at least two masks. Hence [deletion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) has no first step. At positive weights the incidence vectors span at least a bank's size by projecting onto one bank. With a uniform law this also lies outside the logarithmic moment rank promise for large $r$. Indeed the positive background described in [the layers test](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) would have zero disagreement by two nonexceptional core labels, forcing identical membership off the exceptions. Choose two nonexceptional labels in different choices of a bank. Their background singles are equal and their joint probability is zero, forcing all background singles off the exceptions to vanish. A mask cannot fit in logarithmically many exceptions. No alternative support helps since all positive cliques are precisely the displayed masks and each cross edge determines its weight.
* The constant three in the moment comparison matters for actual fixed sizes. For $`r\ge4`$ take three special labels, uniform on the six proper nonempty subsets, then fill uniformly to size $r$ among the other $`n_0=3r-3`$ labels. Compare with three independent fair labels followed by the same filling rule. All singles agree. The special word selecting those three labels has mode $01$ losses zero and $`1/4`$. Both laws satisfy the first deviation condition at $`\epsilon=1/3`$, and can share one winner even after sorting. Indeed write $`f=(r-3/2)/n_0`$ and let $v$ be the variance of the special count, $`1/4`$ or $`3/4`$. The special-pair entries are $`1/6`$ or $`1/4`$, the cross entries $`f/2-v/(3n_0)`$ and filler entries $`f^2-(f(1-f)-v/n_0)/(n_0-1)`$. Since $`5/18\le f\lt1/3`$ and $`n_0\ge9`$, these classes are in descending order. The relative deviations on cross and filler pairs are at most $`1/5`$ and $`13/40`$ respectively. At $r=3$ the first law has filler deviation $`7/15`$. This is a failure of the uniform comparison at the endpoint, with no lower claim about all covers there.
* The uniform cyclic intervals of [the stress test](flags.md#stress-tests-from-the-earlier-sprint) violate both new promises. Antipodal labels have marginals half and joint zero. Every other pair on the used labels has positive joint probability. Thus each present edge belongs to many cliques obtained by choosing one of each antipodal pair. A mode $01$ word selecting an antipodal pair has zero loss, excluding positive background mass as well. No conclusion about the cost on this family follows from the two tests.

## Verification

[Slice.lean](Slice.lean) proves the two integer corner estimates, the comparison from a deviation bound, the two-high case, the inversion payment the scalar transfer, perturbed interchange and the uniform lower estimate. Eight axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [slice.py](slice.py) tests 91,881 count and threshold choices through 80 selected labels, the endpoint at 118 sizes including the small exception, and 479 masks in the bank families. On four labels it checks 9,072 choices with unique triangles, including 129 contacts and 5,292 possible mistaken choices charged by deficits. Extension, combinatorics and assembly above are hand arguments. I inspected the primary permutahedron theorem and earlier segment proof, checked local and program matches on private labels, order and covariance, and searched the [same partial academic snapshots](flags.md#checks-and-attribution). The journal DOI produced 35 S2AG citations, no S2AG references and two Crossref references. A separate arXiv identifier was unresolved. Priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact
python3 -B "$d/slice.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Slice.lean")
node graph/github_math.cjs "$d/slice.md"
```
