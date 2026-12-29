# Information in the sensitive part of an address

GEOMETRY · 29 December 2026 UTC · [Fixed-wiring lemma](paths.md) · [Address decision](address.md)

A small number of globally computed check bits cannot by themselves repair the projection problem. Here is a consequence that applies even if **every** bit can depend on **every** name.

Use the [four-edge clock](paths.md#an-actual-endpoint-with-many-independent-low-digits), with $`p=\Theta(m)`$ rows, $`k=\log p`$ low digits per row and $`n=pk`$. Fix a labeller with exact projection and any deterministic choice of one successful face for every $`(\pi,z)`$. Include any auxiliary proof fields consumed by its verifier. Suppose there are at most $`Kn`$ such address and proof bits for fixed $K$, and the verifier including projection, range tests and equality with a supplied endpoint has fixed depth $d$ and $`p\log^{O(1)}p`$ ports. Use the acceptance convention of [the path lemma](paths.md#a-bound-for-fixed-wiring).

Set aside the projected bits themselves and any fixed number of literal copies of the endpoint. More generally one can set aside fields with at most $`\log p`$ sensitivity per bit and $`O(n)`$ total changes at every word, with uniform constants. These sites are kept in the graph and charged directly. This exclusion matters because the endpoint itself already contains an entire permuted parity vector. For fixed $`\pi`$, call the **remaining** selected bit functions $`f_j(z)`$. Their sensitivities are

```math
s_j=\max_z\left|\{v:f_j(z)\ne f_j(z^{(v)})\}\right|
```

where $v$ ranges over the $n$ independent digit slots and the superscript flips one slot. The maximum counts the number of changes **at one input**. It places no restriction on the union of all relevant digits. For $`B=6(d+3)`$, some fixed $`\epsilon,\eta\gt0`$ and all but a $`2^{-\Omega(p\log p)}`$ fraction of permutations, the set

```math
J_\pi=\left\{j:s_j\gt \epsilon\frac{\log p}{\log\log p}\right\}
```

satisfies the following bound for uniform $z$ at that fixed permutation.

```math
H_z\big((f_j(z))_{j\in J_\pi}\big)
\ \ge\ \eta n/\log^B p. \qquad (3)
```

In particular there are at least this many bits in the set. Repeating a few sensitive checks many times does not increase their joint entropy. The set can vary with the permutation and the choice of faces. The exceptional permutations can be fixed using the physical circuit alone and the stated resource bounds.

## Proof

First change two steps of the path lemma.

1. At a fixed permutation and selector, a Boolean site of sensitivity at most $`\log p`$ has a DNF for each polarity of log size $`O(\log^6 p)`$. Indeed [Huang, v2, Theorem 1.4, p. 3](https://arxiv.org/pdf/1907.00847v2#page=3) bounds exact multilinear degree by squared sensitivity, and [Midrijanis, v2, Theorem 4, pp. 3–4](https://arxiv.org/pdf/quant-ph/0403168v2#page=3) bounds deterministic decision-tree depth by twice the cube of that degree. Expand root-to-leaf paths for each polarity. Constants are immediate. These external results concern total Boolean functions, which the selected bits are since the clock family covers the whole cube. No such trees are needed in the physical layout. The row parity reports and all other supplied endpoint bits have support at most $k$. The marked-record predicates thus admit the same restriction estimate with $`a=6`$.
2. To lift paths for one word, each site needs at most as many copies as there are directions changing it **at that word**. Thus $`\lceil\log p\rceil`$ copies suffice for the internal Boolean sites of small sensitivity, and sites that are constant after selection need no paths. The graph and its counting estimate are independent of which functions were chosen. No fixed support list is used in the hybrid.

Now fix any permutation outside the graph exception. Give the selector the tuple of values on $`J_\pi`$. Prescribe those bits as constants when the selector is frozen. Keep each other bit, including every set-aside bit, equal to its original function on the entire cube, independent of the selector. The prescribed functions still give the selected valid assignment at every actual choice. If (3) fails, the entropy calculation **at this permutation** gives at most $`n/16`$ bad directions in expectation, with a sufficiently small $`\eta`$. This uses the conditional calculation before averaging over permutations, with a common restriction probability and the same fan-in cutoff. Hence some word has at least half the rows good in at least half the columns.

By the graph count, on that word at least $`c n\log p/\log\log p`$ site changes are necessary for a constant $`c\gt0`$. This $c$ can be chosen first using the upper cap $`\log p`$, independently of $`\epsilon\le1`$. Yet the frozen tuple never changes. All remaining address and proof bits together contribute at most $`Kn\epsilon\log p/\log\log p`$. The public digits and the separately supplied true endpoint contribute only $`3n`$ changes. The set-aside fields add $`O(n)`$ more. Taking $`\epsilon\lt c/(2(K+1))`$ gives a contradiction for large $p$.

## Controls and limitation

An adaptive addressed-bit function with $h$ selector digits and $`2^h`$ data bits uses all $`h+2^h`$ inputs across its domain, but at one word only the $h$ selectors and the selected datum can matter. The maximum $`h+1`$ is attained by setting the data selected by each one-bit neighbour opposite to the selected datum. This explains why (3) covers some placements with large supports that the direct support estimate would miss.

Conversely, on these very clocks an address could contain auxiliary checks encoding combinations of the row parities. For example, include all adjacent pairwise XORs of the $p$ row parities along a line, repeated $k$ times. Each check has sensitivity $`2k`$, and their joint entropy is $`p-1`$ since the first parity and these differences determine the entire vector. The checks alone take $`O(n)`$ bits and satisfy (3) for large $p$ without certifying a correct address. The information bound itself is compatible with $`O(n)`$ bits. It constrains which fields could certify a proposed projection. It does not rule out that length or apply to a bare threshold. In particular the clock has constant colour throughout.
