# Checking the mixture of the two parity cases

The [Lean source](EarlyParity.lean) checks the passage from the two weighted cell masses in [equation (9)](converse.md#exact-risk-at-a-first-record) to the lower bound in (10). It directly imports [the earlier two-cell proof](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/CircularMenu.lean) pinned at `31c1472666f2d06408606a4431f8c928f026d211`. The real parameters are the crossover $`e=\epsilon`$, outside agreement probability $w$ and normalization $`z=Z`$ for an observed first record. The symbol $z$ in the Lean file is local to this likelihood argument.

| Declaration under `EarlyParity` | Verified statement |
|---|---|
| `likelihood` | Mixing any probability with its complement at crossover $`0\le e\le1/2`$ gives a value between zero and $`1-e`$. |
| `mixedRisk` | The smaller mixed weight is $`e+(1-2e)\min(w,1-w)`$. |
| `scaled` | The factor of (10) times $`1-e`$ equals that weight. |
| `bounds` | The factor is at least both $`\min(w,1-w)`$ and $`e/(1-e)`$. |
| `afterChoice` | For any finite second records with nonnegative weights, the weighted Bayes masses divided by $`0\lt Z\le1-e`$ dominate the sum of the smaller group risks times this factor. |

In the application the weights are the probabilities of second records in the auxiliary product experiment. The two group risks are computed under that law. Each record is evaluated with the list fixed by the actual first replies and early hint. Justification of these identifications, including why the exact late parities give precisely the two cells, is by hand. So are the selection, information, concentration, path, compression and limiting arguments.

## Reproduce

Use the repository root with the sibling `math` packages built and the pinned parent Git object available.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity
python3 -B "$ticket/formal.py"
python3 -B "$ticket/control.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) checks both toolchains for Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and every package against the sibling manifest. It reads the earlier source at its exact Git revision, builds the imported module in a temporary directory and checks the new proof with warnings as errors. All five new declarations and the parent passed. `#print axioms` reported `propext`, `Classical.choice` and `Quot.sound`. This is partial machine coverage. Independent review remains open.
