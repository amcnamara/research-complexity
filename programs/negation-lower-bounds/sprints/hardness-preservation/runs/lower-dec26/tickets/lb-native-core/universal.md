# The flag cost of one fixed target for all subcubic sources

Can the [universal test](defect.md#a-single-sequence-of-tests) keep nearly the linear arity of the [source-dependent test](scale.md)? Yes. At original side $n$ one fixed cubic host $`V_n`$ with
```math
M=\Theta(n\log_2(n+1)) \qquad (19)
```
flags suffices for **every** subcubic bipartite source. It preserves the comparison (6), expansion (7), deletion guarantee (8), deficiency (9) for the uncorrected projection and (10) on negatives of deficiency one. Just one copy suffices for the two-weight problem with unrestricted negative deficiency. For deficiency one use at most $n$ copies as in (11). One fixed host works before the original host, start, span and deletion lists are chosen.

Moreover the order in (19) is **necessary for a single exact-gap projection** even without any target graph requirements. This lower bound is for the cost of universality. It gives no lower bound on the gate count of a freely redesigned separator.

## Routing the old edges

Put $`p=2^{\lceil\log_2(3n)\rceil}`$, $`L=2\log_2 p-1`$. Use a Beneš network with $L$ stages of pair switches. Each of the $`L+1`$ layers has $p$ vertices. In each stage each pair of incoming wires has all four directed arcs to its pair of outgoing wires, with fixed wiring between stages. Thus it has $`u=p(L+1)`$ vertices and $`2pL`$ possible arcs.

Every permutation from the first to last layer is realized by choosing two disjoint arcs per switch, making $p$ disjoint paths covering the entire network. For $`p=2`$ use a single switch. Otherwise pair the inputs and outputs, with two subnetworks of half the size in between. Draw each desired transfer as an edge between its input pair and output pair. This bipartite multigraph of degree two has even cycles, including possible double edges. Alternate two colors around each. Send one color through each subnetwork by induction. This is the classical [permutation construction, Nassimi and Sahni, pp. 148–149 and Figures 1–2](https://www.cise.ufl.edu/~sahni/papers/benesSetup.pdf#page=1). Compare the [fixed switch argument](https://github.com/amcnamara/research-complexity/blob/17fc194a9f0f8399e3748485cd91ff8d2a878639/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md#fixed-switches). Here the switch settings encode only the host.

Build an intermediate bipartite graph on the original $n$ rows and columns and **three** of these networks. As in (17), each network vertex gives a row and column with a high self-pair. Each directed arc gives an edge from its tail row to its head column. Use the first network as follows.

* Give each old row three input terminals and each old column three output terminals. Add the $`3n`$ contacts at each end, from old rows to input columns and from output rows to old columns. Terminals past $`3n`$ have no contacts.
* Assign the incident edges of each host vertex to distinct terminals of that vertex. Extend the resulting partial bijection of terminals to a permutation. Keep the $`pL`$ arcs chosen for this permutation, with every other arc in this network low.
* Each used input contact carries its old flag. Pin unused input contacts low and **all** $`3n`$ output contacts high.

For a matching, each path's $`u/p`$ vertex pairs supply at most $`u/p`$ edges including its contacts unless **both** contacts are used. This follows by counting endpoints on the path including at most one outside vertex when at most one contact is used. With both it can supply at most $`u/p+1`$. Paths using both give disjoint old edges of the input. Conversely for each edge of an old matching use both contacts and the directed arcs along its path as matching edges. Leave the other paths matched by self-pairs. Thus with the first network alone maximum matching size increases by exactly $u$.

## Two networks to control the deficit

On the remaining two networks keep every arc high. Link the original rows to the first $n$ inputs of the second network, and the first $n$ outputs of the third network to the original columns. Put $n$ bridges between corresponding positions among the first $n$ outputs of the second and inputs of the third. Use all $`2n`$ outside contacts here, and the first $j$ bridges, $`0\le j\le n`$.

The proof of (17) still works. Cover all the additional edges except bridges by the second network's columns and the third network's rows. For attainment take the old maximum matching realized by the first network as above. Its unmatched vertices are all original. Route $`\min(\delta,j)`$ unmatched pairs by extending partial bijections to permutations in the two other networks and keeping only the needed paths in the matching. With old deficiency $`\delta`$, the intermediate graph has deficiency $`\max(\delta-j,0)`$.

Its full side, number of possible positions and selected weight are
```math
h=n+3u,\qquad m=3u+6pL+9n,\qquad w'=w+3u+5pL+5n+j. \qquad (20)
```
The two sets of external contacts account for $`6n+2n`$ possible positions. There are also $n$ bridges. All counts are independent of the routing. In particular every source flag has one occurrence.

Apply the spliced construction with this $`h,m`$. This gives (19) with $`M=180m+9h`$. Translate the start by the offset in (20), which gives a valid start even with all $`3n`$ original positions high. For $`j=0`$ we have the exact one-copy projection for every start and every gap in range. For $`j=0,\ldots,n-1`$ AND the $n$ copies to obtain (11) on arbitrary subcubic sources. As before the separator need only work on two layers with every input restriction from (7), (8) and (10). Equation (10) is required only on the deficiency-one negatives. The original comparison uses (6), never a computation of the routing or a recognition test for the image.

In [the native estimate](native.md) use $`V_N`$ in place of $`U_N`$. No original component has degree above three, and padding by isolated pairs preserves this. With the same (13) and a target size at most $`M^B`$, it now suffices to have price exponent $`A\gt\max(2,B+1)`$ in place of $`A\gt\max(2,2B+1)`$. If the separator handles arbitrary negative deficiencies, a single copy reduces the price requirement to $`s\ge S+2N^2+2`$. The gain and coupling calculations are unchanged.

## Why a fixed host costs more

Fix any integer $`1\le d\le2n-4`$, possibly depending on $n$. Suppose a **single increasing predicate** on $M$ bits works for every simple cubic bipartite source of side $n$ in the following sense. Each source has one positive coordinate substitution into those bits, allowing repetitions and constants. Yes words at weight $n$ go to accepted words of a common weight, and no words at $`n+d`$ to rejected words heavier by exactly $d$. Even the common starting weight may depend on the source. No further behavior is required. Then
```math
M\ge n\log_2 n-O(n\log_2\log_2 n). \qquad (21)
```
One may take the predicate to be matching on the fixed target, or a single positive circuit on a target promise. In the latter case just the projected signs and weights matter.

**Repetitions are forced out.** Write $`b=n+d\le3n-4`$. For any two distinct flags, isolate an old row incident to neither. There are $`3n-5`$ other flags away from this row and the two distinguished flags. Take any $`b-1`$ of those, then add one of the two distinguished flags. Both choices are no inputs of weight $b$. Equal image weights imply equal multiplicities. Thus all multiplicities agree. A cubic graph admits a perfect matching. Comparing such a word with a weight $b$ no word, the positive gap $d$ forces the common multiplicity to be one.

**The two layers determine every perfect matching.** Every weight $n$ word other than a matching isolates some vertex, since otherwise all degrees would be one. It can be enlarged to weight $b$ while keeping that vertex isolated. Positivity forces rejection already at weight $n$. Hence the predicate after substitution specifies the family of perfect matchings exactly among all $n$-subsets of the flags.

**Many different families up to renaming.** Take cyclic indices modulo $n$. Join row $i$ to columns $i$ and $`i+1`$, and also to $`\sigma(i)`$ for a permutation $`\sigma`$. At least a constant fraction of all $`n!`$ choices, for large $n$, give simple graphs with the property
```math
|\Gamma(S)|\ge |S|+2 \quad\text{for every row set with}\quad 1\le |S|\le n-2 . \qquad (22)
```
Here is the count.

* Simplicity forbids $`2n`$ positions. For fixed $k$ the number of unordered choices of $k$ of them with distinct rows and columns is $`(2n)^k/k!+O_k(n^{k-1})`$. In ordered choices each previous entry forbids only a bounded number of subsequent entries. The probability a uniform permutation uses a specified compatible choice is $`1/(n(n-1)\cdots(n-k+1))`$. Inclusion-exclusion truncated after the negative term $`k=5`$ gives probability of simplicity at least $`\sum_{k=0}^5(-2)^k/k!+o(1)=1/15+o(1)`$.
* The fixed cycle supplies $`|S|`$ neighbors plus the number of cyclic runs of $S$. Only intervals can fail (22). Length one is handled by simplicity. At length $`n-2`$ one column is missed by the cycle edges from the interval. Its two cycle neighbors are the two rows outside. Simplicity forces its permutation preimage inside.
* For one interval of length $s$ from two through $`n-3`$, all its permutation images must lie inside the $`s+1`$ cycle neighbors for failure. This has probability $`(s+1)/\binom ns`$. Sum over $n$ intervals at each length. The terms at $`2,3,n-3`$ contribute $`O(1/n)`$ in total. From four through $`n-4`$ use $`\binom ns\ge\binom n4`$ to get the same order. Subtracting this unconditional failure probability from the simplicity bound proves the assertion.

By (22), any two disjoint edges extend to a perfect matching. After removing their endpoints the remaining graph satisfies Hall's criterion. Thus two flags are incident exactly when they never occur together in a weight $n$ yes word. In a simple cubic bipartite graph the triples of pairwise incident edges are exactly the stars of vertices, since there are no triangles. These triples and their incidences with flags recover the graph up to isomorphism.

Each unlabelled graph so recovered arises from at most $`4n\,3^n`$ permutations. Its distinguished spanning cycle omits one incident edge per row, giving at most $`3^n`$ choices of cycle with the shores fixed. For each cycle there are at most $`4n`$ ways to place its start and orientation, allowing either shore first. The remaining edges then determine $`\sigma`$. Consequently there are at least $`2^{n\log_2 n-O(n)}`$ distinct weight $n$ yes families even after arbitrary renaming of flags.

**Count the target choices.** Up to renaming, a substitution with each flag occurring once is specified by its $`3n`$ free positions and the other pins. Hence
```math
2^{n\log_2 n-O(n)}\le \binom M{3n}2^{M-3n}.
```
If $`M\gt2n\log_2 n`$ we are done. Otherwise the logarithm of the binomial coefficient is $`O(n\log_2\log_2 n)`$ by $`\binom M{3n}\le(\mathrm e M/(3n))^{3n}`$, proving (21).

The comparison is with **one projection per source** into one fixed predicate. Multiple copies followed by arbitrary gates, larger weight stretch, and source-dependent targets fall outside (21). In particular the count does not constrain the linear source-dependent construction. The weight $n$ layer itself has an easy test. The lower bound prices how many different such families the fixed target must encode.
