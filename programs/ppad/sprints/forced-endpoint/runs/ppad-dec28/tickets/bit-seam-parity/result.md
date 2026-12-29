# Exact binary degree of the right signed threshold

**Candidate for [mass and alternative](../../../../../../OBLIGATIONS.md).** Let $n$ cap the number of positive full faces. Supply $t$ distinct full faces with addresses and signs, then allow $r$ adaptive seam label reads on the [fixed square](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md#observations-and-quantifiers). Let $Q$ be the **least power of two at least** $n$, including $`Q=1`$ for $`n=1`$. With $`U=\max(0,H-1-r)`$ and $`C=\lceil2U/3\rceil`$, the optimal worst-case degrees in the remaining labelled signed face indicators are

```math
 \boxed{\displaystyle d_2=\min\{2n-1-t,C,Q\},\qquad
 d_{\mathbb R}=\min\{2n-1-t,C\}.}
```

The target is **exact positivity** of the right signed count, including all cancellations. The real formula is [prior work in this run](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md). The extra binary ceiling is sharp. With no seam reads and $n$ a power of two, binary degree stays at $n$ through $`t=n-1`$. The first drop is at $`t=n`$. Over the reals every additional supplied face saves one degree. In general, with no reads, $`2n-Q`$ faces are necessary and sufficient for the first binary drop.

## What the reader sees

Use side $`H=9L`$ with $`8\mid L`$, $`L\ge128n`$, $`n\ge1`$, $`0\le t\le 2n-1`$ and $`r\ge0`$, all integers. The unit squares have the upper-left to lower-right diagonal. On the left exterior edge the colour is one up to and including height three and zero above. The rest of the exterior is two. The seam is the vertical midline. A triangle belongs to the half containing its interior. A full triangle has three different colours. The sign is positive for cyclic order $0,1,2$ counterclockwise and negative for the reverse. Every triangle has a separate Boolean indicator for each sign. Write $`R_+,R_-,L_+,L_-`$ for the corresponding counts on the two sides. The target bit is $`[D\gt0]`$ for $`D=R_+-R_-`$.

The reader knows the parameters and the supplied list. It must succeed for every legal list on every compatible grid. Count every access to a seam vertex colour, including preprocessing. The deterministic choice of a site can depend on all past replies. Each transcript allows a separate polynomial over the specified field in **all** remaining indicators. Degree counts distinct indicators in a monomial after multilinearization. Coefficients, support and reuse of replies are free. No other label, indicator, circuit or helper can be inspected to select a polynomial. The values away from the compatible grids are unconstrained. The two fields may use different readers. The upper bounds use the same consecutive reads. The lower bounds hold for each reader separately, with both degrees witnessed on one transcript of that reader.

## Refinement by signs and halves

A positive on the right or a negative on the left votes one. The other two cases vote zero. If the supplied faces give $u$ one votes, set

```math
 X=n-1-u,\qquad Y=n-1-(t-u),\qquad m=2n-1-t=X+Y+1 .
```

If either capacity is negative, both degrees are zero. Otherwise, **even fixing the four supplied counts by sign and half** and maximizing over valid addresses within that profile, the degrees are

```math
 d_2=\min\{C,J(X,Y)\},\qquad d_{\mathbb R}=\min\{C,m\}.
```

Here $`J(X,Y)`$ is one plus the largest $`x+y`$ for $`0\le x\le X`$, $`0\le y\le Y`$ with no common one bit in their binary expansions. This is the [Hopf–Stiefel value](pascal.md#pascal-rectangles). If $X$ and $Y$ have no common one, it equals $m$. Otherwise round $m$ down to a multiple of the power of two immediately above their highest common one bit.

For example take $`n=3`$, $`t=2`$ and $`U=4`$. If both supplied faces lie on the right, two positives leave degree three over either field. Changing one to negative gives binary degree two and real degree three. Two negatives again give degree three in both. If only the numbers by sign are fixed, every possible vote count remains attainable by choosing sides. The first pair of formulas therefore still holds for each feasible split by sign alone. If the actual positive count is also supplied, the same argument replaces the cap by that count, and the saturated lower examples remain available in the worst case.

## Proof

**Charge range.** Sum the cyclic colour increments in $`\{-1,0,1\}`$ counterclockwise. Each triangle contributes three times its sign, zero when nonfull. Shared edges cancel and the exterior contributes three. Thus $k$ positives entail $`k-1`$ negatives and $`1\le k\le n`$. The number of one votes is $`D+k-1`$ and of zero votes is $`k-D`$. Since the known list supplies $u$ and $`t-u`$ respectively,

```math
 -X\le D\le Y+1.
```

This proves the constant cases and includes inputs with fewer positives than the cap. The seam read upwards has total increment $`-3D`$. Read consecutive sites upwards from the bottom. Only the final gap of $`U+1`$ steps can vary. Its increment ranges between $`-(U+1)`$ and $`U+1`$ in one residue class modulo three. This restricts $D$ to an integer interval of width at most $`\lfloor 2(U+1)/3\rfloor=C`$. An empty or one-sided intersection with the charge range needs only a constant.

**Upper bounds.** Any crossing intersection has the form $`[-x,y+1]`$ with $`0\le x\le X`$, $`0\le y\le Y`$ and $`x+y+1\le C`$. On this transcript $D$ is an integer shift plus a signed sum of the remaining right indicators. Apply the [signed binomial construction](lift.md). It gives binary degree at most $`J(x,y)\le\min(C,J(X,Y))`$ and real degree at most $`x+y+1`$. This is an extension on the original coordinates. In particular the reduction in degree does not follow merely by dropping an even leading coefficient.

**A single cube attaining both.** Suppose $`w=\min(C,m)\gt0`$ and $`j=\min(C,J(X,Y))`$ in a nonconstant profile. By [Pascal descent](pascal.md#pascal-rectangles) there is a live pair in the rectangle with sum $`j-1`$. Enlarge it coordinatewise within the rectangle to $`(x,y)`$ with $`x+y=w-1`$. There is room since $`w\le m`$. Now $`J(x,y)=j`$ by inclusion of that live pair and the two upper bounds. A centred interval need not have this property.

Use the [placement lemma](placements.md) on $n$ positive and $`n-1`$ negative slots. Fix the $t$ supplied slots according to the profile, then fix another $`X-x`$ one votes and $`Y-y`$ zero votes. Their sum is $`m-w`$. A slot of either sign supports either vote. Give the reader precisely the prescribed $t$ addresses and signs before answering queries. The lemma keeps the full interval $`[-x,y+1]`$ on a single transcript with all $w$ remaining votes independent. The count is $`D=|v|-x`$. Every indicator pulls back to a constant or a literal of a vote, including the unused locations and opposite signs. Thus no leaf polynomial can reduce the [two cube degrees](pascal.md#from-one-face-to-a-symmetric-signed-test) of $j$ and $w$. This proves the profile formulas. It asserts worst-case addresses, with no lower bound for every individually specified geometric list.

**Maximizing over profiles.** The square $`0\le x,y\lt n`$ has maximum live sum $`Q-1`$. Hence $`d_2\le\min(C,m,Q)`$. For $`m\gt0`$ take a live pair of sum $`\min(m,Q)-1`$ and enlarge it inside that square to $`(X,Y)`$ of sum $`m-1`$. This is possible since $`m\le 2n-1`$. The deficits $`n-1-X`$ and $`n-1-Y`$ are nonnegative and add to $t$. Choose the supplied votes with those two counts, in any prescribed feasible split of signs. This profile simultaneously attains the two worst cases. When $`m=0`$ the list is exhaustive.

## What the comparison rules out

**Ordinary symmetric weights.** The full alternating test on the $w$ votes has nonzero real pairing, but its integer pairing is even if $`j\lt w`$. Instead sum the alternating tests over all $j$-sets with the other votes fixed to zero. This gives [integer weights](pascal.md#from-one-face-to-a-symmetric-signed-test) constant within each vote layer, annihilating real degree below $j$ with **odd** pairing. Pushing those weights onto the constructed grids preserves the test even for position-dependent polynomials. No integer weights killing all real degree through $j$ can pair oddly there. This sharpens the parity comparison on the prescribed threshold. The symmetry is among the free vote positions. It does not require a geometric symmetry of the whole square or give a mass lower bound on printed bits.

**Literal common-half agreement.** If all full faces must lie in a single half, $D$ is zero or one and gives that half directly in either field. One supplied face determines it. With no supplied face the exact degree is one if $`U\gt0`$ and zero otherwise. For the lower bound use the one-slot construction with cap one, which also satisfies any larger cap. Here values outside the agreement promise are free, including real values on mixed inputs. Binary parity gives a Boolean completion automatically. Requiring a Boolean real output on every mixed grid is a different condition studied in [the earlier range comparison](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/signed.md#transfer-to-fixed-full-triangles). A separate promise forbids opposite signs within either half. Then all votes agree. If $`D\gt0`$, the right has positives and the left has sum $`1-D\le0`$, so it can have only negatives or no full faces. For $`D\le0`$ exchange the sides. One supplied sign and side are decisive. The two promises are incomparable. With two positive faces on the right, placing the one negative there gives literal agreement with cancellation. Moving it to the left gives unanimity of votes across both halves. Both placements occur in the slot construction.

**Scales.** The [lower-bound circuits](placements.md#all-indicators-including-faces-away-from-the-seam) use $`O((n+p)p)`$ bounded fan-in gates for $`p=\lceil\log_2(H+1)\rceil`$, with wire names and supplied addresses charged separately. At $`L=\Theta(n^2)`$ the label cost is $`O(n\log(n+1))`$ gates and reading every seam site takes polynomially many calls. At $`L=4\cdot2^a`$ and $`n=\lfloor a/2\rfloor`$ for large $a$, the label cost is $`O(a^2)`$ gates. Polynomially many reads in that description length leave the original no-read degrees. A complete seam takes $`H-1`$ interior reads. These claims concern the stated observation model. They do not constrain unrestricted inspection or sharing inside the printed labelling circuit.

[Verification, sources and the next decision](evidence.md) give the coverage of the argument.
