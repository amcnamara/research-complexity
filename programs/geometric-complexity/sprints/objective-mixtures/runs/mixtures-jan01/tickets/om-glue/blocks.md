# Incomparable lists of negative winners

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** The [order test](orders.md) has a counterpart on the zero-word columns alone. Here the evidence comes from the **whole** optimizer complex. Containment of two selected winner lists would force an expensive table inside a single closed cell.

## Claim and cost

Use the [direct model](../../../../MODEL.md), $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`D=n(n+1)/2`$ and binary logarithms. Fix any nonempty polytope $Q$ and any valid joint dictionary $F$ of width $b$, including all losing columns. It suffices that the dictionary works at the vertices of every exact cell by [interpolation](cells.md#which-finite-test-is-exact). Write $`a=\mathrm{rank}_+(T)`$ for the least width on the negative deficits alone. Take the local count from [DUAL](../om-dual/tags.md),

```math
 b_*=\max_{q\in\mathrm{vert}(Q)}
 \#\{i:F_{i,(0,q)}=0,\ \exists x,\ F_{i,(x,q)}\gt0\}.
```

For sufficiently large $r$, set $`d=\lceil(\log r)^2\rceil`$. If $`b_*\lt(3/2)^d`$, the negative winner lists at selected mixtures include $N$ pairwise incomparable sets, where

```math
 \log N=(2+o(1))r^2\log r,\qquad \min\{b,\mathrm{xc}(Q)\}\ge a\ge \log N .    \qquad (1)
```

These lists give distinct sets of incident closed optimizer cells. There is no assertion that their vertices are all different across lists. Both ranks in [the support bounds](orders.md#two-charges-on-disjoint-indices) are forced even on a factorization of $T$, with the same binomial exception bounds. In particular

```math
                   B(n)\ge (4-o(1))r^2\log r .                               \qquad (2)
```

Indeed $`b\ge b_*`$, so exceeding the threshold already suffices. Otherwise (1) applies. The two charges in (2) are the two summands in the definition of $B$. We do not add the price of a subset of the joint factors to that of the whole dictionary.

## Many arrays, each leaving whole blocks free

Use parameters

```math
\begin{aligned}
 L&=2+d+\binom d2,\qquad w=\lceil(\log r)^6\rceil,\qquad
 h=\lfloor r/(w+1)\rfloor,\qquad m=hw,\\[0pt]
 f&=\lceil r^{2/3}\rceil,\qquad t=2(r-2)-2f .
\end{aligned}
```

Reserve $m$ item labels $`X_j`$, $`h-1`$ gap labels $`Y_l`$, $t$ selector labels and $`2f`$ fillers. This uses at most $`3r`$ labels. The first half of selectors are ordinary and the other half reversed. Here $t$ counts selectors. The two special bits are always $`(0,1)`$ on our test words.

For each selector $i$, choose a map $`\pi_i:[m]\to[h]`$ with exactly $w$ items per block. An array $`\pi`$ consists of all these maps. For each $`(j,l)`$ the array specifies one mask containing $`X_j,Y_l`$. Include ordinary selector $i$ if $`\pi_i(j)\gt l`$, and reversed selector $i$ if $`\pi_i(j)\le l`$. Pad to size $r$ with the first available fillers. Keep arrays where this is possible at every pair.

With independent uniform maps across selectors the mean selector count at each pair is exactly $`t/2=r-2-f`$ by reversal. The centered Bernoulli estimate in [the order calculation](orders.md#size-of-the-family) at $`|\theta|=f/(2t)`$ gives failure probability at most $`2m(h-1)\exp(-f^2/(4t))=o(1)`$. No independence across pairs is needed.

Thin these arrays until every two distinct arrays $`\pi,\rho`$ have some mode $i$ and block $s$ of $`\pi_i`$ in which at least $L$ items move to a different block under $`\rho_i`$. The condition is symmetric because each block has size $w$ in both maps. Each chosen array rules out at most

```math
 \left(\sum_{j=0}^{h(L-1)}\binom mj(h-1)^j\right)^t
 \ \le\ (2^m h^{hL})^t
```

arrays including itself, by counting changed items per mode. The logarithm of this upper bound is $`o(tm\log r)`$ since $`L/w\to0`$. We began with $`(1-o(1))(m!/(w!)^h)^t`$ arrays, whose logarithm is $`tm\log h+O(tm)=(2+o(1))r^2\log r`$. A maximal such family thus has the size in (1).

Take one generic positive mixture of the defining masks per retained array. That is, avoid all proper hyperplanes of equality between the readings of two vertices of $Q$ in this weight simplex. For the full list $`F_\pi`$ of maximizing vertices, each pair in that list has equal reading on **every** defining mask separately. This conclusion permits arbitrary boundary ties in the full price space.

## Why containment would put a hard table in one cell

Suppose $`F_\pi\subseteq F_\rho`$ for distinct arrays. Fix the mode $i$ and block $s$ witnessing many moves. Turn on just selector $i$, called the pin. For an ordinary mode set gap $`Y_l`$ to $`\mathbf1_{s\le l}`$. Put items of earlier blocks to one, later blocks to zero, and allow items in the block to vary freely. For a reversed mode complement all item and gap bits. Fillers and unused labels are zero. The count on a defining mask of $`\pi`$ in ordinary orientation is

```math
        \mathbf1_{\pi_i(j)\gt l}+\mathbf1_{s\le l}+X_j \in\{1,2\}.
```

For a reversed mode the count is three minus the ordinary count. Thus every such mask is tight, meaning loss zero throughout the words. For a moved item use the rival mask of $`\rho`$ at gap $`l=s`$ if moved later or $`l=s-1`$ if moved earlier. Both choices are in range when used. Apart from the actual item bit, there are **zero or two** constant hits. This holds also after reversal.

Use $L$ moved items as follows, prescribing the actual bits after any reversal.

* One dummy is zero if its rival gives zero other hits and one if it gives two.
* Use $d$ independent bits $`x_1,\ldots,x_d`$, one complementary bit $`1-x_1`$ and one bit $`z_{ab}=(1-x_a)(1-x_b)`$ for each $`1\le a\lt b\le d`$.

Fix the other free items to zero. There are $`2^d`$ selected words. At least $`r+2`$ labels are constant zeros, since the other selectors alone suffice for large $r$.

Refine the mixture for $`\pi`$ to a generic positive average of **all** masks tight throughout these words. Choose it sufficiently close that no previous loser becomes a winner, using finite strict gaps. This is possible since the old mixture is supported on tight masks and the exceptional proper hyperplanes are finite. Write $E$ for the new nonempty list. For any two vertices of $E$, let $`\phi(A)`$ be the difference of their readings on mask $A$. It vanishes on all tight masks by genericity. Since $`E\subseteq F_\pi\subseteq F_\rho`$, it vanishes on every defining mask of $`\rho`$ as well, by the **original** genericity for $`\rho`$.

### Padded readings

The following details adapt the [filler exchange](../om-dense/slices.md#putting-the-cube-inside-one-negative-face) to allow product bits. On masks of size $r$, $`\phi`$ is a quadratic by the direct prices. Exchanging two constant-zero labels in a mask gives an affine difference on the other $`r-1`$ labels. It vanishes for the pin with zero labels, and still vanishes when one of those zeros is replaced by any other available nonpin label. All those masks are tight. There are enough zeros even avoiding the two being exchanged. Thus all affine coefficients apart from the pin agree. A choice without the pin using the opposite pair $`x_1,1-x_1`$ with zeros is tight too, so the pin coefficient has the same value. The difference vanishes everywhere.

Consequently any subset $S$ of at most $r$ nonzero-role labels, padded to size $r$ by arbitrary constant zeros, has reading

```math
       c-\sum_{u\in S}\ell_u+\sum_{\{u,v\}\subseteq S}B_{uv}.               \qquad (3)
```

Indeed average over all paddings. For $M$ zero labels the individual and pair inclusion probabilities are $`(r-|S|)/M`$ and $`(r-|S|)(r-|S|-1)/(M(M-1))`$. The mixed terms are quadratic as well. Reduce squares of bits.

For any constant-one label $p$, the tight singleton and pairs with $p$ give $`\ell_p=c`$ and $`B_{pu}=\ell_u`$ for all other labels in (3). The dummy rival has zero or three constant hits and only zeros otherwise. In either case (3) gives $`c=0`$. Each chosen variable item $u$, including each product, has a rival with $u$ and zero or two ones. Its reading is $`c-\ell_u`$ or $`\ell_u`$. Thus $`\ell_u=0`$.

For a pair $`a,b`$, the pin with $`x_a,z_{ab}`$ is tight because those two bits cannot both be one. This gives $`B_{a,z_{ab}}=0`$, and likewise for $b$. Now $`x_a,x_b,z_{ab}`$ together always give one or two hits. Their tight triple gives $`B_{ab}=0`$. Hence $`\phi`$ vanishes at every padded subset of the $d$ independent labels. Merely forcing the singles to vanish would leave the pair terms unpaid.

### One fixed vertex suffices

Move from the refined average a common sufficiently short positive fraction $`\epsilon`$ toward each of these padded masks separately. The list $E$ stays exactly the same at every new price, by the identities just proved and the strict gaps to the other vertices. Fix a vertex $`q\in E`$. On the columns at $q$ for our selected words and rows indexed by the padded subsets $J$, the joint entries are exactly

```math
                  \epsilon\,g(|J\cap Y|),\qquad
                  g(j)=(j-1)(j-2)/2 ,
```

where $Y$ is the set of independent bits equal to one. The zero-word column at $q$ vanishes. Only the indices counted by $`b_*`$ can pay anything here.

Each positive factor support is a rectangle avoiding all single hits. It covers at most $`2^d`$ disjoint entries. Indeed split the disjoint entries according to last bits $`00,10,01`$ and project away those bits. The last two images are disjoint, else a cross pair has exactly one hit. The first image united with either one has no single-hit cross pair in the shorter length. The sum of the two union sizes is at least the original size. Induct from one entry in length zero. This is the [Kaibel–Weltge count, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Covering $`3^d`$ disjoint entries contradicts $`b_*\lt(3/2)^d`$. This proves incomparability.

## What the exact cell union must pay

For each retained array average the negative columns over **all** members of $`F_\pi`$ with positive weights. Evaluated at the retained mixtures, the resulting square table has zero diagonal and strictly positive off-diagonal entries. At least one vertex in each other list loses. This uses the actual losing columns, even at a price with many winners. The support of the row coefficients determines the zero pattern, proving $`a\ge\log N`$. A negative lift gives such factors by attained support duality at fixed preimages, including unbounded fibers and free equations. The zero-word restriction of the joint table does so too. This proves (1).

For **any** width $A$ factorization of $T$, apply [the basis code and signed deviations](orders.md#two-charges-on-disjoint-indices) to those averaged columns. With the notation there, $`I_\pi`$ is now the union of supports of all the winning negative columns and $`J_\pi`$ is the support of the corresponding row. They are disjoint. Each of the two rank exceptions at threshold $s$ has size at most $`\sum_{i=0}^s\binom Ai`$. For $`A=O(D\log D)`$ both ranks and both signed deviations from fixed linear sections are $`\Omega(D\log D)`$ outside at most $`2\sqrt N`$ arrays, since the ordinary negative table rank is at most $`D+1`$. These conclusions hold also on the full common dictionary by taking $`A=b`$ and the zero-word columns, then enlarging the restrictions. Arbitrary signed kernel changes preserving nonnegativity and all entries are allowed. No rank bound on corrections relative to **arbitrary pure averages** follows.

## Scope and checks

[DUAL's tag test](../om-dual/tags.md) at `a2360fe3b34c1729d0c461fdbe937a8e82c5ae6a` also gives the negative counting order and a local signed alternative. The present argument uses large blocks, both orientations and pairwise noncontainment. Its leading constant in the logarithm is two, versus one in the stated polynomial-width specialization there. The [supervisor's binary array test](../../reports/2027-01-01-pivots.md) at `0602f85fa20d052e5924c2fafa15d25c39c21949` counts support bases under a dimension estimate. No such estimate or simultaneous selection lemma is used here. The filler argument follows [DENSE](../om-dense/slices.md) at `a4924be07c4d0befe6fe2b622407ff9c2311602f`. See the [reviewed rectangle proof](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) at `495474b10c2286363154359abe58c33057adac47` and the [published reference](https://doi.org/10.1007/s00454-014-9655-9). The [earlier comparison](cells.md#verification-and-attribution) describes index coverage. Priority and independent review remain open.

[Lean](Blocks.lean) checks the two orientations, an available separating gap, the last affine exchange, the dummy and single equations, product hits and pair cancellation, and strict gap stability. All nine axiom reports use only standard axioms. [Exact checks](blocks.py) cover 972 blocks with both orientations, 373,248 tight-mask and 62,208 rival readings, 69,984 tight triples, 62,208 child entries and three small counting bounds. The counting asymptotics, generic perturbations, reduction to padded readings and application to the full table are hand arguments.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/blocks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean")
```

**Open.** The counts still permit the same factors to pay at all these prices. To exceed the counting scale one needs an incompatibility that bounds actual reuse across the cells, or a more numerous family. No claim here concerns arbitrary signed prices or a class separation.
