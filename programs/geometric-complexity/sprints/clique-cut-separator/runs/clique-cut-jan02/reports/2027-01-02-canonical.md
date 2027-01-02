# Fixed singleton frequencies on disjoint squares with unique unsigned encodings

**Supervisor candidate · clique-cut-jan02 · 2 January 2027 UTC · [transfer and pin](../../../../../OBLIGATIONS.md).** The [matching construction](2027-01-02-matching.md) lets singletons vary and uses signed fields on the larger grid. The [proper marginal construction](2027-01-02-proper.md) fixes singletons but changes many incident edges. Here the entire signed promise fits on a prescribed disjoint union of four-cycles. All second unsigned fields in the larger instance are zero, every edge is positive, the singletons are fixed and every proper number of slots admits consistent marginals with full support. Only constants, input bits and their complements are used. Two names of one small array become two distinct larger arrays agreeing on every designated tight-cut loss.

This is a test of where a separator must operate. Polynomial size, quasipolynomial size and the requested direct lower bound remain open. This construction makes no claim about the cost of recognizing a general input.

## Scope and parameters

Write $`d=\binom{3r}2`$, $`\nu(j)`$ for the binary population count and
$`T=d(4+7\nu(r)+\nu(r^2))`$. Use any sufficiently large $`R\ge 16T`$, with field width $W$ at $R$. The smaller unsigned width $b$ may be any positive integer at most $`W/4`$. In particular the [registered width](../../../MODEL.md#the-registered-test) at $r$ fits for $`R=16T=O(r^2\log r)`$. Prescribe any $4T$ vertex-disjoint four-cycles among the $3R$ labels. At most these edges change. Their maximum degree two is minimal for a nonconstant image with fixed total and fixed singletons, since a varying edge by itself changes the row sum of a degree-one endpoint.

The signs of the full promise are exact in both directions, including zero, all cancellations and the free gap. Every source bit can be read back from a single larger bit, up to complementation. Intersecting any separator for this slice with the affine substitution therefore gives a separator for the smaller grid at **no additional inequality cost**. The larger cube already supplies the original cube bounds. This applies to arbitrary real lifts with free equations and unbounded fibers. In the other direction a full larger separator serves the slice. Even an upper bound just on these slices at $R=16T$ would transfer at polynomial or quasipolynomial scale.

## The physical words

Use [the tight list and its kernel](2027-01-02-matching.md#the-tight-cuts-and-the-kernel) at `04b9610cfb05ceb03bec7b2130abf69ba5695325`. Let $C$ be the sum of the listed masks, using every filler completion. Its mass $M$ is the number of terms. There are markers selected on every designated cut, fillers on none, and copies of both signs of each of $3r+2$ variables. Set $`A=2^{2b+R^3}`$. The output is $`AC+\Delta`$, with no negative fields. Each designated cut is tight on $C$. Every other cut has homogeneous loss at least one there. Every pair has weight at least one.

For source entries $`Y_{ij}`$, data choices $`x_i`$ and two control choices $u,v$, use the polynomial from [the matching proof](2027-01-02-matching.md#independent-physical-edges)
```math
 P_Y=\sum_{i\lt j}Y_{ij}\bigl(2(1-u-v+uv)+r(u+v-1)(x_i+x_j)+r(r-1)x_ix_j\bigr).
```
Expand $r$ and $r^2$ into powers of two, keeping $r^2-r$ as a difference. Include the four terms of the first parenthesis. This gives $T$ terms of the form $`\pm 2^h Y_{ij}st`$, allowing either factor to be one. Subtracting the two source fields gives two terms $`\epsilon 2^h qst`$ per term, with $`\epsilon=\pm1`$ and $`0\le q\le L=2^b-1`$. Give each unsigned term two squares on fresh vertices, one a copy of the other. In each square the two left labels have choices $s,0$ and the two right labels $t,0$. Use a marker for a constant one and a filler for a constant zero. The $16T$ vertices leave enough labels to ensure both signs of every variable, two markers and at least $R+2$ fillers. All remaining labels can be fillers.

Start with the intended change on both squares, in the order just specified,
```math
                 \epsilon 2^h q
                   \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
```
Its row and column sums vanish. The cut sees $`\epsilon 2^h qst`$ per square. For each entry with a negative multiplier in this matrix do the following in the two copies.

* On the two original edges use the nonnegative change $`2^h(L-q)`$ instead. This adds $`2^h L`$ on each.
* On the two edges crossing between copies at the **same entry**, subtract the fixed amount $`2^h L`$ on each. These edges are outside the prescribed squares.

Each endpoint has its extra amount canceled exactly. Both crossed edges have the same endpoint choices as the two original edges. Thus all designated readings are preserved. The resulting $\Delta$ has zero row sums and reads $`2P_Y`$ on the designated cuts. The undisturbed entries and crossed edges are constants. On each variable edge the high digits of $AC$ are untouched because $`h\le 2\log_2 r+1`$. The inserted block consists of the bits of $q$ or of their complements. In particular even at zero decoded input there is no variable borrow. The crossed edges stay positive. The entries fit in $W$ bits by $`W=\Theta(R^7)`$ and $`\log_2 M=O(R)`$. Counts for $C$ use binomial coefficients over polynomially many nonfiller patterns. These constants, the bit positions and all equations with unit coefficients can be generated in polynomial bit work.

The total absolute change is at most $`2^{b+O(\log R)}`$. Hence no other cut becomes nonpositive. With one control selected, a negative edge is exposed on its two labels. For nonnegative arrays only the zero-control case can be negative, where the reading is twice $r(r-1)$ times the small homogeneous loss. Zero stays required by the next argument.

For genuine $Y$ pad each source atom with the two controls and fillers as in the matching proof, now multiplying the weights by $2r(r-1)$. This yields a genuine array $G$ with reading $`2P_Y`$. The vector $`\Delta-G`$ lies in the span of the listed masks. The same nonsingular minor argument bounds its basis coefficients by $`\left(\binom{3R}2\right)!\,2^{b+O(\log R)}\lt A`$ by expanding a determinant with one replaced column. Adding $AC$ absorbs all negative coefficients. Conversely, dividing the readings of every atom of a genuine image by two gives a positive decomposition of $`P_Y`$ into the same hit polynomials as in the [inverse argument](2027-01-02-matching.md#independent-physical-edges). The zeros at empty data with nonempty controls and at one data bit with one control bound the absolute slopes by one. The weighted square identity there forces every contributing data pair to come from an $r$-clique. Thus $Y$ is genuine. This also proves preservation of the gap.

## Why all shorter laws are available

Normalize by $AM$. The singleton probabilities are fixed. Write $`D_{ij}=\Delta_{ij}/(AM)`$ for the normalized pair change. Some changed edges involve individual fillers, so the filler symmetry used in the [earlier extension](2027-01-02-proper.md#a-single-shorter-law) cannot be assumed for this change.

First take the center alone. Delete a uniformly chosen position of a center mask. Every specified nonfiller pattern of size at most two now has probability at least $\alpha$ for some inverse polynomial $\alpha$ in $R$. For the empty pattern delete a lone marker. Two literals can be left by deleting a filler from a complementary pair or the missing opposite from a listed triple. Deleting a filler or one marker from the patterns with one or two markers or a marker and a literal supplies the other cases. Conditional filler completion is uniform. There are polynomially many patterns, their completion counts $`\binom f{R-j}`$ for $f$ fillers and $1\le j\le3$ differ by at most a polynomial factor, and a prescribed deletion costs a factor of at most $R$.

Consequently the same inclusion-exclusion adjustments on patterns of size at most two as in the earlier extension allow a component of weight $`\eta=\alpha/(100R^2)`$ of the uniform law on all $(R-1)$-sets. Indeed the residual change of each mass, singleton or pair is at most $\eta$. Each pattern adjustment has magnitude at most $`40R^2\eta`$. Filler symmetry determines the rest at the center.

Now put $n'=3R$, $a=R-1$ and $`p_j=\binom aj/\binom{n'}j`$. With respect to the uniform probability measure on $a$-sets $U$, add the following **signed density** to the center law,
```math
 \frac{R-2}{R\lambda}\sum_{\{i,j\}\subset U} D_{ij},
 \qquad \lambda=p_2-2p_3+p_4
     =p_2\frac{(n'-a)(n'-a-1)}{(n'-2)(n'-3)} .
```
Here $\lambda$ is bounded below by a positive constant for large $R$. The zero row sums give zero change of mass and of each singleton. Relative to any edge $e$, the sums of $D$ on edges meeting it in two, one or zero vertices are respectively $`D_e,-2D_e,D_e`$. Their contributions to its inclusion probability use $`p_2,p_3,p_4`$. This is exactly the required pair change $`(R-2)D_e/R`$. The density has absolute value below $\eta/2$ by the bound on $\Delta$. Uniform ordering gives the prescribed ordered pair law and retains a uniform component of weight at least $\eta/2$. Restricting gives consistent laws at all proper lengths. This is one affine formula on the entire image, of polynomial description and coefficient bit length. It makes no assertion that a smaller separator can charge these laws individually.

## What a response bound would measure

Suppose a polynomial separator exists at $R$. Choose any separating affine reading for each forbidden corner. Restrict its differences between required columns to pairs of **distinct canonical arrays** in this slice agreeing on all the designated losses. Conditional on [the response estimate](../tickets/cc-adversary/slots.md#statement) at `ab3707738a9c7303175a653134b6c06bdcc4baf1`, the rank of this table for the registered $b$ and $R=16T$ is at least
```math
       \Omega\left(\frac{2db}{(\log r)^3(\log\log r)^2}\right).
```
Indeed pull the readings back to the small grid. Equivalent names there map to the pairs just described, and deleting zero columns does not affect rank. This rank can still fit in the physical bit dimension. The [common auxiliary construction](../tickets/cc-adversary-sharing/common.md) collapses names of one array. It need not collapse different arrays with the same designated losses. In the other direction an affine restriction alone does not give a lower bound on the number of inequalities beyond the smaller price. No claim on direct $B$ or $V$ follows here.

[Exact tests](canonical_slice.py) check 4,032 canonical square readings and 10,153 shorter subsets with all pair changes. [Lean](CanonicalSlice.lean) checks the offset, row cancellation and two scalar identities in the density calculation at trust zero. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B canonical_slice.py` here and the [earlier Lean command](2027-01-02-proper.md#physical-costs-and-verification) with `CanonicalSlice.lean`. The general embedding and existence of the shorter law are hand proofs. The earlier independent dimension verdict covers a different statement. The stronger response estimate is under review. This slice has no independent verdict or priority claim.
