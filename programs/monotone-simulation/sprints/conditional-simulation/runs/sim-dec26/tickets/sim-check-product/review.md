# Product sampling and a common list of colorings

**Confirmed for all three finite statements.** The small-bias failure probability is at most $`(\kappa\lambda)^h`$. At the stated palette size the probability of any failing choice of colors is at most $`2^{-g}`$. One fixed list of $`r+1`$ maps works for the given family. The successful entry can vary with the function.

**Scope and exposure.** I checked the 17 manifest hashes by `git show` for `sim-table-random` at `3015df3b7da373bc6068a767b588d880c5a05840`. The verdict covers [spread.md (1)–(3) and the proof via (4)–(6)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/spread.md) and [transfer.md (7)–(9) through the common list](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/transfer.md). It excludes the circuit interpretation, asymptotic choices and lower example.

I had substantial exposure to earlier sampling, entropy, threshold and restriction work through `sim-check-recounts`. Earlier searches could have shown related statements or hints. I had not deliberately verified these precise claims. Before disclosure I froze a test using bad sets with values close to the threshold, high overlap, forced cores and disjoint sets. For the color claim I tested the effect of choosing colors after seeing the map. Recovery preserved the initial freeze and the same pin.

## The exact claim

Let $`|U|=r\ge1`$, let $`T_p`$ include the elements of $U$ independently with probability $p$, and fix a decreasing $`F:2^U\to[0,1]`$. Use $`0\lt\alpha,\delta\le1`$ and an integer $`h\ge1`$. The premise is

```math
\mathbb E F(I\cup T_\alpha)\ge\delta
\quad\text{for every }I\subseteq U\text{ with }|I|\lt h .\qquad (1)
```

Put

```math
L=\lceil\log_2(r+1)\rceil,\qquad u=\lceil\log_2(4/\delta)\rceil,\qquad
n=4(L+u),\qquad \kappa=64n/\alpha .\qquad (2)
```

Then for all $`0\le\lambda\le1`$,

```math
\Pr[F(T_\lambda)\lt\delta/2]\le(\kappa\lambda)^h .\qquad (3)
```

The same function must meet every challenge. No joint success across challenges is needed. If $`h\gt r`$ then forcing $U$ gives $`F(U)\ge\delta`$. The same follows for $`\alpha=1`$. At $`\lambda=0`$ the empty set is safe by (1) and monotonicity. When $`\kappa\lambda\ge1`$ the bound is automatic.

## Independent check using covers

Let $`\mathcal B=\{S:F(S)\lt\delta/2\}`$, an upward-closed family. For any allowed $I$ let $`p_I`$ be the probability of avoiding $`\mathcal B`$ after forcing $I$ and sampling at rate $`\alpha`$. Bounding $F$ by one on success and by $`\delta/2`$ on failure gives

```math
\delta\le p_I+(1-p_I)\delta/2,\qquad p_I\ge\frac{\delta}{2-\delta}\gt\delta/4 .
```

This is the adverse two-value test in the freeze. Even placing the failure values arbitrarily close to the cutoff cannot evade this constraint.

