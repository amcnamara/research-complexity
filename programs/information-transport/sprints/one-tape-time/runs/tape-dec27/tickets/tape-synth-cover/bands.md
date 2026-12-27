# Where high NO prices occur on the leading split

SYNTH · [Circuit construction](reject.md) at `8627476030210bc9314291cc072af6abc8212dc9` · [Spectral test](factor.md) at `fca01c66e0c6223250c70f1ea8b2b1e50b4e724c`

The two half costs can agree exactly and **every** one-coordinate restriction cost of the left half can equal the corresponding cost of the right half. Hard NO entries persist even when the individual costs approach the maximum from below. There is also a cheap band at the very top. All prices here use genuine membership, with the conventions of (1).

## Two edges of the cost range

Let $`c(f),c(g)`$ denote minimum gate counts on $`m-1`$ bits. A selector with one NOT, two AND and one OR makes every pair with $`c(f)+c(g)\le s-4`$ a YES. Duplicating a half costs exactly its own cost by restriction and ignoring the selector.

If the halves differ, each must cost at most $`s-1`$ for a YES, and at least one must cost at most $`s-2`$ for $`s\ge2`$. Indeed, the selector bit must feed some gate of a pruned circuit unless it is itself the output. In the latter case the halves are constants. Fixing the bit eliminates an incident gate on both sides. If it is a NOT it becomes constant on both sides. For an AND or OR one of the two settings makes it constant. On such a setting either this is the output, or a consuming gate is eliminated too by constant propagation or bypass. The minimum on that side is at most $`s-2`$.

Thus on the product of the two ranges $`c\ge s-1`$ the only YES entries are affordable duplicates. Any row or column of cost exceeding $s$ consists entirely of NO. On affordable rows and columns in this band a random independent two-coloring of the common half-word labels and taking opposite prescribed colors covers each unequal pair with probability $`1/4`$. These are safe rectangles in the full matrix because the cost ranges are imposed on each projection. Mixing with the two overflow rectangles costs a constant. The YES cover within the band need not be cheap.

## A family of bands approaching both edges

