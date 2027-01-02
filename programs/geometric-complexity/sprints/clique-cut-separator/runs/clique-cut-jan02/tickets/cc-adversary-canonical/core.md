# What every common list must pay on distinct losses

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. There is a family of **actual one-bit violations** on the canonical grid with the following property. For almost every tested violation, many genuine arrays of strictly positive loss have **every individual product** bounded by its values on exponentially many other genuine arrays tied at that same violation. The strict arrays suffice to interpolate the forbidden array in all decoded polynomials up to linear degree. The comparison uses one common vector per actual array. No hypothesis on how that vector depends on the array is needed.

One consequence concerns the exact completion of a proposed partial payment. If it uses the entire budget on the ties, a cheap nonnegative completion must vanish also on an interpolating set of **strict** losses. More generally a low-degree residual extending negatively to the defect needs an exponential spread of tie values or exponentially many products. This rules out even an arbitrarily large common tie offset in that model. A full payment can escape by changing the distribution on the ties or by foregoing the polynomial extension. The unrestricted cost remains open.

## Statement

Use the [registered notation](../../../../MODEL.md#the-registered-test) $r,k,d,w=dJ$ and write
```math
 m=r-2,\quad C=\binom r2,\quad h=\lfloor m/4096\rfloor,\quad
 B=2^{\lfloor w/4\rfloor},\quad L=\lceil 2^{m/100}\rceil .
```
Work at sufficiently large $m$. A fixed affine section $J(P)$ below encodes a quadratic $P$ on $m$ bits by a **nonnegative** edge array with zero second fields. The unnormalized cut losses on the designated transversals are exactly $P(t)$. Distinct polynomials always give distinct actual arrays and readings. For each subset $S$ of $[m]$ of size $`\lfloor m/3\rfloor`$, identify $S$ with its bit string. Set
```math
 P_S(t)=4H(S,t),\qquad y_S=J(P_S-1/C),\qquad
 x_S^0=J(P_S),\qquad x_S^+=J(P_S+1/C).
```
The only negative cut at $`y_S`$ is transversal $S$. Both displayed required words are at physical Hamming distance one from it. Call a required word in the section **tied** at $S$ when $P(S)=0$, and **strict** when $`P(S)\gt0`$.

Choose **any** $`s\le 2^{m/100}`$ nonnegative products $`a_i(x)b_i(y)`$ on the full lists, or just the genuine and forbidden words on the section below. Each function may be arbitrary. This includes any product list for $H-e$ at **any** admissible $`e\gt0`$, any subset of such a list and the product of any fixed choice of lifted slacks and nonnegative multipliers. For an affine reading with an extra nonnegative constant include that as one product. Write $E$ for the sum. For all but a $`2^{-m/32}`$ fraction of $S$ there exists a nonempty finite collection $`\mathcal G_S`$ of strict words with **both** properties.

1. For each $`x\in\mathcal G_S`$ and each $i$ there are at least $L$ distinct tied words $x'$ with $`a_i(x')\ge a_i(x)`$. The ties may depend on the product. Thus
```math
             E(x,y_S)\le s\,\tau_S ,                                  \qquad (8)
```
where $`\tau_S`$ is the $L$-th largest value of $`E(\cdot,y_S)`$ on distinct tied words in the section, padding by zero if needed. The same collection works for every sublist, using its own sum and length. All the strict words used have $`B\le P(S)\le(h+1)B`$.

2. For **every** real polynomial $p$ of degree at most $h$ in the multilinear coefficients of the loss quadratic, let $`M_p=\max_{J(P)\in\mathcal G_S}|p(P)|`$. Then
```math
 \begin{aligned}
 |p(P_S-1/C)|&\le 2^{m^2}M_p,\\[0pt]
 |p(P_S-1/C)-p(P_S)|&\le (2^{m^2}/B)M_p.                           \qquad (9)
 \end{aligned}
```
This applies in particular to polynomials in the decoded edge entries, since $J$ is affine. A polynomial in physical digits need not have this degree on the section. The first inequality says that evaluations at the strict words linearly determine evaluation at the forbidden word. Indeed the kernel of the former evaluations is contained in the kernel of the latter.

## Consequences for the original payments

* Suppose on some columns the residual $E$ of a nonnegative partial payment below $H-e$ has a factorization as above. For instance take all products of a full exact factorization which vanish on the designated tie pairs. At a column where $E$ is zero on all its ties, it is zero throughout $`\mathcal G_S`$. This still holds if up to $L-1$ ties in that column have positive residual. No polynomial of degree at most $h$ vanishing at those **strict** zeros can be nonzero at the violation. The statement holds even if the polynomial is chosen after seeing the products. Conversely, a proposed residual whose zero set in the strict rows is separated this way on more than the exceptional fraction needs more than $`2^{m/100}`$ products. The partial payment can itself use unlimited width.
* Suppose instead that $`E(J(P),y_S)=p(P)`$ on the genuine section and $`p(P_S-1/C)=-\gamma_S\lt0`$, with degree at most $h$. Put $`v_S=E(x_S^0,y_S)`$. Every nonexceptional column of this kind satisfies
```math
              s\,\tau_S\ \ge\ (B/2^{m^2})(v_S+\gamma_S).             \qquad (10)
