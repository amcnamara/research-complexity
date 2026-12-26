# One proof per low yes graph can supply a common positive circuit

**TABLE · reuse · candidate for independent review.** Yes, under a quantitative proof condition. It suffices to count distinct negative leaves of **one** proof per low yes, **only on one prescribed polynomial-size set of edges**. The higher no test can even be confined to one weight. Ordinary polynomial size alone has not supplied this condition. There is no new numerical budget for either benchmark under its ordinary hypothesis alone.

## The implication at one degree

Assume eventual ordinary size $`N^A`$ for native HALF-CLIQUE on $`N=\binom V2`$ labelled edges, threshold $`\lceil V/2\rceil`$. Separately suppose that for fixed $`C,\alpha,\delta`$ with $`0\lt\alpha,\delta\le1`$ at every large order there are a signed DAG of size $`N^C`$ or less, a central weight $`N/3\le w\le2N/3`$, and one set $E$ of $`M\ge N^\alpha`$ edges with the following properties.

* Every true graph at $w$ has some accepting proof on genuine signs using at most $`M^{1-\delta}`$ distinct negatives inside $E$. All other negative uses, repeated reads and positive uses are unrestricted.
* The same DAG rejects **every** false graph at weights $`w,\ldots,w+D-1`$ for some $`D\to\infty`$. A correct frozen answer after a weight-only jump has this soundness. In fact [one higher rejection weight (18)](endpoints.md) suffices, for example $`w+g`$ with $`g\to\infty`$ and $`g\le M^\delta/1024`$.

Then there are polynomial positive answers on growing intervals of native HC at **all sufficiently large old orders**. Use binary AND and OR, unary NOTs charged including input negations, free constants and fan-out, exact nonuniform size. The two-weight argument uses the signed hypothesis directly. Ordinary size allows [attaching a correct band answer to an exact source](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/controls.md). It cannot justify replacing a frozen answer by the original source when counting proof leaves.

For old length $`r=\binom v2`$, take $`V=\lceil r^{2/(\alpha\delta)}\rceil`$ in the interval case. With $`d=\min(r,D(V))`$ and $`m=\lceil r/d\rceil`$, [equations (5)–(8)](eligible.md#applying-the-packing) give at most $`\lceil\log_2 m\rceil`$ NOTs and size

```math
4m(r+1)(N^C+2r^2+1)+2r^2+
4(2^{\lceil\log_2 m\rceil}-1)+\lceil\log_2 m\rceil+2m+1.
```

This is one polynomial for fixed constants. The saving diverges. For a bound depending only on $A$, the additional parameters must be supplied as functions of $A$. The [single higher weight version (19)–(20)](endpoints.md#common-size-with-one-upper-no-test) also transfers to any increasing family with a polynomial certificate graph. In particular K3 could use its own ordinary size bound for this step. A positive band on native HC is itself a signed example with zero requests. Thus the representation condition captures positive band existence allowing polynomial changes of size and length.

## Where consistency is paid

[The template](placement.md) hides one live link per old variable among many candidates. An absent variable leaves its **whole** candidate set zero. A proof chosen on the presented graph can identify every high link, yet its negative requests at absent positions have expected live count at most $`t/B`$, with $t$ requests and $B$ positions per set. [The packing](eligible.md) finds $`B=\Omega(M/r^2)`$ even on a star or on an arbitrary graph of $M$ edges.

[Every copy](slots.md) ties each forced zero to the pair $`(0,1)`$ and each surviving variable to $`(x_i,0)`$ at all occurrences. An ambiguity never grants both signs. A weight test after deletions, or a reserve with both rails zero, ensures domination by the genuine signs of a promised no graph. The rejection proof holds simultaneously for **all** copies and all required no inputs. Only completeness uses sampling. One fixed list, with all gates paid, works on every low yes.

| Test | What survives |
|---|---|
| [Enabled proofs (13)–(14)](overlap.md) | With a global power bound, a fixed number of negative requests on present edges also works. Allowing $`\log^2 N`$ such requests can require superpolynomially many preassigned overrides to realize the short proofs. |
| [Placement capacity (16)–(17)](capacity.md) | Correlating the positions does not improve worst-case prediction of a single absent address beyond the independent order in the specified raw projection model. |
| [Long intervals (9)–(12)](lower.md) | Conditional on the sparse monotone matching theorem, a sufficiently long logarithmic interval forces $`\Omega_C(M/\log N)`$ requests in any prescribed $E$ at some low yes. The [many-pool version](pools.md) even allows a menu of exemptions. |
| [Single gap (21)](endpoints.md#what-a-single-distant-no-weight-forces) | Under the same input, at any one gap from a sufficiently large multiple of $`\log N`$ through $`M/1024`$, the lower bound is $`\Omega_C(M/\max\{\log N,\sqrt g\})`$. |
| [Separate published input (15)](published.md) | The Cavalar–Kumar–Rossman bound alone excludes a power saving in requests for full sources, with a weaker logarithmic loss and a longer required interval. |

## First missing step

A bound for **every supplied syntax** is already false. Conjoin $`\bigwedge_i(x_i\lor\neg x_i)`$ to any exact answer. This preserves its function at linear extra size. Every actual proof now requests every absent edge. For any $E$, a uniform relabelling of a fixed low true graph misses $`(1-w/N)M\ge M/3`$ of those edges in expectation. Some low true graph therefore violates (6) for that $E$. The conjunction can simply be removed in a redesign.

The real issue is existence after redesign, with one common degree, on a slowly growing interval. A useful next check is the [diffuse distribution criterion](eligible.md#applying-the-packing) for the frozen answer at such widths. It asks for one law of low mass on the requests of a chosen proof for **each** lower yes. Choosing the law after seeing the graph would not suffice. Independently review (19)–(21), especially the quantifiers of the two endpoint test.

[Proof comparisons, checks and limits](evidence.md)
