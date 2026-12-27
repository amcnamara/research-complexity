# Which simultaneous readers must overlap?

**ORACLE · structural follow-up to [the five-reading bound](five.md).** Same exact decision, arity $`B=\Theta(n^4\log n)`$, $`N=2^n`$, $`L=N/B`$, $`Q=O(L)`$ and positive count $`2^\Lambda`$ with $`\Lambda=O(n^2\log n)`$. All results here are candidate hand arguments. The first test applies to arbitrary constant budgets. A second test describes the first remaining regular case. A control shows a specific failure of the dimension argument.

## A factorization forbidden at every constant

Allow a partition of the readers into groups of any bounded size $r$, retaining all their output bits. Write $`T_g`$ for group $g$'s raw support. Suppose a set $S$ of positive density in the table has the following property. In each group after fixing the bits outside $S$, its output vector on $`z\in\{0,1\}^{T_g\cap S}`$ has a representation
```math
 h_g\left(z|_{J_g},\ \sum_{i\in T_g\cap S} z_i w_{gi}\right),\qquad
 J_g\subseteq T_g\cap S,\quad w_{gi}\in G_g,\quad |G_g|\le m . \qquad (14)
```
Here $`G_g`$ is a finite abelian group, $m$ is constant, and $`h_g`$ is arbitrary. Every position in $S$ belongs to at most one $`J_g`$. The sets $`J_g`$ may be fixed in advance. More generally they and the representations may be chosen by a fixed local rule from that group's exterior bits, provided the overlap bound holds for every simultaneous exterior setting. The sums may include the exceptional inputs.

**Claim.** This is impossible. For example even an arbitrary number of overlapping parity and fixed-modulus tests within the stated budgets, with one additional arbitrary block output of bounded width per position, cannot work. The same proof gives a local necessary condition on sparse restrictions, without positing (14) in advance.

