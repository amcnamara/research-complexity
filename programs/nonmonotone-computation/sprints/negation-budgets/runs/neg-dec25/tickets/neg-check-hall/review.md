# CHECK · Can one exact Hall size force many gates?

**Confirmed for the assigned separator.** Take any integer $`n\ge 2^{200}`$ and integer $`1\le k\le n^{1/16}`$. On $`n^2`$ independent edge bits let a deterministic nonuniform monotone Boolean DAG with one output accept every permutation and reject every board

```math
H(U,V)=\mathbf 1-\mathbf 1_{U\times([n]\setminus V)},
\qquad |U|=k,\quad |V|=k-1 .
```

It uses **strictly more** than $`n^{k/200}`$ binary AND and OR gates, with arbitrary depth and fan-out and free inputs, wires and constants. All other values are unrestricted. The explicit threshold for $n$ is sufficient and was not optimized. No external hardness or sunflower theorem is needed.

I reviewed `neg-residual-hall` at `9cfcb06b00ddaf331d80cb61cdf6ba888d435c12` only. The default pin contained [separator.md](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md) and [Steer.lean](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/Steer.lean). I verified both SHA-256 digests against the [review record](../../results/neg-check-hall.json). This verdict covers the displayed promise, including its exact exponent. It says nothing about preservation through a shared NOT, a particular restricted host, or any other consequence. For the [extract obligation](../../../../../../OBLIGATIONS.md), the missing step is to obtain both test classes on one surviving set of independent edge bits with the claimed cost.

## Blind controls

I had reviewed five earlier claims in this run and knew Hall examples, sparse upper bounds and matching approximation methods. I had no known exposure to this precise proof. The record contains the test and prior exposure frozen at 05:43:17 UTC on 26 December 2026. Before opening the pin I had the essential-edge test, the shared-vertex problem and the idea of dualizing. Below I work out those controls and then audit the pinned argument.

* For an edge $e$, pick a permutation through it and $k$ rows including its row. Use the images of the other chosen rows as $V$. The rejected board contains every other permutation edge. A circuit ignoring $e$ would accept it by monotonicity. Thus all $`n^2`$ variables reach the output. With $a$ binary gates in the output cone, connectedness gives $`2a\ge a+n^2-1`$, even allowing shared wires and constants. This already proves the strict bound for $`k\le399`$, since $`n^{399/200}\le n^2/2`$.
* A Hall test on a nonempty row subset $S$ requires at least $`|S|`$ distinct neighbors. On $H(U,V)$ it fails precisely for $S=U$. Any fixed collection omitting one $k$-set misses its board. Even if rows are first grouped by colors, a threshold of $k$ on the pooled neighborhood passes as soon as one row outside $U$ supplies every column. Testing all $k$-sets costs $`O(kn\binom nk)`$ gates by a threshold table. Restricting to just a free $k$ by $k$ block with a fixed permutation outside admits the full matching subset recurrence in $`O(k2^k)`$ gates. This restriction loses the necessary dependence on $n$. These controls alone give no general growing-$k$ lower bound.
* Replacing a collection of singleton edge terms by their empty intersection can be expensive. For $t$ distinct edges with one common row and independent uniform $U,V$ of the stated sizes, the probability that all are absent equals
  $`(k/n)\binom{n-t}{k-1}/\binom{n}{k-1}`$.
  Taking $`t=\lfloor n/(2k)\rfloor`$ leaves probability at least $`k/(2n)`$ by a union bound on $V$. With a common column the probability is $`(1-(k-1)/n)(k)_t/(n)_t`$, using falling factorials. The pin avoids this asymmetry by charging its closure error on permutations.

## Uniform permutation estimate

Use $`s=n^{3/2}`$, $`\epsilon=n^{-10k}`$, $`x=\log_2 n`$. Consider a law on $t$-matchings, $`1\le t\le k`$, on shores of common size $`n-k\le m\le n`$. Assume the chance of extending any $j$-edge specification is at most $`s^{-j}`$. We need a random permutation to contain a member of the support with probability strictly above $`1-\epsilon`$.

Pair two independent random orders. Read $`R=\lceil40k\ln n\rceil`$ groups of $`L=\lfloor m/(32kR)\rfloor`$ pairs. Here are explicit margins for the floors. Since $`R\le41kx`$ and $`m\ge n/2`$, the quantity being floored is at least $`n/(2624 k^2 x)\ge2`$. Hence

