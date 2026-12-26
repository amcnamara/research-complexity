# When SHARE can use a bounded number of fair bits

**SYNTH · reuse · candidate consequence.** Use the [scalar circuit models](models.md). Fix a rational threshold $p=a/t$ in lowest terms with $`1/2\lt p\le1`$, and a positive NOT cap $q$. The question is universal over data lengths, targets and finite external laws. The required internal size from per-draw size $s$ is at most $`(n+1)^{O(1)}(s+1)`$ up to a constant, with the NOT cap unchanged. The exponent is independent of $s$. We ask for the same pointwise threshold.

**Decision for SHARE.** Write $c/d=2p-1$ in lowest terms and $`b=2^q-1`$. A constant number of independent fair inputs, depending just on $p,q$, suffices if and only if

```math
p\ \text{is dyadic}\quad\text{or}\quad c\nmid b. \qquad (1)
```

For arbitrary scalar targets the obstruction when (1) fails holds at **every size**. For increasing targets the necessity at the stated size scale uses the external sparse matching lower bound. In this case the [positive correction for increasing outputs](https://github.com/amcnamara/research-complexity/blob/dabc78c709af6f74a0fba0d04d528ee5d9b83064/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-063558-fair.md) still gives a polynomial size factor with a growing tape. All sufficiency statements here and the parity obstruction are independent of matching hardness. This is an application of existing candidate implications, with the dependencies below.

For example, at $5/7$ the signed advantage is $3/7$. A power of two is $1$ modulo three exactly at even exponents. **Odd** positive $q$ admits a bounded tape for all targets. At **even** positive $q$ there is no such universal conversion. Increasing outputs allow conversion with a growing tape. [The supervisor's subsequent chain result](https://github.com/amcnamara/research-complexity/blob/7d27e718b517d1b19cd5dd16966bcf5bf28ec9ed/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-065058-chains.md#decision) enlarges this latter domain to strict chain slack. It permits the number of fair inputs to depend on the data length. At $5/6$ the numerator is two and never divides $b$. At $2/3$ the numerator is one, so every positive $q$ hits the obstruction.

## The exact test for a given tape

For $`H=2^h`$ words let $`k=\lceil Ha/t\rceil`$, $w=2k-H$, and put

```math
W=\left\lfloor\frac{tb}{2a-t}\right\rfloor,\qquad
D_h=\left\lfloor\frac{Hb}{w}\right\rfloor,\qquad
g=tb-(2a-t)W,\qquad e=tk-Ha.
```

Here $e$ measures rounding in units of $1/t$ of a correct word. The number of erroneous words allowed is $H-k$. Since $tw=H(2a-t)+2e$ and $`0\le e\lt t`$, we have $`D_h\le W`$. Testing $`Ww\le Hb`$ after multiplying by $t$ gives

```math
D_h=W\quad\Longleftrightarrow\quad 2We\le Hg. \qquad (2)
```

* If $g=0$, equality requires $`t\mid H`$, using $`W\gt0`$ and coprimality. This is possible for a power of two precisely at a dyadic threshold. Also $g=0$ exactly when $b/(2p-1)$ is integral, that is, $`c\mid b`$.
* If $`g\gt0`$, taking $`H\ge 2W(t-1)`$ suffices. For non-dyadic $p$, equality requires $`H\ge2W/g`$ because $`e\ge1`$. Thus among the caps with $`g\gt0`$ at fixed non-dyadic $p$, the smallest $h$ passing (2) is $`q+O_p(1)`$ since $`1\le g\lt 2a-t`$ and $W$ is proportional to $`2^q`$.
* At $q=0$ both widths vanish. The positive majority and fixing argument gives an exact deterministic circuit of the required size, with no coins. This exception explains the positive-cap restriction in (1).

| $p$ | $q$ | $W$ | First $h$ passing (2) | Interpretation |
|---|---|---|---|---|
| $2/3$ | 1 | 3 | None | Five-bit EVEN rules out every finite tape outside the promise |
| $3/4$ | 2 | 6 | 2 | The exact required fraction is already on the grid |
| $5/7$ | 1 | 2 | 2 | Three successful words out of four preserve the width |
| $5/7$ | 2 | 7 | None | The width-seven increasing example needs a different argument |
| $5/7$ | 3 | 16 | 5 | $23/32$ suffices |
| $5/6$ | 2 | 4 | 3 | $7/8$ suffices |

## Why these integers decide the transfer

**If (2) holds.** Apply the [supervisor's trial-to-score statement](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md#from-trials-to-ordered-scores) to the original law. It gives a score $2v+F$ with $`0\le v\le W`$ and positive circuits for its cuts of size $`(n+1)^{O(1)}(s+1)`$. The sampling slack there is $`(2p-1)-b/(W+1)\gt0`$ even if $g=0$. Sampling is used to obtain cuts, with no assertion that the empirical law still attains $p$.

Invoke [SHARE's list converse](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#exact-count-of-the-falls) with $H$ words and error count $H-k$. The condition for this call is precisely $`W\le D_h`$. Finally apply [SHARE's marginal replay (8)](https://github.com/amcnamara/research-complexity/blob/4fc55ff758c70ec4de0d02add568bc211670c518/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-internal/conversion.md#any-small-explicit-dyadic-list) to the resulting uniform list. Its length is $H$ and each entry uses at most $q$ NOTs. For fixed $p,q,h$ the two calls add only constant factors and additive constants to the score cost. This is one DAG on positive fair wires. The replay preserves the marginals of the **new** list. Nothing in these calls requires $F$ increasing. For longer tapes one may ignore unused bits.

**If (2) fails, arbitrary outputs.** Take EVEN on $2W-1$ data bits. The chain has $W$ falls. [Fathi, Theorem 47](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=33) with $m=W$ and $R=b+1$ gives an external law with at most $q$ NOTs and success $`(1+b/W)/2\ge p`$. A tape with $H$ words would attain at least $k/H$. [Morizumi, Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) then forces $`W\le D_h`$, impossible. This uses published necessity and external attainment directly. If (1) fails, the same function defeats every finite fair tape.

**If (2) fails, increasing outputs.** Use the [costly interval and private-ballot construction](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md#the-lower-direction-on-increasing-functions) at arity two and with $W$ private copies. Its external premise is the [sparse matching lower bound at the cited revision](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94), with the [host interpretation](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) used there. The needed consequences are as follows.

* Along unbounded lengths $`n=s^{o(1)}`$ its increasing AND of the copies has cheap score width $W$ and hence an external law at $p$ with size cap $s$ and NOT cap $q$. The arity test is $`W(2-1)\le W`$.
* Any positive cuts for a score of width **strictly below** $W$ on this same family include a restriction computing one whole costly ballot. Its positive size is at least $`s^{2-o(1)}`$. This step uses only the score conclusion of the private-ballot comparison.

Freeze a proposed internal DAG of size $u$ on its $H$ words. The [prescribed-list forward bound (2)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#exact-count-of-the-falls) gives score width $`D_h`$ with size per cut at most

```math
O\left(H(b+1)\left(u+1+\log^2(2H(b+1))\right)\right).
```

Use this bound directly. Applying a fixed-error asymptotic estimate to the slightly higher success $k/H$ would hide dependence on $H$. For fixed $q$, if $`H\ge s^2`$ then $`H(u+1)\ge s^2`$ already. Otherwise the logarithmic term is at most $`O_q(1+\log^2 s)`$ and is absorbed into $`s^{o(1)}`$. Thus on one family, simultaneously for every $h$ failing (2),

```math
2^h(u+1)\ \ge\ s^{2-o(1)}. \qquad (3)
```

In particular, if (1) fails, polynomial dependence on $n$ times linear dependence on $s+1$ requires $`h\ge(1-o(1))\log_2 s`$ on that family. This is compatible with the [growing-tape construction](https://github.com/amcnamara/research-complexity/blob/dabc78c709af6f74a0fba0d04d528ee5d9b83064/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-063558-fair.md#implications-for-the-price-comparison). It does not assert that this many bits suffice, or that increasing targets ever become infeasible at unlimited size.

## Cost in data length when (1) fails

The same substitution transfers the **length** lower bound of [SHARE's interval estimate (10), at exponent one](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/coins.md#how-many-bits-as-a-function-of-the-input-length). Use its interval step at length $`N=\lfloor 3n/W\rfloor`$, before its three copies are formed. Here $W$ is fixed and at least two. The step gives a parent on $`m\le N/3`$ bits with positive cost at least $`K\,2^{\Omega(N/\log N)}`$, where both children and their split threshold cost $O(K)$ and $`K\ge N^2`$. This is the conditional parent-to-child estimate in that proof.

The $W$ copies fit because $`Wm\le n`$. Leave unused bits idle. The width-$W$ private-ballot source above has size cap $`s=O_{p,q}(K)`$ since all counts on the fixed number of children have constant range. Every finite $h$ now fails (2). Its smaller-width cut must pay the parent cost. For $`h\le n`$ the log-squared term in the displayed cut cost is $`O_q(n^2)`$. If $`u\le(n+1)^{O(1)}(s+1)`$, this gives $`2^h\ge 2^{\Omega_{p,q}(n/\log n)}`$ after absorbing polynomial factors. For $`h\gt n`$ the conclusion holds immediately.

Thus the worst-case coin requirement at the stated gate scale jumps from a constant to at least order $`n/\log n`$ across (1), under the sparse premise. The increasing-target upper bound is linear in $n$. This applies the existing interval estimate with a different fixed number of ballots. It leaves the logarithmic gap open.

**Scope.** The two-thirds instance with three private blocks is already in [SHARE's earlier price bound](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/price.md). The comparison here identifies exactly which fixed rational budgets need the increasing-target provision for the universal transfer. The dependence on the denominator and the large-list charge preclude reading this as a uniform gate bound over arbitrary changing thresholds. All uses of the cited score and circuit comparisons are conditional on those results as stated. No independent check of their proofs is claimed.
