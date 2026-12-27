# Reproduction and coverage

From the checkout root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-plans
python3 -B "$ticket/checks.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

## Numerical and exact checks

The [Python replay](checks.py) tests the mixture at $`k=1,2,7,17`$ and $`t=1/1024,1/3,1`$. It checks the residual probabilities, equality to the joint channel on restoring the local law, and normalization of the weights for all $768$ combinations. It enumerates the $256$ signed decision tables in [the advice proof](information.md#proof-by-one-group-inversion), their eight input values and the eight possible reconstructions. The two centering equations hold and the bounds four and five are both attained.

For [the entropy comparison](feedback.md#why-pointwise-comparison-fails) the two channels, conditional means, row normalizations and plan averaging are checked with fractions. For each logarithm of a positive rational $x$ put $`u=(x-1)/(x+1)`$. Use the first $28$ terms of the odd power series for $`2\,\mathrm{arctanh}(u)`$. The absolute remainder is at most $`2|u|^{57}/(57(1-u^2))`$ by comparison with the geometric series. Rational intervals verify the strict comparisons and have width below $`10^{-11}`$ for each of the five printed numbers.

| Quantity | Approximation |
|---|---|
| $`g(p)`$ | $0.0030830134$ |
| $`g(e_{00,0})`$ | $-0.0626533816$ |
| $`g_*`$ | $-0.0236671835$ |
| $`\kappa`$ | $0.0006860279$ |
| Probability of exposing the auxiliary tag | $0.1024291321$ |

The [flag control](control.md) check computes the final two moments from the limiting conditional sign masses. It is not a finite simulation of large covering lists. The numerical search that suggested splitting off the $`w=0`$ atoms is unnecessary for the checks or proof.

## Formal checks

[Plans.lean](Plans.lean) uses the coordinates $`(a\oplus c,b,c)`$. Differences use bitwise xor. The mass is scaled by $27$ and the inverse of the decision table by $72$. Lean checked these statements under Lean 4.19.0 with the [pinned driver](formal.py), using the built sibling `../math` checkout and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

* `Plans.centered` and `Plans.backward` prove both identities (8) for arbitrary integer tables, thus including all sign tables. Their `#print axioms` lists contain `propext` and `Quot.sound`.
* `Plans.size` proves the uniform bound $288$ on the scaled inverse for tables bounded by one. `Plans.advice` combines the gain, advice and budget inequalities with additive slack to prove the inequality used in (7). Their axiom lists additionally contain `Classical.choice`.

Warnings were treated as errors. The finite one-atom inverse used for the separate third-bit replay was checked in [the parent formal file](https://github.com/amcnamara/research-complexity/blob/c927dca9f00c8ee8d2567424a7427dc777cfead7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pilot/Pilot.lean). The stochastic reductions, adaptive chain rules, entropy and graph arguments, control code and limits are hand proofs. All checks are by the author. None supplies independent verification.
