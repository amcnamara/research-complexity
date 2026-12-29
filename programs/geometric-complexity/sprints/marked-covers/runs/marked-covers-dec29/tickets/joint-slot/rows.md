# Simultaneous rows with freely chosen top colors

This extends [the common braid](../one-slot/braid.md) in two ways. The rows may use different alternating groups. Also each row will now give $2^b$ different tables for the **same** braid, where $b$ is fixed before the braid is built. The extra choices protect a class count even if another part of the construction loses some of its old tables.

## Rows and alphabets

Fix $K\ge6$. Take all odd prime powers $r\le K$ and all powers of two $4\le r\le K-2$. For each one include every row $(r,j)$ with $1\le j\lt r$. The group in that row is $A_d$ for

```math
d=d(r)=
\begin{cases}
\max(5,r)&r\ \text{odd},\\[0pt]
r+2&r\ \text{even}.
\end{cases}
```

Let $m$ be the number of rows and $\ell=\sum_{(r,j)}(d(r)-2)$. Then $m\le K^2$ and $\ell\le Km$. Choose $x,z$ in the row by [the earlier moved pair formulas](../short-witness/proof.md#choosing-a-moved-pair) on $d$ letters. Their product $h=xz$ has order $r$, and $x'=x^{h^j}\ne x$. Put $z'=z^{h^j}$ with $a^p=p^{-1}ap$. They have a common cycle type. Relabel the letters so that $x$ has one of the following forms, and define a second label $y$ of that type. Here $E$ is the product of the remaining disjoint transpositions on letters beyond those displayed, or the identity.

| Type | $x$ | $y$ |
|---|---|---|
| Even involution fixing letter five | $(12)(34)E$ | $(15)(34)E$ |
| One four-cycle and an odd number of swaps | $(1234)(56)E$ | $(1432)(56)E$ |

This is possible for order three as well, using the extra swap in the five-letter construction. Each of $y,z,x^{-1}$ is conjugate to $x$ by an even permutation since the cycle type contains a swap that can correct parity.

## Word and initial tuples

Work coordinatewise in the direct product over rows of $A_d\times A_d$. A diagonal entry agrees in the two projections of each row. A pair starting with $a$ consists of $a,a^{-1}$. Fix an integer $b\ge0$ and a string of $b$ bits. We give one word **independent** of those bits. In each row the initial first tuple is $v$ and the initial second tuple is $v\cdot\sigma_2^{2j}$. Use the [parent tuple](../one-slot/braid.md#separating-the-rows) with this layout.

1. In the first projection start with $x^{-1},x,z,z^{-1},x^{-1},x$. The second starts the same except for $x',z'$ on ports two and three.
2. Give each row its own two diagonal pairs per star $`g_\nu=(1\,2\,\nu)`$, $3\le\nu\le d$. Their starts in that row have quotient $g_\nu$ by the [short permutation expressions](../short-witness/routing.md#short-permutation-expressions). In each other row both starts equal that other row's $x$.
3. Add $b$ diagonal pairs starting with $x$ or $y$ according as the bit is zero or one. This ends the prefix.
4. The suffix begins with a diagonal pair starting with $x^{-1}$ at port $s=7+4\ell+2b$. Add two fresh pairs per row and star, then two common pairs and $b$ receiving pairs. All these starts are initially $x^{-1}$ in both projections.

Thus $n=12+8\ell+4b$. The star quotients in the first projection generate $A_d$. When evaluating such a row in $A_k$ for $k\ge d$, let every label fix the remaining letters.

## The shared correction

Apply the [parent preparation and correction](../one-slot/braid.md#correcting-one-row-at-a-time) with each list of stars running only up to its own $d$. We spell out why the operations survive the different alphabets.

* The product of the first two ports is supported in the second projections, where it is $x^{-1}x'\ne1$. A diagonal star read from two starts in step 2 is supported only on its own row. Their commutator is supported on just the chosen second projection. The parent construction of any triple there costs at most $184$ accesses. It uses only five letters for the initial nontrivial commutator and the short star expressions on the row's own alphabet. The bound holds for $d=5$ too. The only needed small-group facts are two spare letters outside a triple and the presence of a fixed letter for a double swap.
* Consequently the fresh pairs of each row can be prepared with starts of quotient $g_\nu$ only in the chosen second projection. Elsewhere both starts remain $x^{-1}$. A signed read of the two starts gives just this isolated star. An access acts on a pair of product one by the conjugating word, giving both strands that word as raw path. It restores every other path. On nesting the two pairs we may instead read their quotient as a block of length two, using a lifted commutator to restore all auxiliary paths when the target product commutes with the block products. Each access costs at most $4n$ crossings by [the block calculation](../one-slot/braid.md#available-operations).
* Insert the pair at five and six between ports two and three to get $B,D,D^{-1},C$. Put $D=B^{-1}$ everywhere using the isolated stars. For one row at a time change $D$ to $C$ in its second projection. Apply $\sigma_2^{-2j}$ on the left two strands and the commutator correction with value $h^{-j}$ on the right two in that projection. The left product is one on every other projection. The right product is one on this one, so the commuting-products hypothesis holds everywhere. Restore $D=B^{-1}$ and proceed. As in [the four-strand identities](../one-slot/Paths.lean), this sends $B,C$ from $x',z'$ to $x,z$ there and does nothing to the other rows. Put the inserted pair back. The first six letters now agree in the two projections.
* No control word in this part uses the extra pairs of steps 3 and 4. Routes over them and back contribute trivial paths. Conversely all words below use inverse-pair accesses whose controls are restored with trivial paths. These facts hold even for rows with smaller support than the row currently being corrected.

## Two commutators per bit

Use each row's isolated stars to prepare the two common pairs of step 4. Change just the two second-projection starts to the short conjugates of $x^{-1}$ of quotient $`g=(1\,2\,3)`$ in that row. The first starts stay equal. The resulting word $S$ reading the first start and the inverse of the second has value one in **all first projections** and $g$ in **all second projections**. This costs at most $2\cdot12\cdot8$ accesses per row once.

Take one prefix bit pair with start $A$ and its receiving pair with start $F$. Initially $A=x$ or $y$, and $F=x^{-1}$. Ports one and two still read $x^{-1},x$. With $[a,b]=aba^{-1}b^{-1}$ apply these two words, conjugating a whole pair in each case.

```math
f=[x^{-1}A,S],\qquad F\gets F^f,
\qquad
p=[xF,S],\qquad A\gets A^p .
```

Each commutator costs eight accesses. The word reads the **updated** $F$ in the second operation. Both are trivial in every first projection. For a zero bit they are also trivial in every second projection. For a one bit in the second projection, direct multiplication gives the following table.

| Type | $f$ | Updated $F$ | $p$ | Updated $A$ |
|---|---|---|---|---|
| Involution | $(15)(23)$ | $(24)(35)E$ | $(152)$ | $x$ |
| Four-cycle | $(14)(23)$ | $(1234)(56)E$ | $(14)(23)$ | $x$ |

The tail $E$ cancels in the two commutators. Now each first prefix retains its chosen bits while the second prefixes have every such start equal to $x$. A pair in the suffix carries the change. Different bits act on disjoint pairs and read the same restored controls.

## Closing and counting paths

Reset the rest of the prefix in the second projections as in [the two cap pairings](../one-slot/braid.md#two-cap-pairings). Write $W_0$ for the pure word so far. Rotate the entire suffix left once by $\rho=\sigma_s\cdots\sigma_{n-1}$ and take $W=W_0\rho$, $\beta=\sigma_1\cdots\sigma_{n-1}$. In each first projection the prefix stays paired and the rotated suffix repeats $x,x^{-1}$. In each second projection the prefix repeats $x,x^{-1}$, while the rotated suffix starts with $x$, continues in pairs and ends with $x^{-1}$. Thus

```math
u=v\cdot W\ \text{is paired},\qquad
v\cdot\sigma_2^{2N} W\beta\ \text{is paired whenever } N\equiv j\bmod r .
```

The $2^b$ top tuples $u$ of a given row are different already at the prefix bit pairs. Each generates $A_d$ on its support since Hurwitz moves preserve the generated subgroup. They give exterior actions on the moving plat with braid $W^{-1}\sigma_2^{2N}W\beta$.

The preferred longitude in all these actions is one. Here we check the full hypotheses of [the paired path calculation](../one-slot/paths.md). Normalize the middle power and the explicit row powers and their inverses by using the common product power as the path of each strand. In the moving row the two contributions $h^{-j}$ cancel $h^N$ separately on the original ports two and three. The split pair receives $h^{-j}$ on both strands. Every other row gives identity on those normalized paths. The remaining operations, including both new commutators per bit, act on whole inverse pairs with equal paths on their two strands. Controls always have trivial net path. Thus in $W_0^{-1}\sigma_2^{2N}W_0$ every original pair has equal comparison paths. The initial suffix pair has paths one. Its rotation contributes canceling paths, and every other pair except the first cancels in opposite travel directions. At the first pair the path conjugates $M=x^{-1}$ to $x$, so the normalized tour is $M^{-1}$. Restoring the discarded factors contributes $M^{-2N}$ and the writhe is $-2N-1$. The preferred correction gives one. In particular changing a bit does not require an additional framing term.

## Size

The [parent cost](../one-slot/braid.md#cost-of-the-common-word) per row bounds preparation, row correction and reset by $(4416+24+16+216)d=4672d$ accesses. Add $192m$ for the common starts and $16b$ for the extra pairs. The local crossings outside the accesses pay for nesting and undoing, explicit powers, moving the split pair twice and rotating the suffix. For $b\le3K^3$,

```math
\begin{aligned}
n&=12+8\ell+4b\le21K^3,\\[0pt]
\lvert W\rvert
&\le 4n(4672Km+192m+16b)+6\ell+2Km+8+n\\[0pt]
&\le410000K^6 .
\end{aligned}
```

The fixed word in [common.py](common.py) uses the row order and all the listed operations. The choice of a bit string occurs only in the labels, after the word is built.
