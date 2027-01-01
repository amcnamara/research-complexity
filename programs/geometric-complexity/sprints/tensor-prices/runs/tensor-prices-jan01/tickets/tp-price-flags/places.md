# One place in either signed field already needs many binary coordinates

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author obstruction with partial integrality.** Consider the signed binary grid of [ESCAPE](../tp-escape-residual/grid.md#statement) at `aacbdcb52`. Let $`L=dJ`$ be the number of bits in each field of each pair, $`N=2dL`$, $`k=3r`$ and $`d=\binom k2`$. Write $`Y(b)`$ for the decoded pair array. A polytope $`P\subseteq[0,1]^N`$ must contain **every** binary encoding of a genuine array $`Y\in K`$. Let $w$ be the number of real lift inequalities. All equations, coefficients, fibers and behavior on the gap are free.

Pick **one** sign and **one** place $j$ with

```math
                         r^{10}\le H=2^j\le 2^L/(8r).
```

Fix any set $A$ of pairs to remain binary at this place. Keep every bit at every other place and sign binary. Even require **all decoded entries integral and nonnegative**. Suppose these conditions on a point of $P$ imply every word loss is nonnegative. Then for sufficiently large $r$ there is an absolute $`c\gt0`$ such that

```math
             1\le s\le\sqrt r,\quad w\le r^s
              \quad\Longrightarrow\quad |A|\ge c r^2/s .             \qquad (1)
```

More precisely, too few retained bits allow a point with a mode $01$ reading less than $`-H/4`$. For polynomial cost, the law of this failure can be localized even when many bits are retained. If all edges on some set of $`C\log r`$ labels are allowed to be fractional, that same failure occurs with at most $`O(\log^2 r)`$ fractional bits. Here $C$ may depend on the polynomial. Thus in a polynomial lift any fixed set of bit positions whose integrality suffices, even together with integrality of $Y$, has size $`\Omega(N)`$. The lower bound holds per place, separately in both fields.

A polynomially priced simultaneous decrease on the specified support lists would give such a polynomial lift with **all** bits binary. The new full [upper construction](../tp-escape-plane/plane.md) at `5b2ad3079` is in the range $`s=O(r^{1/3})`$, giving $`\Omega(r^{5/3})`$ required bits per indicated place for that budget. This charges the number of binary coordinates that must be kept in the test. They are supplied as inputs in the original problem. A lift can enforce the right result only at binary inputs and still be a legitimate solution there.

## A rounding argument inside an affine section

Here and below use the original, unnormalized linear word losses $`F_V`$ on decoded pairs. Suppose $P$ contains binary representatives of $`H v_I`$ for finitely many integer arrays $`v_I\in[0,2r]^d`$. Require these representatives identical outside some set of free bits. Impose their common fixed values by equations. Take the image under $`Y/H`$ and intersect it with the affine hull of these $`v_I`$ and the box $`[0,2r]^d`$. Call the result $T$. Its lift costs at most $`w+2d`$. Suppose $`0\le F_V(v_I)\le r^2`$ for each of the word columns being tested.

If no point of the fixed-bit section having nonnegative integral decoded array has $`F_V(Y)\lt-H/4`$, then

```math
                         F_V(v)\ge -1 \qquad(v\in T).                \qquad (2)
```

Indeed take an affine basis $`v_1,\ldots,v_b`$ of retained points, $`b\le d+1`$. Write $`v=\sum_i a_i v_i`$ with $`\sum_i a_i=1`$. Suppose $`F_V(v)\lt-1`$. Set $`\theta=2b/H`$. Round $`(1-\theta)a_i`$ **up** to multiples of $`1/H`$. Their sum is at most $`1-\theta+b/H\le1`$. Add the remaining deficit to one coefficient. The new combination is

```math
                   v'=(1-\theta)v+\sum_i t_i v_i,\qquad
                   t_i\ge0,\quad\sum_i t_i=\theta .
```

No size bound on the signed $`a_i`$ is needed. Convexity gives $`v'\in T`$, and $`Hv'`$ is integral because the final affine coefficients are multiples of $`1/H`$. It is nonnegative by the box. But $`F_V(v')\lt-1+\theta(1+r^2)\lt-1/4`$. This proves (2). Convexity here is within **one specified lift**, never across candidate changes.

By (2) the table $`(1+F_V(v_I))/2`$ has nonnegative rank at most $`w+2d+1`$. Use one lift preimage per row and one supporting multiplier vector per column with a nonnegative constant, by linear programming duality. This argument tests a discrete-only soundness guarantee without replacing it by an assumption on real prices.

## Mask arrays varying only at the chosen bits

Take a data pool $D$ of size $`n_0\le r`$, two distinct anchors $`a,b`$ outside it, $`m-2`$ extra labels $E$ and $`r-m`$ common fillers $`C_0`$. All sets are disjoint and $`2\le m\le n_0/2`$. Use the words with both anchors and any $`W\subseteq D`$. For each $m$-set $`I\subseteq D`$ use the sum $`v_I`$ of the pair arrays of these masks, once each:

* $`I\cup C_0`$,
* $`\{a,i\}\cup E\cup C_0`$ for each $`i\in D\setminus I`$.

This uses the [two-anchor tight masks](face.md#the-face-and-its-genuine-directions) to cancel variation on all filler edges. The earlier [threshold proof, Section 5](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#5-why-2r-positions-are-also-necessary-in-rank) cancels singleton variation by signed reweighting. Here the explicit integral sum is important. Each added mask hits the selected word once or twice. Thus the reading is **exactly**

```math
                    F_{\{a,b\}\cup W}(v_I)=g(|I\cap W|),
                 \qquad g(h)=1-h+\binom h2 .                        \qquad (3)
```

Each datum appears once and is paired with every common filler once. Off the data labels the pairs are fixed because the number of added masks is constant. The only varying entries are

* pairs within $D$, equal to the indicator of lying in $I$ together,
* pairs from $`i\in D`$ to $`\{a\}\cup E`$, equal to the indicator of $`i\notin I`$.

Every varying entry is zero or one. For the positive-field test encode it after scaling by $H$ with the one possibly varying bit at $j$ and zero negative field. For the negative-field test keep the positive bit equal to one there and take the negative bit equal to the complement of the entry. Use canonical unsigned encodings with zero negative field on all fixed entries. All these choices fit. For the second test the requirement on **all encodings**, including duplicates of zero, matters.

## Rank on a subfamily

For a family of relative density $`\delta`$ of the $m$-subsets, suppose all its rows admit this common fixed-bit section. Then the table with entries $`(1+g(|I\cap W|))/2`$ on **all** $m$-sets and all subsets $W$ has rank bound

```math
 \mathrm{rank}_+\le
     \left\lceil(1+\log\binom{n_0}m)/\delta\right\rceil (w+2d+1).    \qquad (4)
```

Use independent permutations of the pool to cover all rows by images of the family. The expected number missed is at most $`\binom{n_0}m`$ times the exponential of minus the number of trials times $`\delta`$, strictly below one. In each image permute word subsets too. Assign each row to **one** image covering it, extending each block of factors by zero on all other rows. Finiteness gives a deterministic choice. These are rank bounds on the numerical table, with no permutation hypothesis on $P$.

By [Sinha, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145#page=4), for $m$ above a sufficiently large absolute constant and $`n_0/m`$ sufficiently large the left side of (4) is at least

```math
                         \exp(c_1 m\log(n_0/m))                      \qquad (5)
```

for an absolute $`c_1\gt0`$. The entries at zero and one hits are one and $`1/2`$. Take gap $`1/2`$ and choose the absolute ratio large enough for the stated eighth-power condition. The binomial lower index in that theorem is then a positive constant times $m$ up to rounding. We use no inequality at the other hits except nonnegativity.

## Counting the forced bits

Set $`m=\lceil C_1(s+1)\rceil`$ with $`C_1`$ sufficiently large as a function of (5). View the pairs in $A$ as a graph. Suppose it has fewer than $`r^2/(1000m)`$ edges. All but at most $`r/25`$ labels have degree at most $`r/(20m)`$ by summing degrees. Choose $`m-1`$ such labels for $`\{a\}\cup E`$. Their entire neighborhood contains at most $`r/20`$ labels. Choose $`n_0=r`$ further low-degree labels outside this neighborhood for $D$. There remain enough labels for $b$ and $`C_0`$. Retain all independent $m$-subsets $I$ of this pool. No bit on $A$ varies, because the protected data pairs are identically zero and no protected edge runs between the pool and $`\{a\}\cup E`$.

Sampling an ordered $m$-set without replacement, at each step fewer than $`r/20`$ further labels are excluded by earlier neighbors out of at least $`r-m`$ available. Thus $`\delta\ge 2^{-m}`$. In (4) the logarithm of the upper bound is at most

```math
                 (s+O(1))\log r+O(m).
```

On the other hand $`\log(r/m)\ge(\log r)/3`$ eventually, uniformly over $`s\le\sqrt r`$. By the choice of $`C_1`$ this contradicts (5). This proves (1).

For the localized version use $`n_0=\lceil C_2\log r\rceil`$ and $`m=\lfloor c_2 n_0\rfloor`$ with $`c_2`$ sufficiently small and fixed for the threshold in (5). Take $D$ and $`\{a\}\cup E`$ in the entirely unprotected block. No rows need be removed. For fixed polynomial budget choose $`C_2`$ sufficiently large to violate (4). Only the two listed kinds of edges within the block may be fractional.

## Unbounded auxiliary integers and the actual price

For comparison suppose the lift may use $h$ arbitrary auxiliary integer variables, but the input is just the **decoded integer array**. Equivalently allow freely varying real bit fields with their decoding equations and require integrality of the decoded values. Allow a union of $M$ such lifted sets with at most $w$ linear inequalities each. Require representation of every required array and exclusion of every forbidden one. Then

```math
                   \log(M(w+2d+1))+h\log r=\Omega(r).              \qquad (6)
```

Here the input coordinates themselves are already integer and are not charged as auxiliary variables. Take $`n_0=r`$, $`m=\lfloor c_2 r\rfloor`$ and choose the least power of two $`H\ge r^{10}`$. Assume $`h\le r`$, else done. For each $`H v_I`$ choose one piece and one integral auxiliary witness. Partition rows by piece and the residues of these $h$ coordinates modulo $H$. Within a part take the continuous relaxation in the **joint** coordinates $`(Y/H,\nu)`$ where $`\nu`$ is the auxiliary integer vector now allowed to be real. Intersect with the affine span of the selected joint points and the decoded box as before. Now $`b\le d+h+1`$. The same rounding forces both $Y$ and $`\nu`$ integral. Indeed the rounded affine coefficients sum to one and are multiples of $`1/H`$, and the selected $`\nu`$ all have the same residues. Consequently (2) still holds. Stacking the row factorizations of the parts gives width at most $`MH^h(w+2d+1)`$ on the entire table. Apply (5). For binary auxiliaries $`2^h`$ replaces $`H^h`$, so a subexponential lift and piece count require $`\Omega(r)`$ binary choices. Compare [Cevallos, Weltge and Zenklusen](https://arxiv.org/abs/1712.02176) for the mixed-integer lower bound framework. Here only correctness at the decoded integer inputs is assumed and the joint residue rounding is direct.

Finally let $`\lambda`$ be the **single** cone price on the fixed support lists. [The physical conversion](face.md#from-a-simultaneous-change-to-every-direction) gives a particular negative body $Q$ and one nonnegative joint factorization of cost at most $`2p+\lambda`$, with every mixture, word and vertex included. The [grid equations](../tp-escape-residual/grid.md#1-from-any-solution-on-the-grid-to-the-binary-test) at this very solution produce a separator with

```math
                         w\le 2p+\lambda+6N .
```

They impose for one scalar $t$ and one nonnegative row vector $C$ the equations

```math
        C^\top f_{xv}=Y^\top(a_x-v)+t\qquad(\text{every }x,v).
```

At the fractional point forced above take a vertex maximizing $`Y^\top v`$ and the failing word. These equations still hold, so $`t-h_Q(Y)\gt H/4`$. At a binary point the linked products require $`t=Y^\top q\le h_Q(Y)`$ for $`q\in Q`$. Thus the failure is a **quantitative overestimate of the optimizer** at an integral decoded array, on any such inexpensive representation. The full cone does not demand exact product linkage on these fractional inputs. In particular (1) and (6) leave that price open.
