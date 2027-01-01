# Additions alone have a logarithmic cost per price coordinate

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** Even if every maximum were free, exact output-free coverage requires $\Omega(k^2\log k)$ physical binary additions. This is a separate payment from the [lower bound on comparisons](strict.md). It still holds if only a particular set of simple walls is tested arbitrarily near one prescribed price. The proof counts which values can enter the additions, with all ties retained.

Write $a$ for additions, $g$ for maxima and $`R=k^2\log_2 k`$. In the [sprint model](../../../SPRINT.md) we obtain

```math
 \begin{aligned}
 a &\ge \left(\frac{1}{2\log_2(27/4)}-o(1)\right)R,\\[0pt]
 g &\ge (\tfrac12-o(1))R,\\[0pt]
 L(k)&\ge\left(\frac12+\frac{1}{2\log_2(27/4)}-o(1)\right)R .       \qquad (1)
 \end{aligned}
```

The first line holds **without any upper bound on $g$**. The second holds for arbitrarily many additions. In particular the displayed total coefficient exceeds $0.681$ for sufficiently large $k$. The order is still polynomial. No superpolynomial exclusion or matching upper bound is claimed.

Use the full real price $`w=(a_0,y)`$ with gaps $`h_x(w)=H_x w=a_0-p(x)^\top y`$, where $p(x)$ lists bits and distinct pair products. Write $D=1+k(k+1)/2$. At a high price every gap is nonnegative. On a simple wall just one gap vanishes. Away from proper within-wire vertex equality cuts require a nonpoint maximizing face at some actual maximum. Count each physical sum and maximum once, including discarded wires. Zero and the coordinates are free, reuse and depth unrestricted. In particular there is no charge per appearance of a shared expression.

## A record with no entry for a terminal maximum

For now use the whole high cone. Later we will take just the gaps indexed by a fixed subfamily $Y$ and require the same coverage on the resulting simple walls. Call the raw coordinates, zero and every addition output **names**, at most $P=D+1+a$ in all. They are the wires immediately available after expanding a maximum backwards only through maxima. Any maximum value is the maximum of a fixed nonempty subset of earlier names by associativity and idempotence. Do not assume that the addition values are linear.

Take one row for each **distinct maximum wire used directly as an input to an addition**, a total of $u\le 2a$. The row lists its available names as above, starting afresh at each addition. At a price record the full set of attaining names in each row. Let $c$ count distinct addition outputs in the union of these lists. The pool for the rows has size at most $q=D+1+c$, even if $P$ is much larger. Write $m$ for the number of physical maxima with some addition as a strict descendant. This counts shared predecessors of the $u$ rows once, so $u\le m\le g$.

Let $B$ count different row records over the prices under consideration. Two upper bounds will be used.

```math
 B\le
 \min\left\{\binom{u+D}{D}\binom{u+D+q}{q},\space
              2^m\binom{m+D}{D}\right\}.                             \qquad (2)
```

The **first bound** is the reason there is a separate cost for additions. Row identity is fixed by the physical graph. We need no factor for arranging the choices in row order.

1. At price $w$ take one attaining name in each row. Resolve all additions by these choices in topological order, obtaining linear forms $`f_j`$ for the names. They are correct at $w$. The selected name $`s_i`$ of row $i$ supplies its value. Form the linear differences $`f_{s_i}-f_j`$ for **all** other attaining incidences $(i,j)$. Take a basis among them, of size at most $D$. Mark these incidences as well as the original choices.
2. Record just the number of marks in each row **minus one**, and the number of marks at each name across all rows. The sums of the lists are at most $D$ and $u+D$ respectively. Counting nonnegative integer vectors by adding a slack coordinate gives the first expression in (2).
3. Suppose another price $v$ gives the same two lists. Write $`t_j`$ for the actual values of the names at $v$ and $`r_i`$ for their maxima on the rows. For either set of marks $S$, the sum

```math
                  \sum_{(i,j)\in S}(r_i-t_j)
                    =\sum_i \deg_S(i) r_i -\sum_j \deg_S(j)t_j
```

is the same by the two lists, and is zero for the marks taken at $v$. Every summand is nonnegative. Thus **every mark from $w$ attains at $v$**. In particular the original choices from $w$ give the actual name values at $v$ by induction through the additions. The extra marked differences vanish on $v$, so their entire span does too. All incidences attaining at $w$ therefore attain at $v$. Reverse the prices to obtain equality of the two full records. This proof permits reconvergence, repeating a slot in a sum and coincident names.

