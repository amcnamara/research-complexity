# How large must an orbit of gates be?

This is the lower bound for [the inspection test](guard.md). Fix $`n\ge d\ge2`$. The six relations of $B$ are $`R^j_a`$, consisting of the $j$-tuples of bits whose sum modulo two is $a$, for $`1\le j\le3`$ and $`a\in\{0,1\}`$. Suppose $h$ out of the $m$ description names can be permuted freely. The remaining names are fixed individually, before the input bits are chosen.

**Claim.** For all sufficiently large $h$, any symmetric majority circuit for either answer has a gate orbit of size at least

```math
\binom{h}{k},\qquad v=2\lfloor h/12\rfloor,\qquad k=\lfloor v/8192\rfloor . \qquad (2)
```

The threshold on $h$ is independent of $`m,d,n`$. In particular the bound is $`2^{\Omega(h)}`$, since $`k=\Theta(h)`$ and $`\binom{h}{k}\ge(h/k)^k`$. This measures names. Even at $`h=m`$, the number of input slots is cubic in $m$.

## Model and source of the obstruction

Use a finite directed acyclic circuit with constants, tuple membership bits, NOT, and unordered AND, OR and majority of unbounded fan-in. Depth, sharing, total number of gates and nonuniform choice of the circuit are unrestricted. Each permutation of the $h$ names must lift to a bijection of gates preserving labels of operations, wires and the single output, and acting on every input tuple componentwise. Measure an orbit under a group of such lifts projecting onto all permutations. The bound also applies to the number of distinct translated **expressions** at some gate. This works with repeated subexpressions and multiple lifts.

