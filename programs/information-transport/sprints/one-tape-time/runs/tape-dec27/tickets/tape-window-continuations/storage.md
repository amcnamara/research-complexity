# Checking a stored catalogue in time linear in its size

For every $A$ as in [the lower bound](lower.md), one fixed deterministic table can accept **exactly**

```math
\{xP_m(x):x\in A\}
```

with $`O(mM)`$ initial bits and $`O(mM)`$ total steps on all inputs of length $`2m`$. It rejects incorrect pairs even outside the promise. In fact the construction handles any $M$ distinct binary rows of this length. The preparation is arbitrary as allowed in the question. Its offline author knows the rows. The machine has no row pointer, external table access or uncharged initial movement.

## Why row access costs only the stated time

Store the binary prefix tree of all rows, with one common root, one child per possible next digit and no edges after the end of a row. At each fork choose the child with fewer leaves as light, breaking ties toward zero. The other child is heavy. The **rank** of a node here is just the number of light edges from the root. In a subtree reached at rank $r$ there are at most $`M/2^r`$ leaves. This uses the halving argument of [Sleator and Tarjan, §3, Lemma 1](https://www.cs.cmu.edu/~sleator/papers/dynamic-trees.pdf#page=9), with the size taken to be the number of leaves.

Use twelve tokens, each encoded by four consecutive binary cells. Start with the binary digits of $m$ and a start delimiter. Encode the tree in the following order.

* A leaf gets `LEAF`. At a node with one child put `FORCED0` or `FORCED1` followed by the child.
* At a fork of rank $r$ put `LIGHT0` or `LIGHT1` to indicate the light edge, then $`r+1`$ tally tokens and `BEGIN`.
* Follow this by the entire light subtree, then `SEP`, then $`r+1`$ tallies and `END`. Put the heavy subtree last.

The remaining work cells are blank. There are at most $`2mM`$ nonleaf nodes by summing root-to-leaf lengths, exactly $`M-1`$ forks and $M$ leaves. The extra cost of all the delimiters and rank strings is $`O(M(1+\log M))=O(mM)`$ bits, with the header also fitting the bound.

Start at zero. Read through the start delimiter. A forced edge requires the corresponding current input digit. Consume it and go to the next token. A fork consumes a bit too. On the light choice pass over the tally to `BEGIN` and enter the next token. On the heavy choice skip to the heavy child as described below. Reject a missing or wrong digit. Accept at a leaf precisely on the persistent marker. One can drain on mismatch before the single final rejection. The successful route through this tree has length $`2m`$ in real input advances. In particular the first half has already selected a unique row before any continuation test.

## A skip without a free counter

Use two marks on a spare component of the fixed work alphabet. On the heavy choice, place the near mark on the branch token. Walk across its tally, and on reaching `BEGIN` extend one token beyond and place the far mark there. Return to the near mark, erase it, then place it one token to the right. At this first probe the far mark is exactly $`r+2`$ tokens ahead of the near mark.

At every probe remember whether the near token is `SEP` and walk to the far mark. If it was `SEP` and the far token is `END`, erase the far mark, rewind to that separator, erase the near mark and follow its tally through `END`. The next token begins the heavy child. Otherwise move the far mark one token ahead, walk back and advance the near mark one token. Continue with the same separation. This procedure uses only tests of the current symbol, the marks and finite control.

Every intervening separator belongs to a fork in the light subtree, hence has rank at least $`r+1`$. A probe from it reaches a tally token. At the wanted separator the probe reaches `END`. Thus the skip stops at the first separator of the correct rank, even along a long chain of heavy choices at the same rank. There is no stack to restore. Each token passed by the near mark costs $`O(1+r)`$ visits, including the return. Setup and cleanup cost $`O(1+r)`$ more per skip.

The input stays put while moving through the representation except for the designated real advances. To implement the tokens, read the four bits with a finite buffer, rewind, update the two mark flags on the first bit and make a fixed four-step move to the next token, previous token or same token. Input advance can occur on the last physical step. In [the explicit table](trie.py) an ordinary token instruction takes eleven unit steps and the last verdict takes seven. Both heads start at zero. The transition table sees no position or time index.

## Sum over the actual single path

At rank $r$, all skips are made along one heavy chain from a subtree of at most $`M/2^r`$ leaves. Its skipped light subtrees are disjoint. For each skipped subtree with $l$ leaves, the size including ranks is $`O(ml)`$ since each leaf contributes at most $`2m`$ edges and each fork adds $`O(1+\log M)`$ tokens. The skips at this rank also have at most $`M/2^r`$ opening and closing headers to cross, each of length $`O(1+r)=O(m)`$. Altogether the cost of the skips is at most a constant times

```math
mM\sum_{r\ge0}\frac{1+r}{2^r}=4mM.
```

Outside skips the parser passes through at most the representation length, and an optional drain costs at most the input length. This completes the time bound, with no dependence on balance or on a distribution of queries. For $`M=\lfloor m^{1/3}\rfloor`$ the bound is $`O(m^{4/3})`$. It matches the lower order for worst-case time even if a longer preparation were permitted.

**Scope of rejection.** If one additionally requires *acceptance* of every correct pair outside $A$ as well as global rejection of incorrect pairs, a fixed preparation must recognize the entire permutation graph. Then [the fixed-tape bound](lower.md) forces quadratic movement on all but an exponentially small fraction of uniform prefixes. The [order ticket's rotations](../tape-reuse-order/order.md#matching-algorithms-and-the-cut-comparison) at `7537ff71260e96a50c3e106df94b4b73373e31ee` take $`O(m^2)`$ steps for the two halves. Simply store both halves on parallel tracks, omit the third comparison and rotate the four port tracks as there, using $m$ to mark lengths. Arbitrary initial data on another track can be ignored.
