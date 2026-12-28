# How often must a positive transcript meet deep tests?

Keep the [model and three premises](proof.md#finding). The argument extends to arbitrary intervening producers. The shallow positions may even depend on the transcript. This costs more than the prefix estimate, and gives a necessary condition on a proposed routine that saves NOTs.

## A bound with exceptions

Mark some internal nodes of the binary tree of actual NOT-input words, before choosing a restriction. At a marked prefix the next bit has an unbounded fan-in depth $h$ description of polynomial total size across all marks. It suffices to have agreement on **positive words reaching that node**. Signed input literals are allowed here, since switching works for either sign and the final certificates may be signed. This allowance concerns the auxiliary descriptions only. The physical separator is charged for every gate as before. At every other node the producer is arbitrary.

Fix $`0\le j\le k`$. Call a complete actual transcript exceptional if it has fewer than $j$ marked positions. Let $E$ be the number of distinct exceptional words of length $k$ reached on the full positive side. Then for a constant $c\gt0$ and $`w=O(\log P)`$,

```math
E+(1+jw)2^{k-j} \ \ge\ M+1,\qquad
 M\ \ge\ \frac{cP}{(\log P)^{h-1}(\log\log P)^6}
 \quad(h\ge2).
\qquad (11)
```

For $h=1$ take $w=1$ and $`M\ge cP/\log P`$. The exception count can even be taken just on one projected product of positive sets chosen by the proof. In the fixed-position case, if every nonexceptional word is marked at common positions $`1\le i_1\lt\cdots\lt i_j\le k`$, replace $`jw2^{k-j}`$ by

```math
w\sum_{l=1}^j 2^{i_l-l}. \qquad (12)
```

Thus a prefix has just the additive cost $jw$. The [sharper direct two-level case](proof.md#direct-argument-at-depths-one-and-two) uses the special order of that prefix.

## Proof

For $`h\ge2`$ use (4)–(10) of [the proof](proof.md) with $`H=h-1`$, right up to the last certificate step. These calculations also apply at $H=1$ with no later switching stages. Include all marked descriptions in the union bound. Let $M$ count intact blocks after dropping the damaged ones. For $h=1$ use the direct packed product. Every mark now has a one-sided certificate of width at most $w$ whenever the certifying polarity occurs. Across all remaining positive products, this is an implication about **that prefix**. The descriptions need never predict a value for an input whose earlier answers were different.

Consider just the trie of initially realized nonexceptional positive transcripts on this product. Retain only the first $j$ marks on each path. In (12) use just the specified marks on those paths. Process nodes in increasing depth. All branches share a **single** set of permanent block fixings. At each retained mark with any surviving normal witness, consider the current product positives that reach this prefix and have nonexceptional transcript. If the next bit is constant on them, keep that answer. Otherwise take a certificate at such a witness, fixing at most $w$ additional blocks to their values there. This forces its answer whenever the prefix is still reached by a normal witness. Either way at most one child can have such witnesses in the future. No other prefix needs to be forced and no witness can reappear, since subsequent products are subsets. Skipping an empty node is safe. This reasoning uses actual deterministic transcripts, even when restrictions change the set of reachable nodes.

The surviving normal leaves number at most $`2^{k-j}`$. Delete the marked answers in their paths. At a first divergence the node cannot have been marked, so their remaining strings are distinct. For each $l$ the **visited** $l$-th marks cost at most $`w2^{k-j}`$, including marks that later lose their whole branch. Indeed the unmarked strings preceding these visits form a prefix-free set. Two different such nodes cannot be ancestors of each other. At their divergence both children must have been available after processing their common ancestors, so this divergence was unmarked. Every string has length at most $`k-j`$ since the node once had a normal completion. Pad to that length to count. For prescribed positions its length is $`i_l-l`$ instead. This proves both cost estimates.

On the final product the positives have at most $`E+2^{k-j}`$ distinct words. The strict descent argument of (3) needs one more positive word than the remaining number of blocks, even without any common prefix. At most $`jw2^{k-j}`$ blocks were lost. This proves (11) and the refinement (12).

## A test for attempted savings

For $`h\ge2`$, $`k\le\lceil\log P\rceil`$ and any fixed $`\delta\gt0`$, set $`j=\lceil(h+\delta)\log\log P\rceil`$. The unrestricted bound gives $`j\le k`$ eventually for separators in the cap. Then $`(1+jw)2^{k-j}=o(M)`$. Thus $`E\ge M/2`$ for all large orders. With all paths of interest marked at least $j$ times, (11) would instead require

```math
k\ge j+\log P-h\log\log P-7\log\log\log P-O(1)
\quad\text{for }j=O_h(\log\log P),\quad h\ge2.
```

In particular, fix any depth $`h\ge2`$ and any polynomial description cap $`P^D`$ per prefix. Mark **every** node with such an exact description on its positive prefix domain. There are at most $`2^k\le2P`$ nodes to consider, so the total cost hypothesis holds. A separator at or below the displayed NOT budget needs at least $`M/2`$ distinct positive transcripts with more than $`k-j`$ positions lacking even this local description. Different depths or polynomial caps can give different exceptional sets. This supplies a quantitative obstruction to inserting a few deep tests to bypass the prefix bound. It does not show that physical circuits with such deep producers are impossible.
