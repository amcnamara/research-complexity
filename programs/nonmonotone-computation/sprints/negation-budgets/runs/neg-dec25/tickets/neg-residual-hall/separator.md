# Separating permutations from small Hall violations

**Candidate theorem, hand proof.** For all sufficiently large $n$ and every integer $`1\le k\le n^{1/16}`$, more than $`n^{k/200}`$ binary gates are necessary for a monotone Boolean circuit on $`n^2`$ edge bits that

* accepts every permutation matrix, and
* rejects every board obtained from the complete board by deleting $`U\times([n]\setminus V)`$ with $`|U|=k`$ and $`|V|=k-1`$.

One orientation and **one exact size** suffice. No other outputs are prescribed. The circuit is nonuniform, deterministic and acyclic, with one output, arbitrary depth and fan-out, AND and OR gates, free wires and constants. No promise is imposed on gate behavior. In particular the result applies to separators that need not compute perfect matching.

For the promise with both orientations and every smaller side through $k$, testing the Hall inequalities on sets of up to $k$ vertices of either shore costs $`n^{O(k)}`$. For each set, OR into each possible neighbor and apply a binary monotone threshold table to the resulting bits. Every permutation passes. Each specified missing rectangle has a side with fewer neighbors than vertices. Thus the size for the ticket's cutoff $`\lfloor\log_2 n\rfloor`$ is $`n^{\Theta(\log n)}`$. Every diverging smaller cutoff also precludes polynomial size.

## Proof overview

Complement the inputs and the answer, swapping AND with OR and interchanging the two constants. Now the sparse set of **selected rows** belongs to a positive test. A negative test comes from a permutation. We describe a gate on negative tests by the partial permutations that suffice for acceptance, allowing a tiny amount of extra acceptance. After closing this description, even after fixing some matching edges, there are few minimal ways to extend them to a certificate.

Choose $`U,V`$ independently and uniformly at the prescribed sizes. Inside $`U\times V`$, try one certificate at a time and ask for the partners of **all** its endpoints. Each fresh attempt names many new vertices that had to land in $`U,V`$. Counting the resulting paths gives shallow query trees for every gate at once. There is no bijection between these unequal sets. But any three trees are too shallow to exhaust the smaller set. This lets us pass truth through a binary gate using only two child trees and one parent path. We never unfold the circuit.

## 1. A random permutation hits a spread family

All estimates below are uniform for the stated range of $k$. Put

```math
s=n^{3/2},\qquad \epsilon=n^{-10k}.
```

A random matching $Z$ of fixed size $`1\le t\le k`$ on two shores of size $m$, where $`n-k\le m\le n`$, is called $s$-spread if for every edge set $D$,

```math
\Pr[D\subseteq Z]\le s^{-|D|}.
```

**Lemma.** A uniform permutation between the shores contains some member of the support of $Z$ with probability greater than $`1-\epsilon`$.

**Exposure.** Independently order the rows and the columns uniformly and pair them in order. Read consecutive groups of pairs, with group count $R$ and group length $L$ given by

```math
R=\lceil40k\ln n\rceil,\qquad L=\left\lfloor\frac{m}{32kR}\right\rfloor .
```

Only the first $RL$ pairs are used. Write $`w_v`$ for the probability that $Z$ meets vertex $v$. Then $`w_v\le m/s\le n^{-1/2}`$ by summing over incident edges, and $`\sum_v w_v=2t`$. The total weight $W$ of the vertices exposed by the end bounds the mass of matchings lost by deleting every matching that touches any exposed vertex.

Let $`p=RL/m`$. On either shore a specified $j$-set is included among the exposed vertices with probability at most $`p^j`$, by sampling without replacement. The two shores are independent. Expand the exponential moment as a product of terms $`1+{\bf1}_{v\text{ exposed}}(e^{\sqrt n w_v}-1)`$ with nonnegative coefficients. Thus

```math
\begin{aligned}
\mathbb E e^{\sqrt n W}
&\le\prod_v\big(1+p(e^{\sqrt n w_v}-1)\big)\\[0pt]
&\le\exp\big(p(e-1)\sqrt n\,2t\big)
\le\exp\big((e-1)\sqrt n/16\big).
\end{aligned}
```

The second step uses convexity on $`[0,1]`$. Consequently $`\Pr[W\ge1/2]\le e^{-\sqrt n/3}`$.

**One group.** Condition only on the history **before** a group, with exposed weight below $`1/2`$. Delete touched matchings and normalize the remaining law to $`\nu`$. It has $`\Pr_{A\sim\nu}[D\subseteq A]\le2s^{-|D|}`$. Write $b$ for the number of remaining vertices on either shore, so $`m-RL\le b\le m`$. With $`(a)_j`$ the falling factorial, the next group contains a specified remaining $j$-matching with probability

```math
p_j=\frac{(L)_j}{(b)_j^2}.
```

