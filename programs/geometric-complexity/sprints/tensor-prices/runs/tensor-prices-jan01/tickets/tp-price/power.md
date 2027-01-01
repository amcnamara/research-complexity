# One fixed positive perturbation works at every power

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Regularization preserves an exponential numerical obstruction on the [Section 7 cube](../../../../TRANSFER.md), even along a sequence of tests with distinct unique optimizers. For arbitrary additions we give a cost implication on small crossed products and a ceiling on **all** probes with a prescribed uniform component. The two results separate strict positivity from a quantitative floor. Neither gives a new unrestricted bound on $B$.

## A weighted bound for all powers

Use the [optimized matrix price](square.md) $c$. Put $`c(0)=0`$ and

```math
 c_\infty(X)=\lim_{p\to\infty}c(X^{\otimes p})^{1/p}
           =\inf_{p\ge1}c(X^{\otimes p})^{1/p}.
```

Product covers give submultiplicativity and hence the limit. Taking a subsequence gives the power law $`c_\infty(X^{\otimes t})=c_\infty(X)^t`$. An exact decomposition provides a cover with weight one per term. Thus $`c_\infty(X)`$ lower bounds both asymptotic and one-copy nonnegative rank. Nonnegative left and right matrix multiplication preserve domination, rank at most one of each term and the covering inequality. Both prices are monotone under these operations, including restrictions and duplication, and invariant under positive row and column scaling.

Let $E$ be a nonempty set of positive cells, possibly just a small part of a matrix $X$. For $`e=(i,j)`$ and $`f=(k,l)`$ write

```math
 R(e,f)=\sqrt{\frac{X_{il}X_{kj}}{X_{ij}X_{kl}}}.
```

Choose a simple graph on $E$ with edge set $H$, weights $`0\le w_e\le1`$ of positive total $W$, and an upper bound $A$ on the weight of any independent set. For $`0\lt z\le1`$, put $`K=R^z`$ entrywise and $`U\ge\max K`$. Then

```math
 c_\infty(X)\ \ge\ \frac{W}{AU+\sum_{\{e,f\}\in H}K(e,f)} .                    \qquad (1)
```

This uses the largest geometric mean of crossed ratios. Either individual cross can be arbitrarily large if the other compensates.

**Proof.** For a dominated atom on power $p$, write $`s(x)`$ for its share at $`x\in E^p`$. The rank-one identity after exchanging the two whole column words implies that $`h(x)=s(x)^z\ge s(x)`$ satisfies

```math
 h(x)h(y)\le\left(b\prod_{j=1}^p K(x_j,y_j)\right)^2,\qquad b=1.
```

In fact for every nonnegative function satisfying this inequality at scale $`b\ge0`$, the sum of $h$ with product weights is at most $`b(AU+\sum_H K)^p`$. The empty word case follows by squaring. At a fixed suffix $x$ drop a lower endpoint of each edge according to the values $`h(e,x)`$, breaking ties arbitrarily. The survivors form an independent set. Since each weight is at most one,

```math
 \sum_e w_e h(e,x)\le A\max_e h(e,x)+
 \sum_{\{e,f\}\in H}\min(h(e,x),h(f,x)).
```

Apply induction to the maximum at scale $`bU`$, using the maximizing letters at both suffixes. Apply it to each minimum at scale $`bK(e,f)`$, taking letter $e$ at one suffix and $f$ at the other. Summing proves the assertion. Thus one atom contributes at most $`(AU+\sum_H K)^p`$ against total demand $`W^p`$. The same law $`(w/W)^{\otimes p}`$ works for all atoms. This proves (1) without assuming a product form for any atom.

### Direct cost implication

On the subset pairs of [Sections 6–8](../../../../TRANSFER.md) suppose a nonnegative table $Y$ has disjoint entries at least one, single hits at most $`\delta`$ and maximum $`L\ge1`$. Use all $`3^m`$ disjoint pairs as unit-weight cells, joining two if either cross is a single hit. An independent set is a valid set in [Kaibel–Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) (KW, established). Indeed its row and column projections avoid every single hit in their product. Hence $`A=2^m`$ suffices. There are fewer than $`9^m`$ edges, giving

