# A common library from small switches

**WIDTH · sharing · candidate upper bound.** On all permutations of $k$ positions, there is a polynomial library with sound lists of length $`O(k/\log\log k)`$ for every positive image query. It even works without balancing. This improves the one-test-per-row upper bound but is still larger than $`O(k/\log k)`$. The construction uses the classical rearrangeable network of [Beneš](https://doi.org/10.1002/j.1538-7305.1964.tb04103.x) in a variable radix. The point here is the size of the permutation predicate library when a list only specifies *bits* at the ports.

## A fixed network for every permutation

Take $`k\ge4`$, $`K=2^{\lceil\log_2 k\rceil}`$ and $q$ the largest power of two at most $`\log_2 k`$. Extend a permutation by fixing the extra positions and extend both data words by zeros. Put $`h=\lceil\log_q K\rceil`$ and write $`K=q^{h-1}b`$ where $`2\le b\le q`$ is a power of two.

For one level use a single $b$-port switch. For larger $K$ use a first and a last bank each of $`K/q`$ switches of radix $q$. Join the banks through $q$ parallel copies of the network of size $`K/q`$. Each switch of the first bank feeds one input of each copy and each switch of the last bank receives one output of each copy. Use the bank index as the position inside that copy.

Here is why it routes. For each input make an edge between its first switch and the last switch of its requested output, retaining both local port numbers. This is a $q$-regular bipartite multigraph. For any set of first switches, counting edges gives at least as many last neighbours. A perfect matching exists by the marriage theorem. Remove a matching and repeat until there are $q$ of them. Send each matching through its own copy, which has the required routing by induction. This constructs the two outside banks and all the inside switches. Fix all choices as functions of the permutation alone, for example by a prescribed ordering of perfect matchings at every step. The same configuration is then used for *all* query pairs at that permutation.

There are $`2h-1`$ stages. The central bank of small $b$-switches can be grouped into $`K/q`$ units of $`q/b`$ switches since these sizes are powers of two and $q$ divides $K$. Treat a group as one $q$-bit block carrying a product of smaller permutations. This step avoids losing a factor when $b$ is small.

## What a predicate says

For each stage and block $j$ and two strings $`u,v\in\{0,1\}^q`$, include the predicate on $`\pi`$ that the canonically configured block at $j$ maps $u$ to $v$. The identifier includes the stage. This gives at most

```math
 s=(2h-1)(K/q) 2^{2q}\quad\text{predicates},\qquad
 p=(2h-1)(K/q)\quad\text{tests on a list}.
```

In particular $`s=k^{O(1)}`$ and $`p=O(k/\log\log k)`$. Storing the tables of whole local permutations as the **names** of the tests would introduce up to $`q!`$ choices per block. Only a pair of port words is named here.

Given $`\pi X=Z`$, mark the input ports by the bits of $X$. Follow the fixed routing of $`\pi`$ to obtain bits at every port. Include one test for each block specifying its observed input and output words. The interconnections agree by construction and the final bits are $Z$. Any permutation $`\sigma`$ satisfying those same tests must take the same words through the same interconnections, even when the internal permutations differ. By induction over the stages this gives $`\sigma X=Z`$. Thus the list is sound. Completeness holds separately for every positive. The library has no supplied input strings other than $`\pi`$.

A complementary test for the balanced image problem needs only one indexed mismatch. For general matched disjointness the same positive construction guesses a target word equal to the image of the occupied source set and disjoint from the occupied target set. This final disjointness is a restriction on which lists are offered. Two arrays $`\alpha,\beta`$ can instead have tests on the composite $`\beta\circ\alpha^{-1}`$. These are statements about abstract predicates.

## What the library does not supply

The matching proof chooses all internal port words consistently. A physical branching program does not get a store containing them. In a direct stage-by-stage interpretation, retaining the current $K$ bits would allow consistency checks but could require exponentially many states. Already at a fixed permutation the layer words are injective functions of the source word, since the stages are permutations. This counts explicit layer words only. A different traversal, rereads and shared subcomputations remain possible.

Also, evaluating the predicate at one block needs its canonical configuration on the actual permutation. Merely choosing a possibly different routing for each block test would invalidate the induction. An abstract truth table over all permutations does not have polynomial description length in the printed input length. Even if configurations are computed by a combinatorial routing procedure, all its name queries, work space, position among the stages and repeated uses must be priced in a proposed acyclic graph. The [comparison with the two-array problem](https://github.com/amcnamara/research-complexity/blob/5e0ebd15d37644fa917912cd82eb1f54d860f2bb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-phase-cost/matching.md) preserves the joint phase and length targets only for actual literal programs. The abstract upper bound makes neither of those physical claims.

## Can fixed linear mixing shorten this construction?

If the program for a permutation consists simply of $t$ configurable switches on at most $q$ positions each with fixed interconnections, $`(q!)^t\ge k!`$ is necessary. Every two distinct permutations act differently even on the balanced words, since a half-set can separate two distinct preimages. This proves $`t=\Omega(k/\log\log k)`$ at $`q=O(\log k)`$. The count concerns constructions checking every switch, and gives no bound against picking only some checks for each word.

A similar conclusion holds in a larger **linear** model. Over a fixed field, allow the entire transfer matrix to have the form

```math
 A_h D_h A_{h-1}D_{h-1}\cdots A_1 D_1 A_0 ,
 \qquad (1)
```

where the $`A_j`$ are arbitrary fixed linear maps of compatible dimensions, even dense ones. Each $`D_j`$ is a block diagonal layer with blocks of at most $q$ inputs and $q$ outputs, with freely configurable entries. Require that every permutation matrix of size $k$ be attained by some setting of all the entries, simultaneously on the entire vector space. All information must pass through each block layer. Count $t$ blocks in total. For $`q=O(\log k)`$ necessarily

```math
 t=\Omega(k/\log\log k).
 \qquad (2)
```

Indeed take one formal variable per configurable entry, at most $`tq^2`$ variables. Each entry $`M_{ij}`$ of (1) has degree at most $h$. For each permutation $`\pi`$ form the polynomial $`\prod_{i=1}^k M_{\pi(i),i}`$. At a setting realizing $`\sigma`$ the value is $1$ if $`\pi=\sigma`$ and $0$ otherwise. These $`k!`$ polynomials are linearly independent over every field, including finite fields. Counting monomials gives

```math
 k!\le\binom{tq^2+kh}{kh}
 \le \big(e(1+tq^2/(kh))\big)^{kh}.
 \qquad (3)
```

We may assume $`1\le t\le k`$ and $`h\ge1`$, or the lower bound is immediate or the required family impossible. Taking logs gives $`h=\Omega(\log k/\log\log k)`$. A transfer of rank $k$ needs at least $`k/q`$ blocks in each layer, proving (2). The degree argument for $h$ still holds with fixed linear bypasses and wiring between nonadjacent stages as long as no path uses more than $h$ configurable entries. The per-layer rank step then need not hold.

This is a polynomial interpolation argument for a particular way of generating certificates. It permits arbitrary polynomial-size linear preprocessing and fixed mixing for free, and even arbitrary choices of field coefficients at a block. Over a fixed finite field the input and output strings of a block still cost $`O(\log k)`$ bits. A nonlinear predicate, a different verification graph, an implicit system with feedback, or a list chosen afresh without a common transfer matrix need not satisfy (1). In particular (2) is not a lower bound on arbitrary libraries.