Use $`h,\ell,L`$ from [the parameters](reject.md#paying-for-the-dictionary-and-all-remaining-bits). Allow $`\delta=\delta(m)`$ with

```math
10^6\ell/h\le\delta\le1 .
```

For all sufficiently large $m$ there is a set $X$ of half-words of **one** minimum cost

```math
i=(1-\delta/2)s+\Theta(s\ell/h). \qquad (13)
```

All members of $X$ can have the same values for any given list of local tests whose combined response takes $`o(s\ell)`$ bits per half. A test takes a single half as input. The same tests are used on both sides. On $`X\times X`$ the logarithmic fractional price of the NO entries and the logarithm of the exact NO factorization norm obey

```math
\begin{aligned}
P_0&\ge \delta L/2-O(s\sqrt{\delta h\ell}),\\[0pt]
\log\gamma_2(C)&\ge\delta L/4-O(s\sqrt{\delta h\ell}) .
\end{aligned}
\qquad (14)
```

The bounds are at least $`\delta L/3`$ and $`\delta L/6`$ respectively throughout the indicated range eventually. For fixed $`\delta`$ the errors are $`o(L)`$. The factorization result for the YES indicator follows by subtracting at most one **before** taking logs. The cover price and the norm in (14) refer to the restriction to the product. Intersecting any full safe rectangle with the product preserves safety, and any safe rectangle inside this product is safe globally.

The expensive NO family for the cover in (14) can be required to have full table cost $`s+\Theta(s\ell/h)`$. One may also require both halves on every **other** single address coordinate to cost $`s/2+\Theta(s\ell/h)`$. Each half in (13) remains affordable on its own. Hence no individual restriction, cheap selector or duplicate test detects these NO words. At $`\delta=1`$ this retains the leading constants in (1) and (8). At $`\delta=10^6\ell/h`$ the pair costs are both $`s-\Theta(s\ell/h)`$ and $`P_0=\Omega(s\ell)`$, still superlogarithmic in $M$.

For example fix as responses the exact costs of all restrictions of a half on at most $a$ of its address coordinates. Only costs up to $s$ are needed by restriction, so this fits whenever

```math
\left(\sum_{j=0}^a 2^j\binom{m-1}{j}\right)\lceil\log(s+1)\rceil=o(s\ell).
```

This includes $`a=1`$ on both schedules. On the exponential schedule it includes $`a=\lfloor\eta(m-1)\rfloor`$ for small fixed $`\eta\gt0`$ with binary entropy $`H_2(\eta)+\eta\lt\nu`$. If tests require longer answers outside the affordable range, truncate them there. The result concerns equality of local responses across the two projections. It does not fix a separate answer to a joint test on every crossing pair.

## Shared and private payloads

Modify (6) as follows, keeping $`R=2^{h-3\ell}`$ and $`d=h-30\ell`$.

```math
\begin{aligned}
J&=6\lceil\sqrt{h\ell/\delta}\rceil,\qquad
B=2\lceil(h+J)/2\rceil,\qquad T=\lceil 40s\ell/J\rceil,\\[0pt]
G&=\left\lceil\frac{\delta s(h+\ell)}{RB}\right\rceil,\qquad
N=RG,\qquad U=NB,\\[0pt]
F&=2\left\lfloor\frac{(1-\delta)s(h+\ell)}{2R}\right\rfloor,\qquad W=RF .
\end{aligned}
```

We have $`U=\delta s(h+\ell)+O(s/h^2)`$ and $`W=(1-\delta)s(h+\ell)+O(s/h^3)`$. The leading bit selects a half. Each of the $R$ rows on either side has $F$ common columns containing the **same** string on both sides and $`GB/2`$ private columns. Pair the private columns on the two sides in blocks of $B$ as before. The three independently chosen strings are the common $W$ bits $w$, and two private strings of $`U/2`$ bits. Setting all remaining positions to zero gives $`2^{W+U}`$ distinct tables.

Make both column sets closed under bitwise complement of the column address, using distinct complementary pairs. This is possible since $F$ is even and $G$ is eventually even if needed by increasing it by one. Make that rounding whenever $`GB/2`$ is odd. It adds at most $`RB`$ bits, absorbed by the stated errors. Take $`\lceil\log(F+GB/2)\rceil`$ column coordinates after rounding. Require every spare coordinate to equal the first row bit on the support. The number of active address bits excluding the selector is still $`\log s+O(\log\log s)\lt m-1`$. Thus each other address coordinate bisects the common data and each private string, either by the row labels, by the complementary column pairs or by the spare-coordinate constraint.

The gate count for a table with at least $T$ private dictionary hits is at most

```math
(W+U-T(B-d))/d+O(s/h^2)\le s .
```

Indeed represent the common part once by ordinary pieces of length at most $d$ within each row, using column indicators independent of the leading bit. Use the paid indicators of [the packing](reject.md#paying-for-the-dictionary-and-all-remaining-bits) for the private part, including the leading bit in its column tests. OR the two contributions before masking each row and apply the spare-coordinate check. All ordinary libraries cost $`O((F+GB)^2 B^3 2^d)`$ or less, which is $`O(s/h^2)`$ since $`F+GB=O(h^4)`$. The number of rounding and mask operations is $`O(R+m)`$. The same saving $`T(B-d)\ge40s\ell`$ applies. This holds also at the smallest $`\delta`$ here.

Without any dictionary hits one can always pack all $`W+U`$ independent bits ordinarily, costing at most $`(W+U)/d+O(s/h^2)\le s+40s\ell/h`$. Likewise each leading half costs at most $`(W+U/2)/d+O(s/h^2)\le(1-\delta/2)s+40s\ell/h`$. Any other one-coordinate half costs at most $`(W+U)/(2d)+O(s/h^2)\le s/2+20s\ell/h`$. To see this, keep the available rows and the prescribed columns. For a fixed spare bit use only the rows with the corresponding first bit. The common entries are still paid once. The selected positions in each row have fixed addresses so ordinary pieces may skip unused positions. All their pattern indicators are computed on the remaining bits. There are at most polynomially many in $h$ different pieces before multiplying by $`2^d`$, bounded by the same library estimate. On fixing a row bit the remaining row labels distinguish all retained rows, and the equality mask uses the fixed value if needed.

## Choosing one common string and one local response

For independent uniform payloads, the full table carries $`W+U`$ independent bits, either leading half carries $`W+U/2`$ and every other coordinate half carries $`(W+U)/2`$. These are uniform images, with the duplicated common positions counting only once. By (3) exclude all words on which any of these costs is at most its respective base

```math
s,\qquad (1-\delta/2)s,\qquad s/2
```

plus $`s\ell/(4h)`$. The total excluded fraction is at most $`2^{-s\ell/4+O(s)}`$ including the union over coordinates. Each image has at least its base times $`h+\ell`$ bits up to $`O(s/h^2)`$, and the base is at least $`s/2`$.

Fix $w$ with no larger excluded fraction among its pairs. The set of private strings giving permitted leading costs has density $`1-o(1)`$ and is identical on the two sides. Keep a largest class for the exact cost and the local test responses. Its density among all private strings is at least $`2^{-o(s\ell)}`$. This defines $X$. At least a $`1-o(1)`$ fraction of its square avoids every exclusion above. In particular these are genuine NO words with the indicated extra properties. There are also YES words in the square, including its entire diagonal.

## Quantitative loss and sharing

Apply the dictionary and matrix $`W_{\mathrm{test}}`$ of [the spectral argument](factor.md#a-matrix-equal-to-one-on-every-no-in-the-product) on the **private** product for fixed $w$. The full cost calculation above authorizes the same truncation. Since the blocks are balanced the bound before absorbing errors gives

```math
\log b(W_{\mathrm{test}})\le -U/4+N(B-d+7)+TB/2 .
```

All NO entries in this product have test value one. Set $`E=s\sqrt{\delta h\ell}`$. Eventually $`B\le1.01h`$, $`N\le 2\delta s`$, $`B-d+7\le 7\sqrt{h\ell/\delta}`$, and $`T\le7s\sqrt{\delta\ell/h}`$. Hence the two losses sum to at most $`18E`$. In particular $`T\lt N`$. The mass of the retained NO set in the full private product is at least $`2^{-o(s\ell)}`$. Every all-NO rectangle has mass at most $`b(W_{\mathrm{test}})^2`$ there. Pairing with the NO indicator on $`X\times X`$ padded by zeros gives the norm claim by (12). As $`E\le\delta sh/1000`$, these estimates imply (14) and its stated uniform constants.

In this same product every circuit of at most $s$ gates for any accepted pair retains at least $`2i-s`$ original gates on both restricted computations by [the gate overlap inequality](../tape-synth-split/shared.md#gates-shared-across-a-split). At the small end of $`\delta`$ this requires all but $`O(s\ell/h)`$ gates to survive on both sides. There are even distinct accepted pairs, since otherwise all unequal pairs would have a constant NO cover price by the two-color control. This localization leaves open the precise transition within $`O(s\ell/h)`$ gates of either edge.
