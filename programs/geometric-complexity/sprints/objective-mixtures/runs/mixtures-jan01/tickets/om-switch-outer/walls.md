# A full subset table within one region of comparison signs

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author obstruction for [the prefix lifts](after.md). Use the [direct common-winner model](menu.md#model-and-first-adverse-tests) only. This extends [DENSE's opposite copies](../om-dense-triples/walls.md) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71`, [reviewed on triples](../om-check-edges/review.md) at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The present change is to leave filler labels in the price family, allow every subset size on the remaining positions while fixing the full mask size, and bound the denominator of the common tight law. This yields an exponential obstruction and controls the first residual after that law terminates.

## 1. Statement

Write $`k=3r`$, $`r=\lfloor n/12\rfloor`$. Consider successive subdivisions of the mixture domain by signs of affine functions of the pair readings. At each stage allow at most $`r^a`$ comparisons, for a fixed positive integer $a$. Each later family may be different for every possible pattern of earlier signs, with equality a separate sign. There is no bound on the number of resulting parts. Coefficients are arbitrary real. Put

```math
 b=4a+8,\qquad c=\frac1{8(a+12+\log_2(8b))}.
```

For $`1\le h\le c\log_2 r`$ stages and all sufficiently large $r$, one final part contains a family as follows. There is a probability law $`w_0`$, a number $`m\ge r/(8b)^h`$, words of mode $01$ indexed by $`W\subseteq[m]`$ and pure-mask pair vectors $`x_I`$ indexed by $`I\subseteq[m]`$ such that

```math
 \begin{aligned}
 G_W(w_0)&=0,\qquad G_W(x_I)=g(|I\cap W|),\qquad g(j)=1-j+\binom j2,\\[0pt]
 (1-\delta)w_0+\delta x_I&\text{ has the same complete sign pattern as }w_0
                 &&(0\lt\delta\le\delta_0,\ \text{all }I)
 \end{aligned}                                                     \qquad (1)
```

for some $`\delta_0\gt0`$. Here $`G_W`$ denotes the direct word loss, with the index interpreted by the labeling below. The entire convex hull in (1) stays in the same part.

If after positive rescaling each comparison is an integer form on the original pairs with one-norm less than $`C\ge r`$, one may take a common denominator

```math
                          N\le C^{(a+6)h}                           \qquad (2)
```

for the background law. A constant in an affine form can be homogenized with the mass reading. The size condition in (2) concerns the resulting form.

As an immediate test, a negative support affine on each final part forces joint width at least $`(3/2)^m`$. Take one winner at the average of the $`2^m`$ displayed rows at a fixed positive $`\delta`$. Its nonnegative deficit is affine on the hull and averages to zero, so this one winner works on every row. Restrict to its columns and divide by $`\delta`$. On disjoint pairs the entries are one, and at one hit zero. Each nonnegative product covers at most $`2^m`$ of the $`3^m`$ disjoint pairs by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), as used in [the list review](../om-check-lists/review.md). Equally, a single polyhedral cone of good word signs containing these rows needs exponential cost by evaluating its valid inequalities. The [prefix consequence](after.md) allows a fresh polyhedron at every prefix, plus earlier-vector corrections.

## 2. Why a random assignment works

First use masks of size $p$ on $3p$ labels with $p$ divisible by $b$. Put $`u=p/b`$. Randomly assign the labels to $3u$ equal groups of size $b$. Pair the first $2u$ groups into opposite sides of $u$ bits. Use the last $u$ groups as one pool of $p$ fillers. The word on a subset of the bits uses the positive group at each chosen bit, the negative group at each other bit, and no filler.

Use as common tight masks a pair of opposite labels, any distinct third label, and $p-3$ further fillers. Here $`p\ge4`$. These masks hit every word once or twice. Any current comparison evaluated on a moving mask is a sum of fixed edge coefficients $`E_{ij}`$ on that mask. This includes fixed padding, since a constant and singleton readings on a fixed-size slice are sums of edge readings.

Suppose the comparison vanishes on every tight mask. Two labels $x,y$ in the same side have identical coefficients to every third label. Indeed, let $`d_j=E_{xj}-E_{yj}`$ on the other labels. The sum of the $`d_j`$ on any common remainder of a tight-mask exchange of $x$ with $y$ is zero. Take one opposite label $z$ and $p-2$ fillers as remainder. By filler exchanges, all filler differences equal some $f$. Replace a filler with any further nonfiller $l$ distinct from $x,y,z$. Both masks stay tight so $`d_l=f`$. Change $z$ to another opposite copy to include the formerly excluded $z$. Now $`(p-1)f=0`$.

