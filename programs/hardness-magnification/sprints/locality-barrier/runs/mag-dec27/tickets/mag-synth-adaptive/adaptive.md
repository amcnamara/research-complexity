# Adaptive identification by inspecting a shared circuit

**Yes.** Put $`N=2^n`$, $`s=n^2`$. Both inner and outer circuits use AND and OR of fan-in two, unary NOT and nullary constants, with one unit per physical gate and free inputs, fan-out and output designation. Fix **any** exact decision DAG of size $S$. Inspect one existing wire per question, including raw bits. The next question may depend on the earlier answers. Let $D$ be the minimum worst-case number of questions so that each leaf is consistent with at most one accepted table. The tree is deterministic and nonuniform. Its description, choice of questions and postprocessing are free.

For $`M\ge 2`$ accepted tables the following bound holds even for an arbitrary accepted set of that cardinality, provided the circuit decides it exactly.

```math
D\le\min\{N,\ 4\sqrt{(N+7S)\ln M}+1\}.
```

In particular, at the square threshold,

```math
D=O\left(\sqrt{(N+S)n^2\log(n+1)}\right).
```

Indeed $`M\le2^B`$ for $`B=(s+1)(2\lceil\log_2(n+s+1)\rceil+3)`$ by counting descriptions. Use a length and output wire and at most $s$ slots with an opcode and two references each, padding unused fields. This is the same [catalog count and exact decision model](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/endpoint.md) as before. Hence $`S=Nn^{O(1)}`$ forces $`D\le\sqrt N\,n^{O(1)}`$ after arbitrary redesign. For $`M\le1`$ use zero questions.

## A bound for local relations

Regard a complete evaluation as a Boolean word on the set $V$ of actual wires, one vertex per raw coordinate and one per gate output. Each gate gives a constraint on its input and output wires. Repeated inputs use the same vertex. Add a unary constraint on the decision output. Denote the set of words satisfying all these constraints by $Y$. Topological evaluation gives **exactly one** such word for each accepted table. Distinct tables have distinct raw coordinates somewhere. The following argument only needs that $Y$ consists of **all** solutions to the given local constraints.

Make each constraint scope a clique in a simple undirected graph on $V$. Write $`H(A)`$ for the union of the closed neighborhoods of a set $A$. Give a vertex $v$ weight $`w_v=1+\deg(v)`$ and extend by summation to sets. Put $`W=w(V)`$. We have

```math
|H(A)|\le w(A),\qquad
W\le |V|+\sum_g r_g(r_g+1)
```

where $`r_g`$ is the number of operand wires at gate $g$. Each scope contributes at most its number of ordered pairs of distinct vertices. There is no multiplicative charge for the number of paths using a gate. In particular $`W\le N+7S`$ in the stated basis. Use the distance $`d(x,y)=w(\{v:x_v\ne y_v\})`$.

### Fixed first questions

Let $`r=\sqrt{W\ln M}`$ and $`q=\lceil2r\rceil`$. There is a fixed list of at most $q$ coordinates such that words in $Y$ agreeing on it have distance at most $r$. For $`r\ge W`$ use the empty list. Otherwise draw $q$ coordinates independently with probabilities $`w_v/W`$. Each pair at distance greater than $r$ agrees on all draws with probability at most

```math
(1-r/W)^q\le e^{-qr/W}\le M^{-2}.
```

There are fewer than $`M^2`$ pairs. Fix a successful list, discarding duplicates. No random choice occurs at inspection time.

### Identifying a word in a cell of small diameter

Fix the answers to the first questions. Stop on an empty cell. In a nonempty cell choose a reference word $b$ and a word $a$ in that cell maximizing $`d(b,a)`$. Put $`A=\{v:a_v\ne b_v\}`$. Query $`H(A)`$. Whenever an observed value differs from $b$, query all its still-unseen neighbors. Continue until none remain to be queried. The order of pending questions can be fixed in advance.

Let $Q$ contain all observed positions, including the first questions, at termination on a possible word $x$ of the cell. At most $`w(A)\le r`$ new queries are used for the initial neighborhoods. Further queries belong to $`H(\{v:x_v\ne b_v\})`$, of size at most $`d(b,x)\le r`$. The total is at most $`q+2r`$. To give the same worst-case guarantee off the accepted set, prune every branch as soon as its answers have no compatible word in $Y$. Every internal node then has an accepted continuation. A deepest leaf with no compatible word has a sibling at the same depth with a compatible word.

