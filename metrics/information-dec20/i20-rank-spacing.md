# The spacing threshold for polynomial sequential memory

RANK · `i20-rank-spacing` · 20 December 2026 · start `e26c37605` · [representative compiler](i20-rank-realization-cost.md) at `1901121d8` · [prefix projections](i20-synth-realization.md) at `5ff16c718`

## Exact worst-case criterion

Fix alphabet size $`q\ge2`$ and ordinary rank bound $`r\ge1`$. For words of length $N$ on this alphabet prescribe arbitrary allowances $`0\le\alpha_t\le1`$ at the full prefix cuts $`1\le t\lt N`$. A law qualifies when each such joint table is within TV $`\alpha_t`$ of a nonnegative probability table of ordinary rank at most $r$. The fits may disagree. We study the width needed for **every qualifying law**, allowing a different generator per law. Preprocessing is offline with full tables. Width counts all persistent memory, including classical labels. Time and horizon may be external and there is no free shared randomness, hidden state or past readback.

For $`1\le L\le N`$, choose boundaries $`0=t_0\lt t_1\lt\cdots\lt t_b=N`$ with gaps at most $L$. Define

```math
A(L)=\min \sum_{j=1}^{b-1}\alpha_{t_j},
\qquad S=\min\{L:A(L)\le1\}.
```

The minimum uses only the error allowances. For example set boundary costs at zero and $N$ to zero and compute $`f(0)=0`$, $`f(j)=\alpha_j+\min_{\max(0,j-L)\le i\lt j}f(i)`$. Then $`A(L)=f(N)`$.

**At any fixed whole-word TV tolerance $`0\lt\eta\lt1`$, polynomial paid memory is guaranteed exactly when $`S=O(\log N)`$.** This holds both for classical generators and for quantum instruments, even time-varying ones chosen separately at each horizon. More quantitatively, write $d$ for the worst qualifying law's minimum quantum dimension and $w$ for its classical analogue, taking the worst case separately. Then

```math
c_\eta S-O_\eta(1)\le\log_q d\le\log_q w
\le O_{r,\eta}(\log(N+1)+S).
```

For rank one the classical upper bound improves to $`O_\eta(S)`$. Failure of the spacing criterion excludes every polynomial guarantee, with superpolynomial growth along a subsequence. If $`S/\log N\to\infty`$, the growth is superpolynomial along the entire sequence.

**One polynomial width with worst-case TV tending to zero** exists exactly when $`A(\lceil C\log N\rceil)\to0`$ for some fixed $C$. Cap gaps at $N$ whenever necessary.

For the uniform bound $`\alpha_t=\alpha_N`$ these conditions become

| Desired guarantee | Necessary and sufficient allowance |
|---|---|
| Any fixed $`0\lt\eta\lt1`$, polynomial allowed to depend on $\eta$ | $`\alpha_N=O(\log N/N)`$ |
| One polynomial width and worst-case TV tending to zero | $`\alpha_N=o(\log N/N)`$ |

Indeed $`A(L)=(\lceil N/L\rceil-1)\alpha_N`$. For positive $`\alpha_N`$, $`S=\lceil N/(1+\lfloor1/\alpha_N\rfloor)\rceil`$, of order $`1+N\alpha_N`$. For zero allowance $`S=1`$. A large allowance on a few isolated cuts can be harmless. Only the ability to select enough inexpensive boundaries matters for this worst-case guarantee.

## Upper bound by emitting one block at a time

**Thinning.** Keep the endpoints and one residue class modulo $k$ of the internal boundaries **in their list order**. The cheapest class costs at most a $`1/k`$ fraction and the new gaps are at most $k$ times as large. This includes empty classes when the list is short. In particular

```math
A(\min(N,kL))\le A(L)/k .
```

**Grouping.** At the selected boundaries the blocked word has exactly the same full cut tables up to indexing. Apply [the representative bound](i20-rank-realization-cost.md) to the $b$ blocks as letters, with slack $`0\lt\xi\le1`$. It gives a classical blocked generator with error at most $`4A(L)+\xi`$ and width at most

```math
B=2r\left(1+2\sqrt{2r(b-1)/\xi}\right)^{r-1}
```

for $`b\ge2`$. For a single block use its true law and width one at the endpoints. The representative theorem uses the actual conditional rows and a coordinate for future approximation costs. It imposes no bound on the block alphabet. In particular the width is polynomial for fixed $r$ and inverse polynomial slack.

**Storage within blocks.** For a block of length $l$, the blocked transition is a joint distribution on its entire contents and the next label, given the previous label. Emit the first $`a=\lfloor(l-1)/2\rfloor`$ letters one by one from the corresponding marginal conditionals, storing the old label and this partial string. At the next letter jointly sample that letter, the remaining suffix and the new label from the conditional transition. Emit that letter and subsequently drain the stored suffix, retaining the new label. Use arbitrary stochastic rows for null histories. This needs at most

