# What one row of counts cannot decide

A limitation on one proof method, even with ordinary binary strings. Suppose we know a stack length $w$, its first $p$ symbols and the following exact counts. Label each possible start by the forward window of length $`p+1`$, padded at the far end by a special symbol. Count all tuples of up to $D$ starts by their labels, repetitions and relative order. Include every marginal, for instance counting an unrestricted nearer cell as one extra start.

There are arbitrarily large $D$ with the following property. For **each** $`0\le p\le D`$ there are stacks of the same length
```math
 D\le w\le \exp\big(O((1+\log D)^2)\big)
```
agreeing on this information but differing at the very next symbol after the known prefix. In particular all the window power sums used in [the endpoint argument](endpoint.md) through degree $`D-1`$ agree. Giving the counts at no extra cost for the width of each window still leaves this ambiguity.

## Equal scattered-subword counts

Here is a sufficient variant of the template method of [Dudík and Schulman, Lemma 9](https://users.cms.caltech.edu/~schulman/Papers/reconstruction_subsequences.pdf#page=6). Compare also [Angal et al., Lemma 4.1](https://arxiv.org/pdf/2610.41110v1#page=10). For a word $u$ put
```math
 F_u=\prod_{i=0}^{|u|-1}(1+X_{u_i})
```
in the free associative algebra over the rationals with the product in word order. Coefficients count subsequences at strictly increasing indices. Equality below degree $d$ is preserved by deleting a common prefix or suffix, since each factor has a truncated inverse there. It is also preserved by any common substitution of words for symbols, by replacing $`X_a`$ with $`F_{\mathrm{image}(a)}-1`$, which has zero constant term.

Start with the single letters zero and one and $`d=1`$. Given distinct equal-length words $x,y$ agreeing below degree $d$, take $`m=16d^3`$. Two distinct subsets of $`\{0,\ldots,m-1\}`$ have equal sums of the powers of the indices through exponent $`d-1`$, including cardinality. Indeed the number of sum vectors is at most $`(m+1)^{d(d+1)/2}\lt 2^m`$, using $`\log_2(m+1)\le5+3\log_2 d\le 8d`$. In each of the two new words put $y$ at the selected blocks and $x$ elsewhere. They still differ and have equal length.

Write $`A=F_x`$, $`\Delta=F_y-F_x`$. Terms with at least two copies of $`\Delta`$ in either expansion vanish below degree $`2d`$. The single-copy term at block $i$ is
```math
 A^i\Delta A^{m-1-i}.
```
Expand each power in $`A-1`$. At degrees below $`2d`$, the coefficients in $i$ are polynomials of degree at most $`d-1`$, since at most $`d-1`$ copies of $`A-1`$ can occur besides $`\Delta`$. The selected sums therefore cancel. This doubles $d$.

After $r$ rounds take $`D=2^r-1`$. The length is at most $`\prod_{a=0}^{r-1}(16\cdot 2^{3a})`$. Delete the maximal common prefix so that the first letters differ. The remaining length exceeds $D$, since a word of length at most $D$ occurs as a full-length subsequence only of itself among words of that length.

## Labels on a padded pair

Replace each bit $a$ by $`0^Da0^D`$. Initially read all forward windows with $`p+1`$ letters, padding on the far right by zeros. The sequence of labels contributed by any one block depends only on its bit. The next block begins with enough zeros. Thus the label words agree through degree $D$ by substitution. The last $p$ labels are common and can be replaced by the common correct ones using the special end padding. Delete the first $`D-p`$ zeros of each stack. This deletes a common prefix of the label words since the corresponding windows missed the bit. All remaining labels are unchanged.

These are the promised two stacks. They have a common $p$-letter prefix, then opposite bits, and the padding preserves the asserted length bound. Arbitrarily many identical trailing blanks may also be added to each stack by the same common suffix argument. A tuple with a fixed pattern of equalities and inequalities reduces to a subsequence on its distinct indices, or contributes zero if the label specifications disagree. Summing over unused labels proves the claim for the full set of counts.

For scale comparison alone, taking a scheduling index $j$ between $w$ and $`2w`$ gives $`\log n=O((1+\log D)^2)`$ at fixed exponent. The ambiguity therefore includes any fixed multiple of $`\log n`$ for both the order of the counts and the prefix length. This only tests **unanchored single-row statistics**. The data lack absolute starts, adjacency between the chosen starts, the ability to follow a longer path from a specific anchor, strip lengths and conditioning on other rows. In particular the proof supplies neither two computations of the fixed machine nor positive graph laws on a rejected size. See [the actual family](family.md) for the separate test on genuine deterministic scans. [The small examples](decks.py) compare every coefficient in finite instances.
