# Which part of the symmetry forces factorial support?

**Transfer criterion.** Let a finite group $G$ act compatibly on inputs and allowed columns of an exact identity $`\sum c_W W=1`$, where each column takes values in $`\{0,1\}`$. Suppose coefficients on the whole column family, including zeros, are invariant **after merging**, with a common positive denominator $L$. Require the allowed extra literals and the degree charge to be preserved by the group. For each prime $`p\nmid L`$, each $p$-subgroup $`P\le G`$ and each input $x$ fixed by $P$, set

```math
\mathcal A(P,x)=
\{W\text{ allowed}: W(x)=1,\ \forall g\in P,\ gW=W\}.
```

Some column in this set must have nonzero coefficient. Indeed multiplying by $L$ and evaluating at $x$ gives an integer sum equal to $L$, in which each orbit of active columns with more than one member contributes a multiple of $p$. This is the [signed fixed-point lemma](../ge-primal-integral/Orbit.lean) at `957e18ece95a824199682a4d806969a73fbb4373`. Thus with support $J$, absolute mass $M$ and maximum degree $D$,

```math
LM\ge J\ge \min_{W\in\mathcal A(P,x)}|G W|,\qquad
D\ge \min_{W\in\mathcal A(P,x)}\deg W . \qquad (12)
```

An empty set rules out the proof. The two minima can be tested on different inputs. The large orbit is under $G$, while fixedness is under $P$. A lower bound must cover **every** fixed active refinement even if it contains many violations. Recording a distinguished source through the group action would impose an extra condition. The list is static and exact. There is no distributional equality or random resampling of coefficients.

[The ordering test (11)](../ge-primal-integral/symmetry.md) at the same pin uses translations of a leader tournament and a large orbit of the forced comparison graph. Here the large orbit will follow from injective assignments alone. One surplus with a prime-length paired cycle is already [equation (13) of the parent](../ge-primal-integral/symmetry.md). Its direct extension leaving every remaining row in a singleton hole would fail at $`2n`$ rows if only $`2k`$ rows moved and $`k\lt n`$.

## A simultaneous rotation for every surplus

Take **any** $`m\gt n`$ on the [full Boolean board](single.md), either set of sources. Write $`d=m-n`$. For any prime power $`k=p^e\ge2`$ with $`2k\le n`$ and $`p\nmid L`$ put

```math
q=1+\lceil d/k\rceil .
```

Choose $q$ disjoint layers of $k$ rows. In every layer put one mark in each of the same $k$ holes by a bijection with that layer, one per row. Put the leftover rows in distinct other holes with one mark each. This fits because

```math
qk\lt d+2k\le m,\qquad m-qk\le n-k .
```

Rotate the $k$ positions simultaneously in each layer and in those holes, fixing everything else. Call the row component $u$ and the hole component $v$. The generated cyclic group $`P=\langle (u,v)\rangle`$ has order $k$ and fixes this input. Every active column contains a shared-hole collision between two layers. Its cells are forced positive there. If fixed by $P$, it specifies both marks at **every** position in those two layers. Since the input has a unique mark per row, the projection of its positives onto the $`2k`$ rows is exactly that paired assignment. Arbitrarily many added tests, including collisions on other layers, cannot change this projection.

For the joint action by independent permutations this proves

```math
LM\ge J\ge\binom nk\frac{(2k)!}{2^k},\qquad D\ge 2k . \qquad (13)
```

Indeed permuting just those rows realizes every assignment of an unordered pair of rows to each named hole. The columns can be distinguished on these rows alone. Changing the set of $k$ holes multiplies this count by $`\binom nk`$. The same argument proves the following sufficient conditions under less symmetry.

| Symmetry required of the merged proof | Guaranteed support |
|---|---|
| All row permutations and the single hole rotation $v$ | $`(2k)!/2^k`$ |
| All hole permutations and the single simultaneous row permutation $u$ | $`n!/(n-k)!`$ |
| All row permutations and all hole permutations | $`\binom nk (2k)!/2^k`$ |

For the middle row fix the two layers and vary the ordered images of the $k$ holes. In the first row even the two independent permutations within the forced layers alone yield $`(k!)^2`$ distinct projections. To use this weaker count before knowing the witness it suffices to have these permutations in every layer, along with the coupled rotation.

