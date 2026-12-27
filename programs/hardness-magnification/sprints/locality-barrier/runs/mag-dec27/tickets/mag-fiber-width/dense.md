# A lower bound without word-support or decoder restrictions

**Density · candidate hand proof.** For the full ticket model I obtain

```math
W\ \ge\ m\bigl(1-O((\log w)/w)\bigr).\qquad (12)
```

This is linear in the number of words. The [near-quadratic support result](supports.md) needs additional control over which words the parity tests read. Here a parity can read the entire list, and a rejecting decoder need not exhibit any local test.

Fix a seed with zero false acceptance and accepted mass at least $`1/4`$ on uniform lists. Such a seed exists because there are finitely many lists, $`p=\Pr[D]\ge1/2`$, and the per-input rejection bound gives conditional average error at most $`m^{-3}`$. We use just this constant accepted mass and the per-seed cap $`K=2^{w^4}`$ on accepted images. Write $`r=2w-1`$. As in [the support argument](supports.md), all affine outputs can be supplied from $`a\le w^4+2`$ parities. Fix one representative for each nonaffine function up to complement.

## Expose bits of appreciable minority probability

Use a parity tree on a uniform input. Begin with the affine sketch. On the current affine cell, compute the two probabilities for each output under the uniform law on that **whole cell**. If some representative has both probabilities at least $`\delta=w^7/m`$, evaluate its entire tree on this input, and condition on the path. Use a fixed order to resolve all choices. Stop when none qualifies, or after

```math
k=\left\lceil\frac{w^4+4}{\delta}\right\rceil
```

representatives have been exposed. We work at large $w$, so $`0\lt\delta\lt1/2`$. This argument only counts affine equations and makes no algorithmic assumption about how the next bit is selected.

For any prescribed output string, surviving one more exposure while agreeing with it on every observed bit has conditional probability at most $`1-\delta`$ on each continuing cell. Sum over all possible path histories before iterating. Thus accepted mass reaching $k$ exposures is at most $`K(1-\delta)^k\le e^{-4}\lt1/8`$. Let $A_0$ be the accepted inputs stopping earlier. Their mass is at least $`1/8`$. Each stopping cell has cost at most $`a+kr=O(w^4+m/w^2)=o(m)`$.

## Count paths that can still continue

On an early stopping cell, prune a representative's tree by dropping inquiries already determined by the preceding equations and stopping whenever the function is constant on the current cell. Each surviving split is balanced in uniform measure on its parent. There are at most $`\delta 2^r`$ minority leaves since each nonempty leaf has probability at least $`2^{-r}`$. Every internal node has a minority descendant, so at each depth the number of internal nodes is also at most $`\delta 2^r`$.

For actual pruned depth $J$ and $`t=w+\lceil7\log_2 w\rceil`$, on each early stopping cell we have

```math
\Pr[J\gt t+j]\le \delta\,2^{r-t-j}\le 2^{-1-j}
\qquad (j\ge0).
```

This includes a constant bit, for which $`J=0`$. In particular the expected excess $`(J-t)_+`$ is at most one. Average over early cells and then condition on $`A_0`$ at cost at most eight. The expected sum of the $W$ depths on $`A_0`$ is at most $`W(t+8)`$. These are the actual conditional paths for each bit on the early cell. Sharing or additional linear deductions can only reduce the rank of the combined equations.

## Every accepting path certifies distinctness

At any point of $`A_0`$, imposing the prefix and all these paths fixes the entire output. The resulting affine space is nonempty and contains only distinct lists. Its codimension is at least $`(w-1)m+1`$ by [LOCAL's projection argument](../mag-local/scaling.md) at `ed1b4b4052fd45373d52e507cae602adbbece06f`.

For completeness, with $l$ remaining words, let $`b_i`$ be the rank of the constraint columns of word $i$. Holding every other word fixed gives $`2^{2w-b_i}`$ possible labels. At one chosen point these one-word sets are disjoint since any two changes on separate words can be added. Hence $`\sum_i 2^{-b_i}\le1`$ and some $`b_i\ge\lceil\log_2 l\rceil`$. Project out this word. The codimension decreases by $`b_i`$ and distinctness of the remaining list persists. Iterating gives $`\sum_{l=1}^m\lceil\log_2 l\rceil=(w-1)m+1`$.

Average the codimension inequality on $`A_0`$ to get

```math
(w-1)m+1\le a+kr+W(t+8).
```

This proves (12). In particular using a large number of affine outputs or attaching a long suffix of identical complement copies cannot avoid the bound.

## A limitation of pruning alone

For $`w\ge2`$ take $`w-1`$ selectors and $w$ additional bits. Require the latter bits to equal a prescribed $w$-bit string depending on the selector. This function has minority mass $`2^{-w}`$. A tree reading selectors first and checking the string afterwards still has $`2^{w-1}`$ minority leaves, and every path costs at least $w$ after the indicated constant-subtree pruning. This illustrates the scale of the depth estimate for a given tree. A different realization or a joint restriction can behave differently. It does not give an encoder. A near-quadratic bound for unrestricted parity masks would have to control interactions among the remaining bits beyond this depth estimate.