[Anderson and Dawar, Theory of Computing Systems 60 (2017), Definitions 1–4, 10 and Theorem 6](https://doi.org/10.1007/s00224-016-9692-2) identify polynomially bounded gate orbits for symmetric majority circuits with bounded-variable infinitary counting logic on relational inputs. Definition 2 imposes the weaker condition of invariant output. Theorem 6 uses one polynomial in the universe size across the family, even without uniformity. [Atserias, Bulatov and Dawar, ICALP 2007, Definition 1 and Theorem 4](https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf#page=7) exclude precisely the query $`A\to B`$ above from that logic. Thus even the qualitative obstruction already follows for $`h=m`$ by [equation (1)](guard.md). We give the quantitative argument to specify the cost for arbitrary $h$.

Set every slot mentioning an individually fixed name to zero. A map on the remaining names extends arbitrarily to the unused ones. These substitutions commute with the permutations. All fixed text bits and the bound can also be hardwired. Every original lift still works. It suffices to treat the relational query on the $h$ remaining names. Negating the output adds only a fixed gate.

## From gate orbits to the bijection game

On two tables, the game maintains a partial matching of names using pebble pairs. In a move, free one pair if necessary. Duplicator announces a bijection extending the current matching, then Spoiler chooses a name and the new pair follows that bijection. The matched names must induce identical tables, with equality and tuple positions respected. A winning strategy can continue indefinitely. One can forget matched names freely, keeping their pebbles in reserve until they are needed again.

We use the support and game method of [Dawar and Wilsenach, v3, Section 4, Theorems 4.8 and 4.10](https://arxiv.org/pdf/2107.10986v3#page=12). Here are the details for this signature.

1. Assume every orbit is strictly below (2). Unfold a gate into a rooted expression, with each internal label recording the operation and the **multiset** of child expressions. This is an argument about types, with no charge for constructing unfolded trees. Translating a type by a name permutation gives the type of any corresponding lifted gate. Hence the index of its stabilizer in the alternating group is also strictly below (2). By [Dixon and Mortimer, Theorem 5.2B](https://doi.org/10.1007/978-1-4612-0731-3) in the [small-index form of Theorem 4.10](https://arxiv.org/pdf/2107.10986v3#page=14), some set $S$ of fewer than $k$ names has its even pointwise fixer inside that stabilizer. Here $`h\gt8`$ and $`1\le k\le h/4`$.
2. Each type has a **full** support of size below $k$, meaning all permutations fixing this set pointwise fix the type. Leaves use their own at most three names, taking $`k\gt3`$. Inductively take $S$ from step 1. For any odd permutation fixing $S$ and any child type, first transpose two names outside $S$ and that child's full support. Such a pair exists since $`2k+2\le h`$. The resulting even permutation fixes the parent and has the same effect on that child as the odd permutation. Thus each child retains its multiplicity under the odd permutation. This proves full support. The output type has empty support by the lift condition.
3. A winning strategy with $2k$ pairs now forces equal answers. Induct on height, for every type $T$ and every full support $S$ of size below $k$. Whenever the game matches $S$ according to a permutation $`\pi`$, compare $T$ on the first table to $`\pi T`$ on the second. For a relational leaf such a support contains all tuple entries, since an omitted entry could be swapped with a fresh name. Inputs thus agree by partial isomorphism. For an internal node, forget other pebbles. Partition children into orbits under the pointwise fixer of $S$, with constant multiplicity in each orbit. For a representative $U$, list its support outside $S$ in any order. All injective images of this list outside $S$ enumerate its orbit with equal fiber size. Indeed every injection extends to the same number of permutations fixing $S$, and each orbit member has the same number of such permutations taking $U$ to it.
4. Use the strategy to place that list one name at a time. At each prefix the announced bijection pairs all unused choices, giving a bijection on complete lists with those outside $`\pi S`$. At most $2k$ pebble pairs are needed. Each matched list gives equal values by the induction hypothesis on the corresponding translated child, using its translated support. The fiber sizes on the two sides are identical by conjugation with $`\pi`$. Dividing by these sizes and including multiplicities gives equal counts of true children. Every allowed operation agrees. Apply this at the output.

## Tables requiring linearly many pairs

Take a simple connected cubic graph on $v$ vertices with the following property. Deleting at most $2k$ vertices leaves a component of size strictly larger than $`v/2`$. Existence is proved below. Use the [published construction, equations (1)–(3) and Lemmas 2–3](https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf#page=5) over the two-element group. Its $6v$ names are $`(u,e,i)`$ for each incidence of a vertex and edge and each bit $i$. Add $`h-6v\lt12`$ isolated names to both tables.

* For each edge, mark the pair of its endpoint names with indices $`i,j`$ in $`R^2_{i+j}`$ for all choices of the indices.
* For each vertex $u$, mark its three incidence names with indices $`i,j,l`$ in $`R^3_{i+j+l+c_u}`$ for every choice. Use fixed tuple orders throughout, all sums modulo two, and leave all other slots empty.

One table has all $`c_u=0`$. The other has a single one. The first maps to $B$ by sending each name to its index. In the second the index-zero triples require total sum one, whereas the index-zero pairs partition the same names with total sum zero.

For the game, a set of flipped edges swaps indices on both ends of each such edge. This bijection preserves each vertex block and all binary markings. It preserves ternary markings except at vertices where the parity of incident flips differs from $`c_u`$ in the second table. Initially there is exactly one such vertex. Toggling a path from that vertex moves the exception to its other end.

Keep the exception in the large component after deleting all occupied vertex blocks. When a pebble is lifted the new large component contains the old one. Before announcing a bijection, consider **each possible next block**. At most $`2k-1`$ pebbles are still in use. After also deleting that block the new large component lies inside the old one. Choose a path within the old component moving the exception into the new one. The resulting bijection agrees on all old pebbles. For the announcement take its restriction to that candidate block, doing this for every block. Fix isolated names. These pieces make one bijection, since every candidate map preserves every block. After selection keep the candidate map for the chosen block, which agrees at both the new and old pebbles. An isolated choice needs no update. The occupied blocks therefore match as induced structures. This wins with $2k$ pairs and proves (2).

## Existence of the cubic bases

Use two disjoint cycles of length $`v/2`$ and a uniform perfect matching between them. Put $`\delta=1/1024`$. A set of size between $`v/4`$ and $`v/2`$ with at most $`\delta v`$ boundary edges has at most that many boundary edges on the cycles. Two starting bits and those cycle edges determine the set. There are at most $4L$ candidates, where

```math
L=\sum_{j\le\delta v}\binom vj\le \delta^{-\delta v}(1+\delta)^v\le(e/\delta)^{\delta v}.
```

The two side sizes differ by at most $`\delta v`$ if the matching also has at most $`\delta v`$ crossing edges. They thus both lie between $`v/9`$ and $`v/3`$. Specify the exceptional selected vertices on the left that match outside, in at most $L$ ways. At least $`v/10`$ selected vertices on the left must then match inside the selected right set. Exposing these matches without replacement succeeds with probability at most $`(2/3)^{v/10}`$. The union bound $`4L^2(2/3)^{v/10}`$ tends to zero since $`2\delta\log(e/\delta)+\log(2/3)/10\lt-0.025`$ using natural logarithms. Choose a matching with no such cut. If after deleting at most $2k$ vertices every component had size at most $`v/2`$, take a component in the indicated range or accumulate smaller ones until reaching $`v/4`$. All its outgoing edges go to the deleted vertices, at most $`6k\lt\delta v`$, a contradiction.

## Verification boundary

[Reply.lean](Reply.lean) proves that blockwise choices of bijections give a single valid offer before selection, assuming each candidate continuation works on its block. [blocks.py](blocks.py) checks the timing on the complete four-vertex base, with three pebble pairs. It checks all single-exception edge flip sets and occupied sets of up to two blocks excluding the exception. Across 224 states and 5,376 choices, the combined offer always works. In 448 choices announcing the old map instead would disagree with this particular continuation on the new name. This tests an implementation of the move, without refuting other strategies. The four-vertex example does not test an asymptotic circuit bound.

The orbit argument, counting estimate and application of the game are hand proofs. The only external group-theoretic step in the quantitative proof is the stated small-index theorem.
