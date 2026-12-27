# Exact checks for the two list budgets

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/control.py`. The [standard-library program](control.py) uses integers and fractions. Displayed decimals are rounded down to nine places. The indexing and finite covering calculation use the [adaptive square control](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/control.py).

## When extra observations are ineffective

At first absolute reply margin $v$, the posterior odds are $`3^v`$. For a second list of size $j$, the conditional Bayes risk is

```math
\frac{\sum_{i=0}^j\binom ji\min(3^{v+i},3^{j-i})}{(1+3^v)4^j}.
```

For every $`0\le v\le16`$, $`0\le j\le23`$, equality to the original risk holds exactly when $`j\le v`$. For example, at margin five both four and five extra reads give risk $1/244$. Six and seven both give $1805/499712$. The likelihood barrier applies even to an optimally processed final list.

## Nine sites with every read noisy

This local test uses side three outside the asymptotic family. Both procedures use the same first list of $272$ reads. Take three replies on each of the four interior edges, $31$ on each of eight perimeter edges and twelve on the anchor. Use independent tie coins. Each invalid grid or abort gives a fair default. The table concerns **raw** site estimates, with no compression on this test.

* In one list take a perimeter majority per edge. If the perimeter is consistent, compare the two possible extensions using all interior replies, choosing fairly on a tie. Use the anchor majority. The center is worst with error $0.070788267$. The anchor and far corner have errors $0.039132603$ and $0.039157654$.
* In two lists use threshold $H=6$. The individual test below $H/6$ never marks an edge here. The sum test marks all four if their total margin is below six. Any marked edge or odd face causes all four interior votes to be requested afresh at $31$ reads each. Radius one already includes them. A first anchor margin below six adds an independent fresh vote of size $31$. Use the [stored replies rule](construction.md#what-to-do-with-the-replies). If the proposed second list exceeds its allowance, abort the whole grid.

| Proposed extra reads | Probability | Total cap tested | Abort probability at this cap | Worst error at this cap | Far corner |
|---|---|---|---|---|---|
| $0$ | $0.305388390$ | $272$ | $0.694611609$ | $0.347622611$ | $0.347492015$ |
| $31$ | $0.165040401$ | $303$ | $0.529571207$ | $0.265388769$ | $0.265187693$ |
| $124$ | $0.343781888$ | $396$ | $0.185789318$ | $0.097631510$ | $0.097431222$ |
| $155$ | $0.185789318$ | $427$ | $0$ | $0.007097579$ | $0.006897716$ |

The center is worst in every row. Mean proposed extra cost is $76.542551028$. Even allowing $124$ extra reads, this abort rule gives larger maximum error than the one-list procedure. These are comparisons of specified protocols. An observer with two lists can always run a one-list procedure.

For each fixed word the calculations can use correctness signs. XOR checks cancel the true parities, and symmetric tie breaking preserves this reduction. Each signed margin $`2i-k`$ has weight $`\binom ki3^i`$ out of $`4^k`$. Enumerate the four interior margins and the $`2^8`$ perimeter majority error masks. Sum probabilities of first histories with identical error masks and marking decisions, then enumerate the $`2^4`$ possible fresh majority masks, whether used or not. The twelve anchor replies and a possible strong replacement are included independently. This avoids assuming that second-list size and correctness are independent.

## How a repair travels

With three wrong spokes of the central star and correct replacements on the nine-site grid, copying just the edges of failed faces leaves a new unsatisfied check. Taking radius one corrects it. Four wrong spokes of sufficiently large margin pass all face checks and flip the center. Thus sign checks alone cannot exclude that error.

On side $39$ the test takes a straight path of $37$ erroneous dual edges between the two end faces in the first row. One can realize this with unanimous first majorities of sufficiently high margin, so no mark is made. Only the two end faces fail initially. Radius $17$ omits the middle edge and local computation fails even with perfect replacements. Radius $18$ succeeds. This verifies the need to account for (10). It does not claim either radius is optimal.

## An allowed square with the report included

For $`\eta=1/20`$, $B=20$, $n=1$ and $m=400$, the report floor is $52$ by exact integer comparison. Use the [earlier public random covering list](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/experiments.md#one-complete-grid-within-the-assigned-range). Send the index of the nearest of $`2^{52}`$ independent uniform public words, breaking ties by list order. For each estimate its XOR differences from the list are uniform and invariant under permutations of the sites. Hence the compression error is the expected minimum distance divided by length. With $`V_j=\sum_{i=0}^j\binom{400}{i}`$, bound the tail $`(1-V_j/2^{400})^{2^{52}}`$ by $`(1+2^{52}V_j/(64\cdot2^{400}))^{-64}`$ using the exponential inequality twice. Round each bound up to a multiple of $`2^{-64}`$ before averaging. The result is below $0.298049$.

Use $99$ replies for all strong votes. There are $76$ perimeter edges and $684$ interior edges. Write $`p_j`$ for the exact fair-tie majority error at $j$ reads.

* **One list.** Use $24$ reads per interior edge and $96$ at the anchor. With $`x=4(3/4)^{12}`$, the sum in (8) is bounded by $`10x^4`$ using just the exponential bound per cycle. Add $`76p_{99}+p_{96}`$ and compression. At cap $24036$ the error is below $0.300630$.
* **Two lists.** Use $t=9$, $H=14$ and $36$ first reads of the anchor. The first cost is $13716$. Allow the full second cost of $`685\cdot99`$. Unmarked mistakes have integer margin at least three. Use $`\delta=1/27`$ in (10) and (11). Beyond compression the total bound is $`761p_{99}+400(4\delta)^{18}+1025\cdot3^{-14}+14(4\delta)^6`$. At cap $81531$ the error is below $0.298445$.

These are rational feasibility certificates with the full read caps. The second one deliberately pays for every possible replacement on a single grid. The asymptotic saving in (12) uses pooling across many independent grids.
