# A sharp count for the most reused position

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Final sharpening of the [numerical theorem](corner.md).** At $p=m$ the full retained matrix and hence the minimum active lift size at radius $1/m$ satisfy the stronger lower bound

```math
                      \Omega\left(\frac{m^3\ln\ln m}{\ln^2 m}\right).
```

This strengthens the two near-cubic lower bounds in [the layer comparison](layers.md). All hypotheses, the upper bounds and the exact transfer in [§4 of the numerical proof](corner.md#4-exact-transfer-and-its-limit) are unchanged. The sharpness below concerns just the support count.

## 1. Condition on avoiding winners

Use [the notation of §3](corner.md#3-sharing-across-both-sides-and-labels) for one factor, dropping its index. Put $E$ for no winner hits, $`v=\Pr(E)`$, $n=m-1$ for the number of possible changes and $`K_a`$ for the number of labels eligible at position $a$. Then for every $`b\gt1`$,

```math
          \mathbb E[\mathbf1_E\max_a K_a]\le\space
                \frac{\ln n+b-1}{\ln b}.                                 \qquad (1)
```

If $v=0$ this is immediate. For fixed $a$, take all pairs $(T,j)$ with no winner hit and eligibility at $j$ for that change. Flip just position $a$ of the prescription at label $j$. The new test has exactly one winner hit, at $j$. It determines the old pair since flipping again recovers $T$. All tests have equal probability, so

```math
     v\,\mathbb E[K_a\mid E]\le\Pr(\text{exactly one winner hit})\le1.
```

Conditional on $E$ the labels are still independent because $E$ is the intersection of one local event at each label. Write $`r=\max_a\mathbb E[K_a\mid E]`$. The conditional moment $`\mathbb E[b^{K_a}\mid E]`$ is a product of terms $`1+(b-1)u_j`$, with $`u_j`$ the conditional eligibility probabilities at this position. Thus it is at most $`\exp((b-1)r)`$. Bound the exponential of the maximum by the sum of the exponentials and apply Jensen. This gives $`(\ln b)\mathbb E[\max_a K_a\mid E]\le\ln n+(b-1)r`$. Multiply by $v$ and use $`vr\le1`$ to obtain (1).

Consequently the full numerical theorem, even just on the winners and changes used there, has the explicit strengthened form

```math
 p(m-1)^2\le192000 B\,\ln(64Bm)\space
               \frac{\ln(m-1)+b-1}{\ln b}.                               \qquad (2)
```

The same replacement of $`\log_2(1+t)`$ by $`(\ln t+b-1)/\ln b`$ holds for the fixed-layer inequality since a pair swap is also an involution preserving the uniform law. For large $n$ take $`L=\ln n`$, $`\ell=\ln L`$ and $`b=L/\ell`$. The factor in (1) becomes $`(1+o(1))L/\ell`$. Substitute $`B\le4pm^2`$ for the minimum width inside the logarithm and use $p=m$. This gives the claimed order. The ratio of minimum active cost to retained rank is now $`1+O(\ln^2 m/(m\ln\ln m))`$ at balance.

## 2. Sharpness of the count alone

For $p=m$ the supremum of the left side of (1) over physical supports is $`(1+o(1))L/\ell`$. To see the lower side, at each label choose a random product of two subsets of the first-zero cubes, one per physical bank. Include each word independently with probability $`\delta=1/(m\ell)`$, independently between banks and labels. Use the indicator of that product at each label as one column function.

Fix a mixed test. The opposite subsets are all nonempty with probability at least $`1-m\exp(-2^n\delta)=1-o(1)`$. Independently, the chosen subsets avoid all the prescribed words with probability $`(1-\delta)^m=1-o(1)`$. Conditional on both facts, $E$ holds and the changed words are distinct from their label's winner and from one another within each label. The $n$ counts are now independent binomials with parameters $`m,\delta`$ over the random supports. For any fixed $`0\lt\epsilon\lt1`$, take $`k=\lfloor(1-\epsilon)L/\ell\rfloor`$. One count equals $k$ with probability at least

```math
 \binom{m}{k}\delta^k(1-\delta)^m\space
 \ge (1-\delta)^m(k\ell)^{-k}\space
 \ge (1-o(1))n^{-1+\epsilon}.
```

Here $`\binom{m}{k}\ge(m/k)^k`$ by the product formula and $`k\ell\le L`$. With probability tending to one the maximum is at least $k$. Average over tests and supports, then take a deterministic support achieving at least this average. Letting $`\epsilon`$ tend to zero proves the claim. This example only tests a support statistic. Whether such high reuse is compatible with supplying all numerical values at low total width remains unresolved.

## 3. Checks

The maximum has the classical sparse occupancy scale. Compare [Raab and Steger, Theorem 1](https://jobsis.cs.tum.edu/personen/raab/publ/balls.pdf#page=3) for uniform allocation. Here independence of the changes is used only in the random support example. The upper bound uses conditional independence across labels. The proof is self-contained. Local citation lookup for [the proceedings DOI](https://doi.org/10.1007/3-540-49543-6_13) returned citing records and no reference list, with the [same coverage limits](corner.md#5-checks-and-attribution). Priority open.

[Replay](sharing.py) checks the single-hit inequality and product formula for 102,252 position and support choices at two labels through $m=3$, with 8,472 positive equality cases in the first bound. [Lean](Sharing.lean) checks the injection given label involutions and unique hits, and the final conditional weighting inequality. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The probability, asymptotic and rank arguments are hand proofs awaiting independent review.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-table
python3 -B "$d/sharing.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sharing.lean")
```