```math
L\ge \frac{n}{8192 k^2 x},\qquad
\frac{k^2}{L}\le8192 x n^{-3/4},\qquad
\frac{k n^2}{Ls}\le8192 x n^{-5/16}.
```

Both last bounds are below $1/64$ at $x=200$ and decrease thereafter. The remaining size $b$ before each group satisfies $`b\ge m-RL\ge L`$.

Let $w_v$ be the probability of touching vertex $v$, so $`w_v\le m/s\le 1/\sqrt n`$ and $`\sum_v w_v=2t`$. Let $W$ sum these weights on all exposed vertices at the end. For any specified $j$ distinct vertices the inclusion probability is at most $`(RL/m)^j`$ by multiplying the two falling-factorial bounds. In the expansion of $`\exp(\sqrt n W)`$ over vertex indicators every coefficient is nonnegative. Using $`e^u-1\le(e-1)u`$ for $`0\le u\le1`$ gives

```math
\mathbb E e^{\sqrt n W}\le
\exp\big((e-1)\sqrt n\,2tRL/m\big),
\qquad
\Pr[W\ge1/2]\le e^{-\sqrt n/3}.
```

Condition on a concrete past of weight below $1/2$. The lost probability mass is at most that weight. Normalize the survivors to a law $\nu$, so each containment bound increases by at most a factor of two. The next group contains a specified remaining $j$-matching with probability $`p_j=(L)_j/(b)_j^2`$ by assigning its pairs to distinct positions. Write $X$ for the mass under $\nu$ contained in this group. Then $`\mathbb E X=p_t`$. Two independent samples from $\nu$ contribute zero to the joint event if they conflict, and otherwise contribute $`p_{2t-j}`$ for overlap $j$. Given the first sample the chance of overlap at least $j$ is at most $`2\binom tj s^{-j}`$ for $`j\ge1`$.

For $`i\le 2t`$ and $`a=L,b`$, the ratio $`(a)_i/a^i`$ is between $`1-2k^2/L\ge31/32`$ and one by the product inequality. Thus $`p_{2t-j}/p_t^2\le (32/31)^4(b^2/L)^j`$. With $`z=n^2/(Ls)`$, we get

```math
\frac{\mathbb E X^2}{(\mathbb E X)^2}
\le (32/31)^4\left(1+2\sum_{j=1}^t\binom tj z^j\right)
\le (32/31)^4(1+2/63)\lt2
```

by summing the geometric series with ratio $`tz\le1/64`$. Cauchy–Schwarz gives a conditional hit probability above $1/2$. Iterate on histories still under the weight limit and still missing. We never condition a group on the final weight. The chance of missing in the entire permutation is bounded by

```math
e^{-\sqrt n/3}+2^{-R}\le2n^{-20k}\lt\epsilon,
```

since $`n^{7/16}\ge60x`$ and $`\ln 2\gt1/2`$. All these estimates hold after any fixed matching of at most $k$ edges has been removed.

## Closure and the gate count

Dualize the circuit by swapping AND with OR and the constants. The dual on $Y$ computes $`1-C(\mathbf 1-Y)`$. On $`Y=\mathbf 1-\pi`$ for permutation $\pi$ it must reject. For each node use an upward family $F$ of partial permutations of size at most $k$. Write $[F]$ for permutations extending some member. Insert an absent record and its legal supersets whenever the conditional probability of $[F]$ given that record exceeds $`1-\epsilon`$. Each step adds at most $\epsilon$ in unconditional measure. At most $`\sum_{i=0}^k n^{2i}\le n^{3k}`$ steps are possible.

**Independent count for a closed family.** Fix any partial permutation $P$. Let $A$ consist of its inclusion-minimal completing matchings of one size $`t\le k-|P|`$ on unused vertices. Write $c(D)$ for the number containing $D$. I get $`c(D)\le s^{t-|D|}`$ for $`|D|\le t`$ by descending induction. At size $t$ there is at most one. If a smaller $D$ violates the bound, draw uniformly from its fiber and delete $D$. For any nonempty additional disjoint specification $B$ the remaining containment probability is

```math
\frac{c(D\cup B)}{c(D)}
\le \frac{s^{t-|D|-|B|}}{c(D)}
\lt s^{-|B|},
```