**Why the unobserved values are forced.** Form a word $z$ equal to $a$ on $Q$ and to $x$ outside $Q$. A constraint entirely on one side is satisfied. For a constraint meeting both sides, each of its vertices in $Q$ has a neighbor outside $Q$. At every such vertex $a$ agrees with $b$, since $`H(A)\subseteq Q`$. Also $x$ agrees with $b$, by termination of the neighborhood queries. Thus this whole constraint sees the values of $x$. This includes the case where a gate has a changed computed operand and an unchanged raw operand. Unary pins stay satisfied.

It follows that $z$ is a solution in the same cell, since the first questions belong to $Q$. All changes of $a$ from $b$ are in $Q$. Hence

```math
d(b,z)=d(b,a)+w(\{v\notin Q:x_v\ne b_v\}).
```

Maximality forces the last term to vanish. Every compatible word is the observed word on $Q$ and the reference outside. This proves uniqueness and the bound. Equivalently every connected component of the changed coordinates has to meet the initial neighborhoods or it could have been added to the farthest change. The splice proof avoids any disjointness assumption about raw coordinates shared by different candidate changes.

## The majority test and its qualification

Here is a separate check of the proposed small-split test. Work in a cell specified by wire answers with at least two solutions. On the uniform law in the cell, let $p$ be the largest minority fraction of any wire and $b$ its coordinatewise majority word with fixed tie breaking. Then

```math
p\ge \frac1{1+\sqrt W}.
```

If some scope of size $h$ has $`hp\ge1`$, this follows from $`h^2\le W`$. Otherwise a union bound gives positive probability of seeing the entire majority pattern on each scope separately. Thus $b$ is itself a solution respecting all answers. For a cell of size $m$ its probability $`1/m`$ is at most $p$ since some wire is nonconstant.

For a fixed $`x\ne b`$ let $`A_x`$ be its nonempty change set. Consider words $y$ in the cell satisfying $`A_y\cap H(A_x)=\varnothing`$. Overlay the changes of $x$ on $y$. No scope meets both change sets, so the resulting word is in the cell. The map in $y$ is injective, since $y$ agreed with $b$ on all overwritten coordinates. Its images take a particular minority value on any one fixed coordinate of $`A_x`$. Thus at most a $p$ fraction of the cell avoids the neighborhood. For independent uniform $x,y$, the probability of an intersection is at least $`(1-p)^2`$. It is at most $`Wp^2`$ by summing over ordered neighboring pairs, **including equality**. This proves the inequality.

A packing of $j$ nonempty changes with mutually disjoint closed interactions similarly gives $`2^j`$ different accepted words by arbitrary unions. The injective overlay already controls the split without the packing loss. Omitting equality in the interaction test would allow two changes to overwrite the same raw coordinate, invalidating injectivity. The diameter argument above improves on repeatedly using this split and a logarithmic shrinkage estimate.

## What this pays for

The word count concerns a full deterministic trace. The tree can label each live leaf by a table or any of its valid witnesses. This is identification on accepted inputs. On a rejected input the same leaf might be reached. Reading the decision wire first would separate that case at one more query.

The proof supplies no cheap representation of the adaptive choices. A pruned binary tree with $M$ accepted inputs can be reduced to at most $`M-1`$ internal nodes by bypassing queries with an empty child. This still permits a very large nonuniform decoder. A fixed-output injection theorem would have to be applied to **all distinct wires in the tree** or to a separately costed circuit selecting the path. A depth bound alone controls neither cost.

The only use of bounded fan-in in the diameter argument is the estimate on $W$. In particular, $G$ ordinary charged gates and $`Q_o`$ one-bit oracle gates of arity at most $u$ give $`W\le N+7G+(1+u(u+1))Q_o`$, independent of oracle depth. At the [published comparison parameters](https://github.com/amcnamara/research-complexity/blob/5d54a8a140d5f40e424f7547664c03a3d246dfdb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle/comparison.md) with polynomial arity in $n$ and $`O(N)`$ gates, the same square-root times polynomial bound holds. Thus this recovery guarantee does not distinguish the two models. At the other extreme a single arbitrary gate on all $N$ inputs can compute the decision itself. On zero and the $N$ unit tables its output is constant. All are YES for $`s=n^2`$ and $`n\ge1`$, since a minterm costs at most $`2n-1`$ gates. The zero path needs all $N$ raw bits in that example.

The coordinate identification formulation is classical. Compare [Bshouty and Makhoul, ISAAC 2018, Sections 2–3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol123-isaac2018/LIPIcs.ISAAC.2018.34/LIPIcs.ISAAC.2018.34.pdf#page=4). Combining assignments on disconnected parts of a variable interaction graph has precedent in [partition crossover](https://www.cmap.polytechnique.fr/~nikolaus.hansen/proceedings/2018/GECCO/proceedings/proceedings_files/pap427s3-file1.pdf#page=2). Here the use of a farthest word bounds the number of actual wire queries. This is a candidate hand proof. Priority and independent review remain open.