```
In particular a polynomial only in the loss at $S$, extending negatively to that violation, is impossible at low cost on more than the exceptional fraction. Its tied values all equal $`v_S`$. More generally (10) permits dependence on **all** decoded entries, but forces enormous variation even compared to the nearest tie plus the absolute deficit. The offset may be arbitrarily large or small and may vary by column.
* For the [signed payment model](../../../../MODEL.md#pay-for-one-common-decrease), the analogous $E$ is the nonnegative excess over one. If the total extends polynomially in the decoded variables and evaluates to zero at the defect, take $`\gamma_S=1`$. Directed support by itself does **not** give such a polynomial extension. For $H-e$ one may use $`\gamma_S=e`$ when the corresponding extension of its residual really has that value. A rational expression with denominator nonzero at the defect and the strict zeros also obeys the **zero-set** test on its numerator. No denominator bound is used there.

These are conditional exclusions and an unconditional constraint on individual contributions. In particular, replacing a supplied list by a completely different one can change which products vanish at ties. The result charges no term twice for different pairs of arrays.

## One physical section with adjacent signs

Use two markers, $m$ pairs of opposite endpoints and $r+2$ fillers, for a total of $3r$ labels. Transversal $t$ selects the markers and endpoint $t_i$ of each pair. Let $g(j)=(j-1)(j-2)/2$. A clique indicator reads $g(j)$ at a cut hitting it $j$ times. Use all completions by fillers of each of the following patterns.

* One or two markers, or one marker and an endpoint.
* A whole pair, optionally with one marker or a third endpoint from outside that pair.

Let $Z$ be the sum of those clique indicators. Every entry is positive. These masks are tight on every transversal. A tight cut can use at most two fillers since a single-marker mask can contain any three. Avoiding its selected fillers with a single-marker pattern forces both markers, and two markers then exclude every filler. The whole-pair patterns without and with a marker force exactly one endpoint of each pair. Every other cut has loss at least one on $Z$.

The patterns span the kernel of the transversal readings. Here is the [matching argument](https://github.com/amcnamara/research-complexity/blob/04b9610cfb05ceb03bec7b2130abf69ba5695325/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-matching.md#the-tight-cuts-and-the-kernel) specialized to these parameters. For a linear functional zero on the patterns, compare edges to two different fillers. Their coefficient differences sum to zero on each shared completion core. A marker and $r-2$ other fillers imply all other filler differences equal $z$ and each marker difference equals $-(r-2)z$. Two markers and $r-3$ fillers imply $z=0$. A marker and an endpoint then force zero difference on every endpoint. Hence the functional is filler-symmetric. Its value on a nonfiller pattern is quadratic in the pattern bits, since the number of fillers is $r$ minus the pattern size. Write $[U]$ for such a value. The empty, singleton and pair values determine it. Marker values at sizes one and two vanish. For mates $i,j$ and a third endpoint $k$ the vanishing third differences using a marker and then $k$ give
```math
                [i]+[j]=[\varnothing],\qquad [i,k]+[j,k]=[k].
```
Thus at most $`1+m+\binom m2`$ values remain free. All clique indicators span edge space, since vanishing on all masks makes incident differences sum to zero on every core of size $r-1$, forcing them equal and zero, then the common edge value zero. Finally the empty pattern, a zero endpoint and two zero endpoints of distinct axes read the monomial basis on transversals. This proves the kernel assertion by dimension.

Fix an edge $f$ between two fillers and write $e_f$ for its unit vector. Pick one listed mask $U$ containing $f$. For nonempty $I$ of size at most two let $`V_I`$ be one clique with exactly the zero endpoints of $I$ as its nonfillers, **avoiding** $f$. For the coefficients $`p_I`$ of $P$ set
```math
 J(P)=2^{\lfloor w/2\rfloor} Z+U+C p_\varnothing e_f+
                \sum_{1\le |I|\le2}p_I V_I .                         \qquad (11)