with zero probability for oversized or incompatible requests. The permutation estimate on the vertices left by $`P\cup D`$ forces $`P\cup D\in F`$ by closure, contradicting minimality. Taking $D$ empty gives the required $`s^t`$ bound. This argument works separately at every possible record.

At input $`Y_{ij}`$, start with the records pairing row $i$ away from $j$. These represent the input exactly on permutation complements. Constants start with no records or all records. OR starts with the union and AND with the intersection of the closed child families. Intersecting partial witnesses can discard acceptances, which is safe because $`[F_1\cap F_2]\subseteq[F_1]\cap[F_2]`$. Outside the union of all the new acceptance sets from closure, membership implies actual acceptance by topological induction. Each node contributes once, even under unrestricted reuse.

Now take $`k\ge200`$ and suppose the gate bound fails. Merge duplicate sources. Counting all nodes gives $`G\le n^{k/200}+n^2+2\le3n^{k/100}`$. Since the dual always rejects permutation complements, the final family represents measure at most $`G n^{3k}\epsilon\lt n^{-k}`$. A single member gives at least $`1/(n)_k\ge n^{-k}`$, so the final family is empty.

## Adaptive paths by fixing positions first

Here is a separate check on the most sensitive union bound. Set $`h=\lceil k/8\rceil`$ and $`d=2(h-1)`$. On the $`U\times V`$ board run the pinned procedure with a partial matching $P$. Say yes if $`P\in F`$, no if no legal completion inside the board suffices. Otherwise attempt a minimal extension of size $t$. Every subset stays in the board, so it is globally minimal at $P$. Fail if adding $t$ brings the running total to at least $h$. Otherwise ask for partners of all its endpoints, in a fixed order, skipping those already paired. Branch over all available partners. Continue with the actual pairs. A completed stage records at most $2t$ pairs. Before failure there is room, because $`3d\lt3k/4\lt k-1`$. If there is no failure, the total strictly increases between stages and every path terminates within $d$ pairs.

Choose independent uniformly ordered samples of sizes $k$ and $k-1$. Imagine a failing path with a specified composition of its cumulative total $j$. For each attempted edge write down the two **positions** of its endpoints in the samples in the order of the proposal. Also specify the opposite position for each endpoint's reply. For a skipped question or the last stage, put position one in the unused field and ignore it. There are at most $`k^{4j}`$ position schedules. Use a canonical order on the proposed edges, for instance by increasing row, so a given matching has just one allowed list of values. The number of stages and their sizes fix all boundaries.

For each fixed schedule verify only the following necessary conditions, ignoring tie-breaking, earlier stops and the absence of better choices.

1. All past positions revealed have been paired and are in $P$. Discard schedules that reuse any such position in the next proposal or repeat positions on one side within it.
2. Reveal just the proposed values. Given the previously revealed positions and values, the remaining arrays are independent uniform samples without replacement. All checks made so far depend only on revealed values. The global list at $P$ has at most $`s^t`$ eligible proposals. The probability of any one specific ordered assignment to those fresh positions is at most $`(n-k+1)^{-2t}`$. Thus passing this stage costs at most $`(4/\sqrt n)^t`$ in probability.
3. Unless this is the last stage, reveal the scheduled replies as needed and discard illegal branches. This only decreases the probability. All newly named positions are now paired, including second endpoints of proposed edges whose first answers disagreed. Asking only one end could lose this invariant.

This test covers every failing path. Multiplying conditional bounds for fixed schedules and summing over at most $`2^j`$ compositions gives failure probability for one node at most

```math
\sum_{j\ge h}(8k^4/\sqrt n)^j\le2 n^{-h/5},
\qquad 2G n^{-h/5}\le6 n^{-3k/200}\lt1 .
```

The pin's count by names also works. For each fixed transcript, membership of all its distinct names on the specified shores costs at most $k/n$ per name as a product bound. A reply to a fresh query can reuse at most $t$ currently named free opposite endpoints, all from this attempt. Fresh replies have total weight at most $`n(k/n)=k`$. Including a possible skip gives at most $`2k+1`$ per endpoint. Each attempt therefore costs at most $`s^t(k/n)^{2t}(2k+1)^{2t}\le(9k^4/\sqrt n)^t`$. Even the resulting base $`18k^4/\sqrt n`$ is at most $`n^{-1/5}`$ here. Both counts give **one pair** $U,V$ working for every node and every path.

