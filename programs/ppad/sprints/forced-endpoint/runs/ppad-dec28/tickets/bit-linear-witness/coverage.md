# How many permutations can a single menu cover?

**WIDTH · sharing · conditional corollary.** This uses a second external theorem. The [full linear obstruction](witness.md) and the [balanced bound](balanced.md) are independent of this extra premise.

Let $`s\ge1`$ be the number of permutations covered by one linear system as in (2) of [the linear model](witness.md#model-and-elementary-bounds), requiring the exact full graph only at these permutations. Write $`L=\log_2 k`$. Then

```math
 \log_2 s=O\big(1+tq\log_2(q+1)\sqrt L\big).
 \qquad (1)
```

Thus even choosing *which* permutations the design should handle, at $`q=O(\log k)`$ and $`t=O(k/\log k)`$ it can handle only $`(k!)^{o(1)}`$ of the $`k!`$ possibilities. More precisely its logarithmic count is at most $`O(k\sqrt L\log L)`$. The conclusion also applies when $k$ is even and correctness is required only for balanced pairs, with an additive $`O(L^2)`$ in (1).

## Premises and the more general estimate

Use the [Euclidean prices premise](exchange.md#external-premise). In this file only, also use **EXTERNAL-PREPRINT · product of conjugates**, Noam Lifshitz, [Completing the proof of the Liebeck–Nikolov–Shalev conjecture](https://arxiv.org/pdf/2408.10127v2#page=2), version 2, 26 September 2024, Theorem 1.2. I use the consequence for a nonabelian finite simple group $G$ and a subset $A$ of size at least two. There are $`j=O(\log|G|/\log|A|)`$ fixed group elements such that the setwise product of the corresponding $j$ conjugates of $A$ equals $G$. This follows by taking the ceiling of $`\log|G|/(c\log|A|)`$ in that theorem, with its absolute constant $c$. The theorem uses the [companion work of Gill, Lifshitz, Pyber and Szabó](https://arxiv.org/abs/2408.07800). I have not independently verified these external proofs.

Consider $D$ fixed directions for the constraints on $`(x,y,w_1,\ldots,w_t)`$, allowing independent choices of the $t$ homogeneous local constraints for each permutation. For each of $s$ permutations suppose at least one choice yields a projected linear relation $`K_g`$ with the following properties for some $`0\le d\le k`$.

1. On a subspace $`X_g`$ of inputs of codimension at most $d$, all $`(x,P_g x)`$ belong to $`K_g`$.
2. The ambiguity space $`S_g=\{v:(0,v)\in K_g\}`$ has dimension at most $d$.

The set of inputs with any solution may be larger than $`X_g`$. The additional inputs incur no accuracy requirement. Then

```math
 \boxed{\ \log_2 s=O\left(1+\sqrt L\left(\log_2 D+tq\log_2(q+1)\right)+dL\right)\ } .
 \qquad (2)
```

This gives (1) at $`D=1`$ and $`d=0`$. On balanced words, one [sound affine piece covering many pairs](balanced.md#linear-information-forced-by-the-promise) gives these two properties by taking its direction, with $`d=k-\log_2(\text{number of covered sources})`$. Hence if all balanced positives at each of the $s$ permutations are covered by at most $B$ sound pieces per permutation, we may take $`d=\min(k,\log_2((k+1)B))`$. At the target orders, even $`B=2^{o(k)}`$ and $`D=2^{o(k\sqrt L)}`$ allow only $`(k!)^{o(1)}`$ permutations.

## The cost of composition

For an intended permutation $g$ and a relation satisfying the two conditions, arbitrary fixed permutations on the input and output change neither bound. To follow $g$ by $h$, impose both relations, identify the middle words, and existentially eliminate the middle word. The intended product is $`hg`$.

* The subspace $`X_g\cap P_g^{-1}X_h`$ has codimension at most the sum of the two codimensions. Its inputs admit the desired middle words and outputs.
* At zero input any middle word belongs to $`S_g`$. The space of feasible middle and final pairs at zero input has dimension at most $`\dim S_g+\dim S_h`$ by projection onto the middle word and the bound on its kernel. Projecting to the final word cannot increase dimension. This controls even middle words outside $`X_h`$.

Therefore $j$ factors allow defect $`jd`$ on both quantities. The combined fixed relation can be formed by imposing the chosen fixed directions and fixed intervening permutations, then projecting out the middle words **while keeping the separate word blocks**. Each local constraint still sees exactly its own $q$-bit word. There are $`jt`$ such blocks and at most $`D^j`$ directions when the fixed permutations are prescribed. This argument would fail if restricted correctness on balanced words were composed directly, since spurious unbalanced middle words could be used. We compose the two linear guarantees instead.

## From a chosen subset to all permutations

Take $`k\ge5`$ and $`s\ge4`$ as smaller cases are immaterial. Keep the larger parity class and left multiply by a fixed permutation to put it in the alternating group. Call the resulting set $A$. It has size at least $`s/2`$. Apply the product theorem to the simple group of even permutations. With

```math
 j=O(kL/\log_2 s)
```

prescribed conjugates the product covers the entire alternating group. Each conjugation and the parity normalization use fixed relabellings allowed above. Every factor may be chosen independently from its set. A final optional fixed transposition gives all permutations. This costs a factor of at most two in the number of directions, giving $`2D^j`$.

If $`jd\gt\eta k`$ for $`\eta=2^{-1028}`$ then $`\log_2 s=O(dL)`$ already. Otherwise use the proof of [the large-piece bound](balanced.md#a-large-piece-is-rare) at fraction one with the $`2D^j`$ directions and $`jt`$ blocks. For precision, that proof after the coset step uses only the two linear properties stated here. The small-width argument uses $`S_g`$ and $`X_g`$ to bound the number of moved positions for two permutations with a common direction. The larger-width argument uses the same properties to get rank error at most $`2jd`$ per transfer. Neither step needs even $k$ or the original balanced pairs. Thus

```math
 1+j\log_2 D+jtq\log_2(q+1)=\Omega(k\sqrt L).
```

For large $k$ the additive one can be absorbed. Substituting the upper bound for $j$ proves (2).

There is no assumption that a given product representation is efficient to find. This comparison controls simultaneous realizability only. The term $`dL`$ is needed in general. The identity graph meets the two linear conditions for all permutations supported on any fixed $d$ positions by taking inputs zero on those positions, with zero ambiguity. For $`d\ge\sqrt k`$ these $`d!`$ possibilities alone have logarithmic count of order $`dL`$.
