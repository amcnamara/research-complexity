# Repairing a complemented threshold by calls on subgraphs

**Candidate for reuse.** In the range where a permutation lies below the threshold, polynomial-size repair for every continuation is possible exactly for $`w=O(n\log n)`$. A fixed list of masks suffices. Even choosing every queried edge separately by an arbitrary shared monotone DAG that reads earlier replies cannot extend this range. The lower bound uses two hand lemmas from the [one-shape argument](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md). The [independent Hall check](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) confirmed the separator, including the two inputs. This extension to calls awaits independent review. A [sharper comparison](sharp.md) also bounds the number of calls separately given a total budget.

## Interface and cost

Write $x$ for an $n$ by $n$ board, $`N=n^2`$, $`T=\mathrm{PM}`$, $`b=N-w`$ and $`g(x)=[|x|\ge b]`$. Take integral $`0\le w\le N`$. A single supplied Boolean function $H$ satisfies

```math
H(y,\neg g(y))=T(y)\qquad\text{for every board }y.
```

Use one nonuniform deterministic DAG with constants, free wires, unrestricted depth and fan-out, $A$ binary AND or OR gates and $q$ calls. At each call, all $`N+1`$ bits $`(y,z)`$ can come from inputs, constants or any earlier nodes. Require $`y\subseteq x`$ on actual executions. Only the one-bit reply $`H(y,z)`$ is exposed. The supplied function may behave arbitrarily off its guarantee. The output must equal $`T(x)`$ everywhere. A repair may depend on the description of $H$. Charge $`A+q`$, including every available monotone prefix gate in $A$. The upper bounds work without seeing the description.

If instantiating $H$ costs $B$ binary gates and $r$ NOTs after the cut, placing a fresh copy at each call costs $`A+qB`$ binary gates and $`qr`$ NOTs. A single reply can be used any number of times. The estimates allow common external work. They give no free reuse of the internal nonmonotone wires across different arguments. In particular, if the original circuit had $`r+1`$ NOTs, the new construction need not save a NOT overall.

## Bounds

* If $`b\le n`$, one call suffices for every $w$ in this regime. Return $`g(x)\land H(x,0)`$. A positive board contains at least $n$ edges. If $g$ is true the answer is legal, and if $g$ is false the output must be zero. A threshold table and the last AND cost at most $`2Nb+1`$ binary gates (use the constant one as $g$ for $`b=0`$).
* Suppose $`b\gt n`$. When $`t=\lceil(w+1)/\lfloor n/2\rfloor\rceil\le n`$, there is a repair with $`q=2^t`$ and $`A=q-1`$. Over this whole regime $`b\gt n`$ the minimum total cost is at most $`\exp(O(1+w/n))`$, allowing direct monotone computation.
* For all sufficiently large $n$, let $k$ be any integer satisfying

```math
200\le k\le n^{1/16},\qquad 64kn\ln n\le w\lt n^2-n.                 \qquad (1)
```

Then **one** legal $H$ forces $`A+q\gt n^{k/200}`$ for every repair, even just to accept all permutations and reject all boards missing a rectangle of one prescribed shape $`k\times(n+1-k)`$, with the short side consisting of rows.

For example take $`k=\min(\lfloor n^{1/16}\rfloor,\lfloor w/(64n\ln n)\rfloor)`$ when it is at least 200. This gives $`\exp(\Omega(\min(w/n,n^{1/16}\ln n)))`$. Thus the exponential order in $`w/n`$ matches the elementary upper bound from a sufficiently large multiple of $`n\ln n`$ through $`n^{1+1/16}\ln n`$. The lower bound is on the **sum**. Charging only calls would permit zero calls by computing $T$ directly.

For a sequence of thresholds, unbounded $`w/(n\log n)`$ on the lengths with $`b\gt n`$ contradicts any single polynomial bound along a subsequence. A ratio tending to infinity on those lengths gives eventual superpolynomial cost there. Lengths with $`b\le n`$ impose no such restriction. This distinction matters when taking the deficit all the way to the bottom of the cube.

## Fixed masks suffice for the upper bound

