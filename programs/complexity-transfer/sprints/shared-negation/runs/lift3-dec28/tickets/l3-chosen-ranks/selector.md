# A single selector on the full promise

Use the physical experiment, $B$ and $K$ of [the slope tests](slopes.md). Count binary AND, binary OR and unary NOT once each, including input complements, observations and shared producers. Inputs, constants, wires, fan-out and depth are free. Use deterministic nonuniform circuits.

**There is one full decision with at most $`\lceil\ell\rceil-17`$ NOTs and $`O(P^6)`$ gates for all sufficiently large orders.** All its negations act in a single search. The special behavior proved below concerns the value searched, including on enlarged inputs. No layout, prescribed cut, prior history or external sign is an input to the circuit.

## Two ranks

Use the [reviewed width-seven construction](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#application-with-the-graph-fixed) on the fixed [64-cycle grouping](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md). Let $J$ be the number of crossing incidences, with $`1200(J+1)\le v`$. For each group form the list of boundary tuples extending to allowed rows internally. Sum the dimensions of the binary affine hulls of the lists, counting an empty list as zero for the score. Write $r$ for the floor of this sum divided by seven. Its unary thresholds are positive by constant-size local enumeration and addition. Empty groups are separately guarded in the decision. The reviewed positive network, given the exact index flags of $r(x)$, decides both closures with $`O(P^6)`$ physical gates. The window count is at most $v/8400+1$.

Write $`r_0=r(B)`$, $`r_1=r(x)`$ and $z$ for the number of omitted rows. Then

```math
 0\le r_1-r_0\le c z
```

for a fixed positive integer $c$. Only groups containing omitted rows can change. Each has a bounded number of crossing coordinates and the floor inequality follows by increasing $c$ if needed.

## The interval to be treated separately

For the component construction use $`Z_0=\lfloor P^{12/25}\rfloor`$ and for the aggregate construction use $`Z_0=\lfloor v/\ell^2\rfloor`$. These are two circuit choices. Put $`b=|B|`$, $`b_0=4v-Z_0`$, $`b_1=4v`$. Set

```math
 A=[z\le Z_0]\land[b\ge b_0],\qquad
 C=A\land[b\gt b_1].
```

Both are positive. The middle region is $A=1,C=0$. Define a nonnegative integer $f$ there as follows.

**Component construction.** At fixed $B$ compute the varying incidences and the counts $`h_G`$ in each edge component $G$ of [the visible equations](slopes.md#arbitrarily-many-small-components). Let $d$ be the flag for some omitted row having two or more varying incidences. Let $p$ be the total number of enabled ports at omitted rows. Put

```math
 t=\max\left(\sum_G(h_G-K)_+,\ d(4Z_0+1+p)\right),
 \qquad W=20Z_0+2,\qquad f=W(b-b_0)+t .
```

Here $`a_+=\max(a,0)`$. All tests for $t$ are positive in omitted ports at fixed $B$. When $d=0$ one has $`t\le4Z_0`$. When $d=1$ the other term wins. Always $`0\le t\lt W`$ on this region.

For the positive implementation use one computation per $`a=b_0,\ldots,b_1`$. Gate it by $`[b\ge a]`$. At $b=a$ supply the missing sign of each $`B_i`$ by testing whether the other entries reach $a$. Compute both signs of membership in each component from these data, and compute $t$ positively in the omitted lists. Cap its thresholds at $W-1$ regardless of data validity. Let $f$ globally be the maximum of the gated integers $`W(a-b_0)+t_a`$ and zero. In the middle, the matched term dominates all smaller guesses even if their data are wrong. This defines positive thresholds everywhere for $`f\le f_{\max}=W(Z_0+1)-1=o(v)`$.

**Aggregate construction.** Use $`e=\sum_{i\ {\rm omitted}}(|x_i|-1)_+`$, where $`|x_i|`$ counts enabled tuples. Set

```math
 Y=\max(16b,16b+e-K),\qquad
 f=\min(32Z_0,(Y-16b_0)_+).
```

The quantity $16b+e$ is a sum of monotone functions of individual rows. When the zero tuple first becomes enabled, the gain in $16b$ exceeds the loss in $e$. Thus $Y$ is increasing and rises strictly whenever $B$ changes on comparable inputs. In the middle $`f=16(b-b_0)+(e-K)_+`$ since $`e\le14Z_0`$. Take $`f_{\max}=32Z_0=o(v)`$.

## Joining the three regions

Let $`a_0=cZ_0+1`$, $`a_1=a_0+f_{\max}+1`$. Use the **one increasing score**

```math
 S=\max\{r_1,\ A(r_0+a_0+f),\ C(r_1+a_1)\}.
 \qquad (1)
```

The winners are respectively the first term below the middle, the second strictly in the middle, and the third strictly above. The shift $`a_0`$ pays for the possible rank drop at entrance. All unary cuts of (1) use only positive gates. For any sufficiently large order the number of possible indices, allowing also unused intermediate integers, is at most

```math
 v/8400+1+a_1\ \le\ v/8192\ \le\ 2^{\lceil\ell\rceil-17}.
```

Pad with unused indices. Search by binary bisection, one NOT per depth on the OR of the active flags ANDed with their threshold tests. Only the test on the actual branch is active. Route both children by the two signs of that result. This supplies exact index flags for $S$ and every physical NOT output is determined by $S$. All remaining calculations use positive gates.

At the true index $s$ the three region flags are respectively

```math
 [r_1\ge s],\qquad A\land[r_0+a_0+f\ge s],\qquad C .
```

They are disjoint and exhaustive. Use $s$ below and $`s-a_1`$ above to supply the original window index, discarding out-of-range slots. On the middle region one can recover $`r_0,f`$ by testing all splits of $`s-a_0`$ with the two lower thresholds. Only the exact split works. All such conditional calculations are used only on their indicated region, including the supplied signs. Outside the middle the reviewed decision is correct. There is no original, separately searched decision at the output.

## Recovering the omitted data

On the middle region recover the missing sign of a visible bit $`B_{ia}=x_{i0}\land x_{ia}`$ as follows. Recompute the score thresholds after deleting just port $(i,0)$, and also after deleting just $(i,a)$. OR the two tests for reaching $s$. An absent conjunct permits an unchanged input. If both conjuncts were present, either deletion reduces $b$. The new mask either leaves the middle downwards with score at most the old $`r_1`$, or stays there and strictly reduces $f$ while $`r_0`$ cannot rise. In the aggregate variant the displayed expression for $f$ is unclipped throughout the middle, and $Y$ drops strictly. This proves exact recovery. The deletion calculations require no new searches.

* In the component case $f$ immediately gives $t$ by the remainder modulo the fixed $W$ using the index flags. If $`t\gt4Z_0`$ it supplies $p$ exactly. Use omitted-port counts leaving out each bit to recover the other sign, then apply the full affine-hull consistency test to the physical rows. If $`t\le4Z_0`$ all omitted rows are products. Recover both signs of every excess $`(h_G-K)_+`$ by split thresholds against the sum of the other excesses, since their exact sum is $t$. Positive excess gives $`h_G`$ exactly. In such a component, to test absence of a bit value on one omitted incidence, first accept if the opposite value is present and the number of varying incidences **other than this one** reaches $`h_G`$. This is equivalent to absence on nonempty lists. In a zero-excess component use only positive port queries. Apply the component test of [the slope argument](slopes.md#arbitrarily-many-small-components).
* In the aggregate case $f$ and the two signs of $B$ supply $`(e-K)_+`$. When zero, the sum of omitted affine dimensions is at most $`e\le K`$ and the [short slope list](slopes.md#few-varying-bits) suffices. Otherwise $p=e+z$ on nonempty lists, giving the exact omitted bits and the full affine test as above.

The full affine test asks for a binary edge assignment in all row hulls. Coherence suffices, and a negative covering equation holds on the entire local hull at each vertex. Summing would contradict the odd charge. Finally require all raw lists nonempty. This proves correctness on all required inputs, including masks unrelated to any layout or terminal history.

## Size

A bounded row table is positive whenever its output is monotone, by enumerating its true inputs. All scalar additions here can use the quadratic unary threshold table on a linear number of bits. In the component variant, for a given $a$ build the local missing signs, the edge components, their incidence counts and the clipped excess sum at $`O(P^3)`$ cost. To sum the excesses it suffices to maintain a running table up to $W$ across $O(P)$ components, trying at most $W+1$ splits per entry. Even the coarser bound $`O(P^4)`$ for all guesses of $a$ suffices. Repeating the score for each single-port deletion costs $`O(P^5)`$. The aggregate score needs only sums of bounded local tables. Exact component sums with omissions, the selected index flags and the other sign recoveries use at most $`O(P^5)`$ further gates by the same tables. Run the actual slope tests once after recovery, at cost $`O(P^6)`$. Together with the reviewed network and both final choices this gives $`O(P^6)`$ gates. In particular it fits the literal $`P^8`$ cap, with fixed exponents independent of any saving.

The selected interval, the two ranks and the two ways of treating omitted rows are part of the circuit design. No claim is made that they are the only way to decide the promise.
