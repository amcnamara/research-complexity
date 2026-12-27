# Rank loss, corruption and the cost of choosing a test

Use [the law and model](law.md), with integer $`j\ge1`$ fixed first. This note gives two sufficient conditions for [the movement argument](movement.md) and matching strict **reverse** tests for its probability estimates. The reverse tests concern the step excluding patterns from positive words. They do not supply reductions deciding the source.

## Independent positions

Of $`h=8sn`$ indicated bits suppose at least $`r`$ rows of each affine map are independent. Fix one such subset per test in advance and sort it by physical position. Errors can be arbitrary changes at up to $`e`$ indicated bits, even chosen after observing the whole run. There are at most $`e`$ changes on the independent positions. Write

```math
r/(sn)\to R_0\in(0,8],\qquad
\limsup e/r\le\beta\lt1/2,\qquad
\log H\le(\lambda+o(1))sn,
```

where $`H`$ bounds the number of tests, originally $`\lambda=1`$. These are sufficient conditions with strict slack.

| Inequality | Conclusion outside probability $`2^{-\Omega(sn)}`$ |
| --- | --- |
| $`R_0(1-H_2(\beta))\gt\lambda+\sigma`$ | Every matching word has a negative certificate on the selected positions. Hence either $`D=\Omega(NS)`$ or at least $`\Omega(N/(sn^2))`$ matching calls are needed on a path of all matches. This excludes every fixed power saving in $`G_j`$ below $`N^{2\mu}`$. |
| $`R_0(1-H_2(\beta))\gt\lambda+2+2\sigma`$ | $`D=\Omega(NS)`$ at arbitrary call counts, even allowing up to a sufficiently small constant times $`S/s`$ further unrestricted calls. |

Here $`H_2(x)=-x\log x-(1-x)\log(1-x)`$ with the continuous endpoint convention. For the first line, the probability of any positive match is at most

```math
H |B| V(r,e)(2^{-r}+2^{-h-2}),\qquad
V(r,e)=\sum_{i=0}^{\min(e,r)}\binom ri .
```