Two fillers $x,y$ have the same property. Use a fixed opposite pair and $p-3$ of the other $p-2$ fillers as remainder. This again equates filler differences. Replace one of these $p-3$ fillers by any nonfiller outside the chosen pair. Use another opposite pair to handle either excluded label. Thus all differences are zero.

Define equivalence by invariance of $E$ under transposition of two labels. This is transitive by conjugation. We have shown every group lies in one equivalence class. If there is just one class the array is constant, and vanishing on a tight mask forces zero. For a nonzero comparison on the current slice, either this event is impossible or a fixed proper nonempty class must be a union of groups. If its size is $`bj`$, the probability is

```math
      \frac{\binom{3u}j}{\binom{3bu}{bj}}
           \le\binom{3u}j^{1-b}\le (3u)^{1-b}.                      \qquad (3)
```

For the first inequality, count in the denominator choices of $j$ elements from each of $b$ fixed sets of size $3u$. Other class sizes have probability zero. A union bound suffices for every stage below.

## 3. Successive restrictions and rational size

Maintain a nonnegative weighted sum $D$ of old tight masks, initially zero, and moving masks of some size $q$ on $3q$ labels with fixed padding to the original size. The current words allow arbitrary choices on those labels and are off on the fixed padding. Older labels may be prescribed by the current choices. All current words are tight at $D$. Each previously settled comparison either has nonzero value at $D$ or vanishes there and on **all** moving masks. Thus all sufficiently small positive additions of a moving row to $D$ have the settled signs, after normalization. Initially take $q=r$.

Trim to $`p=b\lfloor q/b\rfloor`$, using $q-p$ additional fixed padding labels. Retain $3p$ variable labels. Apply section 2 to the comparisons in the next stage vanishing at $D$ and nonzero on this trimmed slice. With $`u=p/b`$, use a grouping for which no such comparison vanishes on all tight masks. For continuation, keep one positive representative per bit and let $`q'=\lfloor u/3\rfloor`$. Any $q'$-mask among $3q'$ representatives may move, padded with $p-q'$ fillers. The current words can still select any subset of these representatives and are off on the padding. This justifies the invariant.

For large $q$ we have $`q'\ge q/(8b)`$. Thus through $h$ stages every retained size, including $u$ at the last stage, is at least $`r/(8b)^h\ge r^{7/8}`$. In particular $`r^a(3u)^{1-b}\lt1`$ in (3). At the last stage use $m=u$ and take one positive representative for each $`i\in I`$, filling up to $p$ with current fillers. The prescribed words give exactly $`|I\cap W|`$ hits.

To update $D$, choose a tight sum $S$ on this stage with nonzero evaluation for every selected comparison. For example take one tight witness per comparison and one extra tight mask. With $M\le r^a$ selected comparisons, take weights in $`\{1,\ldots,M+1\}`$. Each nontrivial equality rules out at most a fraction $`1/(M+1)`$ of this grid by fixing all but one coordinate. Thus the sum may have positive integer mass at most $`(M+1)^2`$. **For the bound (2) use instead a basis of the tight pair vectors**, of size at most $`\binom{3r}2`$, with the same weight grid. Each selected comparison is still nonzero on some basis vector. The mass $s$ of this sum is at most $`r^{a+3}`$ for large $r$.

Replace $D$ by $`T D+S`$ for a sufficiently large positive integer $T$, keeping all previous nonzero signs and those already nonzero at $D$ in the current stage. Previously settled zeros stay zero because $S$ is made of moving masks. The selected comparisons now have strict signs, and the other zeros in this stage vanish on the whole trimmed slice. For (2), $`T=\lfloor Cs\rfloor+1`$ suffices by integrality at $D$. With $d$ the old mass, $`Td+s+1\le C^{a+6}(d+1)`$ for large $r$. This proves (2) by induction. The new sum stays tight under all future word restrictions. Normalize the final sum to obtain $`w_0`$. Finiteness and the settled signs give (1).

## Scope and prior arguments

The opposite groups, adaptive restriction and count by unions of blocks follow [DENSE, sections 2–3](../om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality). Here equal-side and filler exchanges force transposition symmetries for general mask size. The free filler slots permit the entire subset table to survive in the end. [GLUE's observation fiber](../om-glue/fiber.md) keeps projected moments exactly, and [the singleton comparison](../../reports/2027-01-01-thresholds.md) fixes all singleton frequencies. This restriction keeps just the signs of comparisons, with arbitrary dense pair dependence in the first part. The latter does not require (2) or the external comparison preprint.

The result gives $`2^{\Omega(r)}`$ at every fixed stage count and $`2^{\Omega(r^{7/8})}`$ throughout the stated logarithmic range. These are limitations on the specified subdivisions. The comparison body $H$ itself is free to have much finer regions. In particular this argument alone does not price a general shrink of $H$.
