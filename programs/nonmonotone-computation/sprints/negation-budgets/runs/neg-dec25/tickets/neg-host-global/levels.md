# A global rank forces many simultaneous local descriptions

Consider the **large allocation** of the [two explicit EVEN hosts](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md). Use that graph unchanged, at all large $N$. Fix an integer $`c\ge1`$ and put

```math
L=\lfloor\log_2 N\rfloor,\qquad d=\lfloor\log_2 L\rfloor,\qquad
p=L-d-c,\qquad B=2^p,\qquad M=2^{L-c}-1.
```

The cited construction supplies the exact initial circuit of size at most $`N^2`$ with $p+d$ NOTs, all transcripts attained and all $N$ edges essential. Work on these same bits. Use one increasing output, deterministic exact circuits, arbitrary depth and fan-out, binary AND and OR, unary NOT including on inputs, two counted constants and free wires. The target may redesign the source. We prove a limitation on **obtaining its global cuts by covering the inputs with described local tests**. The explicit assumptions on those descriptions matter.

## What is being counted?

Write $F(x)$ for EVEN, counting isolated vertices. With one binary incidence column per edge and all-ones vector $t$, this is membership of $t$ in the span of present columns. Write $`\rho(x)`$ for their rank. The [local test](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/progress.md#two-local-tests) at a lower anchor $a$ contracts its span and uses small linear projections of the quotient. It accepts all yes inputs and is exact when $`a\le x`$ and $`\rho(x)-\rho(a)\le w`$. With $w+1$ binary rows per projection and $N+1$ projections this costs at most $`2N(N+1)2^{w+1}+N+2`$ positive gates for a fixed anchor. The upper-anchor test uses the dual representation on the complement, then dualizes the Boolean test. Both have polynomial cost for $`w=O(\log N)`$.

A **chart** describes a region of correctness. To cover all points one has to cover each yes point. For the bound allow any of the following ways of accounting for a yes point.

1. A lower anchor $`a\le x`$ with rank increase at most $w$. Hamming distance at most $w$ suffices. Allow any test on the region.
2. An upper anchor $`b\ge x`$ with dual rank increase $`\rho^*(\bar x)-\rho^*(\bar b)\le w`$. Again any test is allowed. Bars on edge sets denote complement.
3. Actual acceptance by the dualized projection method at any distance. Count a linear projection of rank $r$ on the dual instance as a list of at most $`2^r`$ witnesses. Each projection of a family may contribute. A direct list of witnesses is allowed too.

In particular this includes choosing a test on either side using the original guaranteed neighborhoods, even when several anchors cover the same point. A yes must be accounted for by at least one chart. A bare positive default that never certifies a neighborhood or witness is outside this rule.

**Why the third count is valid.** For the incidence matrix $V$, the dual instance has vectors $`(e_i,0)`$ and target $(0,1)$ modulo the image of $`\lambda\mapsto(V^\mathsf T\lambda,t^\mathsf T\lambda)`$. Here $`e_i`$ is the unit vector of edge $i$. If a projection rejects membership on $`\bar x`$, some linear functional on the image annihilates the available columns and takes the target to one. Pulling it back gives a functional $(u,1)$ with $Vu=t$ and $u$ supported on $x$. Thus $u$ is an edge set of odd degree at every vertex. There are at most $`2^r`$ possible pullbacks, irrespective of the input. A quotient for an anchor is absorbed into the projection. This proof also permits changing the basis of the representation. Include the fixed correspondence to the original edges in the description.

## The inputs that test the whole list

The allocation has $`\lfloor M/(2A)\rfloor`$ additional copies of a seed of size $`A=\Theta(N^{1/3})`$. In each use the [split graph with two states and word length zero](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/host.md#graph-for-a-pair-of-indices). It has $`z^2`$ points with $`z=\lfloor\sqrt{A/96}\rfloor`$. Indeed the share divisor is eight and the edge coefficient is twelve. Use the resulting

```math
n=\left\lfloor M/(2A)\right\rfloor z^2=\Theta_c(N)
```

cells. At a point each of the two old left vertices and two old right vertices has become a path of three vertices, all internal edges high. The four external edges are the straight and crossed perfect matchings of the old complete bipartite graph. Fix everything outside the chosen cells to a perfect matching.

At each cell leave both matchings present, or force a bit by retaining only the matching of that bit. Call the set of forced positions $I$. Every such input is yes because the old clusters have odd order and their connected components group them in twos or fours. Erasing a forced bit means **adding** two edges, hence moving up the input order. For each fixed $I$ we have a cube of $`2^{|I|}`$ distinct words. The other positions are all unforced.

For the same argument inside larger split graphs, use any fixed even state count and any fixed word length. Pair the states at each point, retain the four identity-word edges for each pair using the corresponding increments, set all other external edges to zero and all path edges high. The odd cluster size changes but the cell calculation persists, with a different fixed positive density. Thus limiting the atlas to bigger fixed split blocks does not prevent this test.

A fixed description accounts for very few words on **each fixed support**.

* If a lower anchor covers words differing at a position, neither matching contributes an external edge to that anchor at the position. The chosen input there is a forest and both missing external edges contribute independently to its rank increment. Different cells contribute additively. The number of positions varying among all words covered is at most $`\lfloor w/2\rfloor`$, so their count is at most $`2^{\lfloor w/2\rfloor}`$.
* An upper anchor covering both choices contains the cycle through both matchings at each varying position. Its graphic nullity exceeds that of a covered word by at least one per such position. This is exactly the dual rank difference on yes inputs. Indeed dimension in the displayed quotient gives $`\rho^*(\bar x)=|\bar x|-\rho(E\cup\{t\})+\rho(x\cup\{t\})`$, where the extra element denotes the target column and $E$ is the full edge set. On a yes point adjoining $t$ changes no rank. Subtracting proves the assertion, including when other edges of the upper anchor join cells. The independent cycles inside disjoint cells survive these additions. Thus the count is at most $`2^w`$.
* An odd-degree witness needs an odd number of edges out of each old cluster by summing the odd degrees on that cluster. At a forced position there is only one available edge out of each cluster. Consequently any single such witness fixes the entire word on $I$.

Call the sum of these bounds over all currently described charts their capacity $K$. It counts slots that could be used on one fixed support, allowing overlaps and even arbitrary computation to choose among them. We may round the first two bounds up to $`2^w`$ for convenience.

## Arbitrary global ranks

Let $R$ be **any** nondecreasing rank taking values from $0$ through $B-1$. This includes the input transcript of the NOTs, most significant first, with zero padding. For comparable inputs the first differing NOT input must increase as all previous answers agree. In an equal-rank comparison every NOT output agrees, so every wire is nondecreasing along that comparison. See also [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). The positive cuts sought by the route are those of $2R+F$.

Connect comparable points of equal rank among the test inputs, forgetting the direction. First allow a different list of charts for **every connected component** of every rank. Only its capacity bound $K$ must be common. Even the choice of this list is free in the following inequality. Thus one may name a list at each rank by arbitrary means, name a global fixed list, or compute the list with shared gates if descriptions agree within each component. For example, this agreement holds for any total one-hot descriptor, or bits with both signs, produced anywhere in the circuit with this NOT transcript. The same reasoning works for total discrete codes produced by any positive preprocessing DAG with the rank as an additional fixed parameter. A one-hot code that is defined everywhere cannot change between comparable inputs in the same level since its old hot bit must persist. This permits arbitrary sharing, any activation rules for using the named charts, and no restriction on which of the allowed witnesses certifies a point. An unsigned vector of monotone bits need not be stable. The rank used to infer stability must be the transcript of the circuit computing the codes, or stability must be justified separately.

**Claim.** Covering the test inputs forces

```math
\log_2 K\ \ge\ n-2\sqrt{n(B-1)} .
\qquad (1)
```

For fixed $I$ of size $j$ partition its ordinary binary cube by connected component in the full equal-rank graph. Every class has size at most $K$ since the same list serves every member. The average number of bit flips staying within a class is at most $`\log_2 K`$, by the [edge isoperimetric inequality on the cube, equation (1.1)](https://arxiv.org/pdf/1702.01675#page=2). For completeness, a class of size $m$ induces at most $`m\log_2 m/2`$ edges. Split on a coordinate into sizes $`u\le v`$. By induction add the two corresponding bounds and at most $u$ crossing edges. The required inequality is binary entropy at $u/m$ at least $2u/m$, by concavity on $[0,1/2]$ with endpoint values zero and one. Empty classes contribute zero.

The two words at a flip have a common upper point obtained by erasing that bit. If the flip crosses classes, the sum of the two rank increments to that upper point is at least one. Otherwise both endpoints would join through it. Let $`\mu_j`$ denote mean rank over a uniform support of size $j$ and uniform bits on it. Erasing a uniformly chosen forced position produces the uniform distribution at size $j-1$. Counting both orientations of each flip gives

```math
2j(\mu_{j-1}-\mu_j)\ge (j-\log_2 K)_+ .
```

Replace $j$ on the left by $n$, then sum for $`1\le j\le n`$. Twice $n$ times the rank range bounds the sum on the left. For $`\log_2 K\lt n`$ the right sum is at least the integral of $`(x-\log_2 K)_+`$ from zero to $n$, which gives (1).

Here $`B=O_c(N/\log N)=o(n)`$. Some component therefore needs capacity $`2^{n-o(n)}`$. This is a statement about one score on the entire domain. It has no exposure parameter.

## Allowing the chart to be named only when active

Consider a second interface. At each site there may be **no** active label. On comparable inputs of equal rank an active label must persist upwards, and at most one label can be active per site. This follows, for instance, from a positive enable and one-hot positive outputs when enabled, or an enable and both gated polarities for each bit. The descriptor need never be filled in elsewhere. We no longer assume it is constant throughout a connected component.

Suppose on the test inputs $R$ depends just on the number $j$ of forced cells. This holds for arbitrary grouping by weight, rank of the incidence columns or graphic nullity, including nonuniform boundaries. It need hold only on this restriction. Some consecutive interval $[a,b]$ of the levels $`\lceil n/2\rceil,\ldots,n`$ has constant rank and at least $`\lceil(\lfloor n/2\rfloor+1)/B\rceil`$ members. Fix any support of size $b$, and put $`h=\lfloor(b-a)/2\rfloor`$.

For each site reserve as many slots as the maximum capacity of any one of its labels. Let $K'$ be the sum of these reservations. Number the words covered by each description on this **fixed** support in a fixed order. A point using the site and label thus has a slot number. In a Hamming ball of radius $h$ in the support cube no two distinct words can use the same site and slot. Indeed their differing positions number at most $2h$. Erasing these positions gives a common upper input still at the same rank. The labels persist there, hence coincide. The common slot would name the same word. Consequently

```math
K'\ge\sum_{u=0}^h\binom bu\ge N^{\Omega_c(\log N)}.
\qquad (2)
```

For the last estimate take a subradius of order $`\log N`$ and use $`\binom bu\ge (b/u)^u`$. The same argument with orders reversed uses a model with a common lower input and downward persistence. The cell restriction used here gives an upper input, so (2) specifically assumes upward persistence.

## From capacity to gates, and the boundary of the proof

In a direct implementation let $m$ be the number of distinct chart sites, counting separate projection outputs separately. Duplicate sites with identical described lists can be discarded. In particular, for $m$ sites of radius or projection rank at most $w$, both capacities are at most $`m2^w`$. At the logarithmic radii used in the quotient construction this requires exponentially many sites in (1) and superpolynomially many in (2). Even a literal list of $m$ individually routed terms with binary combining gates needs at least $m-1$ binary gates to connect $m$ distinct term wires to one output, independently of shared preprocessing.

More precisely, in a DAG of total size $s$ including the preprocessing there are at most $s+N+2$ distinct available wires. If a named site has its own answer or enable wire and these wires are distinct, take $`m\le s+N+2`$. The same conclusion with a polynomial loss holds for a fixed number of distinguishing wires per site. Include all $p$ NOTs in $s$ and in the same rank for the stability argument. For a fixed projected instance the original full state computation for an image of rank $r$ also uses at least $`2^r`$ distinct state wires if it materializes all attainable sums after reading all columns. Restrict to independent basis columns. Different sums require different subsets of those columns, so the membership functions are distinct. Even allowing all these state computations to share gates, rank $r$ then satisfies $`2^r\le s+N+2`$. These are lower bounds allowing shared computation, with no assumption of paying for a fresh copy at every occurrence.

The inequalities charge **described capacity** in general. An implicit product of choices can have exponentially many terms with very few wires. There is no rule that every term of an expanded formula is a site of a factored implementation. Equally, if a Boolean circuit computes a projected membership bit without all its states, the separate bound on $`2^r`$ needs a new justification. A description varying arbitrarily with the input, unguarded transition bits, or a rule assigning the answer without any local certificate can escape the hypotheses.

Here is a control on the very same face. Even if all four external edges per cell are now independent, the answer on that face is the AND over cells of the OR of the two matching conjunctions. An isolated old vertex gives an odd component, and without an isolated old vertex the two-by-two graph has a perfect matching. This takes $4n-1$ positive gates. It can leave both local choices possible without naming a simultaneous list of global witnesses. Thus (1) and (2) do not lower-bound arbitrary redesign. They also apply to analogous tests on an easy part of a graph. The argument depends on the demand for a simultaneous atlas.

## Replay

[Levels.lean](Levels.lean) verifies stability, the crossing increment, the summed bound $`m(m+1)\le4n(B-1)`$ for integer deficit $m$ from the per-level inequality after clearing a common denominator, and the guarded slot collision. For that bound take $`m=n-\lceil\log_2 K\rceil`$ when nonnegative. The Lean parameter named `B` in `capacity` is the maximum rank. The cube edge count, host embedding, local capacities, integral bound and circuit interpretations are hand arguments. From this directory run

```sh
file="$PWD/Levels.lean"
python3 -B levels.py
cd "$(git rev-parse --show-toplevel)/lean"
lean "$file"
```

On Lean 4.19.0, `stable` and `guarded` are axiom-free. The two other reports use a subset of `propext`, `Classical.choice` and `Quot.sound`. [levels.py](levels.py) checked all 1, 48, 698 and 5,424 rank maps for two cells at respectively one through four levels, and all 15,936 maps for three cells at two levels. It checked 145,335 ordered pairs in balls for sample symmetric ranks through nine cells and all 16 inputs of the single-cell control.