```math
B q^{\max(a,l-1-a)}=Bq^{\lfloor l/2\rfloor}
```

labels at any site. The tables can be large. They produce ordinary symbol-by-symbol kernels. An internal clock, if desired, costs a further factor at most $`N+1`$.

Take $L=S$ and thin by $`k=\lceil8/\eta\rceil`$. Group at the resulting boundaries with $`\xi=\eta/2`$. This proves the stated upper bound. For the vanishing-error assertion use directly the logarithmic gaps with vanishing cost and $`\xi=1/N`$.

At rank one, the product of the **true** left and right marginals is within $`3\alpha_t`$ of the true joint table at each selected cut. Insert the rank-one fit and then change its two marginals, each costing at most $`\alpha_t`$. Splitting off successive first blocks from the remaining suffix costs at most the sum of these errors by marginal contraction. Hence independent true block laws can be used with one label at block boundaries, proving the improved bound.

## The first active block forces a quantum memory lower bound

Use disjoint blocks of length at least $`1+2l`$. An inactive block is all zeros. An active one emits a flag one, a uniform word $X$ of length $l$ and an identical second copy. Any unused sites are zeros. Write $`K=q^l`$. The remaining positions of the law of length $N$ are filled with zeros.

Let $`a_i`$ be the target probability that block $i$ is the **first** active block and $a$ their sum. Given this event, require the uniform duplicated law there. Consider any competing instrument sequence of width $d$. Every classical branch that persists is included in the memory. No product form across blocks is assumed.

Read off the first flag one, if any, and the two words in that block, ignoring all other letters. For the competitor let $`Q_{ix}`$ be the probability of first flag at $i$ and first word $x$, and $`V_{ix}`$ the probability of also seeing $x$ as the second word. These events use only observed letters, so conditioning up to the end of the first word gives a normalized memory state whenever $`Q_{ix}\gt0`$. The next $l$ instruments give a POVM $`(E_{ix})_x`$ by composing their adjoints on the identity. It depends on the site and horizon. The state may depend on the whole conditioning event. Since a density matrix is bounded above by the identity,

```math
V_{ix}\le Q_{ix}\,\mathrm{tr}(E_{ix}),\qquad
\sum_x\mathrm{tr}(E_{ix})\le d .
```

The first inequality also holds when $`Q_{ix}=0`$. The competitor has $`\sum_{i,x} Q_{ix}\le1`$ since the first flag is unique. By Cauchy–Schwarz the common mass on the active part is at most

```math
\begin{aligned}
\sum_{i,x}\min(a_i/K,V_{ix})
&\le\sum_{i,x}\sqrt{Q_{ix}}\sqrt{(a_i/K)\mathrm{tr}(E_{ix})}\\[0pt]
&\le \sqrt{a d/K}.
\end{aligned}
```

The no-flag outcome contributes at most $`1-a`$. Coarsening cannot increase TV, so the full word laws satisfy

```math
D(P,Q)\ge a-\sqrt{a d/K},\qquad
D(P,Q)\le\eta\lt a\quad \Longrightarrow\quad
d\ge K(a-\eta)^2/a .
```

