# A profitable split for every law retaining enough patterns

**BALANCE · Structural lower bound on the number of row orders.** [Sprint](../../../../SPRINT.md) · [Cover obligation](../../../../../../OBLIGATIONS.md) · [Formal checks](Balance.lean)

Choosing the law after seeing the two lifts cannot by itself exclude profitable splits. This holds even if one requires the **same** split to pass every threshold of every factor in a list of replacements. Almost all of its signed mass can be specified from the law alone. The obstruction uses only disjoint pairs, single hits and the origin. Its scope is wider than the slack matrices of polytopes, which is also its limit. The unrestricted cubic decision stays open.

## 1. Quantifiers and cost

Write $D=n(n+1)/2$, $`k=\lceil24\log_2 D\rceil`$, $m=4k$. Choose any panel of $m$ labels and a separate bit $z$. For each nonempty $A$ in the panel the price $`w_A`$ has score $`-(z-\sum_{i\in A}x_i)^2`$ on binary words. At selector one and data support $B$ of size at most $k$ the slack is $`H_B(A)=(1-|A\cap B|)^2`$. All other bits are zero on this column. Include the origin $`\star`$ separately with $`H_\star=0`$.

Give the rows any $r$ total orders. Write $L$ for an arbitrary initial segment in any one of them. For a row law $\pi$, put

```math
\beta=\max\{\pi(F):F\text{ shatters no set of }k\text{ labels}\}.
```

Shattering means that the intersections with that set realize every subset. We use $\beta\lt1$. The sprint test permits $\beta\le 1/D$ since a putative nonnegative offset with mean at most $1-1/D$ is at most one on mass strictly exceeding $\beta$ if $\beta\lt1/D$. At equality, if the mass were at most $1/D$, the complement would contribute strictly more than $1-1/D$. Under the uniform law the [shattering count](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md) gives $\beta\lt1/D$ eventually.

**Claim.** For all sufficiently large $D$, for every $`r\le D^{7/4}`$, any orders and any such law, there are signed vectors $`f_B`$ supported on the law, with

```math
\sum_B f_B=\pi,\qquad f_B(L)\ge0\quad\text{for all }B,L,\qquad -\sum_B f_B^\top H_B\ge \left(\frac65-o(1)\right)(1-\beta)\gt1-\beta.                 \qquad (1)
```

The error is uniform, including when $\beta$ tends to one. The origin receives nonnegative unused mass. All other positive entries occur at single hits and all negative entries at disjointness. The sum of absolute entries in row $A$ is at most $`(17/5)\pi(A)`$. There is a reference allocation determined **before** the orders from which the sum of absolute changes is $o(1)$. We specify it in Section 4.

For each nonnegative column of the left factor $U$ in the [joint test, Sections 3–4](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md), sort its panel values decreasingly, breaking ties arbitrarily. Each column is a nonnegative combination of prefix indicators. Thus $`U^\top f_B\ge0`$ even after **any** nonnegative nondecreasing recalibration of each column. Extend by zero to arbitrary additional price rows. The original unmodified factors give the full dual and both support inequalities with the actual objective of this feasible split. No recalibration is asserted to keep a factorization valid.

In particular an argument that blocks all these splits through a list of orders must use more than $`D^{7/4}`$ of them. To apply this to $Q$ and $`R=C_n+Q`$ of costs $a,b$, put the two lifts' support multipliers in entirely separate blocks. They give at most $a+b$ orders, with arbitrary free equations, affine outputs, real coefficients and unbounded fibers. Affine-hull restrictions and extra prices do not change that count. On a putative sequence of cost $`o(D^{3/2})`$, even $`\lfloor D^{1/4}\rfloor`$ different presentations of cost at most $2(a+b)+O(D)$ each fit at once, with a uniform constant. This includes coupled padding to $Q+R,2R$ at cost at most $a+2b$. The same split passes the concatenated list. Each further redesign is also covered in its own right. We do not sum the widths of hypothetical replacements as a lower bound on the original cost.

## 2. An estimate for one order

Use $s=4l$ labels. Let $`P_j`$ be uniform on ordered pairs of $l$-sets $(A,B)$ with intersection size $j$, for $j=0,1$. Both marginal laws are uniform. Write $c=7/4$ and

```math
\delta_s=2(s+1)^4(2l+1)\exp(-3s/56).
```

Given an order of the row sets and **arbitrary** prefix lengths depending on $B$, let $G$ mean that $A$ is in the corresponding prefix. For any row weight $0\le w\le1$,

```math
\mathbb E_0 w(A)1_G-c\,\mathbb E_1 w(A)1_G\le\delta_s.            \qquad (2)
```

