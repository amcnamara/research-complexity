# One list suffices for the clipped private-tree test

CHECK · `i20-check-side-seed` · 20 December 2026 · starting `0e2c34274`. I confirm [TIMING (1)–(4)](i20-timing-side-seed.md) `0c991430b`. Prior exposure included [the unlimited seed argument](i20-check-side.md) `9a64d320e` and earlier clipped payoff tests. I flagged the order of clipping, tape conditioning, rare cells, symmetrization of the adversary and overhead for type selection.

In a finite experiment Alice sees $x$, Bob sees $`y\sim A_x`$, and Bob must produce a single reusable report of law close to $`B_x`$. Charge public-framed worst-path forward and reverse bit caps $a,b$, and $c$ uniform shared bits independent of inputs and private coins. Interaction depth is unrestricted within the caps. Score worst-input TV after averaging over observations and all coins. Logs are binary except $`\ln`$. With the pin's $`w=\lceil\log_2(1+\ln|\mathcal X|)\rceil`$ and any positive integer $g$, I get

```math
e_{\rm op}(a,b,\max(c,w)+2g)\le e(a,b,c)+2^{1-g},\qquad e(a,b,c)\le e_{\rm op}(a,b,c).
```

The seed on the left can be smaller than in (2). This suffices for the exact limiting profile with sublinear overhead. It can matter that the two finite comparisons use different budgets.

## Private decisions and the dual

With the seed fixed, each reached path restricts the two independent private tapes by a product event for fixed inputs. Alice's restriction depends on the path and $x$, Bob's on the path and $y$. Conditioning on the path thus allows the next bit probability to depend only on the speaker's own data and path. Bob's final report kernel is a function of the path and $y$. On impossible paths fill in defaults respecting the public remaining caps. This yields exactly the recursive private arrays $`D(z\mid x,y)`$ of the pin. The construction in reverse uses fresh private choices at every reached node. These sets are compact by induction on $`a+b`$, including stopping at any node. Public framing forbids revealing a private decision by changing the starter for free.

Write

```math
P_D(x,z)=\sum_y A_x(y)D(z\mid x,y),\qquad L_D(x,z)=\min(P_D(x,z),2^cB_x(z)).
```

Let $C$ be the compact convex hull of the $`L_D`$. For $`t\ge0`$ consider all real arrays $F$ with $`\sum_z(B_x(z)-F(x,z))_+\le t`$ for each $x$. This closed convex set is upward closed. If it misses $C$, strict separation puts its infimum in some nonzero direction $q$ above the supremum over $C$. Necessarily $`q\ge0`$ entrywise. Its infimum is

```math
\langle q,B\rangle-t\sum_x\max_z q(x,z)
```

by spending each row's entire deficit on a maximizer. Negative entries of $F$ are allowed in this separating set. Normalize the sum of maxima to one, let $`p_x=\max_z q(x,z)`$ and use $`v=q/p_x`$ on positive rows, zero elsewhere. Then (1) exceeds $t$. Conversely, a point of intersection bounds every payoff by $t$ because $`0\le p_x v(x,z)\le p_x`$. Hence

```math
e(a,b,c)=\min_{F\in C}\max_x\sum_z(B_x(z)-F(x,z))_+ .
```

An actual seed gives a uniform list of $`2^c`$ private trees. Whenever clipping changes a cell in any list entry, that entry alone already contributes at least the target cell after averaging, even clipped. Otherwise there is no change. This proves the operational lower bound also at target zeros.

## Concentrating one list

Represent an optimal $F$ by a finite lottery. Draw $`K=2^{\max(c,w)+2g}`$ iid trees from it. For one cell put $`u=B_x(z)`$, $`m=\min(u,F(x,z))`$. Rescale the sampled clipped values by $`m/F(x,z)`$ when the denominator is positive and by zero otherwise. This step concerns only the estimate. Each new value has mean $m$, lies between zero and $`2^c u`$ and has second moment at most $`2^c u m`$. Its empirical mean thus has expected absolute error at most $`u\sqrt{2^c/K}\le2^{-g}u`$. Capping that mean at $u$ cannot increase the error, and the actual empirical overlap dominates the capped value. Summing gives expected row overlap at least $`1-e-2^{-g}`$, independent of report alphabet size and of the smallest positive target probability.