Indeed every match with a positive word puts the selected affine value in the corresponding Hamming ball. The certificate uses the **actual** bits, because every positive projection has distance more than $`e`$ from the predicted bits. Use $`V(r,e)\le2^{rH_2(e/r)}`$ for $`e\le r/2`$, obtained by summing the binomial probabilities at parameter $`e/r`$. With (1) this gives the first exponent. The earlier certificate fee $`O(n)`$ per marked bit is $`O(sn^2)`$ per call. A small constant times $`N/(sn^2)`$ such calls still leaves a strict surplus in [the packet count](../tape-scale-queries/queries.md#consequence-for-a-small-total-catalogue). At that count the proposed bill is already $`\Omega(N^{2\mu}/n^2)`$.

For the second line choose a sufficiently small fixed $`\gamma\gt0`$ such that the inequality still holds with $`\beta+\gamma\lt1/2`$ in place of $`\beta`$. Formula (6) of [the grouping proof](movement.md#patterns-made-from-several-positives) now gives the stated exceptional probability, since $`(k+1)\sigma=2+2\sigma`$. All other steps of that proof use only the $`r`$ independent positions. This additional exclusion is how the proof avoids summing a certificate fee over all matching calls.

At $`\lambda=1`$ the following deductions hold simultaneously for every fixed degree, using $`\sigma\le1/4`$.

* With exact tests, rank strictly above $`(5/4)sn`$ by a fixed fraction of $`sn`$ suffices for the first line. The corresponding sufficient rank for arbitrary counts is above $`(7/2)sn`$ by a fixed fraction.
* At full rank, a quarter of all indicated positions may be corrupt in the first line, and an eighth in the second. Indeed $`8(1-H_2(1/4))\gt1.50`$ and $`8(1-H_2(1/8))\gt3.65`$.
* Even at rank $`6sn`$ the second line allows $`e=sn/2`$, a sixteenth of the original $`h`$ positions, since $`6(1-H_2(1/12))\gt3.51`$. These comparisons can all be made by integer powers as in [the replay](replay.py).

## Three kinds of leakage

**Extra options.** A choice among at most $`2^q`$ additional fixed descriptions per test adds at most $`q`$ to $`\log H`$. This includes a data-dependent additive output correction whose range is within a fixed subspace of dimension $`q`$, even if its coefficients are selected by a nonlinear function. Equally, a known linear perturbation of rank $`q`$ can just be absorbed in the affine map with at most $`q`$ loss of rank. Do not pay both charges for the same perturbation. For instance, with full rank, exact bits and the original menu, an extra fixed family indexed by $`4sn`$ bits still satisfies the arbitrary-count inequality.

**Exceptional calls.** An actual low-rank call may select or write arbitrary bits with no useful certificate. In the proof of (8) store its full projection labels at every incident packet. The price $`O(sn)`$ per incidence fits whenever such incidences number at most a sufficiently small constant times $`N/(sn)`$. In particular $`O(S/s)`$ such calls with sufficiently small constant work even if every one touches every packet. This permission can also cover arbitrary failures of the matching condition. Confining hypotheses to named queries suffices in the proof. Internal queries are reproduced directly.

**Unrestricted changes after observing the donor.** One can choose a different offset for every word and use the full-rank linear part to cancel its own value. Even with a precommitted menu there is a low-rank obstruction. Take any rank-$`sn`$ map to $`h`$ coordinates. Include every translate by a vector in its image. The $`2^{sn}`$ allowed tests now certify a match with the constant-zero **positive** query on every single input. With rank zero the one fixed zero map suffices. These examples invalidate an inference of a negative reply. A positive match alone does not certify an efficient decision.

## The old sweep columns really have the required rank

Use [the exact encoding of the previous columns](../tape-scale-sweeps/columns.md) at `27d683cd64dc816ce2ef80d255a8f4661ee46427`. Write $`v=2^{\lceil(\mu-\sigma)n\rceil+c}`$ with its fixed constant $`c`$, and use $`b`$ for the row width. For each column $`\ell`$, each group of $`v`$ consecutive field rows contributes the field element $`\sum_x y(x)x^\ell`$ over that group. This is binary linear in the raw input. It is onto the field because the group contains a nonzero $`x`$ at which one may vary $`y(x)`$ freely. For $`\ell=0`$ the weight is one everywhere. The groups are disjoint, so the independent rank exposed by the unit mask positions in this column equals

```math
L/v=\Theta(N^{3\sigma/2})\gt 8sn .
```

Choose any $`h`$ of those distinct positions per column. No bit at the initial zero mask is needed. There are only $`v\le2^{sn}`$ tests. This works for all the earlier fixed constants and does not use any sparsity of the groups in the theorem. Rank is on arbitrary raw tails. The **untranslated** polynomial source was specifically arranged to give only positive words in the old example. It would fail (4) for this very menu. Translation is what changes that conclusion on a new easy source.

## A matching limit for each pattern exclusion

Here is a converse to the two **exclusion** arguments with strict slack. Use any fixed positive integer $`p`$ of pieces. A pattern is formed by taking at most $`p`$ consecutive runs on the indicated coordinates in their physical order, each from a possibly different positive word. Let $`r/(sn)\to R_0\in(0,8]`$, $`e/r\to\beta\in[0,1/2)`$ and $`\lambda\ge0`$ be fixed. If

```math
R_0(1-H_2(\beta))\lt\lambda+p\sigma , \qquad (11)
```

then there is a fixed menu of at most $`2^{\lambda sn}`$ rank-$`r`$ tests such that **every raw tail** has a test value within $`e`$ changes of such a pattern. This holds on all $`h`$ indicated coordinates including the dependent ones. The menu can even have common positions and one common linear part.

For $`p=1`$ the pattern is a genuine positive projection, so the single-word exclusion cannot hold for **any** donor law on this side of the threshold. For $`p=k+1`$ this defeats the stronger exclusion in (6) even with just $`k+1`$ runs, well within the allowed $`s+1`$. A pattern using different words need not itself extend to a positive word. This is why the two conclusions differ. There is no claim at equality.

### Covering and splitting the positions

Take $`\beta'=\beta=0`$ when $`\beta=0`$. Otherwise choose $`0\lt\beta'\lt\beta`$ close enough that (11) still holds. Put $`q_0=1-H_2(\beta')`$. Blocks of length $`l`$ have a binary covering code of radius $`\lfloor\beta'l\rfloor`$ with log size at most $`q_0l+O(\log(l+2))`$. For positive $`l`$ take $`\lceil l2^l/V(l,\lfloor\beta'l\rfloor)\rceil`$ independent random centers. The expected number uncovered is at most $`2^l\exp(-l)\lt1`$. The stated log bound follows from the binomial term at the radius by Stirling's estimate for fixed positive $`\beta'`$, with the whole cube available at zero radius. Compare [Dantsin et al., Lemma 4, p. 74](https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math268_2007WS/DantsinEtal02TCS.pdf#page=6). Length zero needs just the empty word.

Take $`r_1=\lfloor r\lambda/(\lambda+p\sigma)\rfloor`$ active coordinates for menu offsets and $`r_2=r-r_1`$ active coordinates for the positive words. Divide the latter into $`p`$ consecutive segments with lengths differing by at most one. The common linear part of the tests copies $`r`$ distinct raw bits in order and gives zero on the other $`h-r`$ positions, at the end of the test. This has rank exactly $`r`$. On the first $`r_1`$ coordinates allow offsets from a covering code at radius $`\lfloor\beta'r_1\rfloor`$, zero elsewhere. There are at most $`2^{\lambda sn}`$ choices eventually by (11) when $`\lambda\gt0`$, and just one when $`\lambda=0`$. For each raw tail one of the offsets makes the resulting first part close to all zeros.

### Realizing the other centers inside the actual gate bound

We need each positive word to encode the centers for its own segment. The following version of [the previous packing construction](../tape-scale-stream/cut.md#an-identity-with-freedom-in-the-last-quarter) allows a whole **dictionary of block strings** in place of arbitrary shorter bit blocks. Set

```math
b_0=\lceil\log n\rceil,\quad A_0=2^{\lfloor\log s\rfloor-2b_0},\quad
G=\lfloor s/A_0\rfloor-4n,\quad
l=\left\lceil\frac{r_2}{p A_0G}\right\rceil,\quad
d=\lfloor\log s\rfloor-8b_0 .
```

Then $`A_0=\Theta(s/n^2)`$, $`G=\Theta(n^2)`$, $`A_0G\sim s`$ and $`l=\Theta(n)`$. The length-$`l`$ cover has at most $`2^d`$ strings eventually since

```math
\lim_{n\to\infty}\frac{q_0 l}{n}
=\frac{q_0 R_0\sigma}{\lambda+p\sigma}\lt\sigma,
\qquad d/n\to\sigma .
```

Use distinct high address ranges for the initial zero part, the $`p`$ segments and the final zero part. Inside each segment use $`A_0`$ rows and $`Gl`$ used columns per row. These need $`\log s+O_j(\log n)\lt a`$ bits of address including range selection. There is room for all $`h`$ queried positions, using the ranges in order. In a segment reserve its first required number of row-major used positions, fixing any spare address bits. In the two zero ranges reserve the needed counts arbitrarily. These choices define the common test positions once for all words.

For a single segment precompute all row and used column tests for at most $`2n(A_0+Gl)`$ gates. For each of the $`G`$ disjoint groups of $`l`$ columns prepare the indicator of each dictionary string by OR of its chosen column tests, at cost at most $`Gl2^d=O(s/n^5)`$. In each row OR one chosen indicator from each group, mask by the row and OR across rows. This costs at most $`A_0G+A_0`$ more gates. Restrict to the segment's range at cost $`O(n)`$. The slack $`s-A_0G\ge4nA_0`$ covers all overhead. Thus each segment separately admits arbitrary dictionary choices in its **own** $`s`$-gate word. That word is zero in the other ranges. No joint circuit for all segments is being assumed.

Pad each segment to $`A_0Gl`$ bits, round each length-$`l`$ block to a covering center and use the word so obtained on that segment. Extend the first and last runs through the corresponding zero ranges. For a single segment extend it through both ranges. The total number of mismatches is at most

```math
\beta'(r_1+pA_0Gl)\le\beta'(r+pA_0G)=\beta'(r+o(r)).
```

This is zero in the exact case and at most $`e`$ eventually otherwise. This proves (11). The converse concerns availability of matches, without any algorithm for choosing centers, finding circuits or deciding the source.
