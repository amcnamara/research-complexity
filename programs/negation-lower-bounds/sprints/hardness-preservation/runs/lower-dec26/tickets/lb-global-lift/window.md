# Paying for signed observations by their expected surplus

**GLOBAL · positive upper bound.** Let $A$ have $t$ edges on $n$ vertices, $`N=\binom n2`$. A positive circuit must accept every relabelling of $A$. We can even require rejection of **every** graph of at most $`t+d`$ edges containing no copy of $A$. For almost all templates this stronger task has polynomial price up to $`d=\Omega(n/\log n)`$. We first give a criterion for an arbitrary template. It need not know the positions of any deletions.

## One ordinary observation

Fix a set $T$ of $m$ edge coordinates and an integer $`k\ge1`$. Give a circuit $R(z,x)$ **both signs** of the $m$-bit word $z$ and only the positive edge bits of $x$. Use binary AND and OR gates, allowing arbitrary depth and sharing and free constants and fan-out. It may use ordinary subcircuits on $z$ by keeping both signs of every gate. Suppose

* for a uniformly relabelled $`X=\pi A`$ the probability of $`R(X|_T,X)=1`$ is at least $`\alpha`$,
* for every required negative $y$ and **every** $z$ the value $R(z,y)$ is zero.

The negatives may instead be just one orbit $B$ without containment. In either case they must be closed under relabelling. For fixed $k$, a polynomial-size $R$ gives a polynomial positive separator whenever

```math
\gamma=k\alpha-md/N\quad\text{is positive and at least inverse polynomial}. \qquad (6)
```

For example, from $z$ produce a list of candidate permutations, test that each used map is bijective and accept if some corresponding copy of $A$ is contained in the positive input. The list may be arbitrary on inaccurate samples. On a copy of $A$ it suffices to predict the labelled graph, with ambiguity in its automorphisms allowed. Alternatively, predict a list of edge sets and use the [ordinary fixed-template premise](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives) to discard the noncopies. More generally it suffices to predict positive certificates sound on the one negative orbit. This is an additional hypothesis on *partial* information. A recognizer given a complete ordinary word does not itself provide such a prediction.

### A positive score

Put $`w=|x|_T`$, the number of ones in the sample. For $`0\le j\lt m+k`$ build a bit that accepts if $`w\gt j`$. When $`w\le j`$ it will have the following guarantees.

* If $`j-k\lt w`$ and $`R(x|_T,x)=1`$ it passes.
* If it passes, some $`z\subseteq x|_T`$ of weight greater than $`j-k`$ has $`R(z,x)=1`$.

