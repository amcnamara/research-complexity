# One twist site for an interval of cover degrees

For a based oriented knot plat $D$ write $C_k(D)$ for the number of connected degree $k$ cover classes up to isomorphism over the base after preferred $1/15$ surgery. In group notation the filling relation is $M\lambda^{15}=1$.

**Theorem.** Given $K\ge6$ we can construct one such plat $D_0$ with a single designated positive crossing. Write $D_P$ for the plat obtained by replacing that crossing with $1+P$ positive crossings. For every $5\le k\le K$ and every positive even $P$,

```math
\begin{aligned}
2\exp(A_k)\mid P &\quad\Longrightarrow\quad C_k(D_P)=C_k(D_0),\\[0pt]
2\exp(A_k)\nmid P &\quad\Longrightarrow\quad C_k(D_P)\gt C_k(D_0).
\end{aligned}
```

The same **source, basing, slot and direction of strict change** work throughout the interval. The construction is uniform in $K$, with at most $23K^3$ strands and $830000K^6$ initial signed half-twists. Exactly $P$ further half-twists are printed. No geometric promise on the knots or their fillings is required.

The [previous one-slot theorem](../one-slot/proof.md) fixes the degree first and uses a different source with a decrease at degree five. We reuse its pair and path arguments at [the assigned revision](https://github.com/amcnamara/research-complexity/tree/dfabdeb70335d2ee19ddb76a19cef9f388fc77f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets). A slot isolated in its unknot summand must miss a five-sheet change by thirty. We couple a torus summand to the same crossing, and pay for enough independently variable color pairs to handle the possible loss of old actions.

## Fix the diagram

Let $q$ be the least odd integer at least $K$ and $c=q+1$. Set $b$ to the binary length of $(K!)^{2c+1}$. Thus

```math
2^b\gt (K!)^{2c+1},
\qquad b\le (2K+5)K^2+1\le 3K^3.
```

Take the [single word](rows.md) $W$ with that many bit pairs and all its prescribed rows. On $n$ moving ports put $\beta=\sigma_1\cdots\sigma_{n-1}$. Start with $q$ ordinary torus copies $`J=T(3,5)^{\# q}`$, one distinguished torus copy $A$ and the moving plat. Make the [upper joins and interaction](torus.md#coupling-one-torus-copy-to-the-slot) exactly as there. In order, after the joins, use the $q$ ordinary torus words, then $W^{-1}$ on the moving ports, then

```math
V\,\sigma_8^{-1}\sigma_{10}\,
\sigma_8^{1+P}\,
\sigma_{10}^{-1}V^{-1}
```

in local numbering starting with $A$, then $W\beta$ on the moving ports and the word of $A$ on its six ports. Base the diagram at the first upper port of the first ordinary copy, oriented down, with the basing on the viewing side. The designated maximal slot has global index $6q+8$. All this is fixed at $P=0$.

At zero the interaction cancels, the moving word reduces to $\beta$ and the moving summand is an unknot. Indeed one strand passes under the entire remaining embedded arc. Thus $D_0$ is a sum of $c$ torus knots. Every even increment preserves its single-component wiring and directions.

## Separate the periods

If $2\exp(A_k)\mid P$, use [framed transport](../framed-period/period.md). The filled group has zero abelianization, hence sign is trivial in every permutation action. The common top labels give an equivariant bijection on filled actions into $A_k$, preserving transitivity and stabilizers in $S_k$. By [cover classification](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=48), the transitive actions modulo simultaneous relabeling count precisely the requested classes.

Suppose $P=2N$ fails this condition. The exponent of $A_k$ is the least common multiple of the odd prime powers at most $k$ and the powers of two at most $k-2$. An even cycle requires another even cycle, and an extra disjoint swap suffices to attain each such power of two.

* If $k=5$ and $15\mid N$, then $N$ is odd and $P\equiv30\bmod60$. The [exact framing calculation](torus.md#exact-difference) gives a gain of $-(-7)^q=7^q$ classes.
* Otherwise there is an odd prime power $r\le k$ or a power of two $4\le r\le k-2$ with $r\nmid N$. For $k\ge6$ the power two itself need never be selected, since four is available. Choose the row $(r,N\bmod r)$, already present in $W$.

Only the argument selecting a coloring uses $k$ and $P$. In the second case the row gives $2^b$ different top tuples on the moving summand. They act on $d=d(r)\le k$ letters, generate $A_d$ there and fix the other $k-d$ letters. They have the same first positive meridian $M=x^{-1}$ of order dividing four and preferred longitude one on the moving plat without the interaction. It remains to connect the extra sheets, keep that longitude contribution and compare class counts.

## Connect the extra letters

For this row color $J$ with meridian and preferred longitude both $M$. We need its image together with $A_d$ to be transitive on $k$ letters. Here is a construction using at most $k$ active copies, with unused copies cyclic. Throughout use the common-meridian presentation of the connected sum. Its preferred longitudes concatenate by [Eisermann, Corollary 2.6 and the preceding formula](https://arxiv.org/pdf/0707.3895v1#page=6).

An active factorization $m=uv$ on a subset of letters with $u^3=v^5=1$ gives a torus representation there with meridian $m$ and longitude $m^{-15}=m$ in our types. Indeed in the [torus presentation](https://arxiv.org/pdf/1810.07853v1#page=4) take the two generators to be $u^{-1},v^3$. Use the conjugate basing with meridian the inverse of the first generator times the square of the second. On the complement take the meridional cyclic representation with longitude one, so that the total meridian is $M$. In particular the image preserves the active subset and restricts there to the group generated by $u,v$.

First supply longitude $M$ on the original support as in [the earlier cap lemma](../connected-period/proof.md#supplying-the-longitude-and-keeping-one-slot). The two factorizations are

```math
\begin{aligned}
(12)(34)&=(135)(12534),\\[0pt]
(1234)(56)&=(125)(23456).
\end{aligned}
```

For an involution group the swaps in pairs, using the same fixed fifth letter. For a four-cycle, use it together with each swap in turn, repeating the first such copy twice more if the swap count is three modulo four. Relabel to the actual cycles of $M$. This uses at most $d/2$ copies and gives each swap odd multiplicity and any four-cycle multiplicity one modulo four.

Now attach a copy for every new letter $w$ outside the original support.

* For an involution use the first factorization with the fixed letter five replaced by $w$. The five-cycle links $w$ to the original support.
* For a four-cycle and a swap use the following factorization, with the letters relabeled to those cycles of $M$ and seven relabeled to $w$.

```math
(1234)(56)=(237)(456)\cdot(17364).
```

The right factor fixes two and five. It links seven to the original support although the meridian fixes seven. All these extra copies have **the same** longitude, the chosen two cycles of $M$ acting trivially elsewhere. If any extra copies were used, repeat the first until their total number is divisible by two for an involution, or four for a four-cycle. Their longitude contribution is now one. There are at most $k-d+1$ such copies for involutions and $k-d+3$ for four-cycles. In the latter case $d\ge6$, so the total in either case is at most $k$. Pad to $q$ with cyclic actions. The union of the orbits connecting each new letter to the transitive original support gives transitivity on all $k$ letters.

Give $A$ the cyclic action. The [interaction identity](torus.md#coupling-one-torus-copy-to-the-slot) applies before and after the twist, regardless of the two moving labels. Each of $V,V^{-1}$ restores all labels with trivial paths in this case. Their writhe corrections cancel. Therefore the combined tuples still close, generate a transitive group and have preferred longitude $M$ at the common meridian. The relation $M M^{15}=1$ holds. Changing the basing to the fixed first port simultaneously conjugates the peripheral pair and leaves the test unchanged. The upper joins are invertible braid moves on the chosen colors and preserve the distinct bit pairs.

## An orbit estimate allowing losses

The $2^b$ resulting labeled transitive actions need not be pairwise inequivalent. Each orbit contains at most $k!$ actions, smaller if its relabeling stabilizer is nontrivial. On the other hand $D_0$ has an exterior group generated by at most $2c$ elements from the torus presentations. The same holds for its filling. Thus, even allowing the loss of every old class,

```math
k!\,C_k(D_P)\ \ge\ 2^b\ \gt\ (K!)^{2c+1}
\ \ge\ k!\,(k!)^{2c}\ \ge\ k!\,C_k(D_0).
```

This proves the asserted strict growth in the second case. The separate calculation at five sheets handles the first case with the exact stabilizer factor. The proof does not assert that a particular old table survives a failing edit.

For the interval starting at six only, one can omit $A$, the interaction and the bit pairs. The same rows and connected caps then supply one noncyclic action. Collapsing the edited summand to its meridian preserves every old class with its stabilizer and excludes the new action as in [the previous injection](../one-slot/proof.md#why-all-old-classes-survive). The extra construction above permits five sheets on the very same diagram.

## Cost

With $w=\lvert W\rvert$ the counts are

```math
\begin{aligned}
\text{strands}&=6c+n\le23K^3,\\[0pt]
\text{initial crossings}&=22c+2c+2w+2\cdot126+4+(n-1)
\le830000K^6 .
\end{aligned}
```

There are $c$ joins. The [word estimate](rows.md#size) is before reducing any adjacent inverse letters. All choices use trial division up to $K$, integer products of polynomial bit length, explicit permutations and lists of generators. The diagram construction does not enumerate the bit strings. The literal encoding with generator names costs $O((K^6+P)\log K)$ bits, and the printed increment adds exactly $P$ letters. These are polynomial bounds in the degree limit, with the change charged separately.