We can pass to a positive density subset on which the incidence count per position is bounded by a constant $a$, since there are only $`O(N)`$ pins. Shrinking $S$ preserves the hypothesis by freezing the removed variables, absorbing their values and the constant part of each sum. Apply [sibling separation](four.md#a-domain-on-which-one-small-collision-suffices) to the group supports with these constant bounds. As in [the sampling argument](five.md#sampling-one-inexpensive-background), activate projected positions with probability $`p\in[K/B,2K/B]`$ for a large fixed integer $K$. Put random bits at active positions to obtain a cheap positive $X$. Denote the active part of the remaining $S$ by $A$, and write $`A_g=A\cap T_g`$. Use the same letters $S$ and $`\alpha\gt0`$ for the final set and a lower bound on its density. Let $`C\ge1`$ bound the number of groups divided by $L$.

### A sampled condition with no factorization hypothesis

For **any** such separated $S$, take a local representation (14) on $`A_g`$ instead of $`T_g\cap S`$, chosen from the activations and labels on $`T_g`$ outside $`A_g`$, and from the identity of $`A_g`$, without the labels on $`A_g`$. This always exists by taking $`J_g=A_g`$. Select one by any fixed such rule. Put $`R=100rK`$. Let $D$ consist of those $`i\in A`$ meeting at most one exceptional set $`J_g`$ and meeting no group with $`|A_g|\gt R`$. For any fixed $`\epsilon\gt0`$, for sufficiently large constant $K$ and then sufficiently large $n$, exactness implies
```math
 \mathbb E |D|\le\epsilon KL . \qquad (15)
```
The probability space here is the **actual circuit experiment** of (11)–(12) with hash width and polynomial evaluation independence both increased to $`\lceil(\log B)^2\rceil`$. Its cost is still $`o(n^2)`$ and its total variation error on any fixed $`O(B)`$ projections is $`B^{-\omega(1)}`$ by the same calculation. The constants in this support size may depend on $K$. We use this stronger error to examine neighboring groups.

For the opening claim the fixed representation restricts to each active set by further freezing. Thus $D$ contains every active position except those meeting an overfull group. As in (12), the expected number of these exceptions is at most
```math
 2aKL(2erK/R)^R+o(L)
```
using the conditional binomial tail and the union bound. Since $`\mathbb E|A|\ge \alpha KL-o(L)`$, (15) with $`\epsilon=\alpha/2`$ is a contradiction.

### Disjoint toggles

The flat argument in [the preceding proof](five.md#only-one-nonlinear-group-per-surviving-position) can insist on disjoint supports for the directions. For each fixed alphabet size, dimension $d$ and $`\eta\gt0`$, on sufficiently many coordinates all but an $`\eta`$ fraction of points in any coloring lie in a monochromatic cube of the form obtained by independently toggling $d$ nonempty **disjoint** sets of coordinates. To see this, apply the density argument to the exceptional set of each color. Partition the coordinate set into $d$ nearly equal blocks, choosing the successive translations inside successive blocks. For a set of density $`\rho`$, the average intersection density with its translate by a uniform vector on just one block is at least $`\rho^2`$, by averaging squared densities conditional on the outside. Discard the zero vector. Sufficiently large block sizes allow retaining $`\rho^2/2`$ at each step. All earlier invariances are preserved. This constructs the forbidden cube inside any exceptional color class of density at least $`\eta`$ divided by the alphabet size.

In each group take $`D_g=D\cap J_g`$. The nonempty $`D_g`$ are disjoint. Freeze $`J_g\setminus D_g`$ at the actual labels. Color the words on $`D_g`$ by the vector of values of $`h_g`$ at **all** possible sums in $`G_g`$. The alphabet size is at most $`2^{rm}`$. Write $`u_0`$ for the threshold of the preceding paragraph, enlarged to at least $d$. Under ideal independence, conditional on activations and labels exterior to the projections of $S$, all $`D_g`$ and representations are fixed. The extra labels on $`J_g\setminus D_g`$ can be fixed for this one group. Hence the probability that $`|A_g|\le R`$, $`|D_g|\ge u_0`$ and no such cube passes through the actual word is at most $`\eta`$.

This probability increases by at most $`o(1)`$ in the actual experiment. For a group with at most $R$ active members of $S$, determining the event needs only that group and the at most $`aR`$ groups touching these members. For each specified $`A_g`$ the union of supports is fixed with $`O(B)`$ positions. Include the event of this specified $`A_g`$ in the local comparison. Summing $`B^{-\omega(1)}`$ errors over at most $`(rB+1)^R`$ possibilities suffices. No full independence across groups is assumed.

If (15) fails, discard the $`D_g`$ of size below $`u_0`$ or failing the cube test, losing at most $`Cu_0 L+CR(\eta+o(1))L`$ positions in expectation. Choose $d$ first, then $`\eta\lt\epsilon/(1000rC)`$, then $K$ sufficiently large. Some actual $X$ leaves at least $`\epsilon KL/2`$ positions. Take the indicated cube on each surviving $`D_g`$, and a singleton toggle for each position of $D$ in no exceptional set. This gives a list of pairwise disjoint nonempty toggles of length
```math
 u\ge d\epsilon KL/(2R)=d\epsilon L/(200r).
```
The choices ensure that as long as the sums in (14) return to their original values, all answers agree. Indeed each exceptional input belongs to at most one of the selected blocks, and any of its possible changes is in the monochromatic cube for that block. This is why we colored by all sum values.

Each toggle contributes one fixed increment to the product $`G=\prod_g G_g`$ of the groups. For a changed position $i$ the contribution in a group containing it is $`(1-2X_i)w_{gi}`$. Disjoint supports make increments additive for arbitrary subsets even in odd order. By [van Emde Boas and Kruyswijk, 1969, Theorem 7.1, printed p. 21](https://ir.cwi.nl/pub/7217/7217D.pdf#page=23), every sequence of length at least
```math
 b=\left\lceil e_0(1+\ln |G|)\right\rceil,\qquad
 e_0=\mathop{\mathrm{lcm}}(1,\ldots,m)
```
has a nonempty zero-sum subsequence. This uses a relaxation of their bound with the maximum element order, at most $`e_0`$ here. Since $`\ln|G|\le CL\ln m`$, choose the original constant $d$ large enough that $`b\le u/4`$.

Each subset of the $u$ indices is the union of a zero-sum subset and a remainder of size less than $b$. Take a maximal zero-sum subset, allowing the empty set. Hence there are at least
```math
 2^u\Big/\sum_{j\le u/4}\binom uj\ \ge\ 2^{(1-H_2(1/4))u}
```
different zero-sum choices, with $`H_2`$ binary entropy. Their tables are distinct and have exactly the answers of the same positive $X$. Since $`u=\Omega(L)`$ this contradicts $`\log|Y|=O(n^2\log n)`$, proving (15).

### The first remaining regular case

For any fixed number $`t\ge3`$ of separate readers per position in $S$, suppose every pair of readers meets $`o(B)`$ members of $S$ uniformly. Then (8)–(12) continue to hold with $`t-2`$ red roles and adjusted constants. In detail, choose $`t-2`$ erasures with witnesses of size at most $R$ each touching only their designated group among the groups of that target. The role experiment imposes boundedly many conditions since each witness position has degree $t$. The labels still have bounded length. Sum (10) over the fixed number of roles and use (7) with $`2n(1+(t-2)R)`$ toggles. Thus (8) holds. The local support in (11) is at most $`tB`$. The conditional probability of an extra active position meeting two of the target's readers is still $`o(B)p=o(1)`$. Outside the exceptions of (12), at most $`t-3`$ of the single readers are nonadditive on their active cubes.

In particular at **five** separate readers and under this pair hypothesis use the additive parity representation in each reader. Let its nonadditive positions be the permissible exceptional set, as in [the earlier decomposition](five.md#only-one-nonlinear-group-per-surviving-position). Among representations (14) with $`m\ge2`$ choose one minimizing the number of exceptional inputs subject to using only those permissible ones, breaking ties by a fixed local order. For any desired small constant fraction, taking $K$ large enough leaves, in expectation, all but that fraction of the expected active population in **exactly two** exceptional sets and additive at the three remaining readers. Indeed (15) excludes zero and one, and the preceding paragraph excludes three or more, up to the indicated losses. This necessary condition concerns the sampled restrictions. The original full functions need no asserted decomposition.

## A control for overlapping affine spaces

The following uses five raw occurrences per position and has very strong local separation. It fails decision. It shows why one cannot simply combine two families of local flats, even if each group offers large flats through every word.

Use a simple bipartite graph with $N$ edges, maximum degree $B$, at most $`2\lceil(1+1/n)L\rceil`$ vertices and girth at least $`g=\lfloor(\log_B N)/2\rfloor`$. To build it take $`\lceil(1+1/n)L\rceil`$ vertices per side. Until $N$ edges are present there are at least $`L/n`$ unsaturated vertices on each side. At a chosen unsaturated left vertex forbid all right vertices at distance below $`g-1`$, at most $`O(B^g)=o(L/n)`$ vertices. A permitted unsaturated right endpoint exists. Use integer $B$ by rounding down as needed.

Assign one raw bit per edge. At each vertex two simultaneous Boolean readers return the Hamming weight modulo three of the incident bits in binary. Add a partition into buckets of size at most $B$, one parity per bucket. This costs $`(5+o(1))L`$ calls with $`5N`$ raw pins, arity at most $B$, and depth one before free decoding.

**Local separation.** Choose the buckets by uniform random permutation. A nonempty difference invisible to the vertex tests can have no degree-one vertex. Each nonempty component of that difference contains a cycle and has at least $g$ edges. The number of candidate supports of size $j$ is at most $`2^j(2N)^{j/g} B^{2j}`$. List a composition into component sizes, then for each component a starting vertex and a tour of its doubled edges. For even $`j\le N^{1/4}`$ the probability a fixed support is missed by all bucket parities is at most $`(jB/(N-j))^{j/2}`$ by pairing within buckets, as in [SYNTH's detector](../mag-synth-sparse/transfer.md#nearby-pairs). Odd sizes cannot be missed. Since $`(2N)^{1/g}=B^{O(1)}`$, summing the product gives $`o(1)`$. Fix a successful partition. This controls every background at once.

**Failure of flat composition.** At any vertex with $h$ varying incident coordinates and the rest fixed, every point lies on a constant-residue affine space of dimension at least $`\lfloor h/3\rfloor-1`$. Use disjoint triples of equal bits and toggle each triple freely. But let any global binary affine flat preserve all vertex answers and vary only $M$ raw positions. Parametrize it injectively by binary parameters $z$. For each varying edge $e$ let its linear part be the nonzero vector $`a_e`$. At each vertex the ordinary count modulo three is a sum of constant terms and signed multiples of the characters $`(-1)^{a_e\cdot z}`$ over $`\mathbb F_3`$, using the bit identity $`x=(1-(-1)^x)/2`$. These characters are linearly independent, since the character Gram matrix is diagonal with a power of two on the diagonal. Constancy forces each occurring nonzero vector to appear at least twice at that vertex. The edges of any one nonzero vector therefore contain a cycle and number at least $g$. The parameter rank is at most the number of distinct such vectors, at most $`M/g`$. At $`M=O(L)`$ the dimension is $`o(L)`$ despite the local guarantee. In particular one cannot reserve a global flat of dimension exceeding the number of parity equations this way.

The group test (14) still rules out decision. More directly apply the zero-sum count at the all-zero table to the $N$ individual toggles in a product of order-three and order-two groups. The exponent divides six and the logarithm of the group size is $`O(L)`$. Thus even local separation through $`N^{1/4}`$ changes leaves $`2^{\Omega(N)}`$ inputs with the answers of zero. This control uses joint two-bit residue outputs. It establishes no sufficiency of the sampled condition and no decision upper bound.
