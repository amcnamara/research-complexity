# What changes when the witness can select a law

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · positive controls for the [shared-vector obstruction](coupling.md) at `87391e22818ab5fe1b5c6db76d3b68332ca274e9`. Use the [registered signed grid](../../../../MODEL.md) throughout. **There is a polynomial lift covering all the required examples used in that obstruction, with one genuine shared vector of ten-label inclusion masses.** It chooses a representative on each input. Requiring the shared coordinates to work for every generating law was essential.

There are two wider comparisons. On a neighborhood of the very same centers the price with selected inclusion masses captures the entire smaller signed promise, up to polynomial costs in the two directions. On the full grid at the original size, selected **order** statistics can simulate any lift if one need only preserve the unordered law and all ordered marginals through nine positions. These are cost comparisons against the unknown unrestricted price.

## The region and the available moments

Write $`W_r=dJ`$ for one field width, $`N_r=2d W_r`$ and $`L_r=N_r/2`$. Then $`W_r=\Theta(r^7)`$ and $`L_r=\Theta(r^9)`$ by the grid formula. Use either $`B=2^{r^3}`$ or $`B=2^{\lfloor W_r/32\rfloor}`$. For sufficiently large $r$ the proofs of [the face reserves](faces.md) and [the lower bound](coupling.md) work for both. They only require the stated lower size estimates, clear low levels and $`2^{3r} B^{14}+O(r^2 B^{11})\lt 2^{W_r}`$.

