# Which extra prices can the same matching answer?

**BUILD · fixed old price wiring.** Use the [direct graph](direct.md) or the [full cube graph](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/control.md) at `3e493a41da93a353bd049315c7d321267a191113`. In both graphs put all ordinary outlets first in row order, then all shared outlets in bit order. Keep the original linear price map. Allow arbitrary additional real linear readings of **all** matching edges. For the old cube graph even let the subtracted support come from any nonempty compact convex set in the enlarged coordinates. The answer is required only as a scalar for every simultaneous signed price, without a witness promise.

In one block let $s,t$ mean the two special exit flags. Both presentations can add $st$. Only the cube presentation can also add $xst$. Neither can add $x$ times the own exit at a **different third row**, even in a single nontrivial sum of such terms on distinct assigned blocks. These are tests on two fixed implementations. The full characterizations follow below.

## Edge coordinates

Write $Y$ for the choice of actual pairs and labeled exits, $p=p(Y,x)$ for the original displayed vector and $w$ for the independent decoration bits in the cube graph. Use $b_j$ for the outlet-chain links from [the construction](direct.md#assembly-and-ties). Define the real space of row functions

```math
\mathcal R=\mathop{\mathrm{span}}\nolimits
\{1,\ \text{actual pairs},\ \text{exits},\ s_it_i,\ b_j : 1\le i\le m,\ 1\le j\lt K\}.
```

The constant is available from any vertex degree. Here $u_j$ is an ordinary exit sum at a row outlet and $h_i=s_i+t_i-2s_it_i$ at a shared outlet. In either graph the shared outlet use is an edge sum, so $s_it_i$ is available. Every ordinary menu edge is affine in the individual label indicators. Indeed its state is determined by which crossing, if any, was selected. Subdividing any edge gives copies of its indicator or complement. At an outlet triangle the three external uses have odd parity, so each internal edge is affine in those three bits. For external uses $a,b,c$ the edge opposite $c$ has indicator $(1-a-b+c)/2$. Thus these parts give exactly the stated row functions, together with the marked local exits.

**Direct graph.** The entire space of affine edge evaluations is

```math
\mathcal T=\mathcal R+\mathop{\mathrm{span}}\nolimits
\{x_i,x_i s_i,x_i t_i:1\le i\le m\}.
```

Indeed a local triangle edge is affine in the corner bits by the same parity argument (with even internal uses its edge between $a,b$ has indicator $(a+b-c)/2$). The connectors use $x,s,t,x\oplus s,x\oplus t,s\oplus t$ and complements. The original coordinates are actual edges. This proves both inclusions. In particular, changing $x_i$ from zero to one changes **any** edge score by $A_i+B_i s_i+C_i t_i$, independent of the other bits and all other row choices.

**Cube graph.** Over $\mathcal R$ add seven functions per block. With $I_{ab}$ the indicator of $(s,t)=(a,b)$, these are

```math
I_{00}x+I_{01}w,\quad (1-t)w,\quad I_{10}x,\quad I_{01}x,\quad
I_{11}x,\quad I_{11}w,\quad I_{11}xw .
```

They are respectively the selected left and right inactive one-options, the two selected singleton one-options and the three nonconstant functions needed for the four joint choices. A zero-option is recovered from the corresponding menu use. Its use depends only on the flags. This accounts for all paths in the old table, including unselected menus.

## A criterion from scalar equality alone

Let $f(Y,x)$ be a list of extra measurements on original configurations. Put $`P_f=\mathrm{conv}\{(p,f)\}`$. For the direct graph the new numerator must project to $P_f$. Allowing a denominator projecting to zero in the old coordinates changes at most a constant translation on the new coordinates. Indeed every $p$ is an exposed binary point with one preimage matching, so any such denominator is a singleton. Consequently the exact criterion is coordinatewise membership $f\in\mathcal T$.

For the cube graph write $B w$ for insertion at the bit positions only. Write $g(Y,x,w)$ for the added numerator edge readings. The scalar identity in all directions is equivalent, by support uniqueness, to

```math
\mathrm{conv}\{(p+B w,g(Y,x,w))\}=P_f+Q . \qquad (1)
```

Projection to the old coordinates forces the image of $Q$ to be the bit cube by cancellation. There is no assumption about its fibers. Then (1) is possible exactly for

```math
f=R(Y)+\sum_i x_i(\alpha_i+\beta_i s_i+\gamma_i t_i+\delta_i s_it_i),
\qquad R\in\mathcal R . \qquad (2)
```

Coefficients may be vectors. More precisely, for any realization there is a constant $q$ with

```math
Q=\{(B w,q+\textstyle\sum_i\alpha_i w_i):w\in[0,1]^m\},
\qquad
g=f+q+\sum_i\alpha_i w_i. \qquad (3)
```

Hence keeping the denominator at zero on the **added** coordinates requires $\alpha_i=0$ for every $i$. For example an extra independent reading of a copy of $x_i$ requires adjusting the cube price as well. One cannot simply subtract an unrelated tied decoration.

**Necessity.** Fix every row to an exit, with both special flags one in every block, and fix all bits to zero by minimizing the sum of the visible products on this row face. These restrictions are taken in old coordinates untouched by the cube. They impose a single configuration on the right of (1) and leave all of $Q$. On the left the only choices are the joint decorations. Each block has two remaining options and all choices are independent. Any added edge score is affine in $w$ here by the seven functions above. Taking the hull gives exactly the graph in (3) for some coefficients, including all interior fibers.

Next fix any $Y$ by its binary pair and exit vector. In each block with at least one flag active the product fixes $x$ and then $x+w$ fixes the decoration. In a $00$ block choose $x=w$, so $x+w$ is zero or two and again fixes both bits. At all these points every convex representation on either side is forced to use those labels. Equation (1) gives the claimed value of $g$ there. With flags $01$ the change in $w$ is precisely the coefficient of the left inactive function, so that coefficient must be $\alpha$. With flags $10$ the same holds for the right inactive function. With flags $11$ the decoration increment must be $\alpha$ for **both** $x$, eliminating the mixed decoration term. These tests exist independently by using alternative ordinary labels. With flags $00$ the two coefficients just fixed pay $\alpha(x+w)$, even at $x\ne w$. Comparing to the forced equal pairs gives bit increment $\alpha$ in $f$ there. All decoration increments are now fixed, so (3) holds at every decorated matching, including the ambiguous sums. At $x=w=0$ the remainder lies in $\mathcal R$. Each other increment in $x_i$ is a table on its two flags, giving (2).

**Sufficiency.** Pay $\alpha(x+w)$ on the old bit wires, $\beta xs,\gamma xt$ on product wires and $\delta xst$ on the two joint crossings with $x=1$. Use row functions as above. Add the constant to both sides and pay the corresponding affine cube score in (3). Every decorated vector is a sum with its own decoration. Independence gives (1). For any price the tied decorated matchings are exactly the original winners times the winning cube corners. The displayed sums may identify some of them. This construction covers arbitrary lists of extra prices simultaneously.

For a third-row product, changing $x_i$ would now have different increments for the same two flags when that third exit changes. This contradicts both characterizations. For $xst$ the increment $st$ violates the zero mixed difference in $\mathcal T$, and the old joint crossings realize it. It requires **two added input occurrences per block** in this direct modification of the cube graph. Adding the same aggregate to $r$ blocks uses $2r$ connections, or $2r$ binary additions to the existing prices on those crossings. With price copies only, one can lengthen each crossing path by two edges, adding $4r$ edges and vertices in total and paying for that changed call. The cube correction stays unchanged.

## How many independent readings cost extra?

Measure dimension of the configuration hull exposed by **all** edges. Subtracting one from the rank of the function space discards the constant. The following counts refer to full menus and the indicated order. They measure affine degrees of freedom, independently of how many wires an implementation uses.

| Display | Affine dimension |
|---|---|
| Original, or old numerator projected to original axes | $D-N$ |
| All direct graph edges | $D-N+m+K-3$ |
| All old cube graph edges | $D-N+5m+K-3$ |

Use one ordinary reference label in each row. Relative to the all-reference configuration, individual row changes and single actual pairs span all row freedoms modulo the $N$ independent equations. Bit flips with zero, left or right special flags give three independent increments per block. Adding a cube changes no affine dimension here. The $s_it_i$ supply $m$ further independent terms by mixed differences on the no-pair face. For the raw cube table all seven functions per block are independent modulo rows by varying $x,w$ at each flag pattern. At $00$ this isolates both inactive coefficients, at $10,01$ the singleton coefficients and at $11$ all three joint coefficients.

It remains to count the chain. The first and last link are affine in the endpoint uses. For each $2\le j\le N-2$ use no special exits, ordinary reference exits on unpaired rows and vary the two disjoint actual pairs $(1,j+1),(j,N)$ independently, numbering rows from one. A link is a parity of a prefix of uses up to a fixed complement. Each pair toggles exactly those prefixes separating its endpoints. Only prefix $j$ sees both toggles, giving a nonzero mixed difference there and zero for all earlier row functions. Next vary the first special flag and the pair $(2,N)$ with all other rows ordinary when free. Among the remaining links only link $N-1$ has a mixed difference. Finally with no pairs the links $N$ through $K-2$ are, up to complements, the parities of the special flags on successive suffixes of whole blocks, each with at least two blocks. Their multilinear expansions have distinct nested highest monomials of degree at least four. Eliminate longest first. This proves independence of $K-3$ additional links.

All the row-span tests can be implemented using the actual exit, pair and link edges plus a constant number of additions per shared outlet for $st=(s+t-h)/2$. With the other local functions above, pulling back a dense list of $a$ new scores given by coefficients in these bases uses $O(a(D+K))$ scalar operations and that many coefficient entries, with sparse cost proportional to the entries used plus graph wiring. For integer coefficients of magnitude at most $2^C$ and $B_0$-bit prices, doubling clears the halves. The new prices and scores take $B_0+C+O(\log(a+D+K+1))$ bits. Computing such a representation from a succinct arbitrary function is outside the claim.

[Finite checks](prices.py) on two bits and four rows obtain raw affine dimensions 21 and 29. Adding the two local triples raises the direct rank by two and the cube rank by zero. The calculation uses elimination modulo 1009 for lower checks, with upper bounds from the argument. These small tests lie outside the padding convention. The [direct graph](direct.md) and the old cube graph use different projections and have different scalar primitive costs. None of the dimension differences prices the optimal implementation of one support.