Use the [supervisor's covering observation](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#upper-bound-by-covering-permutations). Here is an explicit menu. In each of the first $t$ rows choose one of two disjoint sets of $`\lfloor n/2\rfloor`$ columns to delete. Wire deleted cells to zero and copy the other bits. Each of the $`2^t`$ masks deletes at least $`w+1`$ cells from the complete board. Thus $g$ on the query is always zero and $`H(y,1)=T(y)`$. OR all replies. No subgraph of a negative board can pass. For any permutation contained in $x$, one can avoid its edge in each of the $t$ rows, so some query retains that permutation. For $`t\gt n`$, $`w=\Omega(n^2)`$. Without calls, compute the predicate for matching the first $`|S|`$ rows onto each column subset $S$ by OR over the last row's partner, starting at the empty set. This takes at most $`2\sum_S|S|=n2^n`$ binary gates.

A permutation cover alone does not prove an adaptive lower bound. The retained cells of a call may vary with the input. Even a single query can retain every permutation, as $`y=x`$ shows. Its behavior on negatives then matters.

## The adverse continuation

Use the same function as in the [unchanged-data argument](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md),

```math
H_*(y,z)=(g(y)\land z)\lor((g(y)\lor z)\land T(y)).
```

This is the majority of the three bits, legal and monotone in every argument. An ordinary polynomial-size matching circuit, a threshold table and four gates implement it. In the original circuit one can put the NOT of $g$ before every NOT used to implement $T$. No bound on those later NOTs is needed.

On input a permutation $`\pi`$, the reply is $`z\land [y=\pi]`$, since $`y\subseteq\pi`$ and $`b\gt n`$. On a negative $x$ the reply is $`z\land g(y)`$ since $`y\subseteq x`$. The first identity gives a way of certifying zero on permutations. The second poses the main difficulty. More than $w$ distinct query coordinates can be zero for different reasons. We need many of those reasons to hold on **one** partial matching.

## Two inputs from the one-shape proof

Here are the precise [closure](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#2-close-one-family-per-gate) and [path count](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#3-short-queries-on-two-unequal-sets) used below. Their hypotheses refer to families of partial permutations, with no hypothesis on how a family is generated.

A label $F$ is an upward family of matchings of size at most $k$ on the $n$ by $n$ board, with upward closure confined to that domain. Write $`[F]`$ for full permutations containing some member. Set $`\epsilon=n^{-10k}`$. If a partial matching $P$ is absent but a uniform permutation conditional on containing $P$ lies in $`[F]`$ with probability greater than $`1-\epsilon`$, insert $P$ and its supersets. Iterate to closure. At most $`n^{3k}`$ partial matchings are available and each insertion adds at most $`\epsilon`$ to the unconditional measure. Keep one closed label per node.

1. For any closed $F$ and any fixed partial matching $P$, at most $`n^{3j/2}`$ inclusion-minimal extensions of size $j$ take $P$ into $F$. This uses the [permutation hitting estimate](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#1-a-random-permutation-hits-a-spread-family) after removing a maximal dense subset. In particular this estimate concerns conditional cylinders even when $P$ is nonempty.
2. Choose uniform independent sets $U$ of $k$ rows and $V$ of $`k-1`$ columns. For a fixed closed $F$, except with probability at most $`2n^{-h/5}`$, where $`h=\lceil k/8\rceil`$, there is a partner-query tree on $`U\times V`$ of depth at most $`d=2(h-1)\lt k/4`$. A fresh query names a row or column, branches over every unused opposite partner and records that pair. The record starts empty. A yes leaf has record in $F$, and a no leaf has no extension in $`U\times V`$ in $F$. One does not assume a full bijection of the unequal shores.

For the second input, try a minimal extension in the restricted board and query **both** endpoints of every proposed edge, skipping paired vertices. Every new attempt of size $j$ names $`2j`$ fresh vertices. The first input bounds choices even after adaptive replies. Overcount paths before sampling the sets, charging $`k/n`$ for each distinct name and at most $`2k+1`$ in total for each reply. The multiplier is at most $`(9k^4/\sqrt n)^j`$. Summing over compositions of attempted size at least $h$ gives the stated failure bound. This calculation does not condition the random shores on which extension was chosen.

## Label the entire adaptive circuit

A label represents **zero** at a node on permutation inputs. Start an input $`x_{ij}`$ with the matchings pairing $i$ to a column different from $j$. At zero take everything, at one take nothing. For AND take the union of the child labels, for OR the intersection as families of partial matchings. At a call with query wires $`y_e`$ indexed by cells $e$ and wire $z$ take

```math
F_z\ \cup\ \{P:\ \exists e\in P,\ P\in F_{y_e}\}.                 \qquad (2)
```

Close the initial family at **each** node. Formula (2) uses only already constructed labels. It is upward, and the cell witnessing a missing edge must belong to $P$. Mere absence of some cell off the permutation would certify nothing.

Off the union of all changes in full-permutation acceptance caused by closure, $`\pi\in[F_a]`$ implies value zero at node $a$ on $`\pi`$. This follows in topological order, using the first reply identity for (2). For an intersection one common partial witness suffices. All shared nodes, including each whole call, are charged once. If $`A+q\le n^{k/200}`$, merge equal inputs and constants to obtain at most $`G\le n^2+2+A+q\le3n^{k/100}`$ nodes. The output label has measure at most $`G n^{3k}\epsilon\lt n^{-k}`$, since every permutation must pass. It is empty because any one partial matching would have measure at least $`n^{-k}`$.

Since $`2Gn^{-h/5}\lt1`$, fix one pair $`U,V`$ with successful short trees for **all** these labels. Let $X$ be the complete board missing $`U\times([n]\setminus V)`$. It is negative by Hall's condition and misses $`k(n+1-k)\le w`$ cells. The same $X$ will be used at all calls, with the actual arguments computed there.

## Two counting facts for a single call

**One unmatched row.** Fix a record $P$ of size $`p\le d`$ on $`U\times V`$. Choose uniformly a matching $Q$ extending $P$ and covering all of $V$. One row of $U$ is left unmatched. For any of the short trees all of whose leaves say yes, with label $F$,

```math
\Pr[Q\notin F]\ \le\ \frac{d}{k-2d}\ \lt\ \frac12 .            \qquad (3)
```

Follow the tree using $Q$. The only possible failure is a question at the unmatched row. To see the bound, add a dummy column paired to this row. Each fixed history reached without failure conditions a uniform bijection just on its known pairs and $P$. The tree is fixed and its choices along that history are determined by the replies. A prescribed or already exposed pair cannot fail. At a new row, the dummy is uniform among at least $`k-p-d\ge k-2d`$ remaining positions. A real column always has a partner. Sum over at most $d$ questions. On success the leaf record is a subset of $Q$, giving membership by upward closure. In particular a **single** $Q$ witnesses at least half of any list of such labels by averaging, even if the trees are different or some wires are repeated. The distribution of $Q$ depends only on $`U,V,P`$.

**Avoidance.** On a remaining square of side $`m\le n`$, let $a$ cells be forbidden. A uniform bijection avoids them with probability at most $`\exp(-a/(2n))`$. Indeed, expose a vertex of maximum forbidden degree $D$ over **both** shores. Its partner is allowed with probability $`1-D/m\le \exp(-D/n)`$. After any allowed choice at most $`2D`$ forbidden cells are lost and the remainder is uniform. Induct with the original denominator $`2n`$, starting from the empty square. The bound is independent of the placement of the forbidden set.

## Pass zeros through the circuit at one negative

We show inductively that whenever a node is zero on $X$, **every leaf** of its tree says yes. Suppose instead that a no leaf has record $P$, of size at most $d$.

For an input missing from $X$, its row is in $U$ and its column is outside $V$. Keep its recorded partner or pair it to an unused column of $V$. This extends $P$ into the label. Constant zero is immediate. At a binary node follow one zero child tree for AND, or both zero child trees in sequence for OR, starting the common record at $P$. Use existing partners and otherwise choose any unused partner. The trees see only their own histories. At most $`3d\lt k-1`$ pairs are needed, and the final record lies in the initial parent label. Each case contradicts a no leaf.

At a zero call, if $`z=0`$ do the same with its tree and use (2). Otherwise $`g(y)=0`$, so the set $`D=\{e:y_e(X)=0\}`$ has size greater than $w$. By induction each of these wires has an all-yes tree. Use (3) at this call's no leaf to find **one** extension $Q$ of $P$, of size $`k-1`$, with $`Q\in F_{y_e}`$ for at least $`|D|/2`$ distinct indices $e$. Remove the indices incident to any row or column of $Q$. The surviving set $L$ has size

```math
|L|\ \ge\ |D|/2-2(k-1)n\ \gt\ 20kn\ln n .                       \qquad (4)
```

Here (1) gives the slack. The square of unused vertices has side $`n-k+1`$. A uniform full permutation extending $Q$ hits $L$ with probability greater than $`1-n^{-10k}`$ by avoidance. For each hit $e$, the partial matching $`Q\cup\{e\}`$ has size exactly $k$. It belongs to $`F_{y_e}`$ by upward closure and hence to (2). Closure of the call therefore puts $Q$ itself in the call label. This is an extension of the alleged no leaf inside $`U\times V`$. Only the auxiliary edge used in the conditional probability need lie outside the restricted board.

This contradiction proves the induction for a call with arbitrarily many adaptive predecessors. The output is zero on $X$, so its tree has a yes leaf, contradicting its empty label. This proves the lower bound under (1).

## Scope

The [unchanged-data correction](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/consequences.md#the-first-not-on-an-overlapping-matching-panel) permits $`O(n)`$ missing cells under the parent candidate. Querying subgraphs strictly improves this. The [dense interval test](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/consequences.md#two-different-promises) also permits $`O(n\log n)`$ but can reject every permutation. It cannot replace the mask cover here. The present lower bound allows arbitrary external positive gates and changing subgraphs at each call. It uses neither the selected-host premise nor a bound on the number of distinct masks. It does not exclude exposing internal wires, querying supergraphs, or using negations outside the calls.

For a finite input-independent distribution of valid repairs of bounded size with pointwise success at least two thirds, polynomial feasibility has the same cutoff. Independently repeat $`O(n^2)`$ times, take a positive majority by a threshold table and fix the samples by an exponential tail bound and union bound over all $`2^{n^2}`$ boards for the single adverse continuation. This amplification charges every repeated call and all majority gates. The deterministic quantitative lower bound then applies to the amplified size.
