# Informative replies with a full permutation's allowance

**Candidate for `reuse`.** On matching boards of side $n$, give each positive adaptive query up to $n$ extra cells relative to the original board on every actual execution. Write $`N=n^2`$, $`L=N-w\gt2n`$ and $`t=w/n`$. For any fixed polynomial budget and any fixed pointwise error below one half, the same adverse continuation rules out repair when

```math
\frac{w\ln\ln n}{n(\ln n)^2}\longrightarrow\infty .                                                   \qquad (6)
```

More precisely, polynomial repair for all legal continuations requires $`w=O(n(\ln n)^2/\ln\ln n)`$ along these lengths. The [fixed deletion menu](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#achieving-the-constant-one) still suffices for $`w=O(n\ln n)`$. For adaptive choices from polynomial lists of fixed pools of $n$ possible added cells the original cutoff $`w=O(n\ln n)`$ is exact. In general only the pool selection cost in [(9)](cover.md) keeps the proof from this cutoff. The list length has a matching obstruction even for informative replies. This leaves the unrestricted cutoff open. This is a change in the covered **addition budget** from the [previous result](https://github.com/amcnamara/research-complexity/blob/94f982c50be57e45a760625a20451e1e5022cbff/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-additions/repair.md) for $`b\le n/64`$. Its sharper call and deficit guarantees remain specific to its range.

## Model and initial simplifications

Keep [the same interface](https://github.com/amcnamara/research-complexity/blob/94f982c50be57e45a760625a20451e1e5022cbff/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-additions/repair.md#interface) with addition allowance $n$. One nonuniform positive DAG with binary AND and OR, free inputs, constants and wires, arbitrary depth, fan-out and reuse must decide total bipartite perfect matching $T$. At each call all data bits and a control $z$ may use earlier wires. Let $`g(y)=[|y|\ge L]`$. Use a single known continuation at all sites,

```math
H_*(y,z)=\mathrm{Maj}(g(y),T(y),z),\qquad H_*(y,\neg g(y))=T(y).
```

Count all $A$ external gates including the prefix, and $q$ calls regardless of reuse. Duplicating a continuation with $B$ binary gates and $r$ NOTs costs $`A+qB`$ binary gates and $`qr`$ NOTs. The proof does not price arbitrary resynthesis. We allow a finite input-independent law of such circuits with expected polynomial $`A+q`$. In each draw every actual query $Y$ must obey $`|Y(x)\setminus x|\le n`$ for every $x$. The proof evaluates the actual monotone query maps induced by $`H_*`$ even on inputs where the output may err.

Use permutation positives and boards missing a rectangle on $k$ rows and $`n+1-k`$ columns as negatives. At a call on a permutation, $`|Y(\pi)|\le2n\lt L`$ so a one requires both a matching and a true control. On a negative a zero with control one implies both a failed threshold and **no matching in the data**, regardless of additions. The second part will protect the new ordinary guards.

A reply constant on both test layers, or equal to its control there, can be replaced on the tests by that bit. Do this in the analysis, keeping the actual tuples for all estimates on auxiliary boards. The two evaluations agree inductively on the tests. It would be invalid to silently assume a new addition promise off the tests after such a simplification. Even a nonconstant response can be uninformative after ordinary substitution. For example, use a fixed permutation with one edge gated by $`x_e`$, all other edges constant, and control one. This is allowed and gives exactly $`x_e`$ on every board. It can distinguish a positive from a negative, yet under uniform positives the permutation agrees with the fixed one in only one position on average. For $e$ off the fixed permutation, conditional on containing $e$ the expected number of agreements is at most $`n/(n-1)`$. A $`1/n`$ fraction of positives succeed and almost all of these require changing at least half the partners. The original exchange estimate cannot simply be restricted to replies distinguishing a pair.

## Guard a nearly present template

Fix a permutation $`\tau`$ and relabel columns by it, viewing the template as the loops. For a parameter $h$ there is a positive circuit $`G_\tau(y)`$ with $`n^{2h+O(1)}`$ gates, satisfying

```math
T(y)=1\Longrightarrow G_\tau(y)=1,\qquad
T(y)=0,\quad|\tau\setminus y|\le h\Longrightarrow G_\tau(y)=0.      \qquad (7)
```

For all disjoint $S,B$ with $`1\le |S|\le h`$ and $`|B|\lt|S|`$, require a directed walk of positive length from $S$ to $S$ avoiding $B$. AND these tests together. Compute each by positive reachability through length $n$ on the remaining vertices, including walks to the same vertex. A shortest such walk needs no more steps. There are at most $`n^{2h+O(1)}`$ gates including all binary combinations.

If a matching exists, follow its permutation from each point of $S$ up to the next point of $S$ on the cycle. These stretches have disjoint interiors so at least one avoids $B$. Conversely a negative board has a row set $U$ with its neighbors contained in a smaller column set $V$. Take $`S=U\setminus V`$ and $`B=V\setminus U`$. Every vertex of $S$ lacks its loop. Thus $`|S|\le h`$ under the second premise. A walk from $S$ avoiding $B$ stays after its first step in $`V\cap U`$ and cannot return to $S$. This proves (7). The guard needs no identification of the missing template edges at execution time.

## Set the parameters

Work first with draws of size at most $`n^{a_0}`$, where $`a_0`$ is a fixed positive constant. Use $`C\gt a_0+6`$ and $`\theta_0=1/1024`$. In [the templates](templates.md) replace $`1/4`$ by $`\theta_0`$ and eight by $`2/\theta_0`$ in the conditional price. As detailed [here](exposure.md#consequence-for-the-circuit), increasing the fixed $K$ makes (3) and (4) valid down to this fraction. For every original call with data $Y$, on every permutation where possible fix one matching $`\sigma_\pi\subseteq Y(\pi)`$ by any deterministic tie rule. Obtain the fixed template list for this choice by (3)–(4), **before** the error tests. This uses $p$ and $d$ as in that lemma.

Take $`h=\lceil H\ln n\rceil`$ with $H$ a sufficiently large constant that $`h\ge1000(p+d)`$. Increase $H$ if necessary so the total number of listed templates over all original calls is at most $`n^{h/1000}`$. The list bound is independent of $H$. The auxiliary ordinary circuits (7) read their own actual data wires and are used only in the analysis. Add also one label node per template, an extra base label per call and binary combinations as below. Counting all these and the original nodes, use $`G\le n^{3h}`$ for large $n$.

Take tree cutoff $`l=100h`$, depth $`D=2(l-1)`$ and label width $`k=10^5 h`$. Then $`k=O(\ln n)`$, $`k\le n^{1/16}`$ eventually and $`\rho=D/(k-2D)\lt1/100`$. These are fixed multiples, independent of the input. The test distribution, including $k$, is common to all draws.

## Labels for one shared DAG

Use the [reviewed closure and path estimates](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#passing-from-labels-to-actual-evaluations) only for their arbitrary closed families and ordinary gates. They apply to these auxiliary gates and label nodes without a bound on the number of consumers. No verdict from that review is assumed on the new call rule.

A zero label is an upward family of partial permutations of at most $k$ pairs. It represents every permutation extending any member. Close at every node by adding a record and its supersets if a uniform completion is represented with probability above $`1-n^{-10k}`$, until stable. This enlarges represented mass by at most $`n^{-7k}`$ per node. Constants use all records at zero and none at one. Input $`x_{ij}`$ uses records assigning row $i$ away from $j$. AND takes union of labels and OR intersection. These rules also compute labels for all guards.

At an original call define $`F(R)=\{e:R\in F_{Y_e}\}`$ from the already closed labels of its data wires. Count **positions** even if wires coincide. To form its zero label, use these additional nodes.

1. The base node starts with the label of $z$ union the records with $`|F(R)|\ge w/2`$.
2. For each template $`\tau`$, start a separate node with the union of the labels of $z$ and $`G_\tau(Y)`$, and the upward family generated by the eligible records from [the segment estimate](segments.md). These are the records with at least $`w/2`$ forbidden cells, at least $`h/2`$ forbidden template cells, and at most $`h/100`$ common row and relabelled column endpoints. Take supersets **after** imposing the last condition on the generator.
3. Close each of these nodes. Combine their labels by binary intersection, closing after **each** intersection. Use the final label for the reply at all consumers. An empty template list leaves just the base node.

The binary combinations are needed. The negative proof can force each template separately and then combine two at a time. The positive proof outside closure errors can use a single template chosen in response to a proposed bad event.

## Positive error per original call

Exclude all closure errors, of total probability at most $`Gn^{-7k}`$. In topological order a represented permutation should give zero at a real node. Ordinary gates, including the guards, obey this implication outside earlier errors. Consider the first failure at an actual reply. Its value is one, so the control is one and the chosen matching exists. Every $`F(R)`$ with $`R\subseteq\pi`$ consists of actual zero data positions. Thus the same matching avoids **all** those sets. Neither a zero control label nor a guard label can explain representation, by (7).

By descending the binary intersections, every initial node represents this permutation before closure. Indeed a represented permutation gained at a closure was excluded, and a record in an intersection belongs to each child. The base node therefore supplies a set of at least $`w/2`$ forbidden cells. Every template node supplies an eligible generator contained in the permutation.

For at most $`\theta_0 n`$ changes, take the [unconditional cover](cover.md#upper-bound-by-sampling-without-pins) leaving mass at most $`n^{-C}`$. Apply [(8)](exposure.md) separately for each pool to the fixed data labels. Under (6) the total error here is at most

```math
n^{-C}+\exp\left(O_C((\ln n)^2/\ln\ln n)-\Omega(t)\right)
\le 2n^{-C}.
```

If the chosen new edges on every successful permutation already belong to one of at most a fixed polynomial number of pools per call, (8) instead costs just $`\mathrm{poly}(n)\exp(-\Omega(t))`$. This gives the same error bound as soon as $`t/\ln n\to\infty`$, with no need for (6). Such pools may depend on the site and draw. They can vary between permutations, and within a pool all activations and deletions may be adaptive. The earlier [(5)](short.md#variable-certificates) gives a simpler proof with a larger loss in the general case.

For at least $`\theta_0 n`$ changes suppose the probability were at least $`n^{-C}`$. By (4) choose a template and a short prescription under which the event together with (4) has conditional probability at least $`n^{-C-200}`$. Apply [the segment estimate](segments.md) to this very template under this prescription. Its hypotheses hold on the chosen event by the preceding paragraph. Its conditional bound is $`n^{-\omega(1)}`$, a contradiction. This second argument needs only $`t\gg\ln n`$. The total error charge is at most $`3n^{-C}`$ per **original call**, independent of the list length.

## Negative test and comparison

Choose independently uniform sets $U,V$ of $k$ rows and $`k-1`$ columns and delete $`U\times([n]\setminus V)`$ to get $X$. Use the [same simultaneous trees and common completion](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#the-same-completion-across-many-wires). Except with probability $`2Gn^{-l/5}`$, every closed label above has a tree of depth at most $D$ on these shores, with a yes leaf recording membership and a no leaf excluding all compatible recorded extensions there. For a tree with only yes leaves, a uniformly random matching $Q$ covering $V$ in $U$, conditioned on any feasible starting record of size at most $D$, belongs to its label with probability at least $`1-\rho`$. This follows by avoiding the single unmatched row along the tree. The estimates require $`3D\lt k-1`$, which holds here.

Also require for every listed $`\tau`$ that $`|U\cap\tau^{-1}(V)|\le h/100`$. The probability of any failure is at most

```math
n^{h/1000}\binom{k}{j}(k/n)^j=o(1),\qquad j=\lfloor h/100\rfloor+1,
```

by first fixing $U$ and testing any $j$ of its rows. Thus **every** completion $Q$ on these shores meets the common-endpoint constraint for each template.

On good shores every real node evaluating to zero has a tree with only yes leaves. Use the usual input argument and ordinary gates. For clarity, at a putative no leaf take its record as the starting condition for $Q$. When one child label is needed, it has conditional mass at least $`1-\rho`$. For an intersection of two required labels both are attained with positive probability by the union bound. The common completion belongs to the parent and contradicts that no leaf. The input case at a zero cell has the row in $U$ and column outside $V$. A completion pairs that row elsewhere with probability at least $`1-1/(k-D)`$ unless already paired elsewhere, which also suffices.

For a zero reply, first handle zero control by its child label. Otherwise more than $w$ positions are actually zero and $`T(Y(X))=0`$. At a no leaf of the base node the expected number of those zero positions **missed** by $F(Q)$ is at most $`\rho`$ times their number, by the child trees. Markov therefore gives the required half count except with probability at most $`2\rho`$. At a template node, if at most $h$ template cells are missing use the zero guard from (7). Otherwise repeat the same half-count argument for both the full set of zeros and the more than $h$ missing template cells. Failure probability at most $`4\rho\lt1`$ suffices at this one node. The resulting $Q$ itself is an eligible generator. This contradicts the no leaf. Finally the binary intersections propagate the all-yes property as above. No simultaneous union over templates of the $`4\rho`$ bound is made.

A uniform $Q$ extended uniformly to a permutation is unconditionally uniform by symmetry. Therefore the probability of rejecting $X$, less $`\rho+o(1)`$, is at most the output representation probability under uniform permutations. This in turn is at most the probability of rejecting a permutation plus $`Gn^{-7k}+3qn^{-C}`$. All bounds are uniform over the size-capped draws.

For a finite law with polynomial expected cost take the fixed exponent $`a_0`$ large enough that draws exceeding $`n^{a_0}`$ have probability $`o(1)`$ by Markov. Simply bound their contribution to the difference of rejection probabilities by one. A fixed pointwise error $`\epsilon\lt1/2`$ requires a gap of at least $`1-2\epsilon`$. When necessary, enlarge the fixed ratio $`k/h`$ above to make $`\rho\lt(1-2\epsilon)/2`$. All previous estimates hold for every such fixed ratio. This gives a contradiction under (6). If the necessary big-O bound fails, apply this argument on a subsequence along which the ratio diverges.

**Remaining question.** The proof allows a full $n$ additions at each actual query and does not require any minimum informativeness of the surviving replies. The uncovered range for general adaptive additions lies between $`n\ln n`$ and $`n(\ln n)^2/\ln\ln n`$. The [sharp obstruction to pool lists](cover.md#what-is-ruled-out) still allows other directed substitutions. There is no general bound here on eliminating the first NOT by unrestricted changes inside the continuation.
