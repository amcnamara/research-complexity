# Free matching squares in two overlapping panels

Let $`P,Q`$ be complete bipartite panels, each with $m$ names on each shore. Share $t$ row names and $u$ column names, $`0\le t\le u\le m`$ after transposing if needed. Use one bit per actual edge, hence $`N=2m^2-tu`$. The total target is $`T=\mathrm{PM}(P)\lor\mathrm{PM}(Q)`$. Each matching must lie in one panel. Rows and columns shared by name identify **all** their common edge bits. In particular sharing just vertices costs the full $`2m^2`$ bits.

A side-$`k`$ installation varies all $`k^2`$ cells of a square in one panel, fixes every other input by constants, and makes $T$ equal ordinary perfect matching on that square for every assignment. No negated inputs, repeated wires, relabeling of individual cells or promise. Rows and columns may be selected separately after the first signal is known. Use the [exact shared DAG model](faces.md).

**Result.** For every fixed $`D\ge 2`$, let $R$ be the largest side guaranteed for **every** monotone first signal of size at most $`N^D`$, requiring the signal to be constant on the installation. Under the matching separation bound specified below, uniformly for all overlaps at sufficiently large $m$,

```math
m-\lceil t/2\rceil-O_D\big(\sqrt t\log m+\log^2 m\big)
\ \le\ R\ \le\ m-\lceil t/2\rceil . \qquad (1)
```

The upper bound is unconditional. For the lower bound alone any fixed positive $D$ works. The surviving square still has linear side and therefore superpolynomial monotone complexity. The smaller shared shore determines the leading loss. Sharing many columns in addition to the same $t$ rows can save input positions for this construction. Even so, [the weight obstruction](faces.md) forbids a universal guarantee using fewer than $`2k^2`$ distinct inputs. No stronger negation lower bound for ordinary matching follows here.

## An explicit first signal

Take a strict majority across the $u$ shared cells of each shared row, then a strict majority of those $t$ results. The prefix threshold tables cost at most $`tu(u+1)+t(t+1)`$ binary gates. If $t=0$ the upper bound is just the side length. Otherwise any side $`k\gt m-\lceil t/2\rceil`$ square contains more than half the shared rows and more than half the shared columns, since it omits at most $`m-k\lt t/2`$ names on either shore. Setting the free square uniformly to either bit forces both majorities to that bit on the corresponding rows and then globally, regardless of all other constants. The signal cannot be fixed. This test uses the geometry of literal squares. For arbitrary positive projections the general bit count in [faces.md](faces.md) applies.

For this signal alone the cap is attained. Leave a square on all but the first $`\lceil t/2\rceil`$ shared names of each shore in $P$, pad those omitted names by the identity, and set all remaining positions to zero. If $`t\lt m`$, a private row of $Q$ is empty. Otherwise both panels coincide. At most $`\lfloor t/2\rfloor`$ shared rows in the free square can contribute to the outer majority. The padding rows have at most one shared one, so cannot contribute when $`u\ge2`$. For $t=u=1$ the sole shared bit is fixed high. Interpret side zero as the empty perfect matching.

## A pivot whose edges can be reused

Write $`s=m-t`$. For $`1\le p\lt v\le t`$, let $`B(v,p)`$ be the minimum monotone size separating perfect side-$`v`$ matrices from those with matching number less than $p$ on a fixed bipartition. There is an unconditional finite statement. **Every** first signal $g$ of monotone size below $`B(v,p)`$ can be frozen while keeping side

```math
k=\min\{m-v,\ s+v-p\} . \qquad (2)
```

Split the shared rows into $`A,B`$ of sizes $`t-v,v`$ and the first $t$ shared columns into corresponding $`A,B`$. Let $`I_P,I_Q`$ be the private rows, and $`J_P,J_Q`$ the columns of each panel outside the first $t$. All four lists have length $s$. The two $J$ lists share $`u-t`$ names. Vary two independent arrays and zero all remaining edges,

```math
X=(A\cup I_P)\times(A\cup J_P),\qquad
Y=(B\cup I_Q)\times(B\cup J_Q).
```

The row sets are disjoint. Let $`X_A,Y_B`$ be the respective common diagonal squares. The exact target now reads

```math
(\mathrm{PM}(X)\land\mathrm{PM}(Y_B))
\lor
(\mathrm{PM}(X_A)\land\mathrm{PM}(Y)). \qquad (3)
```

In $P$ only the $B$ rows can cover the $B$ columns. All those rows must therefore be used there, even when there are edges from them to shared tail columns. In $Q$ the corresponding forced columns are $A$. This checks the potentially spurious witnesses for rectangular overlap, including $u=m$. Empty diagonal squares count as perfect. The two arrays use $`(m-v)^2+(s+v)^2`$ independent bits. The pivot below occupies no additional block. When $`s\gt 0`$, each array alone can be exposed by giving the other's common square an identity and leaving its private rows empty.

Test $g$ at $`X=\mathbf1`$, $`Y_B=Z`$, and zero elsewhere in $Y$. At this point (3) equals $`\mathrm{PM}(Z)`$, including when $s=0$. This restricted signal is too small to be a separator. One of two cases follows.

