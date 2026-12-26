# How wide must the additional data tests be?

On [the parity source](parity.md) there is a sharp order of growth for the missing information. Keep the same $k$, sets $U,V$ and weighted rule (1). A cell includes both its data ports. On either side of any state allow an arbitrary conjunction of

* the original single-tap tests from both cofactors and the entire guard, and
* arbitrary predicates of at most $w$ data cells **per predicate**, wherever located.

There is no limit on the number of conjuncts. The new tests describe domains only. No output of an arbitrary predicate comes for free in the positive circuit. Allow $`1\le w\le k`$. For the upper bound the only terminal wires needed are original taps. A stronger terminal convention for the lower bound is specified below.

**Claim.** With $`r=\lceil k/w\rceil`$ the number $S$ of distinct states satisfies

```math
\frac{1}{10k}\exp\!\left(\frac{\lfloor k/(8192w)\rfloor}{64}\right)
\ \le\ S,\qquad
S_{\rm achievable}=O(k^2+kr2^r). \qquad (19)
```

The upper bound also pays for all binary gates. Thus polynomial proofs exist exactly for schedules with $`k/w=O(\log k)`$. This is an asymptotic statement along the indicated powers of two. If the ratio to $`\log k`$ is unbounded the failure of any fixed polynomial can occur on a subsequence. There is always a linear-size unrestricted positive circuit.

## Upper bound on unrestricted words