For the **second bound**, take a binary completion of the $m$ maxima and substitute those choices. Their ancestors contain no other maxima. At compatible prices the subset of nonzero linear comparison gaps determines the ternary signs given that completion. The signs determine all attaining names in every row by union at ties. The number of supports of $m$ linear tests on a $D$-space is at most $\binom{m+D}{D}$. Indeed discard identically zero tests or split on one test that can be nonzero. Its zero branch loses a dimension and its nonzero branch loses a test. Induct by Pascal's identity, as in [the sparse sign count](strict.md#counting-strict-comparisons-without-charging-ties). Every price has at least one compatible completion. This proves (2).

## Three prices and a first bend

Take three high prices $w,v,z$ with a common row record. Among all words $x$ tight at $w$ the pairs

```math
                             (h_x(v),h_x(z))
```

have **at most $\binom P2$ nonzero rays**. This holds even if arbitrarily many maxima occur after the last addition or in parallel with all the rows.

For any such $x$ approach $w$ within the simple $x$ wall, first favoring $x$ by a small Hamming penalty against the other words, then avoiding proper cuts. On a sufficiently close generic patch no name losing a row at $w$ can attain there, by finiteness. Choose the first nonpoint maximum. All its earlier inputs have point faces. Choose coherent attaining branches, including in both children of this crossing. Their slopes differ by a nonzero multiple of $`H_x`$. Follow each child back only through maxima to a name. These two names must differ, since a common earlier wire has a single slope there.

Resolve every addition using any one attaining name per row consistent with this patch. For the two named children, the resulting linear forms have exactly the two slopes above, by induction on the earlier point faces. Later additions need not have point faces. The resolutions used at every row are attaining at $w$, hence also at $v,z$ by the identical record. Therefore the two linear forms evaluated at the latter prices give the **actual** values of those same two names. Their two differences are a fixed nonzero scalar times the displayed gap pair. A given unordered pair of names can account for at most one nonzero ray since the gaps are nonnegative. This proves the claim. No relation between the branches chosen for different words is required.

Recording just one arbitrary attaining name per row would invalidate this argument at a multiple tie. The extra basis marks in (2) restore all the choices. At the opposite extreme, recording the signs of every comparison would let the count grow with the number of maxima outside addition ancestries.

## Many distinguishable prices in one subfamily

