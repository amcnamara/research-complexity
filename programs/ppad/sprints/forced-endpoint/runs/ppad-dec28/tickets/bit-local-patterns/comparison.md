# What the local tests separate

Use the [two printed controls](boards.md), with $e$ either zero or one. Fix **one** base, pool, grouping if any, and extension size $j$ in [the range of the first sample](sample.md#laws-and-tests). Write $`r=|X|+j`$ for total size and assume $`r\notin E`$. This includes every rejecting size of the parity problem. The tests in this section concern precisely the actual scores and the errors on the same sparse inputs.

## Both controls keep positive mass after small reweightings

For every normalized weight $w$ in either budget of [the sample lemma](sample.md#laws-and-tests), all three means of $`f,g,fg`$ under the reweighted layer law are positive, in fact larger than one for large $n$. Each of the three rejecting patterns has probability bounded below by an absolute positive constant there. This holds simultaneously on **every** such layer, even on ordinary candidate cubes. Thus even sampling the base by inspecting a rare event in advance cannot separate the controls from exact parity just by the demand for these occurrences.

To prove this, first consider $`e=0`$. In [equation (2)](boards.md#fixed-signs-all-placements) replace the divided scores by

```math
 F=5/4-y,\qquad G=y(y-5/4)(7-y),\qquad y=Z^2.
```

The error is exponentially small in $k$ times a polynomial, uniformly by the count bound and $`|Z|\le n^2`$. The first sample gives normal moments through degree sixteen, which suffice for all three first and second moments of $`F,G,FG`$. Their means approach

```math
 1/4,\qquad 1,\qquad 35/4
```

by using the moments $`1,3,15,105`$ of $y$ of orders one to four. Their second moments are bounded. The random positive scales dividing the scores in (2) can be replaced on a fixed layer by deterministic scales with relative error $`O(n^{-8})`$, by the size formulas for $`N,N'`$. Their values grow exponentially in $k$. On the given layer $`A(r)\ge1`$ is constant, so the final offsets and factors of three preserve these normalized limits.

For $`e=1`$ we must control the additional terms involving $T$, even if the weights target their large values. The normalized coefficient budget gives $`\|w\|_\infty\le\exp(O(R\ln n))`$, where $`R=km/n=\Theta(n^{11/40})`$. The degree alternative gives the same bound. Indeed the constant projection diagonal at its degree is at most $`D_1=\exp(O(R\ln n))`$, so $`\|w\|_\infty\le\sqrt{D_1}\|w\|_2\le\sqrt{D_1\|w\|_\infty}`$ by nonnegativity and mean one. By [the high moments](tails.md#high-moments-on-every-layer),

```math
 \Pr\{|T|\gt n^{9/50}\}\le \exp(-\Omega(n^{9/25})).
```

Take moment $`2d`$ with $`d=\lfloor n^{9/25}/8\rfloor`$ and use $`M_{2d}\le(2d)^d`$. Even after multiplying by $`\|w\|_\infty`$ and any fixed polynomial this contribution tends to zero. Outside the event, $`T^2/D=O(n^{-1/25})`$ in the notation of the board formulas. Thus the first moments are unchanged up to $o(1)$, and the second moments remain bounded, by expansion and the first sample bounds. This argument does not require the samples to be independent under a reweighting.

For each divided score or product $P$ with positive limiting mean, Cauchy–Schwarz gives $`\Pr(P\gt0)\ge(\mathbb E P)^2/\mathbb E P^2`$ under the chosen law. Its positive set is precisely its own rejecting pattern. This proves the stated simultaneous frequency and mean conclusions.

## Comparison with the exact necessities

* [Density](counts.md#many-compatible-ordinary-cubes) holds here with room to spare. Each of the three patterns has probability bounded below by a constant on every odd-total middle layer of each ordinary candidate cube. Taking the binomial mixture retains a positive constant for each in a common band of width $`O(\sqrt m)`$, by the variance bound and equal total probabilities of the two parities. This includes the grouped mixture.
* [Common-size means](counts.md#a-single-weight-for-many-sizes) hold here on **all** the tested odd-total layers in the stated budgets, including log price $`cR\ln n`$ in the grouped and full-pool laws, for a small fixed $c$. A weight of mean at least one and coefficient norm at most this exponential automatically meets the normalized budget after division by its mean. In particular this covers normalized weights of log price $`O(n^{11/40})`$, the order of the original [repair sample's log activity](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#counting-every-active-word) for one signed count. A threshold on that count has to be charged separately if used as a mask.
* [Interpolation](groups.md#simultaneous-consequences) follows for these controls up to degree $`cR`$ in the grouped and full-pool laws. Indeed, if a polynomial $p$ vanishes on one rejecting cell, apply the preceding result to $`w=p^2/\mathbb E_{\pi_j}p^2`$ on any odd-total middle layer of nonzero second moment. The resulting positive probability there is impossible. If all such moments are zero, their polynomial in $j$ of degree at most $`2\deg p`$ vanishes identically by the number of middle layers. This forces vanishing throughout the extension family. Here $c$ is chosen to fit the squared degree budget. For ordinary candidate cubes use $`cR/\ln n`$. We do not assert determination through nearly $`m/2`$ for either control.
* The [parent with omitted even sizes](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/layers.md#finding-many-negative-odd-answers-together) fails even unweighted occurrence on the identified base. Both signs there are negative on every odd extension. Two of the three pattern sets are empty, so even the constant polynomial witnesses failure of interpolation. The first two odd means are negative throughout that window. The same absence rules out any strengthening to a rare region in that family.

## The two controls diverge in the rare region

When $`e=1`$, the signs on $`|T|\gt n^{1/5}`$ are both negative on every odd input. Thus (4) of [the tail test](tails.md#exact-parity-forces-all-three-patterns-in-this-region) fails on **each** family, and the [cost of repairing even sizes](tails.md#if-a-required-pattern-is-absent) while retaining these odd signs is $`\ln H=\Omega(m)`$. This applies separately to each score on a good cube, since each of its individual positive rejecting patterns is missing in this region. An arbitrary decoder frozen on the cube must reject the three different odd patterns already present and therefore has only the joint positive cell available to accept.

For $`e=0`$, choose the extra laws for the [first sample](sample.md#many-further-laws-with-limited-descriptions) as follows. Fix any integer $`C\ge 12`$ before choosing its signs. Include **all** the second samples of [the given construction](tails.md) on $n$ marks with the specified estimates. For each, on each layer, use the following laws.

1. Condition the layer law on $`|T|\gt n^{1/5}`$.
2. Reweight by the polynomial power $W$ in [the tail proof](tails.md#one-polynomial-across-all-sizes-for-each-base), for every $`1\le h\le h_*`$, normalizing by its mean. For $`32 n^{2/5}+1\le h\le h_*`$ also allow conditioning this reweighting on $`|T|\gt n^{1/5}`$.

The first conditioning event has probability at least $`e^{-O(n^{2/5})}`$ by the [moment lower bound](tails.md#price-and-use-of-the-diagnostic). The weights in the second item have second moment at most $`e^{O(h)}`$ and mean $`1+o(1)`$. In the range with additional conditioning, the weight below the cutoff has supremum at most $`(4e_{\rm N}n^{2/5}/h)^h`$ by the same argument, with $`e_{\rm N}=\exp(1)`$. Thus each normalized law satisfies (4) in the sample lemma since $`h_*=o(m)`$.

To make the list size explicit use the ordinary polynomial evaluation descriptions in the construction, with names padded to width $`O(nl)`$ sufficient for the index and the dyadic bits. Selection and signs together use $`O(n^2(1+h_*))`$ field coefficients, each of that width, plus the basis modulus. Codes for the sample, base, grouping, power and choice of conditioning use fewer than $`n^C-1`$ bits eventually. This specification includes every successful advice choice in that format. More generally one may include any fixed decoding of descriptions of that length giving laws with the same second-moment bound. The first board's advice can be larger, since its independence order is chosen **after** the description budget. This is not a claim about one board withstanding descriptions of all polynomial lengths.

Apply the $`e=0`$ moment calculation to these laws. All three cells then have conditional probability bounded below by a positive constant. In particular for every such sample and **every** tested odd size on **each** family their probabilities above the cutoff are at least $`e^{-O(n^{2/5})}`$. They pass the occurrence requirement (4) of the tail test even with the sample selected adaptively from the specified class. The high-power laws also preserve positive normalized means. Yet the pair rejects the omitted even sizes.

There is a version without a description limit. Replace the cutoff by $`n^{1/10}`$. For any sample satisfying the same analytic approximation and moment hypotheses, take $`h=\lceil32n^{1/5}\rceil`$. The weight in (3) of the tail proof has degree $`O(n^{1/5}\ln n)=o(R)`$ on grouped and full-pool layers, and even $`o(R/\ln n)`$ on the ordinary candidate layers. Its mass below the new cutoff tends to zero after normalization. Hence the degree alternative alone gives positive reweighted mass for all three cells above this cutoff. Cauchy–Schwarz gives original probabilities at least $`e^{-O(n^{1/5})}`$ for each on every such odd layer. This argument applies to both controls.

## A weight fitted to the first count detects both controls

For the grouped and full-pool tests the order of the **smallest log price that can reverse a signed mean** in this construction is $`\Theta(R\ln n)`$ on every tested odd layer, with $`R=km/n=\Theta(n^{11/40})`$. The lower estimate was proved above. For the upper estimate we use a single weight across the entire window.

Apply the [polynomial truncation and size correction](tails.md#one-polynomial-across-all-sizes-for-each-base) to the **first** sample, using $`k,R`$ instead of $`l,R_0`$. Call the resulting polynomial $p$. Its construction uses only the upper tail and individual sign bounds, which hold by [the first sampling proof](sample.md#additional-uniform-bounds-and-implementation). For every base and pool, simultaneously for $`|Y|\le m`$,

```math
 p(Y)=(1+O(n^{-8}))Z_{X\cup Y}+O(n^{-100}),\qquad
 \deg p=O(R),\qquad \ln\|p\|_{\rm coef}\le O(R\ln n).
```

Use $`w=2p^2`$. Its mean on every tested layer is $`2+o(1)`$. It is nonnegative on all inputs. These prices are for an analytic test with all coefficients collected on the fixed base. An explicit table uses $`\exp(O(R\ln n))`$ entries, and each support has $`O(R)`$ probes. No polynomial-size circuit for that table is used. By contrast the two original board prints compute their uncollected words at the costs in [the verification](boards.md#printing-and-verification-of-both-boards).

Take $`r\notin E`$ and divide the first normalized board score by the positive layer constant $`s_r=48A(r)D(2\overline{N'}_r+1)\overline N_r`$, using the two estimates from the size formulas in place of the actual counts. Write $`F_r=f/s_r`$. The same moment calculation as above gives

```math
 \mathbb E_{\pi_j}p^2 F_r=5/4-3+o(1)=-7/4+o(1),\qquad
 \mathbb E_{\pi_j}p^2 (F_r)_+\le 5/4+o(1).
```

Here $`(v)_+=\max(v,0)`$. The upper bound follows directly from (2) in [the central factors](boards.md#fixed-signs-all-placements), since the extra subtraction can only lower the value. In the equality, the additional mixed term for $`e=1`$ tends to zero by the same tail argument, using $`|p|\le 2n^2`$ on all tested inputs. Thus [the weighted common-size inequality](counts.md#a-single-weight-for-many-sizes) fails on every tested odd layer for this one weight, for both controls. It would have at most $`O(n^{11/20}/\ln n)`$ exceptions under exactness at this price.

The same computation tests the [grouped cell balance](groups.md#simultaneous-consequences). On each of these layers let $a$ be the normalized positive contribution in the second display and $b'$ the absolute negative contribution. Eventually $`a\le1.3`$ and $`a-b'\le-1.7`$. Thus $`a/(a+b')\le1.3/(2.6+1.7)\lt 0.31`$. On the selected even sizes the $`(+,-)`$ cell is empty. Sum with the actual positive scales $`s_r`$ over the unconditioned grouped law. The sizes below $`m/4`$ have probability $`e^{-\Omega(m)}`$ by the fair-bit bound and contribute at most that quantity times $`4n^4H=e^{o(m)}`$, so their total contribution is $o(1)$. The central odd sizes alone supply absolute weight bounded below by a constant. Consequently the $`(+,-)`$ cell carries less than $`3/8`$ of $`p^2|f|`$. Yet $`\deg p=O(R)=o(m)`$.

The operator estimate (1) in [the grouped argument](groups.md#squared-tests-of-arbitrary-coefficients) is valid for both controls. What fails is identifying the sign of $`\chi f`$ from the answer pair on an omitted even input. The layer proof likewise needs **every** accepting layer to have positive scores throughout. Passing the occurrence test, even at one common size and in one common rare region, supplies neither condition.
