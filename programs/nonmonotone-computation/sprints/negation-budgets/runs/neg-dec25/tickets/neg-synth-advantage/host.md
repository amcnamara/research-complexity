# What changes on the two actual EVEN allocations

Keep [HOST's allocations](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md) and [the global rank question](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/result.md). Fix $`c\ge1`$. For each large length $N$ let

```math
\ell=\log_2 N,\quad L=\lfloor\ell\rfloor,\quad r=\lfloor\log_2 L\rfloor,\quad
p=L-r-c,\quad K=2^p,\quad M=2^{L-c}-1 .
```

The target is EVEN on the disjoint union, with every edge essential. The initial cost is $`N^2`$ with $L-c$ NOTs. Count HOST's two shared constants if needed, adding at most two gates to the translations.

**Unrestricted decision.** A polynomial-mean external law with at most one NOT per draw and pointwise signed advantage $`(K+1)/K^2`$ on the **whole larger allocation** is equivalent to the desired polynomial redesign at $p$ NOTs, by [the calibration](calibration.md). The same holds internally with $2p+1$ fair inputs. This includes the anchor choice. The positive evaluator with supplied marks in the global result does not give that law. Its impossibility tests concern particular shared observations or interfaces and leave arbitrary one-NOT draws open. A positive result at a smaller unspecified coefficient on just this family can miss the retained budget. The [amplification by changing length](universal.md) requires a universal guarantee.

The following guarded comparison gives a more local missing premise. It does **not** require any hardness for EVEN.

## A test on a single additional seed

Let $A$ be the largest $`2^i(L+1)`$ with $`A^3\le N`$. There are $`T=\lfloor M/(2A)\rfloor=\Theta_c(N/A)`$ **additional** copies of the $A$-edge seed in the larger allocation. In particular $`A=\Theta(N^{1/3})`$ and $`\log_2 A\sim\ell/3`$. Fix $`q\ge1`$ as an integer bound on guard query depth, independently of the source NOT count. Use the [internal residual convention](selector.md). Prescribe any tape cap $`H\ge128\ell`$ and put $`s_H=\min(\sqrt H,\ell)`$. The following assertions are equivalent, with all parameters fixed before length.

1. On one $A$-edge seed there is a nonnegative weighted sum $S$ of increasing Boolean functions of decision-tree depth at most $q$, with sum of weights at most one. On each closed interval in $S$ of length at most $`\alpha\log_2 A/A`$, a positive circuit agrees with the seed on all points in the interval. The score is **common** across intervals. The circuits can vary with the interval. One polynomial cap and some fixed $`\alpha\gt0`$ work at every large $N$.
2. The larger allocation admits one-NOT external laws of polynomial mean cost with guards of depth at most $q$ and signed advantage at least $`\lambda\ell/N`$ for some fixed $`\lambda\gt0`$.
3. The larger allocation admits polynomial internal one-NOT circuits of the same residual depth with at most $H$ fair inputs and signed advantage at least $`\lambda' s_H/N`$ for some fixed $`\lambda'\gt0`$.

For $q=1$ the score in 1 is just a weighted edge count up to an additive constant. Only the lengths $A$ selected by the allocation are tested. The comparisons work length by length, and also with **every fixed** positive coefficient throughout, allowing separate polynomial degrees. Coefficients can change by factors depending on the fixed parameters. No inference identifies one particular coefficient in this test with the precise crossing for $p$.

### Choosing a copy

In 2 let the total mass under consideration be one. In 3 freeze the coins and set aside all heavy labels of [(16)](entropy.md#entropy-of-the-residual-guard). At most $`2^q\sqrt N=o(T)`$ additional copies meet their supports. The remaining label mass is at most $`2^{q+1}s_H/\ell`$. In either case a guard depends on fewer than $`2^q`$ coordinates. Sum, over copies untouched by the set-aside labels, the probability that the guard depends on at least one of the copy's coordinates. Some such copy has this probability at most

```math
b=O_q(1/T)\quad\text{in 2},\qquad
b=O_q(s_H/(T\ell))\quad\text{in 3}.
```

Fix every other edge high. The answer on this restriction is the one seed. If the actual probability is zero the mean guard is constant and take $S=0$. Otherwise normalize the mean of the touching guards by their mass, obtaining a score $S$ as in 1. On the restriction the mean guard is a constant plus that mass times $S$. Consequently a sufficiently small constant times the advantage coefficient can be used for $`\alpha`$. On an interval of length $`\alpha\log_2 A/A`$ the variation of the guard mean is then at most half the promised advantage. Count guard plus output on a polynomial sample as in [comparison extraction](middle.md#extracting-one-positive-comparison). The empirical means can be made accurate to an eighth of the advantage on **all** seed words at once. A positive threshold works on the interval. The sample and the cap can be common to all intervals. This proves 1 from either law.

### Building votes for the private AND

Here is the accounting for the reverse direction. A component with answer $f$ and an integer score $W$ counting $U$ positive feature bits has a list of length $2U+D$ containing exactly $U+D f$ ones if there is positive agreement on each span of $D$ consecutive integer scores. For endpoints $`0\le j\lt U+D`$ clip the corresponding interval answer below $j-D+1$ and above $j$ by counting the features. The positive votes total $W+D f$. Add one negated vote per feature. Each draw then uses at most one NOT, on a single feature. This is [the sliding calculation](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md#from-bands-to-votes) with multiplicities.

For a group of such lists with parameters $`U_i,D_i`$, each $`D_i\ge D`$, put $`U=\sum U_i,V=\sum D_i`$. Append $V-D$ **zeros**. The combined length is $2U+2V-D$. It has $U+V$ ones when all components accept and at most $U+V-D$ otherwise. The signed count for AND is thus at least $D$. Repetitions multiply both parameters.

**The control.** On the control allocation alone one can take any $`D=\lceil RL\rceil`$ with fixed $`R\ge1`$, at list length at most $`\varepsilon N`$ for any fixed $`\varepsilon\gt0`$. Indeed group the isolated pairs and indices below a sufficiently large fixed $`j\ge3`$ into a single positive circuit by truth tables for the small seeds. Use $D$ copies of this vote. At index $`i\ge j`$ take HOST's [interval circuits](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md#a-genuine-retained-upper-bound-for-the-control) on weights of the $`e_i=2^i(L+1)`$ bits with width $`D_i=\lfloor(L+1)/(i+1)\rfloor`$. The clearing construction there works at every starting point. Repeat the sliding list $`\lceil D/D_i\rceil=O_R(i+1)`$ times per copy. Since $`t_i e_i\le M/2^{i+2}`$ and $`D_i\le e_i`$, the combined length is at most

```math
D+O_R\left(N\sum_{i\ge j}(i+1)/2^i\right).
```

Choose $j$ once for the desired bound. The control also satisfies the internal upper bounds in [the tape comparison](tapes.md#spending-the-coins), including the near-threshold antichain case. These use just the small linear list and its signed count.

**Adding the large seeds.** Use $D=N$ for the combined list. Treat the whole control part by the preceding construction with $`\varepsilon=1`$ and repeat its list $`\lceil N/\lceil RL\rceil\rceil`$ times. Its signed gap is at least $N$, but it need not have a fixed number of ones on false inputs. To combine it with the new lists use its **exact** all-accept count and its **guaranteed** drop on rejection. Equivalently, repeat the component lists before appending the zeros and apply the AND calculation once at the end. This costs $`O(N^2/(R L))`$ votes eventually for any fixed $R$.

Put $`\Delta=\alpha\log_2 A/A`$. In the score of 1 use constant zero for missing probability mass. Take $`U_0=\lceil 4D/\Delta\rceil`$ independent feature draws and fix a list with empirical mean within $`\Delta/8`$ of $S$ at every seed word. The bounded sum estimate gives failure probability at most $`2^{A+1}\exp(-U_0\Delta^2/32)\lt1`$ eventually, since $`N\ge A^3`$. Each feature can be computed by a positive truth table of constant cost depending only on $q$. On $D$ consecutive values of the resulting integer count, true scores differ by at most $`D/U_0+\Delta/4\le\Delta/2`$. Thus 1 gives the positive agreement required for that list. Its clip uses a polynomial counting table. Do this for each additional copy.

The total number of entries including the final zeros is

```math
O\left(\frac{N^2}{R L}\right)+O_c\left(\frac{N^2}{\alpha\ell}\right).
```

The constants here need not grow with $R$ or $`\alpha`$. Each entry has polynomial cost, with degree allowed to depend on both. This proves 2 with a positive coefficient, arbitrarily large if $`\alpha`$ and $R$ can be taken arbitrarily large. For 3 apply [(14)](selector.md) with an even pool just below $`\min(H/2,\ell^2)`$. The selector parameter $h$ is at most $`2\ell+O(1)`$, and its extra $2b+1$ bits are at most $`2\ell+O(\log\ell)`$ for fixed choices. This proves 3 within the cap.

## What is conditional on the actual EVEN lower bound

The common groups of **both** allocations at fixed $i$ have $`e_i/\ell\to2^i`$, $`t_i=\Theta_{i,c}(N/\ell)`$ and $`t_i e_i=\Theta_{i,c}(N)`$. Under [HOST's precise exponential EVEN premise](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md#common-graph-and-two-choices) the two lower bounds in [the tape comparison](tapes.md) therefore apply unchanged. For the strict bound select one of these groups with $i$ large enough for the proposed output degree, and set outside edges high. The restricted-size argument applies to one seed in it. For the quantitative bound discard ballots touched by heavy labels by setting them high and use the AND quota on the others. Width is at least $`t_i/2`$ at the sampled positive cut cost by the same disjoint quota theorem. This deduction requires exponential monotone size for the specified **EVEN** seeds. A separate perfect matching assertion alone would not justify it.

The lower tests are therefore common to both allocations, and the control attains them. What remains for the larger allocation in the bounded-depth comparison is precisely the interval premise in 1. In the unrestricted comparison it is still the whole-bit law at the calibrated threshold or an equivalent global score. The guarded lower bounds do not refute either premise.
