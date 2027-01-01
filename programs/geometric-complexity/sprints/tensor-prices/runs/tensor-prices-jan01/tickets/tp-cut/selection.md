# Changing which entry controls the price

CUT · author comparison accompanying [the rate theorem](powers.md) at `1022e030821e04b7907e0a6fd341c64205cc4124`. The same real matrix is substituted in every occurrence. The reward is the numerical price divided by its supremum over every nonnegative matrix of width at most $h$. Four sites and the two incompatible cuts in [the square](square.md) suffice.

What if a placement is allowed to select the smallest or largest input? This changes the rate. On a submatrix of the direct mixture table the gain at degree one can be exponential where the polynomial gain per occurrence is bounded by four. Both methods still meet the [single dilation ceiling](split.md#a-ceiling-with-no-independence-assumption-on-repeated-inputs) in its stated regime.

## An exact worst-entry comparison

For a nonzero finite matrix $S$ with positive entries indexed by $E$, let $`{\cal Z}_h`$ denote the matrices of width at most $h$ dominated by $S$, as in (9). Set

```math
 \rho=\max_{Z\in{\cal Z}_h}\min_{e\in E}Z_e/S_e,\qquad U_h(S)=-\log_2\rho .
```

This maximum exists by compactness. Use infinity for zero retention. Taking the *best* common approximation first gives $`L_h(S)\le U_h(S)`$, with $`L_h`$ as in (9).

Enlarge the allowed polynomials in (10) to all nonzero order-preserving maps to nonnegative tensors homogeneous of degree $j\ge1$. Write $`R_j^{\rm ord}`$ for the resulting ratio supremum. Then

```math
 R_j^{\rm ord}(S,h)=2^{j U_h(S)}.                                   \qquad (12)
```

For positive $\rho$, apply the same dual restriction to $`\rho^j\Phi(S)\le\Phi(Z)\le\Phi(S)`$ at a maximizer. For the reverse, use just two functions made from positive scalings, powers and extrema,

```math
 f(Z)=\min_{e\in E}(Z_e/S_e)^j,\qquad
 g_H(Z)=\max\left\{\max_{e\in E}(Z_e/S_e)^j,\ H\max_{e\notin E}Z_e^j\right\},
```

with the empty maximum zero and $H\gt0$. Use the baseline $`g_H`$ with addition $`A f`$ on the equal-label tuples, at alphabet size at least $A+2$. The diagonal argument of [the power comparison](powers.md#proof-of-attainability-in-the-rate) gives price $`1+A f/g_H`$ on nonzero inputs. It equals $1+A$ on $S$. Normalize nonzero comparison inputs to $`g_H=1`$. For $H\ge1$ they lie in a common compact box and in the limit as $H$ grows, every accumulation point belongs to $`{\cal Z}_h`$. Hence the limiting supremum of $f$ there is at most $`\rho^j`$. Let $H$ grow and then $A$ grow, proving (12) even if $\rho=0$. This argument proves a supremum and does not presume attainment by finite alphabets.

## Separation with actual mixtures

Take $`3\le N\le r+1`$. Use $N$ distinguished labels and $`r-N+1`$ fixed fillers. For each distinguished label take one mask omitting it, containing every other distinguished label and the fillers. Use one mode $01$ word for each label selecting just that label. The pure word-loss submatrix is the identity. Take a point body. Mix with relative weight one on a selected mask and $d$ on every other mask, where $`0\lt d\lt 1/N`$. Vary the selected mask. Up to common scale the resulting submatrix $S$ has diagonal one and off-diagonal $d$. These are actual rows of the original continuum, obtainable by interpolation even when omitted from a finite row list. The two rates and both ratios are invariant under common scaling.

For every $`1\le h\lt N`$ one has

```math
 \begin{aligned}
 \log_2(1/(hd)) &\le U_h(S)\le\log_2(1/d),\\[0pt]
 \frac{N-h+1}{N}\log_2(1/(hd)) &\le L_h(S)
       \le \frac{N-h+1}{N}\log_2(1/d).
 \end{aligned}                                                      \qquad (13)
```

For the upper bounds start with the constant matrix $d$. For a given law raise to one the $h-1$ diagonal entries with largest probabilities, adding that many singleton terms. The others have total probability at most $`(N-h+1)/N`$.

For the lower bounds take any $`Z\in{\cal Z}_h`$ with positive diagonal and decompose it into $h$ nonnegative rank-at-most-one terms. Assign each diagonal position to a largest contributing term. Whenever two distinct positions $i,l$ use the same term, each receives at least a $1/h$ fraction of its value there. Both off-diagonal entries of that term are at most $d$, so

```math
 Z_{ii}Z_{ll}\le (hd)^2.
```

There is at least one collision, proving the first lower bound. For a group of size $s\ge2$, summing the logged inequalities over its unordered pairs counts each diagonal loss $s-1$ times. The group's total loss is at least $`s\log_2(1/(hd))`$. There are at most $h-1$ singleton groups. Thus the uniform diagonal law attains the second lower bound. A missing diagonal already gives infinite loss on this law and zero worst-entry retention.

Take $h=N-1$ and $`d=2^{-N}`$. By (10), every homogeneous positive polynomial placement of degree $j$ has ratio at most $`4^j`$. By (12), the supremum even for order-preserving degree one with minima and maxima is at least $`2^N/(N-1)`$. The difference comes from whether the comparison matrix can lose on a few lightly weighted entries chosen after seeing the law. It uses no zero entries. The support price of the displayed positive-baseline tests is one at the target. Even the large numerical ratio here only excludes width $N-1$ on an $N$ by $N$ matrix. It does not give that ratio as a lower bound on width.

## Decision for the full table

[CHECK](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc` has now confirmed the ESCAPE claims at `0472b75f210815668f2ea2896af33010f7d6fefd`. In particular, for every positive tolerance one positive dilation gives a shared polynomial-width approximant from below for all real mixtures, all words and all vertices. It agrees at every tie. The separate exact total weight estimate does not supply this width for exact payment. This review verifies the approximation input to [equation (8)](split.md#a-ceiling-with-no-independence-assumption-on-repeated-inputs) with the optional extra summand set to a point. The CUT deductions remain author results.

At [the shared opponent](split.md#a-ceiling-with-no-independence-assumption-on-repeated-inputs), one approximant of width at most $h$ even controls $`U_h`$ by $`-\log_2(1-\delta)`$. Thus this stronger kind of selection also fails to supply a positive rate bounded away from zero uniformly over dilations. With no degree cap and arbitrary sharp proofs of a universal rank charge, [equation (11)](powers.md#sharp-calibration-by-the-width-itself) already recovers exact width using polynomials. This leaves a specific distinction for a successor. Keep the losing-column equations as constraints on the comparison matrices and identify a set of them that still permits a price bound independent of the unknown exact width. A replacement $Y$ that underpays losses cannot serve as a counterexample to such a bound without satisfying those equations.

[Collision.lean](Collision.lean) verifies the two-position collision estimate for arbitrary nonnegative terms with the minor identities and off-diagonal caps. Trust-zero output lists `propext`, `Classical.choice` and `Quot.sound`. The finite grouping argument, comparison of suprema and common-law application are hand proofs. The structural comparisons and literature limits in [the power calculation](powers.md#verification-and-prior-work) apply. Independent review and priority remain open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Collision.lean")
```
