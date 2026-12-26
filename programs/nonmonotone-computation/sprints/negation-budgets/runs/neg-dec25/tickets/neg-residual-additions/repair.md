# Allowing extra cells in adaptive matching queries

**Candidate result for reuse.** Write $`N=n^2`$, $`L=N-w`$, $`g(y)=[|y|\ge L]`$ and $`t=w/n`$. Here $b$ counts new cells per call. The earlier [subgraph comparison](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md) used $b$ for the threshold, now denoted by $L$.

* On lengths with $`L\gt n+b`$, every $`b=o(n)`$ preserves the sharp expected call bound. For $`t\to\infty`$ the single adverse continuation below forces

```math
\ln(2+A+q)=o\big(\min(t,n^{1/16})\ln n\big)
\quad\Longrightarrow\quad q\ge\exp((1-o(1))t).                    \qquad (4)
```

Here $A$ counts external binary gates and $q$ counts calls, in expectation. In particular at $`w=(c+o(1))n\ln n`$ and constant $`c\gt0`$ a polynomial budget forces $`n^{c-o(1)}`$ calls. The fixed menu attains $`n^{c+o(1)}`$. The worst-case minimum log total cost is $`(1+o(1))t`$ for diverging $`t=o(n^{1/16}\ln n)`$.
* On those same lengths even $`b\le n/64`$ preserves the polynomial cutoff. The premise of (4) gives at least $`\exp(\Omega(t))`$ calls by an elementary argument. The [joint estimate](linear.md) gives the full leading constant of (4) for this entire linear allowance when $`t=o(n)`$.
* At $`L\le n+b`$ with $`b\le n/64`$, every continuation has a polynomial repair. Even a constant number of calls suffices at pointwise error one third. Thus allowing **one** addition changes the answer at $`L=n+1`$, although it leaves the high-threshold asymptotics unchanged.

