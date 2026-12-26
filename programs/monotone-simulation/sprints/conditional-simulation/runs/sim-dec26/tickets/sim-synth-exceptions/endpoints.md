# Two spoiled endpoints suffice for positive simulation

We combine [the common projection](projection.md) with the earlier [endpoint argument](https://github.com/amcnamara/research-complexity/blob/aa104bf859645c6d4aa6ebab100ad6eb6e89bcae/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/transfer.md#the-input-needed-from-the-existing-projection). Throughout, use binary AND and OR, charge every unary NOT including at inputs, and allow free constants, wires and fan-out. The output is one bit. All circuits are nonuniform with unrestricted depth.

## The two promises

Let $`N=\binom v2`$, $`k=\lceil v/2\rceil`$. Take any two central weights $`w_-\le w_+`$. They may coincide. Put $`H_*=w_+-w_-+1`$. For the **same** finite input-independent law of mean size $S$ require success at least $`(1+\gamma)/2`$ on

* every HALF-CLIQUE yes word at $`w_-`$ except for a fixed set of size $`E_-`$, and
* every no word at $`w_+`$ except for a fixed set of size $`E_+`$.

Keep LIMIT's guard hypothesis. A draw is positive or its only NOT negates the AND of two distinct edge inputs. If $`\mu`$ is the total guarded probability, require

```math
\varepsilon=\gamma-2\mu(w_+-w_-)/N\gt0 .
\qquad (17)
```

No guarantee is required on the interior. One law on scattered central weights with the stated bias off common exceptional sets at each weight gives these two promises at the extremes. Using a subpair is also legitimate, with its own full span in (17).

**Conclusion.** For any compatibility core of initial order $`u_0=a_0+z`$ as in (1), the following finite test suffices for an exact positive simulation on **any** consecutive block of at most $`H_*`$ source weights in $`[0,r]`$. In particular this applies to every increasing $r$-bit source of ordinary size $s$ with $`4s+2r+2`$ within the order bound. Use one circuit per requested interval. With $`D=\lceil128(r+1)/\varepsilon^2\rceil`$, its size is

```math
O(D(S+1)+D^2).
\qquad (18)
```

For a successful deterministic positive circuit of size $S$ one can simply keep size $S$.

## One order, two comparisons, a fixed substitution

Use the notation of [the finite test](projection.md#core-offsets-and-an-exact-inequality), including $m$ balanced permutations. Require $`C+r\le w_-\le w_+\le C+J`$. In (3) use $`T=w_+-C`$ and either placement row. Test

```math
P_h+\frac{m}{L}\sum_{\sigma\in\{-,+\}}
E_\sigma\max_{0\le y\le r}\binom J{w_\sigma-C-y}^{-1}\lt1 .
\qquad (19)
```

Indeed, at source weight $y$ take the proof prefixes $`i_\pm(y)=w_\pm-C-y`$ of a single order. They need not increase with $y$. The largest prefix tested for danger contains all of them. After undoing a supported permutation, a safe exceptional hit determines the core set as before, including on no words. Its optional positions then give the prefix set and **its size**. Thus the exceptional word can be hit at only one source weight for this placement and permutation. This gives the maximum in (19), without a sum over input weights or source words. A single safe order exists avoiding every required exception. The argument of [rates (8)–(12)](rates.md#uniform-estimates-and-proof) applies unchanged since $`C+y`$ satisfies the same two bounds as $`C+\ell+i`$. Both the yes-relative bound (8) and the fixed-gap bound (9) suffice at just these two endpoints.

Write $`X_j(x)`$ for the projected word with the first $j$ optional edges high. Keep the guard score on its **original** inputs. At the lower proof prefix on a source yes its expectation is at least $`(1+\gamma)/2+2\mu w_-/N`$. At the upper proof prefix on a no it is at most $`(1-\gamma)/2+2\mu w_+/N`$. These probabilities refer to the balanced law. All supported permutations are good on the promised words. The difference is (17).

The sampling and total cost estimates of [the positive conversion](projection.md#from-the-clean-image-to-positive-gates) use at most $`2^r`$ tests here, one per source input, with one fixed list of $D$ votes. Thresholding gives a single positive circuit $G$ on graph inputs satisfying both one-sided requirements on those test words. For a deterministic positive circuit use just the identity and $G$ equal to that circuit. This choice costs no sampling.

Given a desired source block starting at $`\ell`$, take **one** prefix length $`j=w_--C-\ell`$. For every word with $`\ell\le y=|x|\le\ell+H_*-1`$,

```math
i_-(y)\le j\le i_+(y),\qquad
X_{i_-(y)}(x)\le X_j(x)\le X_{i_+(y)}(x).
\qquad (20)
```

Monotonicity of $G$ propagates acceptance from the left or rejection from the right as needed. Substituting $`X_j`$ uses just constants and wires. In particular neither of the decreasing proof prefixes is evaluated inside the circuit. The same $G$ and order even suffice for all starting weights with a different fixed prefix per start. This proves (18). Separate laws for the two ends could constantly accept and constantly reject, so they would not suffice.

## A quantitative obstruction at the same scale

Use the [sparse matching premise, (3)](https://github.com/amcnamara/research-complexity/blob/52886880b8b6d04e0892db7ddfc3bb50532a714f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise), namely a degree-three host on $h$ vertices per shore whose selected-edge matching bit has positive size greater than $`2^{\lfloor3h/c_*\rfloor}`$ for every sufficiently large $h$, for one absolute $`c_*`$. Ignoring dummy input slots preserves this lower bound. A host at these lengths must admit a perfect matching, so the actual edge count $l$ satisfies $`h\le l\le3h`$. This is the only external hardness premise in this section.

For either zero count take its log ratio as $`+\infty`$. Define

```math
R_*=\max\left(0,\ \min_{\sigma\in\{-,+\}}
\frac{\log(Y_{w_\sigma}/E_\sigma)}v\right).
```

Then (17) implies

```math
\min\{H_*,v,R_*\}=O\left(\log(S+2)+\log(1/\varepsilon)\right).
\qquad (21)
```

To see this, use the constants of (8) and take

```math
h=\min\left\{\left\lfloor\frac{H_*-1}{3}\right\rfloor,
\left\lfloor\frac{\alpha_0 v}{8}\right\rfloor,
\left\lfloor\frac{R_*}{8B}\right\rfloor\right\},
```

omitting any infinite term. Below the seed threshold (21) follows by increasing the constant. Otherwise use one part per left row, one vertex per actual edge of that row, and a singleton anchor. Join vertices across rows when their right endpoints differ. Their anchor edges carry the $`r=l`$ input flags. A transversal tests exactly the matching bit. The initial order is $`u_0=l+1\le3h+1`$, so $`u_0\le\alpha_0 v`$ and $`B(u_0+1)\le R_*`$. Also $`r+1\le H_*`$. Thus (18) gives a positive circuit on the **entire** seed cube. Comparing with the lower bound gives

```math
h=O\left(\log(S+2)+\log(1/\varepsilon)+\log(h+1)\right).
```

Absorb the last term for large $h$. This proves (21) with a constant independent of lengths, endpoints and laws. No ordinary-size assumption for HALF-CLIQUE or the seed was needed.

**Sharpness with the degree fixed first.** If $`S\le N^A`$ and $`\varepsilon\ge N^{-A}`$, then for a constant $`C_A`$, whenever $`H_*\gt C_A\log N`$ some endpoint must have

```math
E_\sigma\ge Y_{w_\sigma}\,2^{-C_A v\log N}.
\qquad (22)
```

This applies even to **two** distant weights. In particular the fixed entropy gap (9) forces the span plus one to be logarithmic. Conversely [the all-yes-preserving control](control.md) gives, for each fixed $`L\gt0`$, a polynomial degree and a single positive circuit with zero missed yes words and at most $`Y_w2^{-Lv\log v}`$ false positives per central weight. Thus on superlogarithmic spans the maximum achievable minimum log ratio is of order $`v\log v`$ for each sufficiently large fixed degree. Here $`\log N=2\log v+O(1)`$. The constants need not match. No fixed coefficient in that error budget suffices to rule out **all** polynomial degrees. The construction even meets both answer requirements at every central weight outside its fixed exceptions.

The failure of a general polynomial transfer with those larger allowances can also be read literally for small ordinary sources. For example take a central pair separated by $`\lceil(\log N)^2\rceil`$, the control at any prescribed fixed $L$, and the seed above at $`h=\lfloor(\log N)^2/4\rfloor`$. It has [polynomial ordinary size in the side length](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#external-inputs), hence $`4s+2r+2=o(v)`$, and its full cube fits. A polynomial exact positive conclusion in $N$ contradicts the seed bound. In contrast (21) does not refute a logarithmic span with a sufficiently high polynomial degree.

## Finite checks

Run `python3 -B endpoints.py` in this directory with [fill.py](fill.py) alongside. The [endpoint check](endpoints.py) uses nine vertices and two weights 16 and 19. Six core vertices include a choice of two alternatives. The three flags give the source $`x_0\lor(x_1\land x_2)`$. There are 36 relabellings balancing both incident loads, and one forbidden word at either end. In (19) the three terms are $`514/969`$, $`6/35`$ and $`4/2261`$. Exactly 69,735 of 203,490 maximal prefix sets fail the danger test. A separate reproducible sample of 1,024 orders gives 715 safe, of which 14 have forbidden hits, leaving 701 common orders for all four source weights. The check covers 205,920 labelled endpoint rows and 46,967 monotone cut comparisons. It checks the finite comparison independent of whether a given score law exists.

The older [Shift.lean](https://github.com/amcnamara/research-complexity/blob/aa104bf859645c6d4aa6ebab100ad6eb6e89bcae/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/Shift.lean#L145-L175) lemmas `sandwich` and `fixed_fill` apply to (20) on the restricted prefix domain up to $`T=w_+-C`$. [Clean.lean](Clean.lean) applies to the common-choice and cleared score inequalities. Their hypotheses here, the probabilistic and circuit arguments, and (21)–(22) are hand deductions. The coverage of the external matching input is separate.