1. **Missed perfect matrix.** Keep the perfect $Z$ fixed and decrease $X$ arbitrarily. The signal stays zero. When $`s\gt 0`$, $Y$ has an empty private row, so (3) is exactly $`\mathrm{PM}(X)`$. When $s=0$ the terms coincide and give the same answer.
2. **Accepted matrix of rank $`r\lt p`$.** Here rank means maximum matching size. Keep $X$ complete and **all** old edges of $Z$. For $`s\gt 0`$, fix a maximum matching of $Z$ and add an edge from one unmatched $B$ row to one tail column of $`J_Q`$. Install an arbitrary square $W$ on all remaining unmatched rows and columns of $Y$, of side $`s+v-r-1`$. No old edge joins two unmatched ends. The signal stays one.

In the second case with $`s\gt 0`$, any matching inside the modified $`Y_B`$ has at most $r$ old edges and at most $`v-r-1`$ new edges, since only that many $B$ rows can supply new internal edges. Thus the first term of (3) stays false. In the full $Y$, splitting matching edges into old, reserved and free gives

```math
\nu(Y)=r+1+\nu(W).
```

The old maximum, the reserved edge and an optimum in $W$ attain the upper bound. Consequently the second term is exactly $`\mathrm{PM}(W)`$. Omitting the reservation would allow the common square to become perfect while a private row stayed empty. If $s=0$, omit the reservation and install $W$ on the $`v-r`$ unmatched names on each shore. Then $`\nu(Y)=r+\nu(W)`$ and both terms equal $`\mathrm{PM}(W)`$. In either case the available side suffices for (2). Identity padding trims either outcome to $k$. All outgoing wires of the first NOT can now be tied to its constant answer. Later NOTs may depend on that answer.

## Quantitative input and cost

Use [Rao, 3 September 2026, Theorem 1 and section 3](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf), external preprint, for $`B(v,p)\ge\exp(\Omega(p/\sqrt v))`$ when $`p/\sqrt v`$ is large and $`p\lt v`$. Take $2v$ vertices and the fixed bipartition in the positive test. The negative sample on p. 9 uses a cover of the sampled size. Use cover size $`p-1`$ in that proof so that the rank is strictly below $p$, ignoring same-shore edges. This loses at most a factor two in the exponent for $`p\ge2`$. The same strict-boundary convention and old-edge installation are in the [local matching deficiency proof](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/first-inversion-restrictions-preserve-the-matching-deficiency.md), family 040. No selected sparse host or pointwise randomized claim is used.

For $t$ above a sufficiently large $D$-dependent multiple of $`\log^2 m`$, choose $`p=\lceil C_D\sqrt t\log m\rceil\le t/2`$ and $`v=\lfloor(t+p)/2\rfloor`$. Choose $`C_D`$ first so $`B(v,p)\gt N^D`$ using $`N\le 2m^2`$, then the multiple so $`p\lt v`$. Equation (2) yields $`s+\lfloor(t-p)/2\rfloor`$. The signal can choose the adverse branch. Both sides of the test still leave the asserted matching problem.

For smaller $t$, isolate the first $t$ common names by an identity and zero cross entries. What remains is the OR of two independent side-$`s`$ squares even when some tail columns coincide. On the first use a block diagonal of $`X'`$ and a side-$`h`$ pivot $Z$, with $`h=\lceil C'_D\log^2 m\rceil`$ large enough that monotone perfect matching size exceeds $`N^D`$ by Rao's Corollary 2. The second square $`Y'`$ is unrestricted. Test at $`X'=\mathbf1,Y'=\mathbf0`$. A missed perfect pivot leaves $`X'`$ on decreasing it. An accepted imperfect pivot leaves $`Y'`$ on increasing it. This gives side $`s-h`$ and proves (1). This last disjoint test is the asymmetric composition in [Kardeş, v1, Lemma 2.1 and Remark 2.2](https://arxiv.org/pdf/2612.00464v1#page=5) with ordinary graph blocks.

At fixed $`m,t`$, increasing $u$ from $t$ to $m$ saves $`t(m-t)`$ original bits without changing (2). But the full input still satisfies $`2m^2-tu\ge 2(m-t/2)^2`$, and the two working arrays in (3) each have at least $`k^2`$ bits. If the comparison is to two independent **surviving** copies, there is no saving. What is reused is a hard pivot inside an array, with an explicit price in its surviving side. An improvement past the general bit limit would require exploiting more than the prefix alone, or an operation other than freezing on a positive projection.

## Checks and limits

From the repository root run `python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/panels.py`. The [checker](panels.py) evaluates the two original perfect matching predicates by permutations. It checks all rectangle overlaps and forbidden square choices through side seven (12,064 squares), plus 10,445 assignments at the cap when its side is at most three. For pivots of side at most three with both tested free sides at most three, it checks 5,416 pivots, 420,425 downward and 21,344 upward assignments, including 8,564 upward assignments with old edges outside the selected matching. Without the reserved edge there are 1,714 instances of leakage in the negative control. The companion face test covers 112,683 signal, target and dimension comparisons through four bits. These finite checks use no assumed size lower bound.

Run `python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/verify_lean.py`. [Lean 4.19.0 at trust zero](verify_lean.py) rebuilds [the additivity lemma](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/lean/UnmatchedRowsAndColumns.lean), [the endpoint lemmas](Frozen.lean) and [the new rectangle and reserved-row lemmas](Panels.lean). `Panels.rectangle` reports `propext` and `Quot.sound`, and `Panels.protected_square` also reports `Classical.choice`. The graph construction, extraction, gate and asymptotic accounting are hand proofs. The external separation bound has not been rebuilt or independently proved here. The result concerns two specified panels with complete rectangular intersection and literal square outputs. General shared supports and unrestricted recodings remain outside the sharp side bound.