For clarity, over arbitrary sequences with $`0\le w\le N`$ and $`0\le b\le n/64`$ eventually, polynomial cost for every continuation holds **if and only if** $`w=O(n\log n)`$ on the subsequence where $`L\gt n+b`$. Ignore finitely many lengths. In this statement polynomial cost may mean deterministic exact, bounded pointwise error with a fixed size cap, or bounded pointwise error with expected cost. Necessity follows by taking a subsequence with $`t/\ln n\to\infty`$ if the proposed bound fails. The elementary lower argument also forces $`w=O(n)`$ on the high subsequence under polynomial total cost and bounded expected calls. The [one-call upper](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/consequences.md#the-first-not-on-an-overlapping-matching-panel) in that range already uses unchanged data.

## Interface

Use total bipartite perfect matching $T$ on two shores of size $n$. Fix an arbitrary Boolean function satisfying

```math
H(y,\neg g(y))=T(y)\quad\text{on every board }y .
```

Permit one-output nonuniform DAGs with free constants, inputs, wires and reuse, unbounded depth and fan-out, external binary AND and OR gates, and calls returning the single bit $`H(y,z)`$. Each of the $`N+1`$ arguments may be any earlier wire. On **each actual execution of each draw**, for every call, require $`|y\setminus x|\le b`$ where $x$ is the original board. Deletions are unlimited. No requirement is imposed on infeasible transcripts. Each repair may be designed knowing $H$, which is the same function at all sites. Require correctness everywhere, or pointwise error at most a fixed $`\epsilon\lt1/2`$ for a finite input-independent distribution. Charge all external gates including any prefix. If an instance of the continuation uses $B$ binary gates and $r$ NOTs, duplicating it at the sites costs $`A+qB`$ binary gates and $`qr`$ NOTs in expectation. A single reply may serve many wires. This accounting does not bound the number of NOTs needed under arbitrary resynthesis.

## Upper bounds and the new bottom interval

The [fixed-mask upper](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#achieving-the-constant-one) uses zero additions and remains valid. The batch construction has $`\ln(2+A+q)\le (1+o(1))t`$ for $`t\to\infty`$, $`t=o(n)`$. For bounded $t$, two disjoint half-row deletion choices on each of $`\lceil(w+1)/\lfloor n/2\rfloor\rceil`$ rows suffice. OR the replies with query bit one. Every query is below threshold and one choice retains any given permutation.

For $`L\le n`$ return $`g(x)\land H(x,0)`$, at cost one call and at most $`2NL+1`$ binary gates by a threshold table. Now let $`1\le a=L-n\le b`$ and $`2a\le n`$. A star is a row or a column of the full board. For each star $S$ choose two disjoint sets of $a$ cells in it. For each such set $D$ use the test

```math
g(x\cup D)\land H(x\cup D,0).                                     \qquad (5)
```

On a false guard the value is zero regardless of the illegal reply. On a true guard it is matching on the augmented board. OR these two tests within each star. AND over the $`2n`$ stars. A positive board contains a permutation and in each star one choice avoids that permutation's edge. The union then contains at least $`n+a=L`$ edges and has a matching. A negative board has a missing Hall rectangle with side lengths summing to $`n+1`$. All $`n-1`$ stars outside its two sides preserve the hole under either addition. Any such star rejects.

For $s$ tested stars this uses $`q=2s`$ calls and at most $`2s(2NL+1)+2s-1`$ binary gates by literal wiring, separate threshold tables and the final gates. For the randomized version sample $s$ independent uniform stars. Every positive always passes and every negative passes with probability at most $`((n+1)/(2n))^s`$. Already $`s=2`$ suffices for error one third when $`n\ge7`$. The elementary construction extends to $`a\le\min(b,n-1)`$ deterministically with at most $n$ choices per star, one avoiding each possible partner. No claim that these bottom costs are optimal is needed.

## What breaks on the test inputs

Take $`L\gt n+b`$ and the one legal function

```math
H_*(y,z)=\mathrm{Maj}(g(y),T(y),z).
```

It has an ordinary polynomial circuit and is monotone as a function of its arguments. In any fixed draw, every **actual** query board is therefore a monotone function of the original board by topological induction, even through earlier replies. Thus the [exchange lemma](exchanges.md) applies separately to every data tuple, with no limit on the size of its dependence on earlier calls.

On a permutation $`\pi`$, the data have size at most $`n+b\lt L`$. A one reply requires $`z=1`$ and a matching $`\sigma\subseteq y(\pi)`$. For $`b=1`$ this forces $`\sigma=\pi`$ but the data can also contain a new cell. For $`b\ge2`$ a different permutation can witness the reply. On **any** negative $X$ a zero reply requires

```math
z=0\quad\text{or}\quad g(y(X))=0 .                                \qquad (6)
```

This one-way implication holds even when additions have made $`T(y(X))=1`$. The original [subgraph identity](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#the-adverse-continuation) giving equality to $`z\land g(y)`$ can fail. For example fill just one cell of the missing rectangle of a maximal negative. The result has a matching. If it is below threshold, query one. If it is above or at threshold, query zero. Either way equality fails.

**Deficiency-two test.** Remove $`U\times([n]\setminus V)`$ with $`|U|=k`$ and $`|V|=k-2`$. One added cell gives at most $`k-1`$ neighbors of $U$, so the negative identity holds for $`b=1`$. More generally a deficiency of $`b+1`$ would keep the identity for $b$ additions if there were enough rows. The short trees then face $`b+1`$ unmatched rows, losing up to $`(b+1)d/(k-2d)`$ in the union bound for $d$ questions after at most $d$ fixed pairs. For deficiency two this still tends to zero when $`d=o(k)`$. We can keep the **original deficiency one** for every budget because the induction needs only (6). This avoids spending the addition budget in the tree-depth estimate.

## A permutation hitting at most a few certified zeros

The only new positive-side input needed by the [reviewed subgraph proof](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md) is a replacement for its per-call estimate. We spell out the argument since the conclusion of that review alone cannot be applied to these larger queries.

Suppose $`t\to\infty`$, $`1\le k=o(t)`$ and $`s=(1-o(1))w`$. For each partial permutation $P$ of at most $k$ edges let $`D(P)`$ be any set of cells fixed before sampling a uniform permutation $`\pi`$. Consider the event

```math
\begin{aligned}
&\exists P\subseteq\pi,\quad |P|\le k,\quad |D(P)|\ge s,\\[0pt]
&\forall R\subseteq\pi,\quad |R|\le k\ \Longrightarrow\space
  |\pi\cap D(R)|\le r .
\end{aligned}                                                     \qquad (7)
```

For $`r=o(t)`$ the probability is at most $`\exp(-(1-o(1))t)`$. For $`r\le t/4`$ it is at most $`\exp(-\Omega(t))`$. These bounds are uniform over the assignment. We use the universal line even though the first witness may depend on the entire permutation.

**Fixed cells.** On a square of side $`m=(1-o(1))n`$, fix $`v\ge(1-o(1))w`$ cells. Let $J$ count the hits of a uniform permutation. Keep each marked cell independently with probability $`1-p`$, where $`0\lt p\lt1`$. Avoiding the retained cells has conditional probability $`p^J`$. By the [fixed-set estimate](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#how-often-can-a-sparse-mask-keep-a-permutation) from [Brégman's inequality](https://doi.org/10.1006/jcta.1996.2727), the probability of avoiding any $a$ cells is at most $`\exp(-\lambda_m a/m)`$ with $`\lambda_m=1-o(1)`$ uniformly. Consequently

```math
\Pr[J\le r]\le p^{-r}\mathbb E[p^J]
\le p^{-r}\big(p+(1-p)e^{-\lambda_m/m}\big)^v
\le\exp\big(r\ln(1/p)-(1-p)(1-o(1))t\big).
```

Take $`p=\max(1,r)/t`$ for $`r=o(t)`$, or $`p=1/2`$ for $`r\le t/4`$. The latter gives a positive exponential rate even with the [elementary avoidance bound](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#two-counting-facts-for-a-single-call) $`\lambda_m=1/2`$, since $`1/4-(\ln2)/4\gt0`$.

**Variable cells.** Reveal pairs on $`\ell=\lceil n\sqrt{k/t}\rceil`$ distinct rows chosen uniformly and independently of $`\pi`$. From these pairs alone choose a subset $R$ of size at most $k$ maximizing the number of cells in $`D(R)`$ off the exposed endpoints. Given the reveal, the remaining permutation is uniform. If the maximum is at least $`v_*=(1-4\ell/(n-k))s-2kn=(1-o(1))w`$, the fixed-set estimate bounds the chance of at most $r$ hits there.

Conversely fix a permutation in (7) and one witness $P$. The reveal contains $P$ with probability at least $`((\ell-k+1)/n)^k=\exp(-o(t))`$. At most $`2kn`$ cells meet its endpoints. Conditional on inclusion, the expected further loss from $`D(P)`$ is at most $`2\ell |D(P)|/(n-k)`$, since any other cell touches at most two of the remaining pairs. With probability at least one half the loss is at most twice this bound. The resulting maximum is at least $`v_*`$. Whichever witness the reveal selects, the second line of (7) bounds its hits. Comparison proves both estimates. This uses the [same partial reveal](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/sharp.md#revealing-part-of-a-permutation) with a different conditional test.

## Transfer to the shared circuit

Use the [reviewed conditional closure and path estimates](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#passing-from-labels-to-actual-evaluations). The following identifies the changed hypothesis at a call and the probability charged for it.

1. For one draw assign every node an upward zero label $F$ on partial permutations of size at most $k$, closed at conditional error $`n^{-10k}`$. A full permutation is represented when it extends any member. Inputs use a different partner of their row. Constants use all records at zero and none at one. AND takes union, OR intersection. Close after each node. At a call start with

```math
D(P)=\{e:P\in F_{y_e}\},\qquad F_z\cup\{P:|D(P)|\ge s\}.
```

The assignment is determined by earlier labels. It is independent of the sampled tests. Count distinct cell indices even for repeated wires.

2. Outside earlier errors, a represented permutation gives zero at all preceding nodes whose label represents it. If this call replies one on such a permutation, $`z=1`$, and hence the first line of (7) must hold for a representation before closure. All cells in $`D(R)`$ are zero in the actual data for every $`R\subseteq\pi`$ of size at most $k$. A witnessing matching $`\sigma`$ is disjoint from every such set. Thus the second line of (7) holds whenever $`|\pi\setminus\sigma|\le r`$. Exclude the event of larger exchanges using [(2)–(3)](exchanges.md#parameters-used-in-repair). No independence of these exclusions is needed. For sublinear $b$ the total extra error per call is $`\xi\le\exp(-(1-o(1))t)`$. For $`b\le n/64`$ use $`r=\lfloor t/4\rfloor`$ and $`\xi\le\exp(-\Omega(t))`$. Each closure adds at most $`n^{-7k}`$ to the error per node, as before.

3. Choose independent uniform sets $U$ of $k$ rows and $V$ of $`k-1`$ columns. Use the board $X$ missing $`U\times([n]\setminus V)`$. Let $`d=2(h-1)=o(k)`$, $`\delta=d/(k-2d)`$ and $`s=(1-\delta)w`$. The path estimate costs at most $`2n^{-h/5}`$ per node for $`k\le n^{1/16}`$. It supplies one pair of shores for all nodes outside the exceptional restrictions. At a zero call on $X$ use (6). If the control is zero, steer its tree. Otherwise more than $w$ data wires are zero, counted by position. For a putative no leaf of the call, a uniform completion of its recorded pairs covering $V$ reaches each such child label with probability at least $`1-\delta`$. One common completion therefore reaches at least $s$ of them and belongs to the call label, contradicting the no leaf. The unchanged binary gate argument gives only yes leaves at every zero node.

4. A uniform matching of $V$ into $U$ extended uniformly to a permutation is unconditionally uniform. As in the [output comparison](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#output-and-averaging), probability of representation at the output is at least probability of rejecting $X$ less the tree failure cost and $\delta$. It is at most probability of rejecting $`\pi`$ plus the closure and call errors. Average over draws. With $`G=N+2+A+q`$ this gives

```math
1-2\epsilon\le\delta+2Gn^{-h/5}+Gn^{-7k}+q\xi.                   \qquad (8)
```

Take $`h=\lceil10+10\ln G/\ln n\rceil`$ and $`k=\lceil\sqrt{h\min(t,n^{1/16})}\rceil`$. Under the premise of (4), $`h=o(k)`$, $`k=o(t)`$ and $`k\le n^{1/16}`$ eventually. The first three terms vanish. This proves the two lower bounds including expected cost, without amplification. A matching high-side upper bound for the sharp range follows from the fixed menu. In that range its log cost is itself within the budget premise of (4).

**Limits.** [The premise (1)](exchanges.md) concerns all actual input boards for the same draw. The proof uses this on auxiliary random boards regardless of whether the output is correct there. It does not suffice to check the budget on just the two test layers or in expectation over the draws. The argument does not reclassify the earlier review as a verdict on new calls. The exchange estimate, changed witness argument, bottom construction, joint estimate and resulting tradeoff await independent review.
