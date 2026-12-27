# XOR placement on a complemented-product pyramid

**Candidate for the signed obligation.** Fix the side $n$ and $`N=n(n+1)/2`$. On the same bare pyramid, put $`w=a\oplus b`$ at a public set $T$ of $t$ sites and $`w=1-ab`$ at the other $`s=N-t`$ sites. All pairs of private bit strings are allowed. A label certifies a zero apex, or a one whose children are all zero. At a leaf the latter condition just requires a one.

Over each field $K$ let $`\chi_K(T)`$ be the fewest rank-one terms summing identically to one on this full product, each with any one fixed label legal everywhere on its nonzero support. Entries and cancellation are unrestricted. The following estimates are uniform over fields.

## Both extremes at fixed density

```math
\max_{|T|=t}\log_2\chi_K(T)=\Theta\big(\log(n+1)+\sqrt t\big),\qquad \min_{|T|=t}\log_2\chi_K(T)=\Theta\left(\log(n+1)+\frac{N}{s+n}\right).
```

A packed XOR triangle attains the order of the maximum. For the minimum, spacing entire rows of the complemented product stops long XOR paths. Conversely a translated triangle with at most a small constant times its side in missing XOR sites already costs exponentially in that side. Double counting translations finds such a triangle at the required scale. See [placement](placement.md#an-explicit-placement-bound) and [the two extremal constructions](extremes.md).

## Independent placement

Let $`p_c`$ denote the **site** threshold on the oriented lattice with steps $`(0,1),(1,1)`$ in position and time. Include sites independently with probability $p$. The exception concerns only $T$. On a successful placement all statements hold for every private input pair with zero error and simultaneously over fields.

| Placement law | Exact term count | Exceptional probability |
|---|---|---|
| $`0\le p\le p_c`$ | At most $`n^{O_A(1)}`$ in a disjoint partition, at least $`2N+1`$ | At most $`n^{-A}`$ for any fixed $`A>0`$ and large $n$ |
| Fixed $`p>p_c`$ | $`2^{\Theta_p(n)}`$ even with arbitrary cancellation | At most $`\exp(-\Omega_p(n))`$ |

The [threshold proof](blocks.md) establishes the two strict regimes. It also bounds the chance of reaching $`2^{\epsilon n}`$ at criticality by $`\exp(-\Omega_\epsilon(n^2))`$ for fixed $`\epsilon>0`$. The polynomial bound at equality uses an additional argument.

* For high density the [disagreement rank with holes](holes.md) works even without independence, assuming a uniform exponential bound with sufficiently small base on the probability that any prescribed set is entirely absent. Above the threshold, good windows with both incoming and outgoing paths implement this argument on a coarser triangle. The [last common vertex of two paths](blocks.md#mapping-every-violation-including-at-a-split-or-a-merge) permits repeated meetings while preserving a fixed legal label for each output.
* At criticality [site crossing estimates](boxes.md) give a width at each scale and growth over sufficiently separated scales. [Recursive cuts](critical.md) use disjoint paths to price each separator. Every branch can charge all cuts to its last root. Vertical crossings are controlled in disjoint time bands and horizontal reach in disjoint spatial intervals. The sum of the cut sizes is logarithmic with high probability. This proof only budgets private answers at the cuts. The placement and its graph are public.

The strict regimes persist under some [edits chosen after sampling](extremes.md#robustness-under-edits-after-sampling). In particular above the threshold one may delete a sufficiently small positive constant times $n$ sites adversarially and keep an exponential lower bound with exponentially high probability.

## Tests for one placement and the shared control

1. [Rooted comparison](placement.md#a-criterion-up-to-a-polynomial-factor) gives $`M\le\chi_K(T)\le(2N+4)M`$, where $M$ is the largest optimum after forcing any one site to one and retaining only descendants reachable through XOR sites. A zero prefix in the scan of complemented products is one rectangle. Conversely fixing a path to one forces every label into the chosen cone.
2. If every undirected XOR component has size at most $r$, the logarithm is $`O(\log(n+1)+\sqrt r)`$. Thus components of size $`O(\log^2(n+1))`$ suffice for polynomial cost. A [comb of vertical paths](extremes.md#a-large-middle-cut-is-necessary-for-exponential-cost-but-does-not-suffice) has one connected XOR set of quadratic size and a linear minimum middle cut, yet two bisections suffice. This is an actual upper bound.
3. Write $o$ for the apex and $`C_v`$ for the children of $v$. The [shared covering DAG](placement.md#shared-dag-and-mandatory-sinks) has exactly the following minimum number of sinks, also a lower bound on field terms.

```math
L=1+\mathbf1_{\{o\in T\}}+\sum_v 2^{1+|C_v\cap T|}.
```

The minimum total binary cover size lies between $`2L-1`$ and $`3+18(N-n)+L`$, hence is always $`\Theta(N)`$ even counting sinks. This uses the same witnesses, labels and complete product as the field question. The direction with a large field count and cheap sharing does not give a lower bound on a shared DAG from the cost of these identities.

## Comparison and evidence status

* The earlier [deepest scan](https://github.com/amcnamara/research-complexity/blob/932bebebfe97e8fe20bbe8c67997cdcc45a1b29a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-oriented/scan.md) gives $`2N+1`$ terms with no XOR sites. The [separated groups of seven](https://github.com/amcnamara/research-complexity/blob/932bebebfe97e8fe20bbe8c67997cdcc45a1b29a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-oriented/junction.md) used positive products outside the groups. For a complemented background that same placement is cheap by the component test. The unrestricted all-positive problem remains separate.
* The [bare disagreement lower bound](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md) supplies the full triangle and local comparison layout. An [independent review](https://github.com/amcnamara/research-complexity/blob/37631a3e7288d598cfc456054addb20299c83361/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-bare/review.md) covers specified bounds on the all-XOR control. The arguments with missing sites, random placement and critical separators here have no such verdict. The [earlier group substitution](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/groups.md) changes the clauses. This ticket keeps the bare pyramid. No absolute mass conclusion is needed.
* [De Rezende and coauthors, Theorem A.8](https://arxiv.org/pdf/2001.02144v1#page=24) assume gadget rank at least four. Each one-bit matrix here has rank two. The percolation inputs are [Hartarsky and Szabó, v3](https://arxiv.org/pdf/2103.15621v3) for decay, extinction and speeds, and [van den Berg and Kesten, Theorem 3.3](https://sites.math.northwestern.edu/~auffing/papers/vBK.pdf#page=8) for disjoint increasing witnesses. [Duminil-Copin, Tassion and Teixeira](https://www.ihes.fr/~duminil/publi/2016oriented.pdf#page=7) give the bond crossing method adapted here to sites. [Leproult and Vares, v2, Theorem 6.1](https://arxiv.org/pdf/2610.18312v2#page=10) state lower estimates for critical site crossings. Our separator proof needs uniform upper estimates below one. The [site proof](boxes.md) gives them with the required scale comparison.
* I searched the project index and the public literature under oriented percolation, directed crossings, random pebbling, pyramid XOR and lifting with small gadgets. The [program search record](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/2026-12-27-search.md) describes the partial search coverage. Priority is unresolved.

The claims above are written proofs subject to independent review. The six Lean files check 26 selected lemmas, with no admissions. The rank restriction, routing of a full coarse graph, percolation estimates and probabilistic summation are not formalized end to end. The finite tests exercise small adversarial cases and do not certify asymptotics. A useful adverse review would check erasure at the receiving slots, repeated path meetings, conditioning on a selected site crossing and simultaneous charging over adaptive branches. Optimal polynomial exponents are open.

## Replay

From the repository root run the following checks. The rendering check compares raw TeX, the dashboard's Markdown parsing and the KaTeX output, including the two centered-lattice expressions in [the corrected crossing statement](boxes.md#statement).

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-islands"
for test in placement holes blocks boxes critical extremes
do
    python3 -B "$work/$test.py"
done
node "$work/render.cjs"
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

For Lean use the sibling project at the pinned mathlib revision.

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-islands"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version

for file in Placement Holes Blocks Boxes Critical Extremes
do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$file.lean"
done
```