Indeed its edges can be assigned injectively to $j$ of the $L$ positions, and each shore is sampled in order. Let $X$ be the $`\nu`$-mass contained in this group. Its mean is $`p_t`$. For two independent draws $`A,B`$ from $`\nu`$, write $`J=|A\cap B|`$. If they conflict the joint containment probability is zero. Otherwise it is $`p_{2t-J}`$. For $`1\le j\le t`$, conditioning on $A$ and summing over its $j$-subsets gives $`\Pr[J\ge j]\le2\binom{t}{j} s^{-j}`$.

Uniformly for $`0\le j\le t`$,

```math
\frac{p_{2t-j}}{p_t^2}\le (1+o(1))(b^2/L)^j .
```

To see this, for $`a=L,b`$ and $`i\le2t`$ the ratio $`(a)_i/a^i`$ lies between $`1-i(i-1)/(2a)`$ and one by the product bound. Here $`L=\Omega(n/(k^2\log n))`$, $`k^2/L=o(1)`$ and $`k n^2/(Ls)=o(1)`$ since $`k\le n^{1/16}`$. Therefore

```math
\frac{\mathbb E X^2}{(\mathbb E X)^2}
\le(1+o(1))\left(1+2\left[\left(1+\frac{n^2}{Ls}\right)^t-1\right]\right)
=1+o(1).
```

By the second moment inequality the conditional chance of missing is at most $`1/2`$ for large $n$. A hit in any group gives a hit in the permutation. Iterating the conditional estimate while the past weight stays below $`1/2`$, the probability of no hit is at most

```math
e^{-\sqrt n/3}+2^{-R}\lt\epsilon.
```

This uses no independence between groups and never conditions the next group on its future weight.

## 2. Close one family per gate

Call a matching of at most $k$ edges a partial permutation. Use only families $F$ of these that are upward closed within this size bound and matching domain. Write $`[F]`$ for the set of full permutations containing some member of $F$. The cylinder of a partial permutation $P$ consists of all full permutations extending it.

Close $F$ by inserting any absent $P$ for which a uniform permutation extending $P$ belongs to $`[F]`$ with probability greater than $`1-\epsilon`$. Insert its supersets too. Repeat until no insertion is possible. Each step adds at most $`\epsilon`$ to uniform measure, since the only new full permutations lie in the cylinder of $P$. The number of steps is at most the number of partial permutations, bounded by $`\sum_{i=0}^k n^{2i}\le n^{3k}`$. Closure is for the proof only.

**Bound on minimal extensions.** Fix any closed $F$ and partial permutation $P$. An extension is a matching $A$ on the unused rows and columns such that $`P\cup A\in F`$. Minimal means inclusion-minimal among extensions of this same $P$. For $`1\le t\le k-|P|`$,

```math
\#\{\text{minimal extensions of size }t\}\le s^t. \qquad (1)
```

Suppose the family $`\mathcal A`$ of such extensions has size greater than $`s^t`$. Choose an inclusion-maximal edge set $D$ with

```math
|\{A\in\mathcal A:D\subseteq A\}|\ge |\mathcal A|s^{-|D|}.
```

The empty set qualifies. Any qualifying set is contained in a member, and none of size $t$ qualifies. Condition a uniform member on containing $D$, then remove $D$. Maximality and the displayed inequality give an $s$-spread matching on the unused vertices of $`P\cup D`$. Its size is positive. By the lemma, conditional on extending $`P\cup D`$, a uniform permutation belongs to $`[F]`$ with probability greater than $`1-\epsilon`$. Hence $`P\cup D\in F`$, contradicting minimality of any member containing $D$. This proves (1) for arbitrary contexts, including those reached adaptively.

**Use in the circuit.** Let $Y$ denote the missing-edge matrix. The dual monotone circuit has value zero on $`Y=\mathbf1-\pi`$ for every permutation matrix $`\pi`$, and one on the indicators of $`U\times([n]\setminus V)`$. In topological order attach one family $`F_g`$ to each gate, including inputs. Form the initial family at that gate by these rules, then close it.

* At $`Y_{ij}`$ start with partial permutations containing an edge $`(i,j')`$ with $`j'\ne j`$. This represents the input exactly on $`\mathbf1-\pi`$.
* At zero use the empty family, and at one use every partial permutation.
* At OR take the union of the two closed child families. At AND take their intersection as families of **partial** permutations.

These are upward closed. In particular $`[F_1\cap F_2]\subseteq[F_1]\cap[F_2]`$. Equality can fail when the two witnesses need too many edges. Only this inclusion is needed. Off the union of all full-permutation sets newly admitted by closure, membership in $`[F_g]`$ implies that the actual dual gate is one on $`\mathbf1-\pi`$, by induction. With $G$ gates including inputs and constants, the output family thus represents measure at most $`G n^{3k}\epsilon`$. In particular,

```math
G\le3n^{k/100}\quad\Longrightarrow\quad F_{\rm out}=\varnothing. \qquad (2)
```

Indeed this measure is less than $`n^{-k}`$, while one member would already give a cylinder of measure at least $`1/(n)_k\ge n^{-k}`$. This union bound charges each gate once regardless of fan-out.

## 3. Short queries on two unequal sets