Use the $`m=\lfloor r/4\rfloor`$ disjoint groups of the [anchor placement](coupling.md#placing-the-trades). Each has opposite endpoints, a marker and two fillers. Unused labels are fillers. For every partial orientation $a$ on $I\subseteq[m]$ write

```math
        C_a=H+B^{11}\sum_{i\in I} E_{i,1-a_i},\qquad
        Y=C_a+Z,\qquad \|Z\|_\infty\le B^9.                         \qquad (1)
```

Here $H$ comes from the base measure $`q_*`$ with mass $`B^{14}`$ on every universally tight mask. Let $`\mathcal U_r`$ be the union of these boxes on the grid, together with zero. The private block proof uses the hidden trades of that placement. The same positive construction also works for the replicated placement when each orientation trade has a separate identifying edge, as in that proof.

**Reserves on every genuine point of (1).** Fix a genuine generator $q$ of $Y$. For each completion $x$ of $a$ the loss $`\ell_{S_x}(Y)=\ell_{S_x}(Z)`$ lies in $`[0,O(d) B^9]`$. A mask outside $`\mathcal T_a`$ contributes at least one per unit to at least one such cut, so the restriction $`q_{\rm out}`$ to these masks has mass at most $`2^m O(d) B^9`$. The difference $`Z-Y(q_{\rm out})`$ has zero loss on all completions. By [the span lemma](faces.md#all-completions) realize it as a signed correction on $`\mathcal T_a`$, of individual magnitude at most

```math
               d!(1+2^m O(d))B^9 \lt B^{10}/2 .
```

Add the correction and $`q_{\rm out}`$ to $`V_a`$ from (2) there. This is a genuine representative $q'$ at **exactly** the same pairs. On the universal masks all weights differ from $`B^{14}`$ by at most $`2B^{13}`$. Elsewhere they are at most $`2B^{12}`$.

Pair up fillers and use $`L_r`$ distinct ten-subsets $T$ of these pairs. This is possible since there are $`\Theta(r^{10})`$ choices. For mask $A$ take

```math
       \psi_T(A)=\prod_{(a,b)\in T}
                (\mathbf1[a\in A]-\mathbf1[b\in A]).
```

Its unnormalized mean is a linear combination of $`2^{10}`$ ordinary ten-label inclusion masses. It vanishes on average under $`q_*`$ by exchanging one pair. For each $T$ form a signed measure $`U_T`$ on the $`2^{10}`$ masks with one marker, one label from each pair of $T$ and a fixed completion by fillers outside those pairs. Give each the sign $`\psi_T(A)`$. These masks are universally tight. Every statistic on at most nine labels sums to zero against $`U_T`$ by flipping a pair it misses. The same applies to $`\psi_{T'}`$ for a distinct ten-subset $T'$, while $`U_T[\psi_T]=2^{10}`$.

Thus any desired $`b_T\in[0,1]`$ can be realized together by

```math
                 q''=q'+\sum_T
                 \frac{b_T-q'[\psi_T]}{2^{10}}U_T .                 \qquad (2)
```

Indeed $`|q'[\psi_T]|\le 2^{3r}\cdot 2B^{13}`$ by comparison with $`q_*`$. Even summing all correction magnitudes gives $`o(B^{14})`$. Hence $q''$ is nonnegative and has unchanged pairs. All these statistics can be taken from a single **exchangeable** law by uniformly ordering this measure. The nine-label preservation in (2) is relative to $q'$. Making $q'$ can change higher moments of the original generator.

## A common lift and an explicit region of polynomial cost

Assign each $T$ one position of the canonical nonnegative fields. In a private block per edge subtract the two original unsigned fields with Boolean gates, reject borrow, and equate the result bits to the corresponding linear combinations $`q''[\psi_T]`$ of **shared variables**. At zero take the zero measure. The variables can be the literal inclusion masses appearing in the expansions, with nonnegativity. They need only admit a genuine simultaneous assignment for required points. A central private lift receives their linear combinations as its input fields, with second fields zero. It requires no raw bits. Every feasible assignment gives the exact same fields at a binary input. Even spurious values of the individual masses cannot alter the decision. Each edge block sees only the two fields of one edge.

Here is a central test requiring no unknown separator. Accept zero separately. Recognize (1) by reading one distinctive marker to endpoint edge per orientation trade. Its change from $H$ lies within $`B^9`$ of either zero or $`B^{11}`$. Reject inconsistent choices and check the complete array against the decoded center. Compute on the free bits the quadratic

```math
                        f(x)=\ell_{S_x}(Z).
```

All other cuts are safe. At $H$ the only zero cuts are the specified orientations. Three selected fillers can hit a marker mask three times. With at most two, a marker mask avoiding those fillers forces each marker, and two markers then exclude every filler. Each pair of opposite literals must be hit by its own mask and cannot be doubled by the mask adding a marker. This forces a consistent orientation even with copies. Each other cut has loss at least $`B^{14}`$ there. The displacement of (1) changes losses by at most $`O(d)(m B^{11}+B^9)`$. An orientation disagreeing with a fixed variable has loss at least $`B^{11}`$ before $Z$ and stays positive. Entries remain positive too.

Use either of the following sufficient tests for the remaining cuts.

1. If at most $h$ variables are free, check all their assignments. This accepts **every** genuine point in those boxes and rejects all forbidden points. Take $`h=O(\log r)`$ for polynomial cost or any polylogarithmic bound for quasipolynomial cost.
2. With any number free, accept if $`f(x)=\gamma g(\sum_{i\in T'}x_i)`$ for some subset of free variables and $`\gamma\ge0`$. The constant is $\gamma$. If zero, require an identically zero quadratic. Otherwise the variables giving zero at a singleton are exactly $T'$. Check the identity at zero, singletons and pairs, which determine a multilinear quadratic. This test also implies genuineness. Subtract $`\gamma`$ times the mask with those positive literals and otherwise fillers from the residual array, in edge units. What remains has zero loss on completions and maximum norm $`O(d)B^9`$. Use the same correction on $`\mathcal T_a`$ as above, then add back the mask.

For the [private block proof](coupling.md#one-deficit-for-all-blocks), the ties, positive neighbors and digit repairs are in fully fixed boxes. The [two integral repairs](coupling.md#the-two-integral-repairs) are also there by (5), since even the orientation term is $`O(mB^8)`$. The [common columns](coupling.md#common-columns-for-one-private-lift) have residual norm $`O(m^2 B^6)`$ and satisfy test 2 with $`\gamma=4B^6`$. Thus the actual required examples in that proof have one polynomial-size solution under selected completeness. The unit negatives fail test 1 and test 2. The construction is sound on **every** corner and may miss required points outside the stated region.

## The whole smaller grid fits inside

Let $`q_r^{\rm sel}`$ be the inequality cost of a lift using private single-edge blocks, a central block without raw bits and only shared ten-label inclusion masses, under selected completeness at zero and the genuine points of $`\mathcal U_r`$. Demand exclusion of all forbidden corners and use the larger choice of $B$. Require ordinary affine lifts with local bit inputs, counting the cube, all inequalities and no charge for equations. At genuine points require at least one feasible choice equal to the inclusion masses of a single realizing measure. Then with $`R=4(3s+2)`$,

```math
        p_s\le q_R^{\rm sel}+\mathrm{poly}(s),
        \qquad q_R^{\rm sel}\le p_R+O(N_R).                          \qquad (3)
```

For the second comparison install an unrestricted size $`p_R`$ lift at the central test on the forced canonical fields. The argument for (2) supplies the required witnesses. This also shows why the [anchor lower bound](coupling.md#placing-the-trades) cannot be applied with just one selected representative. That bound already uses only genuine points in these boxes for the anchor construction.

For the first comparison use the polynomial of the [proper slice](../../reports/2027-01-02-proper.md#losses-and-the-inverse-implication) at `608eaafd4d17b252226883710401d01e0c3711fc`. Here is the adaptation to our different center and support. For a signed array $Y$ of size parameter $s$, write $`E=s(s-1)`$, $`M=2\sum_{i\lt j}Y_{ij}`$ and $`b_i=s\sum_{j\ne i}Y_{ij}`$. The $`3s+2`$ orientations are data $x$ and controls $u,v$. On them prescribe

```math
      f(x,u,v)=g(u+v)M+(u+v-1)\sum_i b_i x_i
                          +E\sum_{i\lt j}Y_{ij}x_i x_j .             \qquad (4)
```

Realize the multilinear coefficients by the four-edge trades in [faces.md](faces.md#all-completions), giving a change $Z$. Each coefficient is integral. Add $Z$ to $H$ at size $R$ and use the resulting nonnegative fields. This lies in the empty-assignment box. Indeed $`\|Z\|_\infty\le\mathrm{poly}(s)2^{W_s}`$ and $`W_R/W_s\to 12^7`$ directly from the widths, so there is ample space even after multiplying by any polynomial in $s$. Identical cancellations at the smaller size give the same image. The map covers all smaller encodings, with no injectivity requirement.

A negative entry gives a strict violation with one control and its two endpoints. Otherwise only zero controls can give negative loss, precisely the smaller cut test in units multiplied by $E$. With $`u=s_0,v=1-t_0`$ for original control bits $`s_0,t_0`$, (4) equals the scaled original mode loss, preserving the common zero winner, ties and strict losing values up to the common positive scale. This includes the zero array. All other cuts stay safe as proved for (1).

If $Y$ is genuine, take its generating measure scaled by $E$, padding every mask with both positive controls and fillers to length $R$ and using positive literals for its data. Its losses equal (4) on every orientation. Subtracting its edge array from $Z$ therefore gives a correction in the universal tight span with norm $`\mathrm{poly}(s)2^{W_s}`$. The base pays the correction by [the determinant estimate](faces.md#all-completions). Add the padded measure back.

For the converse, apply the following coefficient comparison from the cited proper slice. Each positive atom of a genuine image gives the loss $g$ of an affine count with slopes in $`\{-1,0,1\}`$, since each variable has just two opposite labels. All atoms must be tight at empty data with either or both controls selected and at one data label with one control. If the count at the origin is zero, both control slopes are one and all data slopes are nonnegative. At count three, both control slopes are minus one and all data slopes are nonpositive with at most one negative. These are the active cases. Larger counts are impossible. At counts one or two at most one control slope is nonzero. If one is nonzero, the two one-control counts differ, forcing all data slopes to vanish. Otherwise the data slopes have a common weak sign.

Let $a$ indicate activity and let $j$ count nonzero data slopes. The constant, sum of mixed $`ux_i`$ coefficients and sum of distinct data-pair coefficients are $`a,aj,\binom j2`$. In (4) their totals are $`M,sM,\binom s2 M`$. Consequently the weighted sum of $`a(j-s)^2+(1-a)j(j-1)`$ vanishes. Active atoms all have $j=s$, excluding origin count three. Inactive atoms have no data pairs. The data-pair coefficients thus give a genuine decomposition of $EY$, including the empty case. This proves both directions for the free region too.

## Allowing selected orders on the full grid

There is another way to supply the canonical bits at **every** genuine point if the witness can choose an ordering of a mask, preserving the unordered law and its uniform-order marginals through nine slots. Allow shared probabilities of events on eleven ordered positions, taken from one law. Use a probability law at positive mass and the zero vector at zero. This is different from demanding full exchangeability.

Among the eleven-subsets of $[r]$, take $`L_r`$ distinct sets $T$ whose index sums have the same residue modulo $r$. There is room since $`\binom r{11}/r=\Theta(r^{10})`$. Two distinct such sets differ by at least two positions in each direction. For a uniformly ordered fixed mask let $`\chi_T`$ be the sign of the relative permutation of its labels at the positions in $T$, read in increasing position order. Exchanging two positions of $T$ reverses this sign. Thus it has conditional mean zero after fixing any nine positions. It is orthogonal to every other $`\chi_{T'}`$ by exchanging two positions in $`T\setminus T'`$.

For canonical bits $`b_T`$ change the uniform density on the orders of **each** mask to

```math
                       1+\frac1{2L_r}\sum_T b_T\chi_T.
```

It lies between one half and three halves, integrates to one and changes none of the stated marginals. The resulting $`2L_r\mathbb E\chi_T`$ equals $`b_T`$, independently of the underlying mask. Shared probabilities for even and odd orders suffice, or list the actual position marginals at polynomial additional cost. Use the same local subtraction and central unrestricted lift as before. In this selected-order model the full price lies between $`p_r`$ and $`p_r+O(N_r)`$ using the two event probabilities per bit. The lower comparison forgets the witness interpretation. This is a representation of an **already given** separator. It supplies no bound making an arbitrary separator small.

## Physical cost and checks

* Generate the base by counting nonfiller patterns. For each variable take the minimum and maximum of the two polarity counts in the pattern. The marker count plus the sum of minima must be at least one, and with maxima at most two. Thus at most four nonfillers occur. Enumerate these patterns and count filler completions containing any required endpoints by binomial coefficients. The disjoint placement is explicit. For a replicated placement use the supplied labels and trades as parameters. No search for a good random placement is part of this upper bound.
* All new arithmetic in (1)–(4) on observed entries uses integers with $`O(W_r+\log r)`$ bits at the relevant size, clearing the loss denominator by $`r(r-1)`$ when testing signs or equalities. Width ceilings can be obtained by integer comparisons with powers of two, using $`U^4\ge 2^{d(d+1)}(8H_0)^{4d}`$ to find the least admissible power of two $U$. To list the completions in test 1, assign free coordinates their consecutive ranks by prefix counting and use the corresponding bits of an $h$-bit constant. Test 2 takes $`O(m^2)`$ evaluations. Sums, products by constants, comparisons and subtraction have polynomial-size Boolean circuits by digit arithmetic. A loose bound on new gates for the explicit region and encoding is $`O((2^h+r^6)r^6(W_r+1)^2)`$, also covering constant generation in polynomial time per entry. No witness weights from the determinant argument have to be generated by these circuits.
* Use at most four inequalities per AND and free NOT equations, force the answer, and include the $`2N_r`$ cube bounds. At corners every gate is forced. The shared expansions need $`O(2^{10}N_r)`$ coefficients and at most that many nonnegativity constraints. An edge subtraction uses linear cost in the field width. The bit overhead of (3) in the smaller-to-larger direction is polynomial by the same integer bounds, using only the map (4), the larger center and the given restricted lift. The order version uses $`O(N_r)`$ extra inequalities and $`O(\log N_r)`$-bit coefficients. An explicit list of all eleven-slot outcomes instead costs $`O(N_r (3r)^{11})`$ entries. Generate the position sets by enumerating eleven-subsets in residue classes. Every simulation inherits the supplied lift's own costs and precision. The comparisons do not assume a way of finding its witnesses.

[Choice.lean](Choice.lean) checks cancellation under a permutation, simultaneous assignment from diagonal statistics, the total mass estimate outside a common tight set and the two-control identity. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. [choice.py](choice.py) checks 289 ten-pair contrast entries, all 882 two-position readings for a reduced four-position version on seven labels, 381 residual profiles and 139,264 readings of the physical trade map on five cases including zero, a negative edge, the one-edge violation, a genuine clique and the two-block free example. The same run recovers the partial assignments from the actual entries of the [private-block replay](coupling.py), checks the radius, accepts 96 genuine tests and rejects all four unit negatives. The counts, large-size analysis, consistency of the assembled system and the full comparisons remain manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling
python3 -B "$D/choice.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Choice.lean")
```

The alternating cube is the classical minimum trade pattern. Compare [Ghorbani, Kamali, Khosrovshahi and Krotov, v2, 11 January 2020, Lemma 4](https://arxiv.org/pdf/1810.02296v2#page=6) and the [journal article](https://doi.org/10.37236/8367). The two-control comparison is inherited as cited above. I checked the [offline snapshots](order.md#checks-and-attribution) for the two trade identifiers, permutation designs, parity and marginal assignments, plus the cited primary statement. The local reference lists for this trade paper were empty. Using these statistics with the full reserves, the bit interpretation, and the selected-witness cost comparisons are deductions here. Priority and independent review remain open.