Use the recomputed row separator from [the positive construction](parity.md#a-positive-computation-in-two-orders). Every left row admits an even choice. Every right word has some row with no even choice, since otherwise there would be a complete even orientation. Partition each row into $r$ blocks of at most $w$ cells. Each block has two positive flags for admitting each possible parity by (13). On a right word a failing row has one of these forms.

1. Some block admits neither parity.
2. Each block admits exactly one parity and the string of these parities has odd sum.

Indeed if no block is empty and one offers both parities, either total can be achieved. For case 1 use a state per block with left side $U$ and right side restricted to that block offering nothing. Return the OR of the two flags. For case 2 use a state per row and odd string with left side $U$ and right side restricted to **that singleton choice in every block**. Return the OR over blocks of the flag for the opposite choice. In both cases the right restrictions are conjunctions of allowed predicates. Every left word passes every OR, and every right word fails at least one of them. Thus one AND merge at the root works.

For an OR state, each flag can take its full one and zero sets on $U,V$ as duties. These children span the right side and cover the left. Every intermediate gate for a block flag has the same type of description since its entire support fits within $w$ cells. The binary gate itself certifies its merge. The flags cost $`O(k^2)`$ once for the whole DAG. All row cases and their final AND use $`O(kr2^r)`$ gates and references. No truth table is an input to the resulting circuit.

## Two restrictions for the lower bound

On the one-choice slice of [the preceding proof](parity.md#a-row-and-column-slice), every added predicate is a Boolean function of at most $w$ ordinary bits. Its conjunction with any number of the other added predicates is a CNF of width at most $w$, by forbidding the unacceptable patterns separately. This statement concerns only the added predicates. A single original tap can see a whole line.

The following larger terminal library is harmless. Each terminal may compute any positive function of all original **non-data** taps and the raw data ports of a fixed set $T$ of cells with at most $`k/2`$ in each row and column. We impose no complexity bound on those functions. Include $`T=\varnothing`$ as an additional set below. On the slice, each non-data tap is ordered from left to right for **every** pair of words, by the mask and mate settings. Thus agreement on $T$ suffices to preclude separation.

Put $`p=1/(64w)`$ and $`h=\lfloor pk/128\rfloor`$. Suppose $`S\lt e^{h/64}/(10k)`$, which for $`S\ge1`$ implies $`h\ge1`$.

**Whole lines.** Use the initial common fixing in [the small-state argument](parity.md#eliminating-states-that-inspect-many-lines), now selecting rows and columns independently with probability $`1/16`$, keeping at least $`3k/4`$ of each live. These size bounds occur with probability at least half. If the original tap tests of a label touch at least $h$ lines on one side, designate one such nonconstant original test on each touched line of that side. Survival together with the size bounds has probability at most $`(1-1/64)^h`$ by the same uniform marginals and the $`3/4`$ bound there. Extra conditions can only shrink the event. A union bound over states gives a fixing under which every state with both sides nonempty touches fewer than $h$ original lines on either side. These are rows on the left and columns on the right.

**Individual cells.** In the remaining submatrix independently leave each entry free with probability $p$, otherwise fix it to a common fair bit. This step is initially unconditioned on parities. Write $E$ for the graph of free entries. With positive probability both of the following hold.

* For every terminal set $T$ including the extra empty set, every live vertex has degree at least $`pk/8`$ in $`E\setminus T`$. Before the step it had at least $`k/4`$ available neighbors outside $T$. A binomial lower-tail bound followed by a union bound gives failure probability at most $`2k(S+1)e^{-pk/32}`$.
* The added CNF on each side of every state has a decision tree querying fewer than $h$ free entries. Failure probability is at most $`2S\,2^{-h}`$ by the switching estimate below.

The sum is less than one by the assumed bound on $S$ and $`pk\ge128h`$. Fix this outcome. The positive degrees allow the prescribed parities to be met on each side separately. The live left row constraints and right column constraints now prescribe residual parities only on $E$. All fixed cells agree. Every relevant degree above is at least $`16h`$.

### Switching estimate used here

This is the standard encoding proof of [Håstad's switching lemma, as in Rossman's lectures 5–6](https://www.math.utoronto.ca/rossman/2429-L6.pdf#page=2). We give the constants to make the restriction independent of formula length. Complement the CNF to a DNF of width $w$. Remove contradictory terms and repeated literals. In a fixed order take the first term not yet falsified, query all its unset variables in order as a group and recurse. Stop if the formula is decided. A path of length at least $h$ gives a prefix of complete groups of total length $`h\le l\lt h+w`$. Use a deterministic choice of such a path.

Replace the $l$ stars of these groups by the bits satisfying their respective terms. Record for each query its position in its term, an end-of-group marker and the actual path bit. This gives at most $`(4w)^l`$ strings for fixed $l$. To decode, the first chosen term is now the first satisfied term. Earlier terms were falsified by fixed bits and all its stars were in the first group. Recover the variables in this group and write in their path bits. Repeat the same reasoning at the next group, since all earlier falsifications there used fixed or already answered bits. Finally restore all recovered variables to stars. The encoding is injective. The ratio of the original restriction probability to the encoded one is $`(2p/(1-p))^l`$. Summing over codes and $`l\ge h`$ costs at most $`\sum_{l\ge h}(8wp/(1-p))^l\le2^{-h}`$.

## Coupling adaptive transcripts

Decide each surviving left label by reading its fewer than $h$ original live rows, then running its decision tree for the additional conditions, reading the entire row on each new cell query. Read no row twice. Use the corresponding column procedure on the right. A transcript includes the whole answers. Each reads fewer than $`2h`$ lines. The choices of later lines may depend on all earlier answers.

A state is viable if it has **accepting transcripts** on both sides satisfying their line parities and agreeing on every common entry. Equivalently we can pin their full lines in common. Either side extends separately, since every unpinned line still has free entries. The root is viable by using empty labels.

Fix witnessing transcripts at a viable state. Pin their lines on both sides, taking these choices in addition to the initial two restrictions. Under $`\mu`$ sample the remaining rows independently uniformly with their residual parities. Under $`\nu`$ do so for columns. Both laws obey the parent labels. No terminal can work. Indeed outside its $T$ every still live line has a free entry even after pinning. The restriction to the free part of $T$ under either law is uniform on all its bits, since each parity has a spare position. Couple to agree there. This orders all available arguments of the terminal.

At a merge, (1) gives a child with $`\mu(X_i)+\nu(Y_i)\gt 1`$. It has both sides nonempty, so use its two short transcript procedures. Let $a$ be a possible left transcript of probability $`P(a)`$ under $`\mu`$, and $b$ a possible right one of probability $`Q(b)`$ under $`\nu`$. Let $`e(a,b)`$ count the still free cells at the intersection of their newly queried rows and columns. Give this pair mass

```math
P(a)Q(b)\,2^{e(a,b)}
\,[a,b\text{ agree on the intersection}]. \qquad (20)
```

**Why the marginals are exact.** Fix $a$. In the right sampling law prescribe the free entries in all the new rows of $a$ to match that transcript. Every remaining column has a spare position since parent and child together use fewer than $`4h`$ rows. In each column the prescribed entries had uniform joint law before conditioning. A right transcript is a cylinder on its queried columns, even though its choice of columns is adaptive. Its probability under the conditional law is therefore zero on disagreement and $`Q(b)2^{e(a,b)}`$ otherwise. Columns it did not read contribute a factor of one. Summing over $b$ gives the left marginal $`P(a)`$ in (20). Interchanging the roles gives the right marginal. In particular no choice of the queried sets ahead of sampling was assumed.

By the strict sum inequality the coupled transcripts accept simultaneously with positive probability. Forget parent assignments except where retained by the child transcripts. This proves viability of the child. Finiteness and acyclicity contradict this perpetual descent and prove (19).

The two restrictions have distinct jobs. Switching only on the raw data would leave some old parity gates seeing arbitrarily many bits. Restricting only whole lines leaves the new predicates free to couple those lines. The result permits both kinds of condition simultaneously. It does not price arbitrary predicates of several *unbounded-support* old gates as $w$-cell tests.
