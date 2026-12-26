# Every profile can have a high average and still lose the placement

Two controls have different scopes. At the small gap the first one is a **presentation** with pointwise success on most indices. The second one is an obstruction to **any** list with a specified larger rejection gap. It applies even to the original full-cube examples, before the extra guard.

## Averages on every labelled degree vector

Assume eventual ordinary polynomial size for native HC. Choose $`0\lt\beta\lt\gamma`$ with $`\beta+\gamma\lt1/2`$. Use [TABLE's matching result (28)–(30)](https://github.com/amcnamara/research-complexity/blob/4b62f57a1deddde82c4d9176ae9e5afc1ef2cecb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/matching.md), which supplies $`L=\lceil8(N+1)N^\gamma\rceil`$ exact signed entries at each large order, $`m=\lceil N^\beta\rceil`$ matching labels per index, and incidence at most $`2m/N`$ as a fraction of entries for each label. At each true graph the fraction of entries without a zero-request proof on their matching is at most $`mN^{-\gamma}`$. Here $`t_j=0`$. The same estimate holds for missed acceptances when suppressing all matching negatives, with rejection on all false words.

### Adding a guard without losing the pointwise estimate

In the exact version, for entry $j$ compute the outside degrees by omitting $`E_j`$, and form $`S_j`$ as in [the induced-core test](density.md#an-actual-signed-witness-at-the-request-scale). Trigger when no outside degree equals $`K-3`$ and at most $V$ edges inside $`S_j`$ **outside** $`E_j`$ are missing. Only on this trigger require [the guards (16)](density.md#an-actual-signed-witness-at-the-request-scale). This costs $`O(N^2)`$ additional gates per entry. Both signs of the tests are computed from outside rails by paired thresholds and binary logic. Every genuine input passes the guards. Each entry is still exact. We can also mask all matching negatives afterward, preserving all rejections.

At a fixed graph, whenever this test triggers the displayed set is exactly the set $S$ of vertices of **actual** degree at least $`K-2`$. An omitted matching changes a degree by at most one, and the only ambiguous outside value was excluded. Thus if there is any trigger at all there are at most $`V+m`$ missing edges in this one $S$. An entry can acquire a compulsory negative request only if it contains one of these edges. The incidence estimate shows that on every true graph, the fraction without a zero-request proof in the guarded version is at most

```math
 p=mN^{-\gamma}+(V+m)\frac{2m}{N}\le N^{-c}
\qquad (18)
```

for some fixed $`c\gt0`$ eventually. In particular at least one index still wins for every graph, and after masking the same bound applies to failures. No distribution on inputs was used.

For **every** labelled degree vector $d$ of low true graphs, take a uniform $h$-subset $B$ of indices, $`1\le h\le L`$. Recall [the uniform completion failure fraction](density.md#which-average-suffices). For each graph all $h$ sampled indices fail with probability at most $`p^h`$, since a draw without replacement after a failure only reduces the remaining failure fraction. Average over completions and apply Markov to obtain

```math
 \mathbb E_B\alpha(B,d)\le p^h,\qquad
 \Pr_B[\alpha(B,d)\gt p^{h/2}]\le p^{h/2}.
\qquad (19)
```

This includes a single index with error at most $p$ for every $d$ by averaging, and most menus at each $d$ have error $`\exp(-\Omega(h\log N))`$ or smaller. The single index or the successful menus can change with $d$. The bound also holds for any completion law at each $d$ fixed **before** choosing $B$. It cannot be substituted for the reference success test with the graph drawn **using** $B$.

In both layouts of [menu.md](menu.md#one-common-histogram) with the bounded fan-out verifier and [density.md](density.md#choosing-the-histogram), the core has minimum degree at least $`K-1`$ and spares have degree below $`K-3`$ eventually. For the cyclic layout this follows from the fixed positive margin below unit cross density. The missing core edges number $`O(H)=o(V)`$ for every fill. For every purchased entry the outside rails are genuine and the trigger fires. Both endpoints of every suppressed reserve edge lie in $`S_j`$. Guard (16) fails there, so **all copies are zero**. On every successful reference draw even the unmasked guarded list has no zero-price winner in the sampled menu because of its designated reserve positions. Thus the problem persists with (19) on every profile at once. Removing a guard or using different placements is outside this conclusion.

## Larger gap, including arbitrary redesign at that gap

Here no ordinary size assumption is needed. Keep arbitrary polynomial-size signed matching lists with $`m_j\ge N^\beta`$, $`t_j=\lfloor m_jN^{-\gamma}\rfloor`$ and central $w$ as in [the menu theorem](menu.md#quantifiers-and-price). Fix any $`\tau\gt0`$ and put

```math
 \rho=\min(\beta,\gamma,\tau)/100,\quad y=\lceil N^\rho\rceil,\quad
 h=\min(L,\lfloor\sqrt y\rfloor),\quad
 r=\binom{y^4}{2},\quad a=\binom y2,\quad g_*=r-a .
\qquad (20)
```

Assume each entry rejects all false words at $`w+g_*`$, for example it rejects on the full cube of false words. There is a common histogram of low true graphs, with labelling law $`\mu`$, such that for all sufficiently large $V$,

```math
 \Pr_{d\sim\mu}\left[
  \exists B\subseteq[L],\ 1\le |B|\le h,\quad
  \alpha(B,d)\le\exp(-P N^\tau)\right]
  \lt \exp(-\sqrt y),
 \quad P=\max_{|B|=h}\sum_{j\in B}(1+t_j).
\qquad (21)
```

Thus on one profile **every** menu of up to $h$ entries misses some common graphs for that menu. The missed set may change with the menu. The histogram can use any common upper value in place of $P$ up to $`h(1+(V/2)N^{-\gamma})`$, so its choice can even precede the particular list when that bound is used. This strengthens [the earlier one-index test (25)](https://github.com/amcnamara/research-complexity/blob/f76c0d0ab83f014745e350892082602ff05c9e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/tail.md#one-law-before-all-the-entries) at the price of using a larger gap than its polylogarithmic example.

### Why paying for all menus is affordable for this comparison

Use the histogram of [the uniform comparison](density.md#choosing-the-histogram), changing the verified old bit to existence of a $y$-clique on $`y^4`$ vertices. Its minimal true inputs all have weight $a$. The membership check and binary counts still use $`O(H)`$ bounded fan-out gates. Replace $`N^\epsilon`$ in (4) by $`y^{20}`$ and set $`k=h`$. Choose a uniform set $B$ of size $h$ before the profile. The following bounds check that all estimates used with this new scale hold.

1. The count $`P=O(\sqrt y(1+V N^{-\gamma}))`$ satisfies $`H=O(P y^{28})=o(V)`$, because $`y^{28.5}=O(N^{0.285\min(\beta,\gamma,\tau)})`$ and $`\beta\le1/2`$. Also $`H\log V=o(P N^\tau)`$. Thus (13) charges at most $`\exp(-P N^\tau/2)`$ failed reference mass at every pair of menu and profile meeting the error test.
2. The pool sizes are $`\Omega(m_j/y^{8.5})`$, so $`b_j/c_{ij}=O(y^{28.5}(N^{-\beta}+N^{-\gamma}))=o(1)`$. The smallest block size is at least $`2y^{20}`$. With $`e=1/(32r)`$, the total probability of a bad draw for [the reverse comparison (7)](menu.md#reverse-a-specified-placement) is at most $`\exp(-\Omega(y^4))`$ since $`r=O(y^8)`$. This remains true after averaging over $B$. The conflict probability is at most $`(3+r)t_j/b_j=o(1)`$.
3. Suppose the event of (21) has mass at least $`\exp(-\sqrt y)`$. Enlarge successful menus to $h$ indices, which can only reduce error. Guessing one such menu costs at most $`\binom Lh`$ in probability. Thus the joint event has mass at least
```math
 q=\exp(-\sqrt y)/\binom Lh\ge \exp(-O(\sqrt y\log N)).
\qquad (22)
```
Both previous losses are $`o(q)`$. Therefore on every minimal true input a paid draw succeeds with probability at least $`q/(8h)`$. Every false word has weight at most $`a+g_*=r`$ and is rejected by the reserve argument.
4. Fix $`\lceil8h(r+1)/q\rceil`$ copies and take the OR by the same union bound as in [the menu proof](menu.md#paying-the-circuit). It accepts all minimal true words, hence all true words by positivity. Even paying for all entries used, the resulting size is $`\exp(O(\sqrt y\log N))`$. [Cavalar, Kumar and Rossman v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20) with their parameter $`1/12`$ at order $`y^4`$ requires $`(y^4)^{\Omega(y)}`$ for that clique predicate. As $`\log y=\Theta(\log N)`$, this is a contradiction.

The additional copies in (22) are **superpolynomial** in general. They are charged only for the lower-bound comparison. At the assigned small gap all positive claims still use one polynomial degree via (8).

## Joint implication on the published weak source

Take the unmodified exact TABLE list or its masked version in (18)–(19), or either guarded version. All four have full rejection and $`P=h`$ with the actual budgets. For any fixed $`\tau\gt0`$, on all but $`\exp(-\sqrt y)`$ of the profiles of (20)–(21), **every** menu of size $h$ has uniform failure above $`\exp(-h N^\tau)`$, yet **most** such menus have failure at most $`\exp(-\Omega(h\log N))`$ there by (19). These quantifiers are compatible. A high pointwise fraction of winning indices and a high average over completions give no whole-profile menu on that law. The new obstruction for arbitrary circuits is subject to (20). At the much smaller $`g=\lceil\sqrt{\log_2 N}\rceil`$, only the specific filtered and guarded placements have been defeated here.

## Verification

[Control.lean](Control.lean) checks stability of the outside class under the guard, the incidence charge and the one-step inequality for sampling without replacement. The [pinned command](menu.md#verification) with `Control.lean` reported only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B control.py` for [the finite checks](control.py). These exercised 46,080 outside observations with 13,560 triggers, 8,565 charges and 14,280 all-miss probability comparisons. The circuit and growth arguments and the use of the external lower bound remain hand proofs.
