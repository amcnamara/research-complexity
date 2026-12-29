# One fixed slot detects the entire period

For an oriented knot $K$, write $C_k(K)$ for the number of connected degree $k$ cover classes over the base after preferred $1/15$ surgery. The filling relation is $M\lambda^{15}=1$ on the meridian and preferred longitude.

**Theorem.** For each $k\ge5$ we can construct, uniformly in polynomial time, one oriented knot plat $K_0$ and one designated positive half-twist slot of exponent $e$. Write $K_P$ for the result of increasing just that exponent to $e+P$. For every positive even $P$,

```math
C_k(K_P)=C_k(K_0)
\quad\Longleftrightarrow\quad
2\exp(A_k)\mid P.
```

Both the initial diagram and the slot are fixed before $P$. The diagram uses at most $14k^3$ strands and $321000k^6$ initial crossings. Printing the increment adds exactly $P$ crossings. At $k\ge6$ the initial exponent is one and the count strictly **increases** for every failing increment. At $k=5$ the initial exponent is sixty and the count strictly **decreases** for every failing increment.

The [previous uniform witness](../short-witness/uniform.md) chose among a list of slots after seeing $P$. Here all the different moving pairs are realized at the same cut of one braid. Only the proof's choice of a coloring depends on the failed divisor. The result concerns a direct increment from the given initial exponent. It implies neither a classification of equal counts between arbitrary new exponents nor a geometric promise on either manifold.

## The upper period and the small degree