```math
 c_\infty(Y)\ge \frac{3^m}{2^m L^z + 9^m(\delta L)^{z/2}} .          \qquad (2)
```

One may instead insert the actual pair ratios in (1), including zeros. If $Y$ is a product of $t$ separately pulled-back tables from the **same** $S$, including positive rescalings, it is a restriction with repetitions of $`S^{\otimes t}`$ up to scaling. Thus the root of order $t$ of (2) lower bounds $`c_\infty(S)`$ and the shared width $b$ in the sprint. For continuum tables take the supremum over finite subtables. The bound charges exact original factors and survives arbitrary correlations in a new factorization at every power. Relative to the one-copy dyadic bound this uniformity costs a stronger smallness condition when $L$ grows. No claim removes arbitrary adverse crossed ratios.

## Full-support cube, including changing optimizers

Use $`k=3r`$ labels and the cube vertices $`q_D`$ of [Section 6](../../../../TRANSFER.md). At a law with singleton vector $p$ the cube score is $`\sum_{i\in D}(2p_i-1)`$. We keep the entire cube. Its lift costs at most $`2k`$. We give two tests indexed by all subsets of $m$ free labels, $`m\ge3`$. Choose any integer $`\ell\ge1`$ and fix the same

```math
 \rho=2^{-12m\ell}
```

before taking **any** powers. Both tests use rows with at least $`\rho`$ times uniform mass on every mask.

* For $`r=m`$ start with the brief's $`m+1`$ equiprobable recipes at row $A$. The first takes exactly $A$ among the free labels and no pin. Recipe $i$ takes the pin and includes just free label $i$ if $`i\notin A`$, no free label otherwise. Fill uniformly to $m$ from $m$ dedicated fillers. The frequencies on free labels, the pin and fillers are $`1/(m+1),m/(m+1),(m-1)/(m+1)`$, respectively, independent of $A$.
* For $`r=2m`$ or $`2m+1`$, start with these same selections and append one label from each of $m$ fresh pairs, independently. Favor the first member if $`i\in A`$ and the second otherwise, with probability $`1/2+\rho`$. Include one further fixed label in the odd case. This fits within $k$.

Mix each resulting law with fraction $`\rho`$ of the uniform law on **all** masks of size $r$. Each old singleton frequency $p$ becomes $`(1-\rho)p+\rho/3`$. None equals one half, including the formerly tied fillers at $`m=3`$. In the second test every favored label stays above half and every unfavored one below. Denote the unique optimizing vertex at row $B$ by $`q(B)`$. The second test has $`2^m`$ distinct optimizing vertices. Each varying coefficient has absolute value at most $`3\rho`$, so the true deficit of $`q(B)`$ at row $A$ is at most $`6m\rho`$ and is strictly positive for $`A\ne B`$ there.

At column $B$ use $`q(B)`$ together with the mode $01$ word on the pin and $B$. For $`g(j)=(j-1)(j-2)/2`$ the pin recipes cost zero and the first recipe costs $`g(|A\cap B|)`$. The uniform word loss is at most $`m^2/2`$ since there are at most $`m+1`$ hits. Scale every row by $`(m+1)/(1-\rho)`$. The actual table on these rows and columns satisfies

```math
 0\lt Y_{AB},\qquad
 g(|A\cap B|)\le Y_{AB}\le g(|A\cap B|)+8m^3\rho\le m^2 .
```

Strict positivity follows already by avoiding the entire word in a uniform mask. The displayed error includes the full deficit, since $`2(m+1)(m^2/2+6m)\le8m^3`$. In (2) take $`z=1/\ell`$. The edge term is at most $`(9/64)^m\sqrt{8m^5}<1`$ for $`m\ge3`$ (check three and the decreasing ratio). Hence

```math
 b\ge c_\infty(Y)\ge\frac{(3/2)^m}{m^{2/\ell}+2^{-m}} .                \qquad (3)
```

