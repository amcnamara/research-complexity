# From subgraph calls to local oracles

**Decision for RESIDUAL.** The semantics transfer even with shared, adaptive calls. Small union measure and bounded positive incidence require additional evidence. Fixed masks supply it. The number of calls alone does not.

## Test space and costs

Use [the adaptive interface](https://github.com/amcnamara/research-complexity/blob/e2f10ad7c217ac16be5fbf0896d2b34769a1d65d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#interface-and-cost) and [the fixed-mask interface](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#model-and-result) on labelled bipartite boards of side $`n\ge2`$. Let $`N=n^2`$, $`b=N-w\gt n`$ and $`g(y)=[|y|\ge b]`$, where $`0\le w\lt N-n`$ is integral. The matching bit is $P$. As in the pinned arguments fix the **same** adverse continuation at every call,

```math
H_*(y,z)=\mathrm{Maj}(g(y),P(y),z).
```

It agrees with $P(y)$ at $`z=\neg g(y)`$. Earlier replies may supply data and control wires to later calls. The subgraph requirement $`y\subseteq x`$ holds on the actual executions. Let $A$ count all binary AND and OR gates outside the calls and $q$ the number of call nodes, with free constants and wiring, unbounded reuse and one output.

Let $U$ be all permutation boards and $V$ all complete boards $X$ missing $`R\times([n]\setminus C)`$ with $`|R|=k`$ and $`|C|=k-1`$, $`1\le k\le n`$. Each such board has $u=k(n+1-k)$ holes and is negative by Hall's condition. Take the independent uniform laws, equivalently an independent uniform permutation, row set and column set of these sizes. No permutation lies in a negative. Conversely every negative has a row or column of degree at least two, so cannot be contained in a permutation. The two individual layers are antichains too. Thus **every** assignment on $`U\cup V`$ is monotone there and extends monotonically by upward closure of its ones.

Use [Krajíček and Oliveira, §2, pp. 5–7](https://cjtcs.cs.uchicago.edu/articles/2018/1/cj18-01.pdf#page=5) with this domain and product measure. A local oracle source for $`(U_i,V_i)`$ must be one on $`U_i\subseteq U`$ and zero on $`V_i\subseteq V`$. Every simultaneous choice of separating monotone functions must give the required output. Locality and positive incidence are

```math
\mu=\Pr_{\pi,X}\left[(\pi,X)\in\bigcup_i U_i\times V_i\right],
\qquad d=\max_{\pi\in U}\sum_i[\pi\in U_i].
```

Their condition $`\mathcal A_d`$ is the latter bound. These are neither a sum of rectangle areas nor a fan-out charge. Their size counts all sources and gates. A single worst evaluation gives the oracle value $`[\pi\in U_i]`$ on a positive and $`[X\notin V_i]`$ on a negative. It is admissible here by the antichain observation. Every other evaluation only helps the desired output by monotonicity, as in their Claims 2.1–2.2.

## A directed simulation

On the actual trace the two reply identities from [the adverse continuation](https://github.com/amcnamara/research-complexity/blob/e2f10ad7c217ac16be5fbf0896d2b34769a1d65d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#the-adverse-continuation) are

```math
h_i(\pi)=z_i(\pi)\land[y_i(\pi)=\pi],
\qquad
h_i(X)=z_i(X)\land g(y_i(X)).
```

Indeed only the whole permutation can have a matching inside that permutation, and no subgraph of the negative can have one. Define the sets **once from the original traces**,

```math
U_i=\{\pi:h_i(\pi)=1\},\qquad
V_i=\{X:z_i(X)=1,\ g(y_i(X))=0\}.
```

Keep the ordinary gates. Replace each call by $`\widehat z_i\land o_i`$ with one fresh source for that pair, shared by all consumers of the replacement. Hats denote wires evaluated in the new circuit. For every admissible choice of sources and every node, the new bit dominates the original on positives and is dominated by it on negatives.

* Ordinary gates preserve the inequalities. On a positive original one at a call, $`z_i=1`$ and the source is forced to one.
* On a negative original zero, either $`z_i=0`$ and the translated control is also zero, or $`X\in V_i`$ and the oracle is forced to zero.

This induction needs no equality of intermediate replies, and no promise about the translated data tuple being a subgraph. In particular one cannot recompute the oracle specifications on the altered trace. At the worst evaluation all replies agree with the original on the tests by induction. The new circuit separates whenever the original succeeds on both layers. It may drop unused wires. Even retaining all shared external logic costs at most $N+2+A+2q$ nodes, including at most $q$ oracle sources. Copying an implementation of the continuation itself would instead charge $A+qB$ ordinary gates and $qr$ NOTs for $B$ gates and $r$ NOTs per copy. These are different cost models.

For a finite law of circuits this construction is per draw. Pointwise correctness on the tests is preserved in the favorable direction even for adversarial admissible evaluations on each draw. A deterministic theorem cannot simply be applied to one draw with error. Repetition with positive majority adds all copies and the majority gates. With separate oracle names, union measures and maximum incidences are bounded by the sums for the draws. A deterministic separator needs a separate correctness argument.

## Fixed masks

Assume $`u\le w`$ for a nontrivial comparison. For $`y_i=x\cap M_i`$, write $`v_i`$ for the number of holes of $`M_i`$. A negative failure with $`z_i=1`$ requires that the union of the mask holes and the negative holes have size greater than $w$. Thus $`V_i`$ is empty unless $`v_i\ge w-u+1`$. Also $`U_i`$ is contained in the permutations avoiding those $`v_i`$ cells. The exact locality is the probability of at least one simultaneous supply and failure, with the two controls evaluated on their own inputs. From the [fixed-mask avoidance bound](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#how-often-can-a-sparse-mask-keep-a-permutation),

```math
\mu\le \sum_{i:v_i\gt w-u}\Pr[\pi\subseteq M_i]
\le q\exp\!\left(-\lambda_n(w-u+1)/n\right),\qquad \lambda_n=1-o(1).
```

The [elementary avoidance argument](https://github.com/amcnamara/research-complexity/blob/e2f10ad7c217ac16be5fbf0896d2b34769a1d65d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#two-counting-facts-for-a-single-call) gives $`\lambda_n=1/2`$ for every $n$. The first construction can have $d=q$ even if the bound on $`\mu`$ is tiny. For example take distinct masks, each containing just the same permutation plus one extra edge, with all controls one and $`b\gt n+1`$. Then all their positive sets are the same singleton and all negative sets are $V$. With $`q\le N-n`$ such masks the union mass is exactly $1/n!$.

**One global exception.** Keep a call's translated $`z_i`$ wire for $`v_i\le w-u`$ and replace every other call by zero. On negatives the result can only decrease. On permutations outside

```math
E=\bigcup_{i:v_i\gt w-u}\{\pi:\pi\subseteq M_i\}
```

it can only increase. These are the directed replacements in [the supervisor's argument](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#lower-bound-by-replacing-calls). OR the output with **one** oracle forced to one on $E$ and zero on $V$. This restores every exceptional positive without risking any negative. Size is at most $N+2+A+2$, incidence at most one, and locality $`\Pr[E]`$ satisfies the displayed bound. This is useful when the bound is small. A successful cover of all permutations by sparse masks gives $`\Pr[E]=1`$.

## Why the two bounds separate on changing queries

Take a first call on $(x,1)$. For each cell $e$ enable a call with control one and data

```math
y_{e,f}=x_f\land x_e\land H_*(x,1)\qquad(f\in[n]^2).
```

The first reply is one throughout the test space since $`u\le w`$. Each later reply is therefore exactly $`x_e`$ there. The first rectangle is empty on the negative side and can be discarded. For each later call the rectangle is precisely

```math
\{\pi:e\in\pi\}\times\{X:e\notin X\}.
```

Already the same example works without the first reply by using $`y_{e,f}=x_f\land x_e`$. The changing data are the essential permission. With all $N$ cells there are at most $N$ shared conjunctions for the enables and $`N^2`$ data conjunctions. The positive load is $n$. Each area is $`u/n^3`$, their sum is $u/n$, and the union is **all pairs**, as $X$ omits some edge of every permutation.

Incidence can also vary with which rows are exposed. With sites from just one fixed row the positive load is one and the union measure is $`u/n^2`$. With $m$ distinct selected rows it is exactly the probability some selected row belongs to $R$ and has partner outside $C$. In particular taking all rows is decisive. These quantities count a shared answer just once.

### Essential replies and recoding

Use an outer positive circuit computing matching on the vector of later replies, by OR over the permutation conjunctions if necessary. This is an exact repair for $`H_*`$ on the **whole cube**. On a positive board the vector equals the board. On a negative it is a subgraph of it. This outer circuit can be large. The example imposes no polynomial upper bound on exact repair.

In this cut every true edge of a permutation is mandatory for any sufficient accepting clamp of true replies. Removing even one destroys its only matching. Every absent cell at a test negative is mandatory for any sufficient rejecting clamp of false replies. Adding any one missing cell permits matching its row across the hole, the remaining $k-1$ restricted rows into $C$, and the other rows into the unused columns. Consequently even optimal truthful clamp policies charge every pair. This uses the [archived certificate criterion](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/what-negative-gate-certificates-cost-on-cliques-and-colorings.md#the-extremal-evaluations).

In fact **any** monotone recoding whose only inputs at the cut are oracle markers and constants must have locality one if its output separates. If a pair is outside their union, every worst-case marker at the positive is at most its value at the negative. The same holds at the output, a contradiction. Thus grouping markers or changing the outer monotone computation cannot rescue that interface, regardless of size or incidence. This is a restriction on access. Feeding the ordinary wires $`x_e`$ instead removes the entire oracle cost in this example on the promise.

The cheaper first stage alone already refutes a size-only claim about the automatic rectangles. It can also precede *any* exact repair for $`H_*`$ at polynomial additive cost since its output board has the same matching bit on every input. This observation concerns the rectangles for the specified calls. It gives no obstruction to simplifying, ignoring or reinterpreting that stage with access to the original bits.

## The theorem one would still need

[Theorem 1.2](https://cjtcs.cs.uchicago.edu/articles/2018/1/cj18-01.pdf#page=4) concerns exact clique edge sets versus complete multipartite graphs with precisely one fewer part than the clique size. For $`5\le K\le n^{1/4}`$ it gives size $`n^{\Omega(\sqrt K/d)}`$ with locality at most $1/16$ and incidence at most $`d\ge1`$. Its construction attains $`n^{O_\epsilon(\sqrt K)}`$ with incidence one and locality at most any fixed $`\epsilon\gt0`$. The second marginal comes from a coloring conditioned on using every color. The theorem gives no matching conclusion. A matching lower bound under corresponding restrictions would still need a translation controlling **both** costs. For fixed masks this is already simpler by direct substitution. For adaptive queries the raw rectangles can fail before any such lower bound is used.
