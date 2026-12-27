# One distribution of NO words for all moving half intervals

SYNTH · online · candidate · All logarithms binary

## Price with the split inside the draw

Let $M=2^m$, $s=m^2$, $`L=s\log s`$ and $H=M/2$. A YES table in increasing binary address order has a circuit of at most $s$ gates. Binary AND and OR and unary NOT cost one each. Inputs, constants, fan-out and the output wire are free. Write $Y$ for these actual tables, $`K=|Y|`$ and $`E=\{0,1\}^M\setminus Y`$.

Take any nonempty family $`\mathcal I`$ of intervals $`[a,a+H)`$ with $`0\le a\le H`$ on zero-based positions. An outcome consists of $`I\in\mathcal I`$ **and** a rectangle $Q$ for $`I\mid I^c`$ contained in $E$. The two outside pieces together are one party. Use arbitrary dependence between the interval and the rectangle. For one distribution $`\pi`$ over such outcomes let $`p_\pi(x)=\Pr_{(I,Q)\sim\pi}[x\in Q]`$. Then

```math
P(\mathcal I)=-\log\max_\pi\min_{x\in E}p_\pi(x)
=\tfrac12 L+O\!\left(s\sqrt{\log s\log\log s}\right)
=(1+o(1))m^2\log m . \qquad (1)
```

Thus the answer is **superlogarithmic** for all the moving halves, including just the leading and central options. The result also holds for circular halves and even for any nonempty family of cuts separating every pair of positions $`t,t+H`$ with $`0\le t\lt H`$. There is no cost per interval in (1). Normalizing a fractional cover gives a distribution, and dividing a law by its positive minimum hit gives a fractional cover. The logarithm in (1) therefore also prices the fractional cover over the union of the allowed families.

## Why the fixed test needs repair

The [fixed-split proof](../tape-synth-cover/reject.md) at `4edf9918ee77be0b0288ed0419c700c711a0c77c` supplies, for each split, a distribution of NO words. The first unsupported step would be to use a distribution chosen for one split to bound rectangles drawn on another. There is a failure even with genuine circuits.

Divide the positions into successive quarters with address prefixes 00, 01, 10 and 11. Embed the leading test's two sets of columns wholly in 01 and 10, with identical remaining address coordinates. This is a valid leading test. Use $`b,1-b`$ as the two highest bits on the support, using $b$ as the side bit, and require this relation in the output mask. This is a constant extra cost and the remaining address bits suffice. Each block still splits evenly on the leading cut. Yet **all** NO words of that test fit in one central rectangle. Fix the outside to zero and allow every middle giving NO with that outside. The converse placement uses 00 and 01 to split each block centrally while the entire support is in the leading half.

Even relabelling a donor pair can destroy safety. There are NO words supported in 01 alone and in 10 alone since $`2^{M/4}\gt K`$ eventually. Both are in the indicated central rectangle. Take the leading fragment from the word supported in 10 and the trailing fragment from the word supported in 01. Their join is zero, a YES.

## A common placement