Use the [two flags per group](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-045327-startup.md#independent-orders-on-nearly-all-pairs) and split each payload into blocks as in the [three-price test](value-rank.md). All logs are base two. Use $r\ge2$ groups, each with $s=b\ell$ data bits, flags $`a_i,b_i`$ and a binary integer $`U_i`$ on $\lceil\log(s+1)\rceil$ further bits. Write $`s_i`$ for its data weight, $`s_{ij}`$ for the weight of its block $`0\le j\lt b`$, and $`x_{ijh}`$ for bit $h$ in that block. A data bit in group $i$ may also be denoted $`x_{ip}`$ for its overall index $p\in[s]$. Set

```math
 C=(\sum_i a_i-1)^2+(\sum_i b_i-1)^2+\sum_{i\ge l}a_i b_l+
         \sum_i\big((s_i-a_i-U_i)^2+(1-b_i)U_i\big)
           +\sum_{\mathrm{spare}}x .
```

All terms are nonnegative on words. Its zero set $Y$ has exactly one selector group $i$ with $`a_i=1`$ and a single data bit $p$ set, and one payload group $`l\gt i`$ with $`b_l=1`$ and arbitrary data. Counts are uniquely determined and all other bits are zero. Conversely all such choices occur. Write $`w_0`$ for the price with this quadratic gap after reducing bit squares.

For each of the $T=\binom r2s$ triples $(i,l,p)$ and each payload block $j$ choose an independent permutation $`\pi_{ilpj}`$ of $[\ell]$. At a center for this entire array use the quadratic gap on $Y$

```math
 \sum_{j=0}^{b-1} A_j\left[
    \sum_i(a_i s_{ij}-s_{ij}^2)
       +\sum_{i\lt l}\sum_{p,h}
                 (2\pi_{ilpj}(h)-1)x_{ip}x_{ljh}
                                  \right].                           \qquad (3)
```

The term $`a_i s_{ij}`$ cancels the selector's own square. Every group can serve in either role. On a legal word, each block contributes its positive weight $`A_j`$ times the sum of the selected odd costs minus the squared block size selected. This is nonnegative and zero precisely on prefixes. Thus the array can be read from the tight sets. These are genuine high prices for $Y$ and there are $(\ell!)^{Tb}$ different arrays. To get high prices for all words one can add a common sufficiently large multiple of $C$.

Put $Q=\ell!$ and $J=\lceil\log(2+P^2)\rceil$. In one record, for each fixed triple $(i,l,p)$ any three arrays have at most $J$ blocks in which all three permutations are pairwise distinct. To check this, take those three prices in order. In such a block the two rank vectors minus the first rank vector are independent. Three distinct permutations on one sphere cannot be collinear. In first-order sequence, cumulative summation is invertible, so two prefix lengths give independent pairs of gaps at the second and third prices. The pairs are nonnegative. Across $`h\gt 0`$ differing blocks, choose one of the two prefixes per block and take empty prefixes elsewhere. There are $2^h$ nonzero pairs after summing, on distinct rays for the following fixed weights.

Take $`A_j=K^{2bj^2+j}`$ with $K=1+4b^2\ell^4$. Sums of any two exponents are distinct for distinct unordered pairs, including repeated indices. Reduction modulo $2b$ first gives the index sum, then one gets the sum of squares. In the determinant comparing two different prefix choices, the coefficient of $`A_j^2`$ at a differing block is nonzero. All coefficients after collection have absolute value below $K$, since each unweighted gap is at most $2\ell^2$ and each product difference of two nonnegative terms has magnitude at most $4\ell^4$. Equivalently bound the whole absolute coefficient sum by $4b^2\ell^4$. The lowest nonzero power cannot cancel modulo $K$ after dividing by that power. Hence the $2^h$ rays are distinct. The name pair bound proves $h\le J$.

For each triple of indices the number of strings of block permutations possible within one record is at most $3^b Q^{3J}$. Here is the [row induction](value-rank.md#counting-records-and-losing-rank). Count up to two last symbols per shorter prefix using the shorter bound. Each excess can be charged to a different triple of available symbols at that prefix. For a fixed triple the shorter prefixes supporting all three have budget $J-1$ since appending three different symbols spends one more position. When $J=0$ no such triple exists. Otherwise the two terms total at most
$2\cdot3^{b-1}Q^{3J}+Q^3\cdot3^{b-1}Q^{3(J-1)}=3^b Q^{3J}$, with the empty string as base case. The argument permits repeated strings when testing triples. Multiplying over rows gives

```math
                  Q^{Tb}\le B\,(3^b Q^{3J})^T .                     \qquad (4)
```

## Consequences for physical resources

Take $r=\lceil\log k\rceil$, $b=\lceil(\log k)^2\rceil$ and
$\ell=\lfloor(\lfloor k/r\rfloor-\lceil\log(k+1)\rceil-2)/b\rfloor$
for sufficiently large $k$. All bits fit, $rs\sim k$, $Tb\ell\sim k^2/2$ and $\log\ell=\log k-O(\log\log k)$. If $a$ is polynomial, $J=O(\log k)$, so (4) gives

```math
                       \log B\ge(\tfrac12-o(1))R.                    \qquad (5)
```

Indeed $3J/b=o(1)$ and $Tb\log 3=O(k^2/\ell)$. For the addition lower bound it suffices to consider $a\le R$, since otherwise the desired inequality already holds. Substitute $u\le 2a$ and $q\le D+1+a$ into (2). The first binomial costs $O(D\log\log k)$ bits. The second costs at most

```math
 \log\binom{3a+2D+1}{a+D+1}
              \le a\log(27/4)+O(D+1).
```

For the inequality retain the term of index $a+D+1$ in the binomial expansion of $(1/3+2/3)^{3a+2D+1}$. This proves the first line of (1), regardless of how large $g$ is.

The following refinements distinguish the operations.

* For **any polynomial addition count** the second bound in (2) and (5) already require $m\ge(\tfrac12-o(1))R$ maxima with a later addition, even if $g$ has no size restriction. For $m\le R$ the binomial costs $O(D\log\log k)$ bits, and larger $m$ suffice directly.
* For **any addition count** count the full ternary records on all $g$ maxima instead. Two prices with the same record have identical tight words. Indeed approach the first price on the simple wall of any of its tight words. On a generic patch take two resolutions at the first nonpoint maximum. Both still attain at the second price by the full record. Their difference forces the same word tight there. This works both ways. Thus $Q^{Tb}\le2^g\binom{D+g}{D}$ without a pair bound, proving the second line of (1).
* If $a=O(R)$ then **both $u$ and $c$ are $\Omega(R)$**. If either were $o(R)$ on a subsequence then the smaller entry of the second binomial in the first bound in (2), after allowing complementation, would be $o(R)$ out of $O(R)$. That costs $o(R)$ bits by $\binom{N}{j}\le(eN/j)^j$ for $`j\gt 0`$, contradicting (5). This counts distinct wires in both directions across the two operations. For a concrete tradeoff put $\alpha=u/R$, $\beta=c/R$. In this range
```math
 (\alpha+\beta)\log(\alpha+\beta)
       -\alpha\log\alpha-\beta\log\beta\ge\tfrac12-o(1),
```
with $0\log0=0$. Apply the same binomial expansion with probabilities proportional to the two entries and use continuity since $D=o(R)$.

**One fixed price.** In fact the argument only needs coverage arbitrarily near $`w_0`$ on all the $Y$ walls, in any fixed open neighborhood. Expose every wire at $`w_0`$. A strict maximum passes its chosen input and a tied one retains a comparison. Addition remains addition. The resulting graph covers the high cone for $Y$. Indeed at any simple direction for $Y$, a sufficiently small positive perturbation of $`w_0`$ in that direction is on the corresponding full simple wall. By generic approach and finiteness a maximum has an attaining pair differing by a nonzero multiple of the word normal there. These slopes still attain after first exposing at $`w_0`$ and then in the given direction. A passed wire or sum cannot be the first source of a nonpoint face. This proves coverage without any assumption on simplicity of the lifted price for the graph. Thus (1) applies after all strict bypasses, and to every further deletion that keeps coverage for $Y$. The counts $m,u,c$ apply to the surviving graph. In particular at least $(\tfrac12-o(1))R$ physical maxima tie at the one price $`w_0`$, with that many still feeding additions in the residual if the addition count is polynomial.

## Consequence for anchored restrictions

There is no need to expand a dense change of input coordinates into the sums being counted. The proof uses at most $D$ independent price forms for the extra marks and $D+1$ raw names. It works more generally with $O(k^2)$ fixed linear input forms in a $D$-dimensional price space if the actual contacts are still present there. Use the number of input forms, including zero, in the two pool sizes. The leading constants are unchanged.

In particular apply the [anchor join](anchors.md#local-rank-including-high-samples) with $n$ free bits and original size $k=O(n)$. In the exposed graph pull back the original inputs by the common linear map $E$, retaining those $`D_k+1`$ raw readings as names. This graph has the required contacts by the attaining-pair argument in that note. Thus (1) with $n$ in place of $k$ holds for the gate counts in this graph even before any sum cost of $E$. If some inputs or entire wires agree identically after restriction, they can be merged whenever coverage persists. No count here charges a comparison twice because several different anchor choices admit this restriction.

## Checks, attribution and remaining limitation

[Operands.lean](Operands.lean) checks the cost identity from the two degree lists, transport of every marked incidence, record equality under the spanning condition, the reduction to actual marked incidences bounded in number by dual dimension, the topological induction, the pair collision identity, the index calculation from the first two moments and the mode cancellations. The dual of a finite dimensional real price space has the same dimension. All thirteen Lean 4.19 reports use at most `propext`, `Classical.choice` and `Quot.sound`. [ValueRank.lean](ValueRank.lean) separately checks the sphere, nonzero coefficient and string induction arithmetic used in the earlier three-price argument. Physical realization, the choice of incidences by topological order, geometry of the walls and asymptotics remain written arguments.

[Finite checks](operands.py) record 4,802 resolutions on a four-price-coordinate example, with 140 distinct attaining records and 248 codes. All 4,554 repeated codes recovered the original record. Without the extra marks 53 different histograms each occurred with multiple records. The two-group check covers 16,384 price and word combinations with 24 ties. Dropping the selector correction makes all 24 negative. There are 1,152 further legal modes tested with 288 ties across three groups. All 86,400 determinant tests for two blocks of length three passed. Equal block weights can merge two choices.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/operands.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Operands.lean")
```

The prior [scalar review](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) and [overlapping blocks](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md) concern an output or a lift. The two-flag family here comes from the historical launch report linked above. Its new use combines the selector correction in (3) with the [block ray test](value-rank.md), counting name pairs in place of the earlier comparison slots. The [trace bound](../tickets/ac-charge-pruning/traces.md) charges both inputs of a used addition but requires a joint label loss to deduce a saving. Here the two degree lists charge additions on their own. Project sources were compared at `ed38432e5d4f6b10f66515e0230d89e74001057d`. No new external premise, priority claim or independent review of this argument is assumed.

The count requires the exact simple patches approaching ties, including arbitrarily small normalized margins. The [precision control](../tickets/ac-build/patches.md) may omit those patches. The argument uses no price for the residual in exact subtraction. It allows one shared last maximum, changing witnesses, several witnesses together and arbitrarily many unrelated breaks. The degree lists can be reused across different families of prices, so separate applications do not justify adding the resulting costs. Excluding polynomial size needs a further constraint on reuse or a stronger invariant. There is no extraction or class conclusion.