Fix a closed family $F$. Choose independent uniform sets $`U,V`$ of $k$ rows and $`k-1`$ columns. Write $`h=\lceil k/8\rceil`$ and assume $`k\ge200`$. We build a tree of questions about a matching inside $`U\times V`$. Its current record $P$ starts empty. A question at an unmatched vertex asks for its partner. Branch over every still unused opposite vertex, adding the pair to $P$. A question at an already matched vertex reads its recorded partner. No complete matching between the two sets is assumed.

1. Stop with yes if $`P\in F`$. Stop with no if no extension in $`U\times V`$ reaches $F$.
2. Otherwise choose one inclusion-minimal extension $A$ in $`U\times V`$ by a fixed tie rule. This is also a global minimal extension because every subset of $A$ is still inside the rectangle. Write $`t=|A|`$ and add $t$ to a cumulative total.
3. Declare failure of the tree construction if the total is now at least $h$. Otherwise query **all endpoints of $A$** in a fixed order, skipping those already paired, and repeat from step 1. The answers need not use the proposed pairs.

Before failure fewer than $2h$ pairs have been recorded. Every requested fresh partner is available. A successful construction terminates with at most $`d=2(h-1)`$ pairs along each path, since each attempt adds at least one to the total.

**Counting failure paths.** A specified list of distinct vertices, with $a$ rows and $b$ columns, lies on the two chosen shores with probability at most $`(k/n)^{a+b}`$. Count possible paths before sampling $`U,V`$, retaining only the requirement that every named vertex lies on its specified shore. Assign weight $`k/n`$ for each distinct newly named vertex. We can overcount by allowing all minimal extensions at each step, without imposing the tie rule or the stopping tests.

For fixed history and attempted size $t$, (1) gives at most $`s^t`$ choices. All $2t$ endpoints are fresh. Indeed every vertex named at an earlier completed attempt has been paired and occurs in $P$. This is the reason to finish querying both ends even if an earlier reply already ruled out that attempt. For each of the $2t$ endpoints there is one skip if paired. Otherwise its partner can be among at most $k$ already named unused opposite vertices, or a new vertex with at most $n$ choices and weight $`k/n`$. The sum of weights over reply choices is thus at most $2k+1$ per endpoint. No replies are needed on the final failed attempt. Consequently the multiplier per attempt is at most

```math
s^t(k/n)^{2t}(2k+1)^{2t}\le (9k^4/\sqrt n)^t .
```

This counts arbitrary adaptive histories. We have used only the probability of containing **a fixed list**, without assuming that random sets stay uniform after a choice of extension. There are at most $`2^j`$ compositions of cumulative total $j$. The probability of even one failing path is at most

```math
\sum_{j\ge h}(18k^4/\sqrt n)^j\le 2 n^{-h/5}. \qquad (3)
```

Here $`18k^4/\sqrt n\le18n^{-1/4}\le n^{-1/5}`$ eventually. Under the gate bound in (2), $`2G n^{-h/5}\lt1`$. Fix **one** choice of $`U,V`$ on which every gate has a successful tree.

## 4. Local composition gives a contradiction

Call a gate true when it is one on the missing-edge indicator of this fixed $`U\times([n]\setminus V)`$. We prove by induction that **every leaf of the tree of a true gate says yes**. A no leaf records a matching $P$ with no extension inside $`U\times V`$ reaching the gate family.

At a true input $`Y_{ij}`$, $`i\in U`$ and $`j\notin V`$. If $i$ is paired its partner already differs from $j$. Otherwise assign any unused column of $V$ to it. This is possible at a leaf because $`d\lt k-1`$. Either way there is a certificate extending the leaf record. Constant one is immediate.

Suppose a true internal gate had a no leaf. Start a common matching with its record. Run the tree of one true child for OR, or both true children successively for AND. At each question use the existing common partner if present and otherwise choose any unused partner on the opposite shore of the chosen rectangle. The branch is legal because the path's own matching is contained in the common matching. Each run adds at most $d$ edges and $`3d\lt k-1`$. Even the smaller shore therefore has room. By induction the runs end at yes leaves. The final common matching extends each of their records, so belongs to the required child families by upward closure. It belongs to the parent family by the union or intersection rule, even before closure. This contradicts the no leaf.

The output is true on this indicator, so it has a yes leaf. This contradicts (2).

Finally, merge equal inputs and constants. If the binary gate count were at most $`n^{k/200}`$ with $`k\ge200`$, then $`G\le n^{k/200}+n^2+2\le3n^{k/100}`$, as assumed. For $`1\le k\lt200`$, every input is essential. Take a permutation using that edge, any $k$ rows including its row, and the $`k-1`$ images of the others as $V$. The rejected board contains every other edge of the permutation, so ignoring this edge contradicts monotonicity. A binary DAG reaching all inputs needs at least $`n^2-1`$ gates, by counting incoming wires in the connected output subgraph. This completes the proof.

**Status.** The proof uses no external matching hardness assumption. The spread argument is a second moment estimate for a uniform permutation. The trees are a proof device on the restricted vertex sets and impose no decision tree hypothesis on the given circuit. Independent review, particularly of (1), the adaptive count (3) and the steering of the two child paths, remains necessary.