For integers and $`n\ge4`$ take the largest power of two at most $`n/2`$, so $`k\gt n/4`$. All three bounds are $`2^{\Omega(n\log n)}`$ **without any cap on degree**, including at $`m=2n`$. At $`m=2n`$ with $n$ itself a prime power one can also take $`k=n`$, $`q=2`$, with no leftovers, for $`(2n)!/2^n`$ under joint symmetry. This special input needs no rounding of the surplus. No factorial upper bound is assumed. All full-assignment masks with coefficient one always give an invariant integer upper bound of $`2^{mn}`$ after forgetting the source.

## Dropping a premise

The [two integer proofs](single.md) give actual $`2^{O(n)}`$ counterexamples to extending the factorial lower bound to either full action alone for $`n\lt m\le2n`$. The coupled rotation is then unavailable on the displayed layered input. Some large extra subgroups still permit a cheap list. For instance if the row subgroup fixes $`n+1`$ named rows one can restrict the hole-symmetric proof to those rows and ignore all moves elsewhere.

On another control take $`m\ge4`$ a power of two and put all rows in one common hole. A transitive cyclic row shift fixes no individual unordered violating pair. Yet the term asserting every one of these marks is an active fixed column with row orbit size one and joint orbit size $n$. Thus the absence of a fixed source gives little information here after merging. This failure of the test says nothing about what other inputs can force. It also explains why the coupled input uses distinct moving holes.


## Two other costs of fixed columns

* [The empty-row rotation](blocks.md) yields $`D\gt mn/2`$ already for the full row action with odd $L$ and $`m\le2n`$. The hole action alone admits $`D=2n`$ at integer coefficients in the functional case.
* Independent rotations also force a high **positive** degree on a different input, without empty rows. Let $`8\le n\lt m\le2n`$, $L$ odd, and $h$ the largest power of two at most $`n/8`$. Take $`q'=\lceil d/(3h)\rceil`$ disjoint rectangles of $`4h`$ rows by $h$ holes, with every cell in them marked. Give each other row a single mark in its own spare hole. Indeed $`4hq'-d\lt d/3+4h\le5n/6`$ and $`m-4hq'\le n-hq'`$. Rotate the rows in all rectangles simultaneously, and the holes independently of that rotation. The resulting two-generator 2-group is transitive on the cells of each rectangle. Every active pair in either convention touches such a rectangle. By (12) one term fixes all $`4h^2\gt n^2/64`$ positives of a rectangle. At $`m=2n`$ with $n$ a power of two, the all-ones board gives full positive degree by transitivity on the whole board.

These degree witnesses and the paired-orbit witness need not be the same column.

## How many bits of denominator are necessary?

Put $`s=\lfloor n/2\rfloor`$ and suppose the joint invariance holds. If either $`J=2^{o(n\log n)}`$ or $`M=2^{o(n\log n)}`$, then

```math
\log_2 L\ge s-o(s). \qquad (14)
```

To see this first consider the support condition. The largest prime at most $s$ missing from $L$ is $`o(s)`$, since otherwise (13) with that prime contradicts the condition on a subsequence. Take zero if no prime is missing. Use [the parent primorial bound (14)](../ge-primal-integral/symmetry.md), which bounds the bit logarithm of the product of primes through $t$ between $`t-o(t)`$ and $`4t`$. Removing an initial interval of length $`o(s)`$ costs $`o(s)`$ bits. Under the mass condition alone, on the indices for which $`\log_2 L\lt s`$ instead use $`J\le LM`$. This proves (14) in either case. A [jointly invariant functional proof](rational.md) achieves linear denominator bit length, exponential support and the unrestricted real benchmark simultaneously up to the stated mass comparison.

## Tests

[Rotation.lean](Rotation.lean) checks the capacity inequalities, propagation from one positive to a full layer or rectangle, and injectivity for the two independent layer permutations. The abstract signed orbit step is [Orbit.lean](../ge-primal-integral/Orbit.lean) at the parent pin. The board interpretation, orbit counts and prime comparison are hand arguments.

[action.py](action.py) checks the coupled capacities through 256 holes for all $`n\lt m\le2n`$ with $`n\ge4`$, and enumerates every compatible invariant positive projection that contains a violation through 12 holes. There were 13,172 such projections on 72 boards. Negative choices are counted symbolically by the number of orbits on unmarked cells. The script enumerates the three projected image counts in the table at $`(n,k)=(4,2),(6,3),(8,4)`$. At the last size it obtains 2,520, 1,680 and 176,400. It also checks the single-hole control and the independent-rotation and empty-row orbits through the sizes specified in the code.