Set $`q=1/\kappa`$. Consider the residual family $`\mathcal H_I=\{X\subseteq U\setminus I:I\cup X\in\mathcal B\}`$. It excludes the empty set by (1). If nonempty, it has maximum set size $`1\le d\le r`$. I used [Bell, Theorem 3 and Definition 1, EJC 30(2), 2023](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v30i2p25/pdf/#page=2), also checked at [v2, 5 May 2023](https://arxiv.org/pdf/2210.03691v2#page=2). If this family were not $q$-small, the probability of containing a member would exceed $`1-\delta/4`$ at rate

```math
48q\log_2(4d/\delta)\le48q(L+u)=3\alpha/16\le\alpha .
```

By monotonicity the avoidance probability at rate $`\alpha`$ would be below $`\delta/4`$. Thus every nonempty residual family has a cover $`\mathcal C_I`$ in which each residual member contains some $`A\in\mathcal C_I`$ and $`\sum_{A\in\mathcal C_I}q^{|A|}\le1/2`$. In particular every cover set is nonempty and uses only labels outside $I$.

Start with the empty set as a single node. Until a node $I$ reaches size $h$, discard it if its residual family is empty, otherwise replace it by all $`I\cup A`$ with $`A\in\mathcal C_I`$. Any bad set containing the node still contains a child. The sum of $`q^{|I|}`$ over live nodes cannot increase, even with repetitions, and every step down the tree strictly increases size. Terminal nodes cover every bad set, have size at least $h$ and have total weight at most one. For $`\lambda\le q`$ the union bound gives

```math
\Pr[T_\lambda\in\mathcal B]
\le\sum_{\text{terminal }I}\lambda^{|I|}
\le(\lambda/q)^h\sum_{\text{terminal }I}q^{|I|}
\le(\kappa\lambda)^h .
```

This argument checks (3) independently of the selected core and the successive exposures. Bell's theorem is a published comparison. The Lean verification below derives (3) directly from the finite hypotheses.

## Audit of the pinned argument

Suppose (3) fails in the nontrivial range. Put $`a(I)=\Pr[I\subseteq T_\lambda,\ T_\lambda\in\mathcal B]`$. For a maximizer of $`\kappa^{|I|}a(I)`$, comparison with the empty set and the product probability for a prescribed subset give

```math
(\kappa\lambda)^h\lt a(\varnothing)\le\kappa^{|I|}a(I)
\le(\kappa\lambda)^{|I|}.
```

Hence $`|I|\lt h`$ and $`a(I)\gt0`$. Condition the bad draw on containing this $I$ and delete $I$. For disjoint $J$ the remaining mass of sets containing $J$ is $`a(I\cup J)/a(I)\le\kappa^{-|J|}`$. For $J$ meeting $I$ this mass is zero. This proves the spread property (4), even for ties among maximizers. Conditioning on a single maximizer suffices.

### Decoding and the loss in one round

Expose independent product sets of rate $`b=\alpha/n`$. Before an exposure, fix the surviving sets with their **absolute** masses. Each has size at most $R$ and, together with the previous exposures, contains an original residual witness. For each surviving $X$ choose a minimum-size $`D=Y\setminus W\subseteq X`$ with $Y$ in the current support and $W$ the new exposure. The choice $`Y=X`$ is feasible. Keeping $D$ preserves the witness invariant through $Y$. Moving mass to subsets and discarding some indices preserves all upper bounds on mass containing a prescribed subset.

The delicate count concerns multiple possible sources $X$ of the same fragment. For $`Z=W\cup D`$ choose a single supported $`Y_0\subseteq Z`$ from the state before the draw, as a function of $Z$. There is one because $`Y\subseteq Z`$. Then $`Y_0\setminus W\subseteq D\subseteq X`$. Minimality and finiteness force $`Y_0\setminus W=D`$. Consequently $`D\subseteq Y_0`$ and $`W=Z\setminus D`$.

Given $Z$ and $`j=|D|`$, at most $`\binom Rj`$ fragments can occur. For each fragment the sum of the source masses is at most $`\kappa^{-j}`$, regardless of collisions. The probability ratio of $W$ to $Z$ is $`((1-b)/b)^j`$. Thus the expected proposed loss at $`R\gt0`$ is bounded by

```math
\sum_{j\gt R/2}\binom Rj\left(\frac{1-b}{b\kappa}\right)^j
\le 2^R\,64^{-R/2}=4^{-R} .\qquad (5)
```

The Lean count multiplies each discarded term by $`8^R`$ and uses $`8^R\le64^j=(b\kappa)^j`$. Summing over all subsets of $`Y_0`$ then costs at most $`2^R`$. This checks the same constant without grouping by fragment size.

### Repeated exposures

At proposed loss at most $`2\cdot4^{-R}`$, accept the update and replace $R$ by $`\lfloor R/2\rfloor`$. Otherwise use the old sets and masses. The extra exposed positions cannot invalidate a witness. Each positive level can cost mass only once, so total loss is at most $`2\sum_{j\ge1}4^{-j}=2/3`$. Conditional on any past, (5) gives acceptance probability at least one half. At zero count further rounds as successes. If $K$ counts successes after $n$ rounds, the conditional multiplier for $`2^{-K}`$ is at most $`3/4`$. After $L$ halvings $`\lfloor r/2^L\rfloor=0`$ and positive mass remains. This verifies the parent's tail estimate

```math
\Pr[K\lt L]\le2^L(3/4)^n
\le2^L(1/2)^{L+u}=2^{-u}\le\delta/4 .\qquad (6)
```

I independently proved a recurrence on the number of **remaining** draws. Maintain mass strictly above $`A_R=(2/3)(1-4^{-R})`$. This holds initially, and $`A_{\lfloor R/2\rfloor}+2\cdot4^{-R}\le A_R`$ for positive $R$. After $d$ further draws the conditional probability of missing every witness is at most $`R(3/4)^d`$. At zero size a witness is already present. At positive size and no draws the bound is at least one. In the inductive step acceptance reduces the size bound at least by half, while refusal leaves it unchanged. The weighted bound contracts by a factor at most $`3/4`$. No independence of the acceptance decisions enters.

The union of the independent rounds has independent coordinates with common inclusion probability $`1-(1-b)^n\le nb=\alpha`$. Monotonicity gives the same miss bound for a rate-$`\alpha`$ draw. The formal comparison also verifies the atom probabilities by induction over subsets from the probabilities of lying inside each prescribed set. Containment of a residual witness makes $`I\cup T_\alpha`$ bad. Its expectation is therefore at most $`\delta/2+\delta/4\lt\delta`$, contradicting (1).

## Choosing colors after seeing the map

For (7) only the finite substitution $`t=s+1`$, $`h=g+t`$ and the resulting hypothesis for all $`|I|\le g+s`$ enter. The argument applies to every $`g,t\ge1`$ and all the permitted rates and means. Choose

```math
B=\left\lceil g\kappa(2e\kappa)^{g/t}\right\rceil,\qquad
\lambda=g/B .\qquad (8)
```

Here $`B\ge g`$. For each fixed $g$-element set $J$ of colors and each $`S\subseteq U`$, exactly $`g^{|S|}(B-g)^{r-|S|}`$ of the $`B^r`$ maps have $`c^{-1}(J)=S`$. This is the product law, including unused colors. Any smaller failing set extends to one of size $g$ since adding colors only enlarges the preimage. A choice made after the draw is therefore covered by the union over all fixed $g$-sets.

The binomial theorem gives $`\binom Bg\lambda^g\le(1+\lambda)^B\le e^g`$. The ceiling in (8) gives $`(2e\kappa)^g(\kappa\lambda)^t\le1`$. With (3),

```math
\Pr[\exists J,\ |J|\le g,\ F(c^{-1}(J))\lt\delta/2]
\le\binom Bg(\kappa\lambda)^{g+t}
\le(e\kappa)^g(\kappa\lambda)^t\le2^{-g} .\qquad (9)
```

The events for different color sets can overlap. Only the union bound is used. The coarser count $`(B+1)^g`$ in (8) also bounds the number of choices by padding a sorted list of colors with zeros. The probability calculation uses the sharper count.

For any fixed family of at most $`2^r`$ functions with the same parameters, draw $`r+1`$ maps independently. The probability that some function fails for **all** maps is at most $`2^{r-g(r+1)}\le1/2`$. Thus one list exists in the order

```math
\exists(c_1,\ldots,c_{r+1})\quad\forall F\quad\exists i\quad
\forall J\subseteq[B],\quad |J|\le g\ \Longrightarrow\ F(c_i^{-1}(J))\ge\delta/2 .
```

The successful index is chosen before the color set. The formal proof counts rejected lists directly using the integer form of (9).

## Evidence and replay

The five new Lean files and three pinned imports verify all three finite statements with the displayed parameters. I used the pinned maximization, fragment decoding, thinning and arithmetic lemmas. The recurrence and product calculations are independent checks of steps previously given by hand.

| Evidence | Coverage |
| --- | --- |
| [Loss.lean](Loss.lean) | Normalization of the Bernoulli masses and the finite sum over all fragment encodings, including repeated residuals. |
| [Containment.lean](Containment.lean) | Existence of the chosen fragments, the reserve inequality and induction on future draws, using [Fragment.lean](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/Fragment.lean). |
| [Product.lean](Product.lean) | Subset and superset probabilities, identification of the full law, union of two exposures and comparison with one draw. |
| [Failure.lean](Failure.lean) | `ProductCheck.productBound` proves (3) for the binary ceilings in (2) using [Core.lean](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/Core.lean). |
| [ColourLaw.lean](ColourLaw.lean) | `fixedLaw`, `price`, `mapBound` and `common` prove the uniform preimage law, the exact real power and ceiling in (8), the failure count and the common list. Uses `cancel` in [Simultaneous.lean](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/Simultaneous.lean). |

The formal model uses a finite type of labels, finite subsets, real-valued antitone functions bounded above by one and exact finite sums. Nonnegativity of the function is unnecessary in the proof. Map probabilities are integer counts divided by the cardinality of the full function type. The final theorem gives existence. It requires no rule for finding the maps. Lean 4.19.0 with `--trust=0` and fatal warnings reports only `propext`, `Classical.choice` and `Quot.sound` for the main declarations.

[adverse.py](adverse.py) is a separate finite test. It exhausts the 7,581 upward-closed families on five labels. For each challenge size it computes the smallest avoidance probability $p$ among all forced sets at the specified rate. For nonempty families with positive avoidance, it takes $`\delta=(1-2^{-20})\,2p/(1+p)`$, assigns $`(1-2^{-20})\delta/2`$ on failure and one elsewhere, and explicitly checks the mean. It checked 47,889 admissible choices and 239,445 product probabilities including both endpoint rates and a point just below $`1/\kappa`$.

Two larger examples test very different forced sets at $`\alpha=1/2`$ and $`\lambda=1/(4\kappa)`$.

* For failure requiring all eleven common labels and any of 2,048 further labels, take $`h=12`$ and $`\delta=2^{-2048}`$. Forcing the entire core gives equality in (1) for the zero-one success function. Omitting a core label leaves avoidance probability at least one half.
* For failure on completing any of 16,384 disjoint twelve-element blocks, take $`h=12`$ and $`\delta=1/128`$. Concentrating all eleven forced positions in one block minimizes avoidance. The test checks the pairwise merge inequality and the resulting minimum exactly. Here $`r=196608`$, $`\kappa=13824`$ and $`\binom rh\gt\kappa^h`$, so counting all $h$-sets would not certify (3).

For the colors the probe groups maps by the 52 partitions of five labels and multiplies each partition with $d$ nonempty classes by $`B!/(B-d)!`$. This counts even multiply witnessed failures once. It checked 9,903 family and parameter combinations, of which 9,893 had nonzero failure probability. Rational bounds on the series for $e$ certified the same palette ceiling from both sides. Extra rounding checks include $`(g,t)=(1,64)`$ and $`(16,1)`$.

Run at the repository root with a built Mathlib project at revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The [runner](check.sh) checks hashes of the pinned inputs, replays the relevant parent probes and compiles all eight proof modules in a temporary directory. The parent probes reproduced 697,316 fragment decodings, 6,642 loss checks, 5,120 retry bounds and 19,800 colorings, including 8,726 with overlapping failures.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-product
sh "$dir/check.sh" ../math
python3 -B "$dir/adverse.py"
```

## Attribution and decision

[Park and Pham v2, Section 2 and Lemma 2.1](https://arxiv.org/pdf/2203.17207v2#page=5) give the minimum-fragment counting method. [Frankston, Kahn, Narayanan and Park v2, Theorem 1.6](https://arxiv.org/pdf/1910.13433v2#page=3) uses fixed-size sampling. [Rao v2, Lemma 4](https://arxiv.org/pdf/1909.04774v2#page=2) includes adjustable failure probability for uniform set sizes. [Mossel, Niles-Weed, Sun and Zadik v2, Theorem 1.2](https://arxiv.org/pdf/2209.11347v2#page=2) gives product containment with constant success for a spread law. Bell's [published Theorem 3](https://doi.org/10.37236/11600) supplies the variable error and explicit constant for the cover proof above. I make no novelty claim for these methods.

I searched program records, history and public sources after the freeze for spread measures, minimum fragments, biased failures, covers, sunflowers and expectation thresholds. I checked title, reference and citation matches including the preprint and journal identifiers for Bell, Park–Pham, Rao and Frankston et al. The local index included S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv through July 2026. Local history and some vectors were stale. Some journal identifiers, including Rao's, had no S2AG match. The search is incomplete and priority remains open.

**Decision for `reuse`.** Accept the finite probability and list steps. The premise requires one function for all challenges, and a family fixed before the map draws. Whether a proposed representation supplies those functions and satisfies the common premise remains a separate question.
