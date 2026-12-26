# The challenge size required by the Boolean test

There is a sharp order for how far to go beyond $g$ in [the fractional certificate test (41)](cover.md#test) if the goal is a partition with no bad erasure. Use $`m=g+s`$ for integer $`s\ge0`$. Allow $`W\ge1`$ varying with the order, $`\log_2 W=O(g)`$. Recall $`g=\lceil\sqrt{\log_2 N}\rceil=\Theta(\sqrt{\log r})`$. The required order of $`s+1`$ is

```math
 1+\log_2 W .
```

In particular **no extra challenge labels** are needed for constant fractional cost. This concerns the fixed entry, menu and criterion. It imposes no necessity on circuit redesign.

## Upper bound with one polynomial degree

If $`\log_2 W=O(s+1)`$, use

```math
 B=\left\lceil gW(2eW)^{g/(s+1)}\right\rceil .
 \qquad (51)
```

This satisfies (14). Keep $`Q=(B+1)^g`$ as the price bound in (43). For the probability estimate instead count **sets** of at most $g$ blocks. Their number is at most $`(eB/g)^g`$, since multiplying that count by $`(g/B)^g`$ gives at most $`(1+g/B)^B\le e^g`$. Apply the same path estimate as in (42), now at depth $`g+s+1`$. The probability that a random partition has any bad erasure for one eligible word is at most

```math
 (eB/g)^g(gW/B)^{g+s+1}
 =(eW)^g(gW/B)^{s+1}\le 2^{-g}.
 \qquad (52)
```

Thus the conclusion of (43) holds with these parameters. If $m$ exceeds the number of labels the conclusion is immediate. The only uniformity needed for the stated polynomial price is a fixed bound on $`\log_2 W/g`$, $`\log_2 W/(s+1)`$ and the other degrees of that test. A constant multiplicative increase in $W$ for the proof version (45) is harmless.

## Lower bound even on the fixed physical layout

Suppose $`W\to\infty`$ and $`s+1=o(\log_2 W)`$. In particular $`s=o(g)`$. I construct one polynomial signed entry with a fixed single guess and $`\delta=1`$ satisfying (41) through $`g+s`$ on **every** word of [the anchor law](pairs.md#test-and-adverse-law). For each such word every partition with $`\log B=O(g)`$ has an erasure of at most $g$ blocks of probability zero in (40). More generally an unbounded ratio $`\log_2 W/(s+1)`$ permits this obstruction along a subsequence.

Put

```math
 n=g-1,\qquad b_1=\lfloor W/16\rfloor,\qquad t=s+2,\qquad
 l_1=\left\lfloor\min(2^{g^{3/2}},b_1^{n/(4t)})\right\rfloor .
 \qquad (53)
```

Use one disjoint array of $`n b_1`$ labels in $n$ rows of size $`b_1`$ and a second set of $`l_1`$ labels. Their combined size is $`2^{o(g^2)}=v^{o(1)}`$. Yet $`\log_2 l_1/g\to\infty`$, since $`\log_2 b_1/t\to\infty`$.

For every $t$-subset $T$ of the second set take a different $n$-set $`S_T`$ with one label per row and with

```math
 |S_T\cup S_{T'}|\ge 3n/2 \quad(T\ne T').
 \qquad (54)
```

Indeed, greedily selecting a word and excluding words within Hamming distance $`\lfloor n/2\rfloor`$ excludes at most $`2^n b_1^{n/2}`$ words per selection. This leaves room for at least $`b_1^{n/2}/2^n\ge b_1^{n/4}\ge\binom{l_1}t`$ selections for large orders. The strict distance gives (54). This is the [standard greedy packing estimate](https://www.cs.cmu.edu/~venkatg/teaching/codingtheory/notes/notes2.pdf#page=1).

Call the sets $`S_T\cup T`$ forbidden. Every one has size $`m+1`$. Each label denotes one distinct choice pair of the anchor law and on any old word is identified with the **low** link of that pair. This is an injection into old coordinates for that word. Use the same true positive control and the absence tests of [the threshold example (49)](cover.md#boolean-survival-with-expensive-proofs). For each forbidden set require the OR of the corresponding pair absence tests, and AND all these requirements into the positive decision. As there, take $`J=\varnothing`$ and one untouched high group. This is upper sound and costs at most

```math
 O\left(rD^2+r^2+(m+1)\binom{l_1}t\right)
```

extra gates even with separate ORs. It is polynomial since $`\binom{l_1}t\le b_1^{n/4}=2^{O(g^2)}`$. Acceptance in (40) is one exactly when no forbidden set of low links is contained in $E$. Otherwise it is zero.

### All short challenges pass

Fix any $`|I|\le m`$. Give each fresh array label weight $`8/n`$. At most one $`S_T`$ can have fewer than $`n/8`$ fresh labels. Otherwise the union of two of them has size less than $`|I|+n/4\le3n/2`$ eventually, contrary to (54). Give an extra unit to a fresh element of the exceptional forbidden set if it exists. Such an element exists since the forbidden set is larger than $I$. The cost is at most $`8b_1+1\le W`$ and every bad extension receives at least one. This proves (41).

### Every permitted partition fails

For every permitted $B$ eventually $`l_1\gt (t-1)B`$. Some $t$ labels of the second set are in the same block. For this $T$ the forbidden set $`S_T\cup T`$ lies in at most $`n+1=g`$ blocks. Erasing those blocks kills the full Boolean output. The argument applies separately to every partition and every word, even if the partition were chosen after seeing that word.

[Slack.lean](Slack.lean) checks the separation and colour counts. [Finite checks](slack.py) cover the probability estimate with $6$ in place of $`2e`$, short challenges and the obstruction, including assignments with more than $g$ colours.

If $`W\ge g^{1+\epsilon}`$ for fixed $`\epsilon\gt0`$, the same order of obstruction holds even for **integral** covers and the bounded proof cost of (33). Use $`b_1=\lfloor(W-1)/n\rfloor`$ in (53), so $`\log b_1=\Omega_\epsilon(\log W)`$. Give every fresh array label weight one, and add at most one extra unit as before. For each OR choose an absence using a label in this cover. This is a single proof per challenge using at most $W$ normalized units, entirely off the challenge, with high survival one on every lift.

## Relation to strong colouring

On the hypergraph of bad sets, an erasure-free partition is exactly a $`(g+1)`$-strong colouring, since (41) excludes small bad sets and badness is increasing. By (41) any sunflower with kernel of size at most $m$ in this hypergraph has at most $W$ petals. Apply the weights at the kernel and sum over the disjoint remainders.

[Hendrey, Illingworth, Kamčev and Tan, Theorem 1.3 and Corollary 4.3](https://arxiv.org/pdf/2406.13402#page=3) already give bounded strong chromatic number for fixed colour requirement with sufficiently large sunflowers of small kernel excluded. Their construction after Theorem 1.3 uses a common set joined to edges of a graph of large chromatic number. Here we need a quantitative price as the colour requirement grows, including a probability bound to cover many words by one list. The stronger fractional hypothesis gives (51)–(52). The separated sets in (54) distribute the common part over many possibilities to keep fractional cost small even after a challenge. This is a comparison of guarantees. Priority remains open.