Replacing a single sampled tree changes actual empirical overlap at any one row by at most $`1/K`$. Indeed adding its scaled probability row to the unchanged submeasure increases the overlap by between zero and $`1/K`$. Expose the independent draws successively and take conditional expectations of row overlap. Each martingale increment has conditional range length at most $`1/K`$ by coupling the remaining draws identically. Its centered exponential moment is bounded by $`\exp(t^2/(8K^2))`$ at argument $t$, since the second derivative of log moment is a tilted variance at most $`1/(4K^2)`$. Iterating and optimizing gives

```math
\Pr(\text{row overlap falls below its mean by more than }2^{-g})\le \exp(-2K\,2^{-2g})\le \exp(-2\cdot 2^w).
```

This is less than $`1/|\mathcal X|`$. A single list therefore works on all rows. Fix it offline. Only a uniform index is needed at execution. Neither this proof nor the pin's two-stage sampling counts the offline list as free runtime shared randomness.

## Type reduction and the limiting statement

Repeat the finite test at length $n$ under the product channels. On any one input type class the private arrays extend to all words by mapping each other word to one chosen word of that type. Restrict the adversary to the type and parameterize by $`p,q=pv`$. The objective is linear minus a support function in $q$, hence concave. Average the feasible variables simultaneously over coordinate permutations. The payoff cannot decrease because these permutations preserve both product channels and permute admissible strategies, also permuting Bob's observations internally. The resulting $p$ is uniform on that class and $v$ is constant on the orbits of the word and report, exactly their joint counts. Observation counts do not enter the payoff. This averaging concerns the separating test and spends no random permutation at execution.

Consequently the largest of the separate type deficits is exactly $`D_n`$ in the pin. Any worst-input code satisfies all the type bounds. For the reverse implication Alice announces the input type in at most $`\lceil |\mathcal X|\log_2(n+1)\rceil`$ forward bits using the one-site alphabet. Each type has its own fixed successful list. The header picks the list, independently generated shared bits pick the index. With $`g=\lceil\log_2(n+1)\rceil`$ and $w$ now computed on at most $`|\mathcal X|^n`$ inputs, extra seed bits and header are logarithmic. If the limiting seed cap is zero one can send that sublinear seed prefix on a charged wire.

For upper rates $`f,r,s`$ put

```math
E=\lim_{\delta\downarrow0}\limsup_{n\to\infty}D_n(\lceil n(f+\delta)\rceil,\lceil n(r+\delta)\rceil,\lceil n(s+\delta)\rceil).
```

The deficit is nonincreasing in each budget, so this limit exists. Every admissible sequence fits all three enlarged budgets eventually at each fixed positive slack. Hence its limiting upper error is at least $E$. Conversely choose decreasing slacks tending to zero. For each slack, beyond some length the displayed deficits are at most $E$ plus that slack. Use increasing such thresholds and the corresponding type codes, absorbing the logarithmic overhead. The limiting upper error is at most $E$. This proves the fixed-tolerance test including its limsup meaning at equality. The earlier unlimited-seed test used conditional information and optional receiver caps. Here the private trees are constrained by actual path lengths, and the regularization makes no claim of a finite block cutoff.

## Hostile finite examples

- For identity on three inputs, no observation, one forward bit and no other resources, two private decoder distributions cannot cover all three symbols with success strictly above half. A singleton and a uniform pair attain half. In the convexified test a uniform choice of the omitted symbol achieves success $`2/3`$. The two decoder distributions have at most two total correct mass across the three inputs even with randomized encoders, so $`e=1/3`$ and $`e_{\rm op}=1/2`$ exactly.
- Let $`A=B`$ be binary symmetric with $`0\lt q\lt1/2`$ crossover and zero budgets. Reporting $Y$ is exact. If clipping were done within observation cells and only then averaged, the best worst-row error would be $`q(1-2q)`$. Under a uniform input the cost at observation zero for a decoder emitting one with probability $a$ is $`(1-q)|a-q|+q|a-(1-q)|\ge q(1-2q)`$. Observation one gives the symmetric lower bound. Using the corresponding target row at each observation attains it on both inputs. A private fair draw for a one-row fair target also shows why clipping within individual private tapes fails.

[Exact Python](i20-check-side-seed.py) checks 8,281 ternary decoder pairs on a grid, 323 premature-clipping examples and 150 sampled-cell estimates down to mass $`2^{-128}`$. [Lean](i20-check-side-seed.lean) verifies the row increment bound and premature-clipping inequality at trust zero using standard axioms. Parent diagnostics passed. Separation, concentration and the limiting argument are hand proofs. This check concerns equations (1)–(4) only. No claim is made for joint observation scoring, fixed message turns or equality of regions across tolerances.

```sh
python3.13 -B metrics/information-dec20/i20-check-side-seed.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-side-seed.lean)
```