Already $`\ell=1`$ gives exponential cost and $`\ell=m`$ retains the KW rate up to a factor tending to one. The positive subtable has support cost one and ordinary rank at most $`D+1`$ by its affine slack formula. On the full table restricted to full-support rows the support cost is at most $`1+2k`$ from one rectangle for all nontrivial word losses and the oriented cube deficits. Neither quantity accounts for (3). This also gives strictly positive matrices whose asymptotic nonnegative rank exceeds both ordinary rank and fractional support cover by exponential factors. Distinct winners do not show that changes of winner are necessary for hardness. Even the first test has a common winner.

### Scope against the two previous constructions

For the second test, the [layer guarantee](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) at `73eda8e451684e494278509b412b321342d633b1` does not apply even with its admissible background. Outside $h$ exceptional labels at least $`m-h`$ pairs remain intact. On their signed incidence differences the second moment matrix before adding uniform mass is $`(1-4\rho^2)I+vv^\top`$, where $`v_i=\pm2\rho`$. Thus the mixed moment on these differences dominates $`(1-\rho)(1-4\rho^2)I`$. A subtracted scaled background with constant pair disagreement outside the exceptions contributes $`dI`$ there by polarization. If at least two pairs remain, $d$ is at most the actual disagreement across any two of their labels from different pairs, at most $`1/2+2\rho^2+\rho`$, since the tail is a nonnegative law. The remaining moment therefore has rank at least $`m-h`$. This covers the uniform segments as well.

The [deletion guarantee](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) at `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e` implies uniqueness among mask representations by its successive subtractions. Here the full-support law admits small nonzero signed changes preserving moments, since the mask count exceeds the number of pair coordinates and these determine mass and singletons. These comparisons only place the rows outside the two guarantees. The bounds have been proved on the cube, with no claim against those actual alternative bodies.

## A uniform component sets a ceiling for every body

Suppose **every** tested row dominates $`\beta`$ times uniform on masks, $`0\lt\beta\le1`$. For any real $Q$ of lift cost $a$,

```math
 c_\infty(S_{\rm tested})\le c(S_{\rm tested})\le a+504/\beta .          \qquad (4)
```

Write $v$ for the number of marked labels of a word and $`d=s+1-t\in\{0,1,2\}`$. Its pure loss is $`g(j+d)`$ at $j$ hits. If $`v\ge3`$, then $`g(j+d)\ge(3/v)\binom j3`$ since at three or more hits $`g(j)=3\binom j3/j`$. Under uniform sampling each marked triple occurs with probability $`\binom r3/\binom{3r}3\ge1/84`$ for $`r\ge3`$, by comparing the three successive sampling ratios. Thus the mean is at least $`(v-1)(v-2)/168`$, while the maximum is at most $`v(v+1)/2`$, at most 504 times this lower bound. For $`v\le2`$ both zero and all hits have probability at least $`1/12`$ and convexity bounds the loss by the larger endpoint value.

One column-only atom equal to $`\beta`$ times this uniform mean is dominated by $M$ and at weight $`504/\beta`$ covers it. Add the at most $a$ exact terms of $T$ from lift duality. All terms are dominated by $S$, proving (4) without a bound on any coefficient of $Q$. This excludes a superpolynomial price with inverse-polynomial uniform component and polynomial $a$, even using arbitrary finite collections of such rows. Exact rank can still charge tiny terms. Choosing $`\beta`$ arbitrarily small after fixing $Q$ remains available.

## Evidence

[Power.lean](Power.lean) checks the weighted discard inequality and the complete induction for arbitrary kernels and nonnegative functions with the stated cross constraints. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The link from atoms, real powers, application of KW, lift costs and cube derivation are by hand. [cube.py](cube.py) uses rational arithmetic for 11,592 uniform moment cases and 32,640 entries, checking actual signs, heights, paid losses and constants. These are author checks. Priority and independent verification remain open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price
python3 -B "$d/cube.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Power.lean")
node graph/github_math.cjs "$d/power.md"
```
