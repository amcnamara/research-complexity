# Common accepting words and recurrence of a fixed word

Use the [clocked construction](test.md) and the [circuit bound](pieces.md). A schedule draws one independent point per edge. Equivalently, give every absolute step an independent fair bit, shared across possible local queries at that step. Only the dedicated point-writing steps use the bits. These steps have data-independent indices, so the same schedule applies to every word. No machine looks ahead at those bits.

## A constraint lost by the two earlier counts

The [abstract extremizer at c3d2add0](../tape-source-mass/limit.md#matching-example) cannot itself be a mixture of these short path languages with the stipulated components. Consider one component on the parameters used there, $`S=2^{21}n^3`$, $n$ a power of two. Its large padding cylinder has one prescribed first bit. **Outside that cylinder** it contains at most $`2^{\mathrm{poly}(n)}`$ words, since the logarithms of the YES count, center count and number of local fillings are polynomial in $n$. Every donor is in the component.

For any actual schedule realizing that component, use the [full product before deletion](../tape-source-mass/local.md#why-a-partial-splice-suffices). A fixed schedule up to a deadline $`L=O(N)`$ can be clocked in at most $`N(L+1)\le N^3`$ states eventually. Keep only donors with first bit opposite the prescribed bit. These have original mass exactly $`1/2`$ by the first row marginal. Retain the **original** denominator in the projection count, so the good reference argument still works with exceptional mass $`2^{-128n}`$. In the notation of [the earlier budget](../tape-source-mass/mass.md), write $`k_0`$ for the maximum color size and $`B_0`$ for the total charge, to distinguish them from the block parameters here. We have $`k_0=\Theta(n^2\log n)`$, and $`B_0 k_0\le54 e N`$ with $`e=O(\sqrt{n k_0})`$. In particular $`B_0=o(N)`$.

At that reference, **all simultaneous choices** of compatible projections are accepted and give at least $`2^{N-B_0}`$ distinct words. Freeze the color containing the first position at its reference projection. This costs a factor at most $`2^{k_0}`$. The remaining $`2^{N-B_0-k_0}`$ or more words all avoid the cylinder, a contradiction for large $n$. This rules out each proposed component already at the first extra condition. It does not prove a quantitative recurrence theorem for different components.

## Whole blocks from different donors

Fix any reference donor polynomial $p$. Fix $h$ schedules arbitrarily, even after viewing the reference. Mark any $s$ blocks. For each marked block $i$ independently choose a donor polynomial $`q_i`$ of degree below $K$ subject to the following conditions.

* Its evaluations equal those of $p$ at both incident points in **each** of the $h$ schedules. Omit a missing edge.
* It agrees with $p$ at the first row of this block and the first row of the next block if present.

The extension has dimension two over $F$. These are consistent linear conditions costing at most $`4h+2`$ dimensions over $F$. Irrelevant slots can repeat an existing point or impose an extra agreement. For $`4h+2\le K`$ the simultaneous replacements therefore give at least

```math
N^{s(K-4h-2)}
\qquad (5)
```

distinct words. Each chosen polynomial is recoverable from its $`R\ge K`$ rows. All choices are accepted in all $h$ schedules.

There is also a literal path splice. For each fixed schedule use the run on donor $`q_i`$ for the entire marked block, from the normalized entry until the next normalized entry. The incoming stored point and the preceding scaled evaluation agree with the reference. The latter agrees because the donor on the whole path is $`q_i`$. The outgoing point and result agree as well. The flag, counter, cleared scratch, head, control and absolute step index match. The extra row conditions retain even the symbol visible just after the cursor enters the block or its successor, including pauses during the preceding comparison. At the end the marker is permanent. The donor pieces on a given block can be reused in all schedules with these agreements, with a separate timed path for each schedule.

For $`h\le K/16`$ and large $n$, take $`s=B`$. Then $`K-4h-2\ge K/2`$, $`R\lt2K`$ and $`nBR=N`$. The box has at least $`2^{N/4}`$ words. By [the catalogue bound](../tape-source-mass/mass.md#constants-and-the-time-implication), putting $`f=\lfloor\log_2 S\rfloor`$ and $`H=(2f+6)S+f+2`$ gives $`|Y|\le2^H\le2^{3N/64}`$. Thus **every pair** of schedules admits exponentially many common false words obtained by simultaneous donor substitutions.

[Common.lean](Common.lean) counts the fiber over the specified reference, the product and the catalogue subtraction. [Visits.lean](Visits.lean) specializes the additive records to both lists of extension evaluations and two base points, proving injectivity from the rows. `RepeatDonor.donorBox` takes the implications from equal words to equal rows and from matching records to membership as hypotheses. The tape argument above supplies them. Missing edges can be padded with arbitrary evaluations of the reference.

## Exact intersection for unrestricted words

For edge $i$ let $`d_i`$ be the degree of the product of the **distinct** minimal polynomials over $F$ of its $h$ sampled points. This is the size of the union of their Frobenius orbits. Each orbit has one or two elements. An unrestricted word is in bijection with the first polynomial and the successive differences $`p_{i+1}-p_i`$, all of degree below $R$. On an edge the difference must be divisible by that product, a condition leaving $`\max(0,R-d_i)`$ dimensions. Distinct factors are coprime, and the zero polynomial is always allowed. Hence the exact number accepted by all schedules is

```math
N^{R+\sum_i\max(0,R-d_i)}.
\qquad (6)
```

This includes arbitrary input hybrids. For example, when concatenating pieces of two words accepted on a schedule, each new seam must join two polynomials agreeing at its edge point. Agreement on unaltered edges alone cannot ensure that.

Since $`d_i\le2h`$, common NO words are guaranteed for every tuple whenever $`n(R+(B-1)\max(0,R-2h))\gt H`$. Conversely, draw $`h=R/2`$ independent schedules. Here $R$ is even. At each edge a point lies in $F$ with probability $`1/N`$. Two points belong to the same orbit with probability at most $`2/N^2`$. The probability of any such defect anywhere is at most

```math
(B-1)\left(\frac hN+\frac{h(h-1)}{N^2}\right)
\le \frac{1}{2n}+\frac{R}{4nN}\lt\frac1n.
```

Without a defect every $`d_i=R`$. Only globally equal pieces survive, all in $Y$ by [the one-piece circuit](pieces.md#assembling-the-table-and-taking-the-contrapositive). Thus the intersection typically loses **all** false words by $`R/2`$ schedules, despite the large common boxes for small tuples. This is a statement about repeating the same experiment, with each individual run charged its own clock.

## What can be chosen after seeing the coins

Write $`\rho=\max_{y\notin Y} p_y`$ for this machine. For a fixed word let $`u_i`$ be the fraction of points passing edge $i$ in [equation (1)](test.md#a-finite-probability-law).

* Two independent schedules accept that word jointly with probability $`p_y^2`$. If the word is chosen using the first schedule, possibly among its accepted NO hybrids, a fresh independent schedule still accepts it with conditional probability at most $`\rho`$ on the event that it is false.
* Choose a schedule by interleaving **whole edge draws** from the two runs. A predetermined choice, or one based on earlier draws before seeing either current point, has the original law. Even allowing a choice for each edge after seeing both entire schedules, the probability that **some** such interleaving accepts a fixed $y$ is exactly $`\prod_i(2u_i-u_i^2)\le(2/N)^{b(y)}`$. Both incident blocks must use the same selected point. The formula does not allow choosing individual bits within that point, changing the word after seeing both draws or switching work states at will.
* For a donor chosen independently of the coins, a fixed interval or mask and schedule-independent replacement law give unconditional probability at most $`\rho`$ of an accepted NO. For an adaptive choice among $`M_0`$ prescribed masks with a prescribed independent redraw law per mask, the bound becomes $`\min(1,M_0\rho)`$ by taking the union over potential experiments. The library and laws may depend on that donor. This also applies to adaptive intervals cutting through rows. All single intervals give $`M_0\le (N+1)^2`$. A coupling that inspects the seed to select the replacement **values** has a different premise.

A splice with unequal segment durations has no general entitlement to the two original local responses. For example, an additional one-step pause before a coin read shifts that read to the next absolute bit, which can differ. A deadline can also be lost by concatenating two longer parts of paths. In the [general argument](../tape-source-mass/local.md#timing-and-the-current-input-symbol) the clock, padding and timed switches constrain this. Here sweep lengths are fixed per row across all words and schedules. First and last blocks can have different durations from interior blocks, but every splice above substitutes at the **same block index** in the original time slots. Unused random-step bits do not realign a mismatched splice.

## Independent redraw on one interval

Take a prescribed suffix of $s$ whole blocks with $`1\le s\lt B`$ and fix the original donor. Take the same $h$ schedules as in (6). Redraw the suffix once and test the resulting word on all schedules.

1. Draw each block independently either from a fresh donor projected onto that block ($`D=K`$), or from uniform unconstrained bits ($`D=R`$). Use the same rule throughout. The polynomial coefficients of each block are uniform in $`F^D`$ by construction or interpolation. At edge $i$ entering a newly drawn block, the preceding polynomial is fixed conditional on earlier draws and has degree below $D$. The number of choices agreeing with it at the scheduled points is $`N^{\max(0,D-d_i)}`$. Thus the exact conditional probability of joint acceptance is

```math
N^{-\sum_{i\ \mathrm{entering\ the\ suffix}}\min(D,d_i)}.
\qquad (7)
```

  To lower bound the accepted NO probability, subtract at most $`2^H/N^{sD}`$ since all drawings are distinct as words. With a single schedule, each exponent contribution is one for a base point and two otherwise. With two schedules it can be as high as four, with conjugate points contributing only two together.
2. A single fresh donor for the **whole** suffix creates at most one unequal edge, hence always a YES word eventually. Marginal uniformity on individual blocks cannot replace the independence in (7).

**A scale check for this machine.** For one schedule and independent donors per block, set $`s=\lceil(H+1)/(n(K-2))\rceil`$. This is positive and less than $B$ eventually, since $`H\le3N/64`$ and $`n(K-2)B\gt N/4`$ for large $n$. It is $`O(n)`$ uniformly in the window. Indeed $`S\lt128n^2r`$, $`f\le4g`$ by [the earlier parameter estimates](../tape-source-mass/mass.md#constants-and-the-time-implication), and $`K=gr`$. Equation (7) gives at least $`N^{-2s}`$ before catalogue subtraction, which costs at most half this amount. Average over the schedule and interchange the two independent draws. Some **fixed** NO therefore has acceptance at least $`N^{-2s}/2`$. In combination with (3) this yields

```math
\Omega_\eta(n^{2-\eta})\le\log_2(1/\rho)\le O(n^2)
\qquad (0\lt\eta\lt1).
```

The upper estimate on $`\rho`$ is enough for the obstruction. The lower estimate confirms that the error is positive and lies well above the caps giving the earlier small-error time bounds.

## Replay

After [Rolling and Edges](test.md#what-has-been-checked), copy [Common.lean](Common.lean) and [Visits.lean](Visits.lean) to the same scratch directory and run

```sh
for module in Common Visits
do
  lean -j2 -t0 -DwarningAsError=true -o "$`module.olean" "`$module.lean" || exit 1
done
```

The seven axiom queries gave only `propext`, `Classical.choice` and `Quot.sound`. The application to the old extremizer, timed composition, exact counts (6) and (7) and their probabilistic consequences are by hand.

### Finite controls

Run `python3 -B controls.py` with standard Python 3. [The script](controls.py) uses a field of order 16 and its quadratic extension. These tiny grids test identities outside the admissible parameter window. They give no classification of circuit size or simulation of the tape clock.

* Reversing the quotient and extracting the low remainder agreed with long division for all 16 monic binary quartics and all 256 dividends of degree below eight.
* Four cosets of four points, four monomials and 256 evaluation points gave 4096 correct scaled evaluations, including nodes. Two nonzero differences with disjoint root sets of sizes two and three gave six ordered independent hits and zero shared-point hits. Permitting edgewise choice between the two sampled points gave twelve ordered hits.
* For all 65536 coefficient vectors of length four, the fibers over each observed value had the predicted cardinality at all six tested point lists. They include repeated and conjugate points, a mixed pair, and unrelated quadratic points.
* In two blocks of eight rows each, differences from the zero donor can vanish at both first rows and at two prescribed conjugate pairs. The 16 scalar multiples of their degree-six product gave 256 distinct common splices for the two prescribed schedules. Each of the 240 unequal pairs passed exactly six of 256 fresh points.
