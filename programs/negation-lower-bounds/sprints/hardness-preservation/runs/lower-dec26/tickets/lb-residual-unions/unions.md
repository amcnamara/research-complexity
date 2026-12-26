# One charge per physical edge for unions of conjunctions

## Claim and first failed step

Use the [K3 graph problem after charging the trees](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#charging-the-trees). Write $b$ for the remaining independent words, $m$ for their common length, $h$ for the seed, $w$ for the number of graph vertices, $`K=\lceil w/2\rceil`$ and $`Q=\binom w2`$. One graph answer $J$ tests for a $K$-clique. For every input $x$ with at most one winning word suppose

```math
\bigvee_{i=1}^b h(x_i)=A(x)\lor(B(x)\land J(x)),\qquad A\le B. \qquad (1)
```

The same $`A,B`$ work on all such inputs. They are polynomial-size positive Boolean circuits in the ambient length $n$. In particular no access to another graph answer is allowed in these cofactors.

Let each physical edge be an OR of at most a fixed number $d$ of conjunctions of arbitrary subsets of the $`bm`$ bits. The subsets can overlap in any way, within or across edges and words. Constants are allowed. Then

```math
bm\le Q/4+o(Q). \qquad (2)
```

The bound includes $`d=2`$. For the proof we count occurrences at physical edges, even if a computed term is shared. This is an incidence count. The circuit pays once per actual gate.

The [ordered swap proof](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/capacity.md) fails already on the two disjoint supports $`\{1,2\}`$ and $`\{3,4\}`$. Moving the one at $1$ to $3$ destroys acceptance on the first support. The reverse move destroys it on the second. Even simultaneous gains of many unrelated bits cannot repair a lost member of a passing pair. Charging one bit per support would lose a factor of two here. Instead we arrange that **no** nonsingleton term containing the lost bit can be responsible for acceptance. Only singleton terms require replacements.

## Common restriction and physical count

Assume $`bm\ge (1/4+\delta)Q`$ on a subsequence for fixed $`\delta\gt0`$. Here $`bm\le Q`$, $`w=\Theta(\sqrt n)`$ and $m$ is polylogarithmic in $n$. Ignore constant edges. A term is internal if its nonempty support lies in a single word. There are at most $`dQ`$ such occurrences. Pin to zero every word with more than $`m^3`$ internal occurrences. This single restriction costs at most $`mdQ/m^3=o(Q)`$ bits. Pinning to zero kills terms touching a pinned bit and creates no smaller nonempty terms. Keep all other words and use (1) on this common cube. We keep the old word indices.

Call a nonconstant physical edge usable if it belongs to a passing $K$-clique on some input supported on a single remaining word with at most $k$ ones. The seed parameters are $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$. On each such input at most $`m^3`$ nonconstant edges pass, since each passing edge needs an internal term there. Terms meeting different words vanish on every such probe. They may still be present in the edge functions.

For each usable edge $e$ take a witnessing clique, then remove an endpoint of each **other** usable edge inside it, preserving both endpoints of $e$. At most $`m^3`$ vertices are removed. The complement $`B_e`$ of what remains is disjoint from $e$, has size at most $`w-K+m^3`$ and meets every other usable edge. The events in a random permutation that $e$ precedes $`B_e`$ are pairwise disjoint. For distinct $`e,e'`$ the two events would impose opposite orders on points of $`e\cap B_{e'}`$ and $`e'\cap B_e`$. Summing the probabilities $`1/\binom{2+|B_e|}2`$ gives the [set-pair bound](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/capacity.md#bounding-the-usable-set) on the physical set $`\mathcal E`$,

```math
|\mathcal E|\le\binom{w-K+m^3+2}{2}=(1/4+o(1))Q. \qquad (3)
```

This is one fixed set over **all** surviving words and probes. Two different cliques using different terms of the same edge contribute just one member.

## Finding a position that needs few replacements

For each usable edge having singleton terms, mark just one of those singleton positions. No mark is needed for other edges. At least $`\delta Q-o(Q)`$ surviving positions are unmarked. Take $`u=\lceil 12\log_2 m\rceil`$. Over the unmarked positions the total number of singleton incidences is at most $`dQ`$. The total number of incidences in internal terms of sizes $`2,\ldots,u`$ is at most $`udQ`$. Average the first count plus the second divided by $u$ to choose one unmarked position $`(i,j)`$ with $`O(1)`$ singleton incidences and $`O(\log m)`$ such other incidences. Here $`j\in\mathbb F_m`$ labels a position of word $i$.

* Let $L$ consist of the marked representatives of every usable edge having the singleton $`(i,j)`$. It has bounded size and excludes $`(i,j)`$.
* From each internal term of size from two to $u$ containing $`(i,j)`$ choose one other position. Their set $H$ in word $i$ excludes $j$ and has size $`O(\log m)`$.

We need $L$ present on the losing input and $H$ absent on the winning input. They may overlap. No contradictory settings of a shared wire are required.

## The comparison used here

Identify words with their sets of ones. Take a product mask $R$ of sufficiently small fixed density $`p\lt 1/64`$ on the remaining bits. Independently let $Y$ be the image of a uniform polynomial of degree below $c$ on $`1,\ldots,k`$ over $`\mathbb F_m`$. By [the sparse comparison, equation (2)](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compare.md#a-sparse-positive-against-many-negatives), for all but $`o(1)`$ of the masks, with conditional probability at least $`2/3-o(1)`$ over $Y$ we obtain a qualifying support $`S\subseteq R_i\cup Y`$ with $`|S|\le k`$ and $`|S\setminus R_i|\ge k/4`$. For every $`a\in S\setminus R_i`$ and every invertible affine map $`\phi`$ on word $i$ put

```math
\begin{aligned}
P_i&=\phi(S),& P_{-i}&=\varnothing,\\[0pt]
N_i&=\phi(R_i\cup(S\setminus\{a\})),& N_{-i}&=R_{-i}.
\end{aligned}
```

Then $`J(P)=1`$, $`J(N)=0`$ and $`P\setminus N=\{(i,\phi(a))\}`$. Denote by $`R^\phi`$ the mask with just word $i$ transformed. In particular $`R^\phi\subseteq N`$.

The hypotheses of the cited lemma hold on the common restriction. The cheap lower cofactor uses zero in all other words and the upper one uses losing masks there. The seed is invariant under affine relabelling. Minimizing $`|S\setminus R_i|`$ among qualifying supports in $`R_i\cup Y`$ makes the deletion lose. The cofactor estimates force the two graph answers uniformly over the possible maps. The bound on $S$ by the **union** of the two samples matters below. The minimizing support need not be the sampled image.

## Excluding long terms

With probability $`1-o(1)`$ no internal term of word $i$ of size greater than $u$ lies in $`\phi(R_i\cup Y)`$ for **any** of the maps. For a fixed term and map pull back any $u$ of its positions. A specified $s$-set of those lies in $Y$ with probability at most $`(k/m)^s`$ for $`s\le u\le c`$, by choosing distinct preimages and interpolating. Sum over which positions are supplied by $Y$ and use independence of $`R_i`$ for the rest. The probability of covering all $u$ is at most $`(p+k/m)^u`$. The sum over at most $`m^3`$ terms and fewer than $`m^2`$ maps is at most

```math
m^5(p+k/m)^u=o(1). \qquad (4)
```

This estimate is unconditional. It therefore applies by subtraction of the failure event, without a distributional assumption about the selected $S$.

## Keeping the singleton alternatives

The mask contains the part of $L$ outside word $i$ with probability at least a positive constant. For the part within word $i$, write $`L_i`$ for its positions and consider, for each possible $a$,

```math
\phi_s(t)=j+s(t-a),\qquad s\in\mathbb F_m^\times .
```

With probability $`1-o(1)`$ over $`R_i`$, **for each** $a$ at least a fixed positive fraction of the multipliers have $`L_i\subseteq\phi_s(R_i)`$. For empty $`L_i`$ this is automatic. Otherwise choose a sublist of at least $`(m-1)/|L_i|^2`$ multipliers with disjoint preimages of $`L_i`$. Each chosen multiplier excludes at most $`|L_i|^2`$ others including itself, by ratios of the nonzero differences from $j$. Each test on this sublist succeeds independently with probability $`p^{|L_i|}`$. A binomial lower-tail bound followed by a union bound over the $m$ choices of $a$ proves the assertion.

Intersect the favorable event on outside words with the typical mask estimates and then the successful sample of $Y$ in the comparison. The resulting probability is bounded below. Subtract (4). Now choose $S$ and any allowed $a$. For uniform $s$, every element of $S$ except $a$ maps uniformly off $j$. The fraction of multipliers mapping any point of $S$ into $H$ is at most

```math
\frac{k|H|}{m-1}=o(1). \qquad (5)
```

Thus some multiplier still puts all of $L$ into $N$ and avoids $H$ on $P$. This argument uses the same two probes for all physical edges.

## Preserving one clique

Take the passing clique on $P$. Constant edges in it stay on. Every other edge in it is usable. Take any term witnessing its acceptance. If the term omits the unique lost position it is contained in $N$. If it is that singleton, its marked alternative is in $`L\subseteq N`$. Every other possibility has been excluded. A term spanning words cannot hold on $P$, a short internal term containing the lost position meets $H$, and a longer internal term is excluded by (4). Hence the same clique passes on $N$, contradicting $`J(N)=0`$. This proves (2).