For $`k=1`$ just OR the strict threshold with the AND of $`[w\ge j]`$ and $R$ on the sample using [the fixed-count substitution](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/flag.md#equal-weights) at $j$. The score, the sum of the output bits, is exactly $`w+R(x|_T,x)`$.

For general $k$ take all integers $`a\in[0,m]`$ with $`j-k\lt a\le j`$. For each such $a$ require $`w\ge a`$ and conjoin the following tests over $`a\le b\le\min(m,j)`$. A test accepts at $`w=a`$ if $`R(x|_T,x)=1`$. It rejects at $`w=b`$ if every $a$-subset $z$ of the sample fails $R(z,x)$. OR the branches for $a$ and the strict threshold. At a passing input with $`w\le j`$, take the test with $`b=w`$ in the passing branch. It proves the second guarantee. For the first use $`a=w`$.

For a test at $a,b$ use the [deletion recurrence (3)–(4)](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/lift.md) on the **sample alone**. For a set $S$ of $`b-a`$ sample positions, clear those positions in the sample and evaluate $R$ by the fixed-count substitution at $a$. The positive input $x$ stays unchanged, including at the cleared positions. For smaller $S$ require at least $`m-a-|S|`$ passing one-position extensions. At weight $a$ missing $S$, every missing position gives another such state. At weight $b$ containing $S$ with every $a$-subset failing, only the $`m-b`$ missing positions can pass at an internal state. This verifies both duties inductively. The price of the whole score is at most $`(N+1)^{k+O(1)}(1+|R|)`$ by counting the sets through size $`k-1`$, the choices of $j,a,b$ and unary counters. The bound relies on **fixed** $k$.

Consequently on every successful sample the score is $`w+k`$, and on every input it lies between $w$ and $`w+k`$. On negatives it is exactly $w$. Under a uniform vertex permutation the mean of $w$ is $`m|x|/N`$ since every edge is equally likely in each position. This proves a mean gap of at least (6).

Use independent random vertex permutations of this one circuit. The score is between zero and $`m+k`$. For each fixed pair of inputs the mean difference is at least $`\gamma`$. By [the bounded-variable Hoeffding inequality](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2), with $`L=\lceil 8(2N+1)(m+k)^2/\gamma^2\rceil`$ copies the probability of a nonpositive sum is at most $`\exp(-L\gamma^2/(2(m+k)^2))`$. Union bound over at most $`2^{2N}`$ pairs. Hardwire a successful list. Apply a single unary threshold to all $`L(m+k)`$ bits just above the largest negative total. The price beyond the copies is $`O(L^2(m+k)^2)`$. As in the [earlier amplification](https://github.com/amcnamara/research-complexity/blob/b0f4a96bd128d4c4accb87a4407a72fd1883d6af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md#from-one-bad-pair-to-a-cut-of-the-relation), all final guarantees are simultaneous and deterministic.

## Recognizing a sample of rows

Take $T$ to consist of all edges touching the first $r$ positions, so $`m/N\le2r/n`$. For an ordered sample $`u_1,\ldots,u_r`$ of distinct vertices of $A$, take the first $q$ as roots, $`q\le r`$ a constant. Write $`D(x)`$ for the neighbourhood of $x$ in $A$. Suppose both conditions hold with probability at least $`\alpha`$ on this random sample.

1. The vector $`(|D(x)\cap D(u_i)|)_{i=1}^q`$ distinguishes every pair of nonroots.
2. The vector $`([u_i\in D(x)])_{i=1}^r`$ distinguishes every pair of vertices outside the sample.

The first condition works with any profiles obtainable from the row of $x$ and the root rows. Enumerate the at most $`n^q`$ candidate preimages of the roots. With a correct guess the observed common-neighbour counts determine the preimage of each other sampled vertex by the first condition. The observed adjacency signatures now determine the preimages of all remaining vertices by the second condition. Test that the resulting map is bijective, and require all template edges on its corresponding input pairs. Missing or nonunique matches can discard that branch. This is ordinary computation on the sample followed by positive edge tests. All operations have polynomial circuit size for fixed $q$. Every branch is sound, and there is a passing branch on each good sample of a copy. Thus (6) applies with no ordinary recognition hypothesis.

### Almost all lower graphs

Choose $A$ uniformly from labelled simple graphs. Set $`q=6`$ and $`r=\lceil 4\log_2 n\rceil`$. For a fixed sample and two vertices outside it the chance of equal adjacency signatures is $`2^{-r}`$. A union bound costs $`O(n^{-2})`$.

For two nonroots $x,y$, first expose all their edges within the nonroots and all edges inside the root set and from the roots to $x,y$. Among nonroots other than $x,y$ the number $l$ of places where the two adjacencies differ has distribution $`\mathrm{Bin}(n-q-2,1/2)`$. Except with probability exponentially small in $n$ it is at least $`n/4`$. Conditional on this exposure, for each root the difference of the common-neighbour counts is a constant plus a signed sum of $l$ independent fair bits. After complementing the terms with negative sign this is a shift of $`\mathrm{Bin}(l,1/2)`$. The maximum atom is $`O(l^{-1/2})`$ by the central binomial estimate. These sums are conditionally independent for the six roots because they read disjoint unexposed edges. Thus the collision probability is $`O(n^{-3})`$ per pair, and $`O(1/n)`$ in all.

Averaging over samples and then applying Markov's inequality, all but an $`O(1/n)`$ fraction of templates have success probability at least $`3/4`$. For every such template take $`k=1`$. The gap is at least $`1/2`$ for

```math
0\le d\le \left\lfloor\frac{n}{8\lceil4\log_2 n\rceil}\right\rfloor . \qquad (7)
```

The **same** polynomial-size positive circuit then separates its orbit from all noncontaining graphs through that upper weight. This is a worst-case assertion on the upper side, with the exceptional fraction only on the choice of the lower template. The conclusion for almost all upper templates against all admissible lower ones follows by graph complementation and swapping AND with OR and the constants.

Compare [Babai, Erdős and Selkow, Random Graph Isomorphism, pp. 628–629](https://doi.org/10.1137/0209047), who canonize almost all graphs using distinct largest degrees and neighbourhoods. Here fixed *positions* are observed, the roots are guessed and the expected weight cost of reading the rows must remain small. The calculation above is direct. No priority claim is intended.

## Why full reconstruction from small samples cannot be required

Here is one fixed pair at $`d=\lfloor\log_2 N\rfloor`$ for every sufficiently large even $n$. Take $`A=C_n`$. For $B$ take two disjoint cycles of order $`n/2`$ and add $d$ different chords from one vertex in the first cycle. This has $`n+d`$ edges, with no copy of $A$ because it is disconnected. It is one orbit on the upper side. Connectivity separates by positive transitive closure at $`O(n^3)`$ gates.

Consider the score construction with a decoder returning a list of **full** candidate copies from the sample, verified by containment. Take $k$ bounded by any fixed $K$. For either the original test or its complement dual, any positive mean drop from such a score requires $`m\lt KN/d`$, since the bonus is at most $K$. Even with unbounded computation and advice on the two templates, the sample is then insufficient for polynomial lists.

Indeed, a random relabelling of either sparse template has at least $`n!/(4n)`$ possible graphs, all equally likely. A cycle has $2n$ automorphisms. In the component with chords, the hub is unique of degree above three and the rest induces a path, giving at most two choices there. The two components cannot interchange, and the other has at most $n$ automorphisms. On the dual input simply count the sparse zeros instead of ones. The number of possible observations is bounded by

```math
\sum_{i=0}^{n+d}\binom mi
\ \le\ (O_K(n/d))^{n+d}. \qquad (8)
```

For the estimate enlarge $m$ to $`\lceil KN/d\rceil`$ and use the elementary binomial tail bound. This count even covers deterministic adaptive observations of that many distinct positions, padding to fixed length. In the actual scores $T$ is fixed. For a list of length $L$ at most $L$ labelled graphs can be recovered per observation since all copies have the required weight. If a bonus bit passes because of some smaller sample word in the window, there are at most $`(m+1)^{O(K)}`$ such extra words per observation by the second guarantee. Hence the probability of **any** bonus on the lower orbit is at most

```math
\frac{4nL(m+1)^{O(K)}}{n!}\,(O_K(n/d))^{n+d}
\ \le\ L\exp(-n\log d+O_K(n+(\log n)^2)). \qquad (9)
```

Here the last logarithms are natural. For polynomial lists this is smaller than any inverse polynomial. For $`m\ge1`$ even the mean penalty $`md/N`$ exceeds the possible mean bonus. At $`m=0`$ the possible advantage is still smaller than any inverse polynomial. The argument applies to scores on the complemented inputs converted by subtracting from the fixed maximum and complementing each bit by gate duality. Nonnegative sums of polynomially many such bounded scores cannot give a strict integer separation by a single final threshold, since that would give mean difference at least one. This includes arbitrary relabellings of their supports. The example limits this particular use of full-copy lists. Predicting a smaller certificate, exploiting other positive gates or combining tests differently is unrestricted in the original problem.

## Checks

[Window.lean](Window.lean) checks the bonus and baseline counts and the implication from injective row profiles and outside signatures to a unique map. For the latter, attach separate names to the guessed roots to extend the first profile to all vertices. Both statements passed at trust zero with printed axioms contained in `propext`, `Classical.choice` and `Quot.sound`. [window.py](window.py) checks 4,278 window cases, both labelling conditions on 6,000 sampled tuples including 1,884 successful ones, and 120 exact relabelling averages. Use the [commands](incidence.md#boundary-and-checks) with these files. The proof of the gate bound, concentration and the sparse obstruction is by hand.
