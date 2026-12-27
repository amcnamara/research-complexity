# Depth versus length for exact distinctness

**LOCAL · local · candidate hand proof.** Let $`w\ge64`$, $`m=2^w`$, $`b=2w`$, $`Q=2^b=m^2`$ and $`N=bm`$. All inputs are ordered lists of $m$ words of $b$ bits. Let $D$ be the distinct lists. A deterministic map $F$ of fixed bit length $L$ separates $D$ from its complement, with $`\log_2|F(D)|\le w^4`$. Its decoder is unrestricted and free. Each output uses its own adaptive affine parity decision tree of worst-case depth at most $d$ on the whole list. Let $T$ count the distinct nonaffine output functions up to complement.

For $`b\le d\le m/w^5`$ we obtain
```math
L\ \ge\ T\ \ge\space
  \left(\frac12-\frac{2}{w}\right)
  \frac{\binom{m-dw^4}{2}}{\binom{d+1}{2}} .
```
The proof also works if each bit is constant on the cells of its own partition into affine spaces of codimension at most $d$. No constraint on the number of cells is needed. Overlapping certificates would require a different argument.

For comparison [grouping the words](encoding.md) uses $`O((mw/d)^2)`$ output bits. Hence **length $`m^{1+o(1)}`$ requires depth at least $`m^{1/2-o(1)}`$ and admits depth $`O(w\sqrt m)`$**. The same exponent holds for exact nonuniform yes-to-yes transfer to MCSP at threshold $`n^2`$, where $n$ is table arity. Depth below $b$ is already excluded by the [parent restriction](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/image.md). Above $`m/w^5`$ the depth requirement follows directly from the size of $d$. More generally for $`d=m^{\alpha+o(1)}`$ with $`0\le\alpha\lt1`$ and $`d\ge b`$, the minimum length is $`m^{2-2\alpha+o(1)}`$. [Encoder gates](gates.md) are a separate cost.

## One common restriction

Here is the part of the [earlier proof](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/image.md) we use. As long as two images of distinct lists remain, choose an output on which they differ and keep the smaller nonempty side of the split of **images**. Intersect with one cell producing this side at a surviving distinct list. This costs at most $d$ affine equations per halving. After at most $`w^4`$ steps one affine space of codimension $`c\le dw^4`$ meets $D$ and gives the same output $y$ on every distinct list it contains.

