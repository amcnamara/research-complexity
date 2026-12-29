# Two weights already test a correlated projection

**PRIOR · compare · candidate.** In the [fixed experiment](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/regions.md#fixed-installation) take [the short-path supplier](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#a-supplier-on-the-fixed-host). On a fixed interior band of at least two weights, no polynomial-size monotone test can rely just on presentation-independent summaries of one full projected relation followed by arbitrary monotone processing with the other side. This includes summaries of the entire joint relation on the controls, with no restriction on the treewidth, number of solutions, local uncertainty, or computational complexity of a summary. The obstruction concerns a specified interface. The unrestricted decision remains open.

Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Keep the graph, labels, matching, split trees, request order and singleton charge at the first core vertex fixed. Count each binary AND and OR and unary NOT once, including shared producers and input complements. Constants, raw ports, wires, fan-out and depth are free. The supplier is monotone on raw inputs, with zero error on the indicated cases and both full physical closures retained in the return. Use the same three lower premises for the comparison. The proof below only needs the geometry for the upper placement.

## First challenge

Let $`E=\mathbb F_2^n`$. The shared controls are two words $u,v$ in $E$. Write $`C(S)=\{(u,v):u+v\in S\}`$ for every nonempty affine subspace $S$ of $E$. Each side can impose such a condition. Each projects **onto both individual words**. A common lift exists exactly when the two spaces meet. For example imposing zero and one respectively on the same single parity of $u+v$ gives no common solution. With $n$ growing the relevant parity can be arbitrary.

Use $`n=\lfloor c\sqrt P/\ell\rfloor`$ for sufficiently small fixed $`c\gt0`$. One layout presents the left relation as

```math
 u+v=z+B y .
```

The vector $z$ is pinned arbitrarily. A fixed grid of $`n^2`$ two-port relations implements the binary matrix $B$. At cell $i,j$ the outgoing value is either a copy of $`y_j`$ or zero, with both incoming values allowed. Choose the relation by enabling exactly its two tuples. Sum each row by a parity tree. Each $`y_j`$ is either pinned zero or free, differing by just **one** permission. Use a second such system with independent private variables on the right. Thus every affine space occurs, and a one-dimensional extension of a space can be made by freeing a single further basis coefficient in a suitable presentation. In particular no data-dependent AND of coefficients is required in the physical substitution.

Split occurrences by equality trees. Route these $`O(n^2)`$ sites and wires in the original all-owner direct cube $Q$ by [the elementary signed subdivision](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#encoding-the-left-side-of-1). Put a wire of more than $`H\ell`$ internal sites at every pinned offset bit, where a regional test observes at most $`H\ell`$ physical ports. This adds $`O(n\ell)`$ sites before routing. The same size condition holds. The used sockets number $`O((n^2+n\ell)\ell)=o(P)`$. The only ternary nodes needed are parity and equality. Their fixed signs exclude $111$. Sign each connecting path to interrupt every run at its ends with at most one internal repetition. Unused incidences are zero. Every successful join thus has a coherent row whose one-edges form vertex-disjoint paths of length at most two. An odd selection in the direct test yields an actual binary solution on every used socket since each allowed relation is affine. Failure therefore gives an actual physical negative.

Allow arbitrary additional permissions off the layout while retaining the zero tuples there. For each regional test, send the actual pinned bit along each long offset wire as far as a site missed by that test, then transmit zero on the remaining portion. The system on the other side admits the zero solution. Adding the missing tuples at unseen sites produces a successful word agreeing on the observed ports. Thus the free-boundary output passes. The response output is zero throughout $Q$ by the anchor argument. Every such image is in the required residual $Z$.

With $D$ fixed ones, $N$ sockets and $M$ permissions, minimum weight for each presentation before extra padding is $`D+N+o(P)`$ and maximum is $`D+M-o(P)`$. For a fixed interior band beginning at $a$, pad to weight $a$ and, when freeing one coefficient, keep the same padding for weight $a+1$. The fixed linear margins suffice. These substitutions only restrict the duty of the circuit. No condition on other additions is removed from the actual supplier problem.

## A necessary interface cost

Suppose first the left side exports $s$ monotone raw signals. For a fixed right input each signal on the test depends on the left presentation and padding only via $C(S)$. Its function of $S$ may be selected using the right input from a menu of at most $`M_i`$ possibilities for signal $i$. On the test the decision is monotone in these signals at fixed right input. It may read all right information. Any additional information about the left used after the interface must also be counted or be constant in this comparison. No decomposition into separate gate costs is required.

For fixed right settings, each induced bit is increasing on nonempty affine spaces ordered by inclusion. Indeed use the two comparable physical words for each one-dimensional extension with that same right setting. A chain gives every inclusion. Each step may reset the presentation and padding. This uses presentation independence and **two weights**, even if the abstract bit was never assumed monotone. Take a fixed presentation of each right singleton and vary the padding on the left. The menu bounds refer to the resulting functions on all left spaces.

Take a uniform $z$ in $E$ and an independent uniform nonzero linear functional $f$. Compare left spaces $`\{z\}`$ and $`H=\{x:f(x)\ne f(z)\}`$ against the same right singleton $`\{z\}`$. Both can be tested at weight $a$. The first answer is one and the second zero. Some left signal must drop. For one fixed candidate bit let $A$ be its set of accepted singletons, identifying each with its point. A drop requires $`z\in A`$ and $`A\cap H=\varnothing`$ by monotonicity. Thus $f$ must be constant on $A$. If $A$ is nonempty with affine dimension $b$, it has at most $2^b$ points and at most $`2^{n-b}-1`$ nonzero functionals are constant there. The probability of a drop is at most

```math
 \frac{2^b(2^{n-b}-1)}{2^n(2^n-1)}\le 2^{-n}.
```

An empty $A$ is useless. Union over all possible functions gives

```math
 \sum_{i=1}^s M_i\ge 2^n .\qquad (1)
```

At most $P+2$ raw or constant producers and one output per physical gate are available. Count a shared signal once. Even if each bit can separately depend on $d$ bits of right context, $`s2^d\ge2^n`$. At any fixed polynomial degree including eight, some signal must have at least $`n-O(\ell)`$ bits of context, or the architecture fails. With no context this is exponential physical size. All unary simultaneous tests for the earlier independent control examples are available in this model, since in those cases every nonempty control choice extends and nonemptiness is itself an increasing property of the projected relation.

## Stakes

This obstruction holds at every sufficiently large order for every width $w\ge2$ in the interior, hence at every diverging width and on subsequences as well. The unrestricted monotone supplier of size $`O(P^{8-\epsilon})`$ for fixed $`\epsilon\gt0`$ would still give the [one-copy decision](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#one-price-for-the-pair-and-both-closures) on both full closures at receiving order $`p=\Theta(P/\ell^2)`$ for a small fixed multiplier. With the pair it costs the supplier plus $`O(p^{7/2})`$ physical gates. Widths $`\Theta(\sqrt\ell)`$ and $`\Theta(\ell)`$ respectively give $`\ell_p-L_p/2+O(1)`$ and $`\ell_p-L_p+O(1)`$ NOTs for $`\ell_p=\log_2 p`$, $`L_p=\log_2\ell_p`$. One fixed exponent below eight leaves the needed slack. No general NOT lower bound or frequency assumption enters (1). A signal can depend on how the constraints are presented or use unrestricted joint information. These are the first unproved restrictions for an arbitrary circuit.