Here are the inputs from [the parent, equations (3)–(7)](../tape-synth-cover/reject.md#the-dictionary-and-the-rectangle-bound) at the revision above. Use

```math
\begin{aligned}
h&=\lfloor\log s\rfloor,\qquad \ell=\lceil\log(h+1)\rceil,\qquad
 J=6\lceil\sqrt{h\ell}\rceil,\\[0pt]
B&=2\lceil(h+J)/2\rceil,\qquad d=h-30\ell,\qquad R=2^{h-3\ell},\\[0pt]
G&=\left\lceil s(h+\ell)/(RB)\right\rceil,\quad
N=RG,\quad U=NB,\quad T=\lceil40s\ell/J\rceil .
\end{aligned}
```

For large $m$ we have $`G=\Theta(h^3)`$, $`B\sim h`$, $`N\sim s`$, $`s(h+\ell)\le U\lt s(h+\ell)+RB`$ and $`RB=O(s/h^2)`$. Put $`D=M/R`$, an even integer with $`D/B\gt G`$. For $`0\le r\lt R`$, $`0\le g\lt G`$, $`0\le j\lt B`$ use the physical position

```math
x(r,g,j)=r+R\left(g+\left\lfloor\frac{Dj}{B}\right\rfloor\right). \qquad (2)
```

Each block indexed by $`(r,g)`$ has $B$ freely chosen bits indexed by $j$. Everything else is zero. Consecutive starting labels $`\lfloor Dj/B\rfloor`$ including the endpoint $D$ differ by at least $G$. The low bits give the row $r$, so all $U$ positions are distinct and in range. Let $C$ be this fixed Boolean cube of tables.

Since $D$ and $B$ are even,

```math
x(r,g,j+B/2)=x(r,g,j)+H\qquad (j\lt B/2).
```

For $`0\le t\lt H`$ the position $t$ lies in $`[a,a+H)`$ exactly when $`a\le t`$, while $`t+H`$ lies there exactly when $`t\lt a`$. This accounts for the endpoints as well. Every block has **exactly half** its bits inside, simultaneously for every allowed interval. Taking complements covers wrapped intervals.

### Gate check

In the [parent's shared libraries](../tape-synth-cover/reject.md#paying-for-the-dictionary-and-all-remaining-bits) the only change is the column labels. Make $R$ row equality tests on the low $`\log R`$ bits. Make $GB$ column tests on the remaining $`m-\log R`$ bits for the explicit constants in (2). This costs

```math
O(hR+mGB)=O(s/h^2)
```

because $`m=\sqrt{s}`$ and $`GB=O(h^4)`$. Unused columns give zero. No floor, multiplication or permutation has to be evaluated by the circuit. All column patterns are shared over every row, and consecutiveness for packing refers to the logical order $`(g,j)`$.

The dictionary from parent (4) has at most $`2^d`$ patterns and works for every internal partition of a block. A random list of that many words misses a given product of more than $`8\cdot2^{B-d+\max(a,B-a)}`$ entries on an $`a\mid B-a`$ split with probability at most $`\exp(-8\cdot 2^{\max(a,B-a)})`$. Union over at most $`2^{2^a+2^{B-a}}`$ products per split and $`2^B`$ splits gives existence. Use one dictionary for the whole construction.

Prepare its indicators at each block index and all patterns on up to $d$ successive bits of a block or on a suffix and prefix of any two ordered blocks with at most $d$ bits total. This costs $`O(G^2 B^3 2^d)=O(s/h^{21})`$ gates. In each row use one indicator per dictionary hit. Concatenate the unhit blocks, packing their bits $d$ at a time with a possible final short piece. Since $`d\lt B`$ this never needs more than the two allowed pieces, even across skipped hits. OR in each row, mask it and OR the results. Choices of wires are fixed for the particular table. With at least $T$ hits the total, including rounding and masks, is at most

```math
\frac{U-T(B-d)}d+O(s/h^2)
\le s-\frac{9s\ell}{d}+O(s/h^2)\le s .
```

Here $`T(B-d)\ge40s\ell`$. Thus a NO word in $C$ has fewer than $T$ hits. The construction requires only a sufficient condition for YES.

## Restrict first, condition last

The tree count in parent (3) gives $`\log K\le L+O(s)`$. A rooted ordered tree chooses one outgoing use of each gate except the output after pruning. Its encoding with gate types costs $`O(s)`$ bits, with at most $`s+1`$ remaining input pins naming gates, inputs or constants. Hence the uniform measure on $C$ puts mass at most $`2^{-s\ell+O(s)}`$ on YES. Take $`\mu`$ uniform on $`C\cap E`$ once for the entire family.

For **any** sampled $`(I,Q)`$, the intersection $`C\cap Q`$ is a product on the free coordinates of that split since the other bits are fixed individually. No product structure of $`C\cap E`$ is needed. Write $`u_i`$ for the smaller count of bits on the two sides of block $i$. For the nonempty intersection, parent (5) gives

```math
\log\frac{|C\cap Q|}{2^U}\le
-\sum_{i=1}^N u_i+N\bigl(B-d+3+2\log(B+1)\bigr)+TB . \qquad (3)
```

Indeed, on each side offer the top $q$ next symbols by continuation count, choosing $q$ so the smallest offered fiber times $q$ is at least the current size divided by $`B+1`$ by the harmonic sum. Take a hit whenever possible, otherwise the dictionary bounds the product of offer counts. Continue inside the chosen fibers. There are fewer than $T$ hits on the resulting word, each losing at most $B$ extra bits. This allows arbitrary correlations within either side. See [the finite selection proof](../tape-synth-cover/Fibers.lean) at the parent revision.

Here $`u_i=B/2`$ for every $i$, and the error in (3) is $`O(sJ)=o(L)`$. Conditioning costs at most a factor of two. Therefore with the **same** $`\mu`$ for every outcome,

```math
\min_{x\in E}p_\pi(x)
\le \mathbb E_{x\sim\mu}p_\pi(x)
=\mathbb E_{(I,Q)\sim\pi}\mu(Q)
\le 2^{-U/2+O(sJ)} . \qquad (4)
```

No union bound over the labels is used. For the other direction fix any allowed split. Use [the sparse cover](../tape-online-sparse/replay.md#sparse-and-common-replies) at `6549f53351c246de754a2a2cc4263d57e279dc9e`. With $`v=\lceil\sqrt K\rceil`$ there are at most $v$ rows with at least $v$ YES partners. Half the time take a uniform such row with its NO partners, or the empty rectangle if none exist. Otherwise include columns independently at rate $`1/(2v)`$ and take every lighter row avoiding YES on these columns. Each NO gets probability at least $`1/(8v)`$, since for a light row the target column is independent of its forbidden ones. This proves (1).

The obstruction even survives restriction of the **tested words** to both leading halves of one common exact minimum size. Their possible supports agree after deleting the top bit, so the [parent's equal-cost argument](../tape-synth-cover/reject.md#the-same-exact-cost-on-both-sides) applies with the column cost just checked. Its square retains density at least $`1/(4(s+1)^2)`$ in $C$. Remove the negligible YES mass and divide the original bound on $`|C\cap Q|/2^U`$ by the remaining density. This uses safety on the full predicate. The square itself need not be a product on the moving split.