For clarity, in a constraint matrix of rank $c$ let $`\delta(A)`$ be the rank lost by deleting the word columns in $A$. Freeze a maximizer of $`\delta(A)-|A|`$ at a distinct witness. The remaining $`l=m-|A|`$ blocks have rank $`q=c-\delta(A)`$ and deleting any $j$ of them costs at most $j$ in rank. Add $`l-q`$ independent dummy vectors in a separate summand, all available to each block. Any $`k\ge1`$ blocks now span at least $`q-(l-k)+(l-q)=k`$ dimensions. [Rado's independent representatives criterion](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11) supplies independent representatives. Exactly $q$ are original columns in different words.

In each pivot word fix all other bits to reserve two labels differing only on its pivot. Avoid the frozen labels and all earlier reservations. The $`Q/2`$ disjoint choices at each step outnumber the fewer than $2m$ forbidden labels. Solve the pivots affinely as functions of the remaining $`s=l-q\ge m-c`$ free words. The pivot columns span the residual column space, so every assignment extends. Write $E$ for this common embedding and $B$ for the set of frozen and reserved labels, with $`|B|\le2c\le2m/w`$.

Call a list **clean** if it avoids $B$. Then $`F\circ E`$ equals $y$ on every clean distinct list of the free words, and differs from $y$ on every repetition. Pulling back the partitions along $E$ preserves their codimension bound after empty cells are removed. A cell producing an output different from its bit of $y$ is called deviating. Copied or complemented bits have identical deviation events, so only one partition per original function up to complement is needed.

## Which collisions can occupy one cell?

Let $U$ be the space of homogeneous constraint rows of a nonempty affine cell on the free words, of rank $`a\le d`$. For any positions $S$ let $`\delta(S)`$ now denote the dimension of the rows of $U$ supported entirely in $S$. This is the rank lost on deleting those blocks of columns. For an integer
```math
1\le r\le r_*=\left\lfloor\frac12\log_2(m/d)\right\rfloor
```
choose a maximizer $S$ of $`\delta(S)-r|S|`$, breaking ties by **largest** cardinality. Then $`r|S|\le\delta(S)\le a`$. After fixing the values on $S$ at any point of the cell, the remaining equations have row space $V$ given by deleting $S$ from $U$. It has dimension $`v=a-\delta(S)`$. For any nonempty set $J$ of remaining positions the rows of $V$ supported in $J$ have dimension
```math
\delta(S\cup J)-\delta(S)\ \lt\ r|J| .
```
In particular a single word loses less than $r$ bits of rank, and a difference of two words loses less than $2r$. Indeed each independent lost bit corresponds to a mask whose pullback is a row in $V$. Uniform input on this residual affine space induces uniform values on each affine image.

At most $v$ singles and $`\binom{v+1}{2}`$ pairs have positive loss. For singles use disjoint supports. For pairs make a graph with one edge per affected difference. Select one nonzero equal-mask row on each edge of a spanning forest. Those rows are independent by removing leaves. A forest with $`f\le v`$ edges supports a graph with at most $`\binom{f+1}{2}`$ edges, by summing $`\binom{f_i+1}{2}`$ over components with $`f_i`$ forest edges.

**Completion.** Suppose the fixed words on $S$ are clean and distinct. A union bound on violations in the residual uniform list costs at most
```math
\frac12+\frac{2}{w}
 +\frac{d(|B|+d)2^r}{m^2}
 +\frac{\binom{d+1}{2}2^{2r}}{m^2}
 \ \lt\ 1 .
```
The first two terms allow the uniform baseline for all unordered pairs, including matches against fixed words, and all forbidden labels. The last two overpay for the affected projections, with $`|B|+|S|`$ excluded values per affected single. Since $`2^r\le \sqrt{m/d}`$, the corrections are at most $`(2/w+d/m)\sqrt{d/m}`$ and $`d/m`$ respectively. Hence some completion is clean and distinct.

Consequently a clean list with exactly one equal pair in a deviating cell must have **both** endpoints in $S$. This covers arbitrary values and uses of all other words. In particular an affine output cannot be responsible for such a deviation. Its pulled-back deviation set is empty, full, or one affine hyperplane. In the last two cases the same argument at $`r=1`$ gives $`|S|\le1`$.

## Planting a pair without a leaf-count factor

Take $`r=1`$ for the adaptive bound. For a pair $p$ of free slots let $`H_p`$ be its equality space. A cell **hits** $p$ if its row space contains a nonzero row given by the same mask in the two slots of $p$ and zero elsewhere. On each cell charge the union $C$ of all hit pairs and the pairs internal to $S$, regardless of the output.

No hit crosses $S$. Its restriction would be a nonzero row of $V$ on a single remaining slot. The forest bound therefore gives
```math
|C|\ \le\ \binom{|S|}{2}+\binom{v+1}{2}
 \ \le\ \binom{d+1}{2},
 \qquad |S|+v\le d .
```
Use the uniform distribution $`\mu`$ on all free lists and for each $p$ the uniform distribution $`\nu_p`$ on $`H_p`$. A cell whose row space does not hit $p$ has the same mass under both distributions. The difference of the two words on this cell has full rank, hence is zero with probability $`1/Q`$, also its unconditional probability.

For a fixed output and $p$, let $`A_p`$ be the event that the reached cell charges $p$. Every cell outside this event has unchanged mass. By subtraction from one,
```math
\nu_p(A_p)=\mu(A_p).
```
Individual cells in the event can have very different masses. The argument uses a partition on the entire cube. It works even when $S$ and the queries depend on the transcript. It is the partition version of the [first-hit comparison](checks.md).

Under $`\nu_p`$ the merged $`s-1`$ words are independent and uniform. The probability $`\rho`$ of a clean list with exactly this collision is at least $`1-\binom{s-1}{2}/Q-(s-1)|B|/Q\ge1/2-2/w`$. Every such list must deviate somewhere. For each output on which it deviates, the completion argument puts $p$ in $C$. Sum over pairs and the $T$ representatives, writing $`A_{i,p}`$ for their individual charge events. This gives
```math
\rho\binom{s}{2}
 \ \le\ \sum_{i=1}^T\sum_p \nu_p(A_{i,p})
 \ =\ \sum_{i=1}^T \mathbb E_\mu |C_i|
 \ \le\ T\binom{d+1}{2}.
```
This proves the stated bound. [Mass.lean](Mass.lean) verifies the finite weighted comparison from its geometric and coverage premises.

## Fixed observations give a sharper logarithmic factor

If a bit sees $d$ fixed affine parities and applies an arbitrary Boolean function to the answers, all its nonempty cells have one common row space. Use $`r=r_*`$ instead. One set $S$ per function now covers every clean singleton collision it detects. Every pair occurs on some such list, so
```math
T\binom{\lfloor d/r_*\rfloor}{2}\ \ge\ \binom{s}{2}.
```
More generally, if each chosen partition has at most $u$ distinct row spaces, multiply the left side by $u$. For $`d\le m^{1-\varepsilon}`$ and fixed $`\varepsilon\gt0`$, the fixed-observation minimum is $`\Theta_\varepsilon((mw/d)^2)`$ by the construction. In particular, for fixed observations, length $`O(m)`$ requires depth $`\Omega(w\sqrt m)`$. For unrestricted adaptive trees the logarithmic gap remains.

### Why a direct extension of the fixed-row count fails

A single adaptive flag can detect more planted clean collisions in aggregate than the fixed-row count permits. Take $B$ empty, $`s=m`$ and $`1024w\le d\le m/w^5`$. Use the first $`a=\lfloor d/16\rfloor`$ slots and set $`t=\lceil\log_2 w\rceil`$. For $`j=1,\ldots,t`$ check the next bit on each survivor, retaining words whose first $j$ bits are zero. Abort with output zero if more than $`4a/2^j`$ survive. Read all remaining bits of the final survivors and flag a true duplicate among them. This bit always vanishes on distinct inputs and costs at most
```math
a+4a\sum_{j=1}^{t-1}2^{-j}+4ab/2^t\ \le\ 13a\ \le\ d
```
queries in the worst case.

Plant a pair among the first $a$ slots. Conditional on its common word having the prefix, at round $j$ the number of other words with the zero prefix of that length has mean at most $`\lambda_j=a/2^j`$ and variance at most $`\lambda_j`$. Since $`\lambda_j\ge2`$, exceeding the cap including the two planted slots requires a deviation of at least $`\lambda_j`$. Chebyshev and a union bound give abort probability at most $`\sum_{j=1}^t 1/\lambda_j\le4w/a\le1/16`$. Even fixing the common value, any additional collision has probability below $`1/2`$ by the ordinary union bound on the merged list. Thus the sum over pairs of the probabilities of a clean singleton deviation is at least
```math
\binom{a}{2}\,2^{-t}\left(1-\frac12-\frac1{16}\right)
  =\Omega(d^2/w).
```
For example, at $`d=\Theta(w\sqrt m)`$ this precludes an $`O(d^2/w^2)`$ per-output bound under the planted laws. One can append this flag to a correct exact encoding with all-zero yes image. It does not detect every collision on its own. Turning such selective flags into a shorter exact cover, or ruling that out jointly, remains open.