## Passing acceptance through shared gates

Evaluate the dual at the indicator of $`U\times([n]\setminus V)`$. I use the stronger invariant that at every true node **any** legal record of length at most $d$ can be extended within $`U\times V`$ to a member of its family.

At a true input $`Y_{ij}`$ we have $`i\in U`$ and $`j\notin V`$. Row $i$ is either already paired away from $j$ or can take a free column. Constant one is immediate. For an internal true node, start from the given record. Follow a true child's tree for OR or both true children's trees successively for AND. At each question respect the common matching, otherwise choose a fresh partner. The current local record is contained in the common one, so each branch is legal. A traversal adds at most $d$ pairs. Including the starting record costs at most $3d$, strictly below the smaller shore size. A no leaf is impossible by the child invariant applied to its local record. Upward closure carries the yes witnesses to the final common record, where union or intersection suffices. This proves the invariant without recursively paying for descendants.

The dual output is true by the promise. Applying the invariant to the empty record contradicts emptiness of its family.

## What was checked

* **Formal.** Using Lean 4.19.0, I replayed the exact pinned `Steer.lean`. Its `answer`, `walk`, `twoChildren` and `dag` prove local steering and output existence for legal boards with room, upward labels, the stated trees and the true-node rules. In particular its `Live` is the stronger invariant above. Supplying those hypotheses for this circuit is a hand step. My [ClosedCount.lean](ClosedCount.lean) proves `bound` and `extensionCount` for canonical distinct uniform minimal sets. Take $`q=n^3`$ in the squared count. `Good D` means $`P\cup D\in F`$ and `CloseSpread` assumes that a nonempty spread fiber below full rank forces this membership. All six axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`.
* **By hand.** The permutation estimate, its implication for `CloseSpread`, circuit translation, closure error, construction and simultaneous success of the trees, application of the formal interfaces and all asymptotic arithmetic are hand deductions. There is no end-to-end formal circuit lower bound here.
* **Finite.** [controls.py](controls.py) checked the star counts at 140 parameter triples through $n=7$. For $`b=5,L=4,t=2`$, enumeration of 14,400 ordered prefix pairs gave the expected joint probabilities for 40,000 event pairs, including 32,600 conflicts. For two singleton attempts in a marked-edge family on a five by five board, 996 combinations of exposed histories and fresh slots gave the claimed conditional sampling law. These test identities on small boards outside the asymptotic regime.

To replay from the repository root, use the project Lean toolchain and Python with assertions enabled.

```sh
set -eo pipefail
base=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets
rev=9cfcb06b00ddaf331d80cb61cdf6ba888d435c12
python3 -B "$base/neg-check-hall/controls.py"
git show "$rev:$base/neg-residual-hall/Steer.lean" | (cd lean && "$HOME/.elan/bin/lean" --stdin)
(cd lean && "$HOME/.elan/bin/lean" "../$base/neg-check-hall/ClosedCount.lean")
```

## Literature boundary

[Cavalar, Göös, Riazanov, Sofronova and Sokolov, v2](https://arxiv.org/pdf/2507.16105v2), Definition 1 and Lemmas 2–4, use the odd-cut distribution with a matching sunflower and DNF approximation. A cut with both colors represented on more than $k$ columns each can have every row of degree at least $k$. The present promise supplies no rejection guarantee there.

[Rao, revision 5](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf), Lemma 5, Corollary 7 and §3, uses incidence to a uniform vertex set and a related extraction of a spread residual. Our rejected boards are incidence graphs of exactly $n-k$ rows and $k-1$ columns. Uniformly sampling a cover of fixed total size allows other splits. For example, even $k$ covered columns give every row at least $k$ neighbors. Also the random object required to hit the spread law in this proof is a **permutation**. I used neither paper as a premise.

I checked the two primary PDFs against the [source manifest](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv), searched local history and the program index for monotone Hall separators and small rectangles, and checked public search and the academic graph under arXiv 2507.16105, DOI 10.1145/3798129.3800824 and Rao's indexed title. The graph includes S2AG CS dated 10 November 2026, Crossref to arXiv links through July 2026 and arXiv metadata through 25 December 2026. Citation and version coverage is incomplete. I checked the preprint text for Cavalar et al. and did not compare the proceedings text line by line. **Priority remains open.**