The use of the first observed flag avoids losing a factor for the number of possible blocks. The [one repeated symbol estimate](i20-synth-realization.md#which-memory-theorem-applies) is the case of one surely active block.

### One randomly located duplicate

Choose exactly one of $J$ disjoint blocks uniformly, activate it, and use zeros elsewhere. At a cut inside a block, replace the event that this block is active by the all-zero word. This changes TV by exactly $`1/J`$. The corrected table has rank at most two. It is supported on prefixes followed by the zero suffix, or the zero prefix followed by suffixes, with the all-zero mass assigned to either term. Between blocks the original table has the same rank bound. Yet $`a=1`$ forces $`d\ge(1-\eta)^2q^l`$. This already gives the uniform obstruction at rank two for superlogarithmic duplicated words when the length allows enough blocks.

### Arbitrary profiles, even at rank one

For any integer $L$ partition the internal cut indices into consecutive windows of $L$ indices, dropping the shorter remainder. Choose a minimum-cost cut in each full window and denote the costs by $`p_i`$. The selected boundaries have gaps at most $`2L`$, including the gaps to the endpoints. Hence

```math
\sum_i p_i\ge A(\min(N,2L)).
```

Choose the odd or even windows with greater total cost. Each selected window of cuts $`j,\ldots,j+L-1`$ corresponds to a block of **letters** $`j,\ldots,j+L`$. Taking one parity ensures disjointness. Use independent activations with probabilities $`p_i`$ on those blocks and $`l=\lfloor L/2\rfloor`$. Any cut internal to a block admits a rank-one probability fit at cost $`p_i\le\alpha_t`$ by forcing just that block inactive, preserving the independent outside law. All other cuts are exact products. The resulting probability of some activation is at least

```math
a=1-\prod_{\rm selected}(1-p_i)
\ge 1-\exp\big(-A(\min(N,2L))/2\big).
```

For fixed $\eta$, take $`k=\lceil2\log(2/(1-\eta))\rceil`$ and $`L=\lfloor(S-1)/(2k)\rfloor`$. If $`L\ge2`$, then $`A(2kL)\gt1`$ and thinning implies $`A(2L)\gt k`$. Therefore $`a\ge(1+\eta)/2`$, yielding

```math
d\ge \frac{(1-\eta)^2}{4}q^{\lfloor L/2\rfloor}.
```

Smaller $L$ means $S$ is bounded in terms of $\eta$ and $`d\ge1`$ suffices for the claimed logarithmic estimate. This proves necessity for fixed tolerance.

For vanishing worst-case error, suppose one polynomial width bound $`d\le N^b`$ works eventually. Choose $`L=\lceil2(b+2)\log_q N\rceil`$. Then $`d/q^{\lfloor L/2\rfloor}\to0`$. The first-flag bound forces $`a\to0`$ for the independent activations above, hence $`A(2L)\to0`$. Increasing the constant in front of $`\log N`$ absorbs the rounding. Thus at the uniform borderline, one may choose a separate polynomial for each fixed error, but one polynomial need not work for all vanishing errors.

## Related criteria and scope

The upper argument consumes the probabilities and independent cut fits offline. There is no sample-access assumption and no claim about efficient learning. The lower bound applies to all simultaneous realizations of a nearby law. It allows arbitrary initial quantum memory states, time- and horizon-specific completely positive instruments, and any accounting of classical labels as orthogonal sectors included in $d$. The flags that select the hard block are part of the **output**. The decoder bound does not grant the competing generator a record of them. A deterministic or random external record available again later would count toward its memory.

The [prefix-space test](i20-synth-realization.md#rounding-unrelated-spaces) starts instead with a common density on enlarged sites with the required observed law and dimension-limited independent prefix projections. Its fixed-width estimate pays the square root of summed rejection. **The same worst-case spacing criterion** holds if the promises are rejection allowances $`\alpha_t`$ for that test at polynomial projection dimension. Retain the chosen projections and regard blocks as enlarged sites. The rounding proof gives TV at most the square root of the chosen sum at the blocked dimension. For fixed TV thin by $`\lceil1/\eta^2\rceil`$. One can sample the whole output block at its first site by the blocked instrument, storing both the resulting memory and the un-emitted classical string. This costs at most a factor $`q^L`$ for maximum retained gap $L$. For the matching lower bound take the canonical pure vector with entries $`\sqrt{P(x)}`$ in the independent activation example. At each internal cut that crosses block $i$, its squared overlap with the product vector for the forced-inactive law is exactly $`1-p_i`$. A one-dimensional prefix projection onto that product's left vector therefore loses at most $`p_i`$. The boundaries have zero loss. This statement compares worst-case classes. It does not require the canonical vector to have small tails whenever a particular law has a small generator.

[Verstraete and Cirac, Lemma 1](https://arxiv.org/pdf/cond-mat/0505140#page=4) bound error for one pure state by accumulated Schmidt tails. [Schuch, Wolf, Verstraete and Cirac, equation (6) and the product example on pages 3–4](https://arxiv.org/pdf/0705.0292#page=3) use repeated rare entangled components to obstruct pure matrix product state approximation. The construction here uses the related rare-duplication idea. The first-flag inequality is on the observed law and handles every candidate instrument sequence, with no choice of purification assumed. No priority claim is made.

## Checks

[Python](i20-rank-spacing.py) checks 3,280 profiles of lengths one through eight with costs from $`0,1/4,1`$, comparing the dynamic program with direct enumeration through length six. It tests thinning, alternating windows, and the uniform formula. On three five-letter blocks it verifies the corrected ranks and TV at every cut for single-location and independent activations. The active overlap bound is attained at $`K=4,d=1`$ by emitting independent copies from a fixed two-element subset. Exact forward computation of three-label block transitions of lengths one through eight verifies the storage bound including even block lengths.

[Lean](i20-rank-spacing.lean) checks the first-active Cauchy–Schwarz inequality from the mass, trace and decoding bounds and the parity choice (`Spacing.firstActive` and `windows`). Both report `propext`, `Classical.choice` and `Quot.sound`. The instrument reduction, spacing proof and grouping theorem are handwritten. Independent review of this result is open.

```sh
python3.13 -B metrics/information-dec20/i20-rank-spacing.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-spacing.lean)
```