This is a specialization of the earlier [capped comparison proof, (10)–(11)](https://github.com/amcnamara/research-complexity/blob/3e28deb14438430c7361ed2b2c5d4d914af62aa8/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md). We give details since the lengths will be chosen using the weights and the order.

It suffices to prove the unweighted assertion. Intersect the rows with each superlevel set of $w$ and integrate from zero to one. Within each restriction put the retained rows first in their original order. Each restricted set is again a prefix. Write $`p=P_0(G)`$ and $`q=P_1(G)`$ and suppose $p\gt c q$. Extend $G$ by zero off the two prescribed sizes.

Take $s$ independent fair choices of row or column side $W$ and independent fair bits $X$ placed on the chosen sides, with zero opposite each bit. The event $G$ then has probability $`p_*=p\Pr(|A|=|B|=l)`$. The union has size $2l$ with probability at least $1/(s+1)$, then splits evenly with probability at least $1/(2l+1)$ by the central binomial modes.

Use natural logarithms in the following entropy argument. Compare the row and column ranks that define the prefix, breaking cross ties in the accepting direction. Distinct ranks need at most $s+1$ bits. Each accepted pair belongs to a unique rectangle indexed by the first differing position $J$ and the preceding common bits $V$. Both sides have fixed requirements on those bits and at $J$. Include the size requirements on each side. Write $K=(J,V)$.

Given $W$ and acceptance, the two sets are uniform on allowed pairs with nested column neighborhoods. Bin the rows by the integer part of the base-two logarithm of their positive neighborhood sizes. In any bin the union of neighborhoods has size less than twice the smallest. The column entropy in that bin therefore exceeds the mean conditional column entropy given the row by at most $\ln 2$. Revealing the bin adds at most $\ln(s+1)$. At these fixed conditions $V$ is recoverable from either side given $J$, so

```math
H(K)\le H(J)+I(A;B\mid J)\le 2H(J)+I(A;B) \le\ln\big(2(s+1)^3\big).
```

The probability of acceptance costs at most $`\ln(1/p_*)`$ in conditional entropy of $X$ given $W$, by the chain rule for relative entropy to the original uniform experiment. Consequently

```math
s\ln2-H(X\mid W,K,G)\le\ln(2(s+1)^3/p_*).                       \qquad (3)
```

Here and below conditioning on $G$ means acceptance. To bound the left side below use conditional subadditivity one coordinate at a time. Fix the other choices of sides. For each rectangle let $a,b,e,d$ be its probabilities over the other fair bits with this coordinate forced to $00,10,01,11$ respectively. Row and column bits are independent with those sides fixed, giving $ad=be$. With $`J_0(x,y)=x\ln(2x/(x+y))+y\ln(2y/(x+y))`$ by continuous extension, use the [four-entry inequality (4)](https://github.com/amcnamara/research-complexity/blob/3e28deb14438430c7361ed2b2c5d4d914af62aa8/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md),

```math
J_0(a,b)+J_0(a,e)\ge (b+e-a-d)/2 .
```

The contribution to the bit's conditional deficit is the left side divided by $`4p_*`$, averaged over the other sides and summed over rectangles. The four comes from the two choices of side and two bit values. Sum now over coordinates. Relative to the base mass $`2^{-s-2l}`$ of a disjoint pair at these sizes, forcing a specified one-sided one multiplies by four, forcing a double zero by two, and forcing the sole double one on a single-hit pair by eight. The ratio of counts of single-hit to disjoint pairs is $`l^2/(2l+1)`$. Thus (3) gives

```math
\ln(2(s+1)^3/p_*)\ge \frac{4(2l)-2(s-2l)}{8}-\frac{l^2}{2l+1}\frac qp \ge \frac{s}{8}(1-q/p)\gt 3s/56.
```

This gives $`p\le\delta_s`$ in the only case needing a bound, proving (2).

## 3. Balancing all the orders at once

Still on the equal sizes let $\sigma$ be the common uniform row and column marginal. Fix $t=6/5$. Choose provisional weights $`1/(1+t)\le w_A'\le1`$ on the rows, writing the prime to distinguish them from prices. For an order $i$ and column $B$ set

```math
e_{iB}=\max_{L}\left( \mathbb E_0[w_A'1_L(A)\mid B]-c\,\mathbb E_1[w_A'1_L(A)\mid B]\right)
```

over all its prefixes, including the empty set. Choosing a maximizing prefix separately in each column gives exactly the event allowed by (2), so $`\mathbb E_{B\sim\sigma}e_{iB}\le\delta_s`$. No independence of the prefix lengths and weights is required.

From the disjoint measure $`w_A'P_0(A\mid B)`$ delete the first $`e_{iB}`$ units in this order, splitting the last atom as needed. This is possible since the maximum is at most the total disjoint mass. In any prefix of disjoint mass $p$ the amount retained is $`\max(0,p-e_{iB})`$, at most $c$ times the corresponding weighted single-hit mass. At every disjoint cell let $`d_{AB}`$ be the **largest** fraction deleted by any order, or zero for an empty list. Extend by zero to other cells. This one deletion preserves all prefix bounds and has cost

```math
L_*=\mathbb E_0[w_A'd_{AB}]\le\sum_i\mathbb E_{B\sim\sigma}e_{iB} \le r\delta_s.                                                      \qquad (4)
```

At a disjoint cell the deletion for one order is the difference between the two neighboring cumulative masses capped at $`e_{iB}`$, divided by its positive mass. Each fraction is continuous in the provisional weights, including at ties between maximizing prefixes. So is their maximum. Put $`a_A=\mathbb E_0[d_{AB}\mid A]`$. By the finite-dimensional Brouwer fixed point theorem the continuous self-map of the row box
$`w'\mapsto(1/(1+t a_A))_A`$ has a fixed point. Use it in

```math
g_B(A)=(1+t)w_A'P_1(A,B)-t w_A'(1-d_{AB})P_0(A,B).                \qquad (5)
```

The two joint laws have the same column marginal. Thus on each prefix the negative measure, before the multiplier $t$, is at most $c$ times the positive measure before $1+t$. Since $tc/(1+t)=21/22$, every prefix sum is nonnegative. In each row the signed sum is exactly $`\sigma(A)w_A'(1+t a_A)=\sigma(A)`$. Its absolute sum is at most $(1+2t)\sigma(A)$. The objective is the entire negative mass, hence equals

```math
t\mathbb E_0[w_A'(1-d_{AB})]=t(1-(1+t)L_*).
```

Indeed $`\mathbb E_\sigma(1-w_A')=tL_*`$. Relative to the fixed signed array $`(1+t)P_1-tP_0`$ the sum of absolute changes is exactly $`2t(1+t)L_*`$. The fixed array on its own need not pass even a single order. For example choose a column and put the rows disjoint from it first.

## 4. Transfer to an arbitrary law

Set $s=4\lfloor k/4\rfloor$ and $l=s/4$. While the support of the remaining measure shatters a $k$-set, take $s$ labels in that set. For each $l$-subset choose a representative row inducing that trace on the $s$ labels. Subtract a multiple of the uniform law on these representatives until one disappears. Use fixed tie rules throughout, independent of the orders. This stops in finitely many steps. The leftover mass is at most $\beta$ since the leftover measure is dominated by $\pi$. This uses only shattering of the current support, with no lower bound on the smallest atom.

For each block use (5) on the induced orders. The column $B$ is the actual $l$-subset of the selected labels, so its intersection size is unchanged even if other labels of the representative row vary. The intersection of a global prefix with the representative list is a prefix of the induced order. Weight the arrays by their block masses and add them, merging identical column labels. Assign the leftover measure to the origin. All equalities and prefix inequalities persist, and the law support condition is exact. This also specifies the reference in Section 1 by replacing (5) with its fixed signed array in every block.

The objective is at least $`t(1-(1+t)r\delta_s)(1-\beta)`$ when the first factor is nonnegative. Since $`s\ge 24\log_2 D-3`$ and $72/(56\ln 2)\gt7/4$, the loss $`D^{7/4}\delta_s`$ tends to zero even multiplied by any fixed power of $s$. This proves (1). There is no factor for the number of blocks in the width. Every block tests the same orders and the output of the argument is one set of signed vectors on the original rows. No lifted variables are copied.

**Concentrating on an optimizer.** If every positive-mass row has the same maximizing point of $Q$, its support slack gives an offset of mean zero by convex combination of the columns for that point. Equivalently every dual split has objective at most zero by evaluating those columns. With few factors (1) forces $\beta=1$ for that law. More generally concentrating on any family shattering no $k$-set gives $\beta=1$ regardless of the optimizer. It cannot witness the required mass test.

## Verification and comparison

The comparison estimate uses the previous project's entropy method at revision `3e28deb14438430c7361ed2b2c5d4d914af62aa8`. [Corner.lean](https://github.com/amcnamara/research-complexity/blob/3e28deb14438430c7361ed2b2c5d4d914af62aa8/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/Corner.lean) checks the scalar inequality. I replayed that file. The antecedents [Braun et al., v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) and [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) concern corruption of products and rank of shifted tables. The earlier [variable row law](https://github.com/amcnamara/research-complexity/blob/7640c81f7cd1f9186b8feccc37c0f4814f85907b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/menu.md) and [redistribution test](https://github.com/amcnamara/research-complexity/blob/7640c81f7cd1f9186b8feccc37c0f4814f85907b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selector.md) do not require a near-prescribed allocation passing all prefixes for a law supplied by the opponent. The present step combines a common deletion over all orders with exact row balancing. Priority is open.

[Balance.lean](Balance.lean) proves the interval and prefix identities of the deletion, dominance under a larger deletion and the fixed point's row identities. Its last two lemmas price a further relative perturbation. The comparison argument, continuity, Brouwer application, trace decomposition and transfer are by hand. No independent verdict is claimed. All six printed declarations and the three in the earlier replay report only `propext`, `Classical.choice` and `Quot.sound`.

```sh
p=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-balance
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$p/Balance.lean")
node graph/github_math.cjs "$p/orders.md"
```

The remaining lower-bound problem is to use the geometry of the two bodies to forbid these signed inequalities. The existence of the splits alone follows from the order count even for arbitrary nonnegative features unrelated to any lift. It provides no charge on $a+b$ without such a prohibition.