```
Here $U$ also denotes its edge array. The reading of $e_f$ is $1/C$, so (11) is a section. Use (11) on integral nonconstant coefficients and $`C p_\varnothing`$ integral, all these integers bounded in modulus by $`B\,2^{m}`$. This covers every polynomial used below. All edges remain positive and below $`2^w`$. All other cuts remain positive. Indeed the perturbation of any entry or reading is at most $`B\,2^{O(m)}`$, the center has at most $`2^{3r}`$ masks and $`w=\Theta(r^7)`$.

If $P$ is obtained by a nonnegative mixture of clique readings of total weight at most $`B\,2^{O(m)}`$ as below, (11) is genuine. Subtract that mixture from the perturbation after the scaled $Z$. Write the kernel difference in an independent basis of the listed masks. An invertible row minor of size at most $d$ has absolute determinant at least one. Expanding with one replaced column bounds all coefficients by $`d!\,B\,2^{O(m)}\lt2^{\lfloor w/2\rfloor}`$. They are absorbed by the center. In particular the two displayed neighbors are genuine since literals and one are readings of single-endpoint and empty patterns. Their distinguished edge entries together with the defect have residues $0,1,2$ modulo four in the order $`y_S,x_S^0,x_S^+`$. All other entries agree. This proves both one-bit claims, including the signs, with no change of names.

## Adding the same set to each reading

A pattern here consists of a multiset of at most $h$ elements chosen from the zero function and the $2m$ literals. Write $\lambda$ for the multiplicities, $I$ for the axes used, and $`A\subseteq [m]\setminus I`$. Set $`j_A(t)=\sum_{i\in A}t_i`$. Use the common genuine words given by
```math
             P_{A,\lambda}(t)=B\left(g(j_A(t))+
                 \sum_\ell \lambda_\ell g(j_A(t)+\ell(t))\right).    \qquad (12)
```
Each summand comes from a mask, using the additional endpoint if the literal is present and completing by fillers. There is no repeated axis. For fixed $\lambda$, different $A$ give different polynomials. On a singleton outside $I$, the value is zero for membership in $A$ and at least $B$ otherwise. A single hit of $A$ at $S$ gives a tie, since the extra hit is at most one. A disjoint pair gives a strict loss between $B$ and $(h+1)B$.

## Ordering by the actual product

Fix $\lambda$ and **one** function $`a_i`$. Order the rows (12) by decreasing value, breaking equalities consistently. For each column $S$ mark a row bad if fewer than $L$ one-hit rows have value at least its value. This is a prefix of the order. We bound the number of disjoint bad pairs, allowing all subsets $S$ for this count.

A rectangle with no one-hit pair has at most $`2^m`$ disjoint pairs by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). A rectangle with at most $L$ one-hit rows per column has at most $`4L\,2^m`$ disjoint pairs. Sample each row independently with probability $`1/(2L)`$ and keep a column if none of its one-hit rows survived. Each disjoint pair remains with probability at least $`1/(4L)`$ by independence and the union bound. Apply the first estimate to every outcome.

Split the order into bins of length $`2^{\lfloor m/2\rfloor}`$, except possibly the last. For each bin take the rectangle with the columns marking the entire bin bad. Each such column has at most $L$ one-hit rows there, by considering the last marked value. Across at most $`2^{\lceil m/2\rceil}`$ bins the rectangle estimate applies. Each column has at most one further incomplete bin. Thus there are at most $`12 L 2^{3m/2}`$ disjoint bad pairs. This bound uses **only order**, with no precision loss or ratio of largest to smallest positive entry.

Delete the union over all functions. For each pattern and each $S$, consider the uniform cube of $`A\subseteq[m]\setminus(S\cup I)`$. Put
```math
                  D=\sum_{j=0}^{2h}\binom mj .
```
Call $S$ exceptional if for **some** pattern more than $1/(2D)$ of this cube has been deleted. The cube has size at least $`2^{m-|S|-h}`$. The number of patterns is $`\binom{2m+1+h}h`$. Since $`\binom m{\lfloor m/3\rfloor}2^{m-\lfloor m/3\rfloor}\ge 3^m/(m+1)`$ by the mode of the binomial expansion, the exceptional fraction is at most
```math
 \frac{12sL\,2^{3m/2}\binom{2m+1+h}h\,2D\,2^h(m+1)}{3^m}
                   \le 2^{-m/32}.
```
For instance $`\binom{2m+1+h}h\le2^{.005m}`$ and $`D\le2^{.008m}`$ for large $m$ by $`\binom ab\le(\mathrm e a/b)^b`$. The remaining words from all these cubes give $`\mathcal G_S`$, with duplicates discarded. For each product on a remaining word, its multiplier is the same at all comparison rows of the column. At least $L$ distinct ties therefore have total at least that product's value. Summing these separate bounds proves (8). No common maximizing tie is assumed.

## Interpolating the forbidden point from the strict survivors

Fix a nonexceptional $S$. For each pattern, the function $`A\mapsto p(P_{A,\lambda})`$ on its disjoint cube has Boolean degree at most $2h$. Indeed every coefficient in (12) has degree at most two in the membership bits of $A$. The maximum absolute value $U$ on the cube is at most $2D M_p$. To see this, expand in the orthonormal products of at most $2h$ sign bits. There are at most $D$ terms and each coefficient is bounded absolutely by the mean absolute value. Therefore
```math
              U\le D(M_p+U/(2D)).
