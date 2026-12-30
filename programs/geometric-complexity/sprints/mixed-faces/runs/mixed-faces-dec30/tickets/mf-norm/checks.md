# Coverage and next test for the mixed norm

1. [Every fixed lift](norm.md) at `bf6631a8be1403ad21203fb4cc3db6515026010c`. For all tests and labels and **every** simultaneous section, width $b$ implies $`\Gamma=O(\sqrt{b\ln(2b)/m})`$. This uses the two published inputs AH and EC in [§6](norm.md#6-proof-inputs-and-attribution). For each label one can use just the local number of available nonempty slots. The proof permits a new matching and new signed coefficients at each label. It gives no common multiplier rule.
2. [Endpoint and sign blocks](endpoint.md) at `d1d43839b35247651d5e28b0a3601fed0c5289f2`. No AH or EC assumption. The block value $`2^k/(4k)`$ is exact after the erasures and after both minimizations. For the minimum over lifts of a given $K$, the exact floor $`\Gamma_*`$ costs $`\Theta(\mathrm{xc}(K)+p2^m)`$. The quantitative extension to excess $`\epsilon\le m^{-3}`$ above $`1/4`$ applies only from $`\epsilon=\Gamma_*-1/4`$ upward. This regime resolves a finer distinction than the convention $`\gamma=\max(1,\Gamma)`$ measures.
3. **Next decision.** At $p=m$, test whether the total squared edge cost used in [§4](norm.md#4-how-many-edges-leave-a-small-set-of-slots) can be limited to the slots actually needed after matching. For example, a reduction to a sublist of $`B=o(m^2/\ln^2 m)`$ cannot work, since rank already needs $`m^2`$ slots. To contradict the predicted $`\Omega(\sqrt{m/\ln m})`$ near the current lower scale via (5)–(8), one needs a saving beyond counting all edges of a full-rank sublist at full leverage. A concrete test is to retain the incidence guarantee (6) on a subgraph with $`M=o(d^3/\ln^2 m)`$ and an assignment covering all columns, when $`b=O(m^{5/2}/\sqrt{\ln m})`$. For the claimed contradiction require this on at least half the labels on a fixed positive fraction of tests, on the same section. This is an unproved sufficient condition. The block example has higher width. No change of the unrestricted positive or signed cost follows.

## Reproduction

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-norm
python3 -B "$d/matching.py"
python3 -B "$d/endpoint.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Norm.lean")
node graph/github_math.cjs "$d/norm.md" "$d/endpoint.md" "$d/checks.md"
```

[Matching replay](matching.py) checks 768 supported directions over every subset of the three-sign cube, including singular second moments. It uses the four tetrahedral axes and their one dependence to evaluate the shortest representative. It checks all 16 fixed-word and side assignments on a tensor basis and 49,005 cuts with both branches of the median argument and a zero-priced spare slot. [Endpoint replay](endpoint.py) checks the two-label ties, folded erasures, cosets and weighted partition matrices as [detailed here](endpoint.md#6-scope-and-comparison). The replays use exact arithmetic on finite cases.

[Local Lean checks](Norm.lean) use Lean 4.19.0 at trust zero with warnings fatal. The six `#print axioms` outputs contain only `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | What it checks | Inputs still needed |
|---|---|---|
| `corner` | The alternating difference cancels affine terms | LP duality, full ties and common supports |
| `medianCut` | The two finite sets with product of sizes at least one fourth of the heavy count times the dimension, including the unused-price condition | Existence of an optimal assignment, complementary prices and a median |
| `tail` | Weighted cut area implies a squared-cost bound | Incidence estimate and edge prices |
| `smallLeverage` | Scalar projected trace inequality for low leverage | Missing covariance and norm estimates |
| `requiredRank` | The sum of defects forces removal of at least three quarters of the tested dimension | The projection and individual bounds |
| `weight` | Nonnegativity of the scaled difference coefficient in (8) at the endpoint | Balanced partitions and the matrix identity |

The sampling argument, probability bounds, spectral algebra, lift realizations and asymptotics are hand arguments. This is author verification. Independent verdict and priority remain open.