Each filled group has trivial abelianization, so its permutation actions land in $A_k$. When $2\exp(A_k)\mid P$, [framed transport](../framed-period/period.md) preserves all filled actions via the top labels, including transitivity and relabelings. By [cover classification](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=48) this suffices for equality of the counts. This is the [earlier upper bound](../connected-period/proof.md#upper-bound-and-small-degrees).

At five sheets use [the capped six-plat](five.md) with twelve strands and $128$ initial crossings. Its count is

```math
37+44[3\mid P]+88[5\mid P]-21[4\nmid P].
```

This reaches its initial value of $169$ exactly for $60\mid P$, as required. The decrease for $P\equiv30\bmod60$ comes entirely from the preferred longitude.

Two [commuting separators](five.md#starting-the-distinguished-exponent-at-one) allow $e=1$ also at five sheets, within the same overall bounds.

## Fixing the braid for larger degrees

Let $k\ge6$. Take the highest power $r$ of each odd prime at most $k$ that fits in $k$, and the highest power of two that fits in $k-2$. Their least common multiple is $\exp(A_k)$ since every even cycle in an even permutation requires another even cycle and a disjoint swap suffices. Take one row for every such $r$ and every $1\le j\lt r$, giving $m=\sum_r(r-1)\le k^2$ rows.

Use exactly the [moved pairs](../short-witness/proof.md#choosing-a-moved-pair) of order $r$ from the earlier construction. In brief, for odd $r$ take alternate matchings along the path from $1$ to $r$, appending a common swap on $4,5$ for $r=3$. For $r\equiv3\bmod4$ with $r\ge7$, multiply the first matching on the right by $`(1\,3)`$ and the second by $`(2\,4)`$. For the power of two use alternate matchings around the cycle on $1,\ldots,r+2$, starting with $`(1\,2)`$ in the first matching. Multiply them on the right by $`(1\,5)`$ and $`(3\,6)`$ respectively. Extend by fixed letters. The cited calculation gives $x,z$ of the same allowed type and $h=xz$ of order $r$. For odd $r$, $h$ cycles the path and $x$ fixes just its last point there. For even $r$, $h^{r/2}$ fixes just $2,4$ on the displayed support and $x$ sends $2$ to $1$. Since $h^{r/2}$ belongs to every nontrivial subgroup of this cyclic two-group, in both cases $x^{h^j}\ne x$ in every listed row.

Construct $W$ and $\beta$ by [the common braid lemma](braid.md) for this **entire** list. Use adjacent caps above and below the following word, oriented down at the first port.

```math
L_t=\mathrm{plat}\left(
W^{-1}\,\sigma_2^{-1}\sigma_4\,
\sigma_2^{1+t}\,
\sigma_4^{-1}W\beta\right).
```

The commuting separators keep the marked power maximal. The middle word reduces to $\sigma_2^t$. The plat is a knot for even $t$, with $L_0$ an unknot since the first strand of $\beta$ passes underneath the remaining crossing-free arc. This uses the same [plat closure](../short-witness/proof.md#a-one-slot-change-from-the-unknot) as before.

If $P=2N$ fails the divisibility test, choose $r\nmid N$ and $j=N\bmod r$. The row's tuple $u=v\cdot W$ supplies a coloring on $L_P$. The upper pairing holds by construction, and after $W^{-1}$ the slot sees $v$. Its new colors are exactly those for $2j$, so the lower pairing holds too. All top labels generate $A_k$, since they did so before applying the invertible Hurwitz moves. Therefore this exterior action is onto $A_k$. Its meridian is $M=x^{-1}$, and [the path comparison](paths.md) gives preferred longitude one, even when $N$ exceeds the listed residue.

## One cap for all rows

Take $J$ to be a connected sum of $k$ copies of $T(3,5)$. Set

```math
K_0=J\mathbin{\#} L_0,\qquad K_P=J\mathbin{\#} L_P .
```

For every possible meridian $M$ above, [the earlier cap lemma](../connected-period/proof.md#supplying-the-longitude-and-keeping-one-slot) gives an action on the very same $J$ with meridian and preferred longitude both $M$. Recall that a double swap on five active letters, or a four-cycle with a swap on six, factors as $uv$ with $u^3=v^5=1$. The torus generators $u^{-1},v^3$ have meridian $uv$ and preferred longitude $(uv)^{-15}=uv$. On complementary letters take the cyclic action with the remaining meridian and longitude one. For involutions use one active pair of swaps at a time with a fixed spare point. For a four-cycle use that cycle together with each swap in turn, repeating the first copy twice more if needed to make the number of occurrences one modulo four. This uses at most $k$ copies and cyclic actions pad the rest. The meridians agree and the preferred longitudes multiply to $M$.

Here the [torus peripheral formula](https://arxiv.org/pdf/1810.07853v1#page=4) writes the two factors of the meridian in the opposite order. Conjugating by the first of those factors interchanges their order and leaves the central power unchanged. At the join, match basings and meridians. Preferred longitudes concatenate by the [connected sum formula](https://arxiv.org/pdf/0707.3895v1#page=6), so the exhibited action satisfies $M M^{15}=1$ since the order of $M$ divides four. It is transitive already on $L_P$. No mirror summands are needed.

## Why all old classes survive

Collapse the $L_P$ exterior to its meridional abelianization, killing its longitude. Together with the identity on the $J$ part this induces a surjection from the filled group for $K_P$ onto that for $J$, which is the filled group for $K_0$. Pullback preserves transitivity and reflects every intertwiner because the homomorphism is onto. Thus all old classes inject with their own relabeling stabilizers. Their restrictions on $L_P$ are cyclic even after conjugation. The extra action restricts there onto $A_k$ and is outside this injection. Finiteness gives the strict increase. This is the comparison formalized in [Connected.lean](../connected-period/Connected.lean).

## Literal cost

Use the [six-strand torus plats and two-crossing top joins](../short-witness/proof.md#literal-accounting). Each outside pair used in a join is disjoint from that used for the other join on a factor. The orientations are those of the connected sum. All joins stay fixed. With $n=8+8m(k-2)\le8km$ and $w=\lvert W\rvert\le160000 k^2m^2$, the bounds are

```math
\begin{aligned}
6k+n &\le 14k^3,\\[0pt]
22k+2k+2w+n+3 &\le 321000 k^6 .
\end{aligned}
```

The second line charges $k$ torus plats, $k$ joins, both copies of the common word, the four middle crossings and the $n-1$ crossings of $\beta$. The initial construction uses trial division through $k$, explicit small permutations and lists of signed crossings independent of $P$. With generator indices included, the literal output uses $O((k^6+P)\log k)$ bits. No diameter bound for arbitrary braid orbits is assumed.

All cited sibling ticket files are used as of [the assigned earlier revision](https://github.com/amcnamara/research-complexity/tree/4ae31a05ef45223dfc63b176b84db26407ce3095/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets).