```
This also bounds the value at the empty core $`A=\varnothing`$, even if that particular input was deleted. This step is why the strict survivors can be used without assuming favorable values at a rare column.

Take for each axis the literal $`\ell_i`$ vanishing at $S$. At empty core, dividing (12) by $B$ leaves
```math
                1+\lambda_0+\sum_{i=1}^m\lambda_i(1-\ell_i).
```
The resulting polynomial in $\lambda$ after reinstating $B$ and applying $p$ has degree at most $h$. Its values at every nonnegative integer vector of coordinate sum at most $h$ have just been bounded by $2D M_p$. For $`\rho\in\{-1/C,0\}`$ evaluate at
```math
           z_0=-1+(4m+\rho)/B,\qquad z_i=-4/B\quad(1\le i\le m).
```
The argument of $p$ becomes exactly $`P_S+\rho`$. Negative coefficients here are used for interpolation only.

Append $`z_* = h-\sum_{i=0}^m z_i`$. A node with appended multiplicities $\alpha$ summing to $h$ has Lagrange weight
```math
                        \prod_{i=0,\ldots,m,*}\binom{z_i}{\alpha_i}.
```
These polynomials of degree at most $h$ are one at their node and zero at the others. Their number $`\binom{m+1+h}h`$ is the dimension, proving the interpolation formula. Each numerator is a product of $h$ factors of magnitude at most $2h+4$ for large $m$. Each factor changes by at most $1/(BC)$ between the two evaluations. Telescoping bounds the change per weight by $`h(2h+4)^{h-1}/(BC)`$. Multiplying by the node count and $2D$ in both estimates costs at most $`2^{O(m\log m)}\le 2^{m^2}`$, proving (9). Combining the second estimate with (8) proves (10).

## Scope, controls and evidence

The [canonical squares](../../reports/2027-01-02-canonical.md) at `d0926c5c4ef42eeb1013500c97093287f53984a5` keep distinct arrays even when their selected losses agree. The [quadratic section](../cc-parabola-overlap/section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c` permits identifying equal readings. Here all comparisons occur **inside one injective section of the readings**, with an edge reserved for three adjacent signs. The singletons need not be fixed in (11). The affine-menu test in [profile.md](../cc-reflect/profile.md) at `946636bde32d8fab77cad2df363e5ddb4d253f10` uses duplicate names. Its hypotheses are unnecessary for (8). The [upper comparison](compression.md) can exhaust the budget on a whole prescribed tie family with a short partial list. Equations (8)–(10) say what an exact nonnegative completion of that list must do. The special choice of the affine forbidden polynomials in this construction leaves a cheap escape on the tested columns.

A full signed list restricts to these actual canonical pairs. The [signed redesign](../cc-adversary-sharing/common.md) at `c1afc8ac9f3e5190e7d5e57cfb29adb4f4e9d793` converts a **complete** canonical payment at additive linear cost, preserving the genuine mixtures, zero, cancellations and strict signs with the free gap unchanged as a promise. A condition on the residual after restriction need not survive a redesign. Neither a rank charge on equivalent names nor a claim about all possible shifts of the direct mixture price is made here.

The external input is the established valid-family bound of [Kaibel and Weltge](https://doi.org/10.1007/s00454-014-9655-9), used only as stated for disjoint pairs with all one-hit crosses excluded. I inspected the corrected v6 proof and the kernel argument at the linked revision. I searched the program and cumulative semantic indexes for nested rectangles, triangular support, order, interpolation and disjointness, and checked references and citations in the academic graph at `1307.3543` and the journal identifier, with further leads from `2607.27014` and `10.1007/s00453-016-0132-0`. Some S2AG reference lists were empty. The [snapshot limits](parity.md#provenance-and-checks) apply. Thinning, binning, the common core and the interpolation calculation here are deductions. Priority and independent verification remain open.

[Core.lean](Core.lean) verifies the two hit cases, the trimmed norm estimate given reproducing weights and the sum of separate product bounds. [core.py](core.py) checks 216 physical readings and 16 flips, 168 simplex evaluations, 4,608 sorted prefixes, 5,120 core evaluations and four union budgets. It uses a reduced center for the physical reading checks. I also replayed [matching_slice.py](../../reports/matching_slice.py) and [MatchingSlice.lean](../../reports/MatchingSlice.lean) for the precursor. Use [the pinned commands](parity.md#provenance-and-checks) with `Core.lean` and `core.py`. The kernel and grid construction, rectangle count, interpolation and asymptotic argument remain hand proofs.
