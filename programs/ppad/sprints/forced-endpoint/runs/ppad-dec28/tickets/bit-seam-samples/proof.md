# Exact degree after adaptive seam samples

Let $H$ be the side length in unit edges. The grid has at most $n$ positive full triangles. Supply $t$ distinct full triangles with their signs, then allow $r$ adaptive seam vertex reads. Write $`U=\max(0,H-1-r)`$ for the number of interior seam sites that can remain unread after using the full budget on different sites.

**Theorem.** On the grids below the minimum worst-case real degree in labelled signed face indicators, for exact positivity of the signed count on the right, is

```math
\boxed{\displaystyle
d(n,t,r,H)=\min\left\{2n-1-t,\ \left\lceil\frac{2U}{3}\right\rceil\right\}.}
```

This holds for $`H=9L`$, $L$ divisible by eight, $`L\ge128n`$, $`n\ge1`$, $`0\le t\le2n-1`$, $`r\ge0`$, all integers. The construction uses the same exterior and literal midpoint cut as the [supplied-face result at revision 829773080](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/signed.md#transfer-to-fixed-full-triangles).

For $`f=2n-1-t\gt0`$ the full original degree $f$ survives while $`U\ge1+\lfloor3(f-1)/2\rfloor`$. In particular even a single unsampled interior vertex can keep the decision ambiguous. On the other hand, if both signs never occur together in either half, one supplied face suffices. The geometric and circuit details matter for the lower bound. [The earlier staircase family](#what-the-earlier-routing-would-reveal) with public slots loses one degree per read.

## Observations and quantifiers

Triangulate each unit square by the diagonal from upper left to lower right. The exterior colour at $`(0,y)`$ is one for $`y\le3`$ and zero above that. All other exterior vertices have colour two. The seam is $`x=W=H/2`$. Assign triangles by the half containing their interior. A full triangle has all three colours. Its sign is positive for cyclic order $0,1,2$ in counterclockwise traversal, negative for the reverse. Every triangle has two Boolean indicators, one per sign. A nonfull triangle contributes neither. Write $`D=R_+-R_-`$ for the signed count on the right. The required bit is $`[D\gt0]`$ on **every** input, including cancellation.

At fixed parameters the deterministic reader knows the geometry and the supplied addresses and signs. Any legal list is allowed, including the worst list for that reader. Only grids admitting the supplied faces are relevant. The reader obtains at most $r$ raw colours, one seam vertex per read. Each address can depend on all previous replies. Preprocessing using labels also counts. At each transcript the reader can choose an arbitrary real polynomial in the remaining signed indicators. There is no limit on coefficients, support or reuse of replies. Degree counts distinct indicators per monomial after multilinearization. The polynomial has no other input bits. In particular neither the labelling circuit nor a hidden encoding of the grid is available for choosing a leaf. The circuit bounds below describe which instances suffice. This is a model of observations, with no claim about the cost of inspecting a printed circuit.

## Upper bound

Around any triangle the cyclic increments of [the seam game](gaps.md) sum to three times its sign, taking sign zero on a nonfull face. Shared edges cancel. The exterior contributes three, so there are $`k-1`$ negative faces when there are $k$ positive ones. The outer arc of the right half contributes zero. Its seam runs downwards, giving $`D=-z(H)/3`$ for the lift starting at zero and reading the seam upwards.

If the list includes $a$ positives and $`t-a`$ negatives, the remaining right sum lies between $`-(n-1-t+a)`$ and $`n-a`$. Adding back the supplied contribution translates that interval. Its width is $`2n-1-t`$. Reading consecutive interior seam labels upwards from the bottom leaves one gap of $`U+1`$ steps. Its possible winding interval has width at most $`C(U)=\lceil 2U/3\rceil`$ by [gap arithmetic](gaps.md#gap-arithmetic). Intersect the two intervals and interpolate the threshold on the remaining integers. Substitution of the affine right sum gives the stated degree upper bound. This includes the cases of a complete seam or an exhaustive witness list.

## Lower bound strategy

Write $`b=\min(f,C(U))`$. If $`b=0`$ the upper bound suffices. Otherwise use $`2n-1`$ slots of fixed sign, $n$ positive followed by $`n-1`$ negative. Each slot has two possible physical faces, one strictly to each side of the seam. A positive face votes one on the right, a negative face votes one on the left. Thus

```math
D=\sum_i v_i-(n-1).
```

Before any queries, fix the first $`2n-1-b`$ votes to the alternating sequence starting with zero. Supply the first $t$ of those faces. The remaining $b$ votes are free. Their weight $j$ requires the winding $`D=j-\lfloor b/2\rfloor`$.

Run the [adaptive reply strategy](compact.md). It produces **one transcript** compatible with every required winding, even if the reader stops early. For each choice of the free votes, take a corresponding seam word. We show next how to realize this word with exactly the chosen faces. The locations of faces with a given slot and side will be independent of every other choice, of the reader and of all seam labels. The existence of these grids certifies the transcript, without presuming that different future replies could be made on the same completed input.

## Putting exactly those faces in place

Work with integer heights, reduced to colour $`(2+z)\bmod 3`$. A pulse starting at height $y$ on a column is the word $2,0,1,2$ for sign $`+1`$ or $2,1,0,2$ for sign $`-1`$, at successive sites from $y$ through $`y+3`$. It changes the lift by three times its sign. Unused sites have colour two.

1. Column one has just a negative pulse starting at height two. Column two repeats it. The left exterior lift is $`-1`$ through height three and $`-2`$ thereafter. Its differences from column one across horizontal and diagonal edges are at most one in absolute value. There is no full face in that strip. Repeating the pulse on column two also creates none.
2. Number slots from zero. Put $`y_i=6+3i`$. For a slot of sign $s$ placed on the left, add a pulse of sign $s$ at $`y_i`$ on column two. The unique full triangle is the upper right triangle in the cell with lower left corner $`(1,y_i+1)`$. Its counterclockwise order uses the pulse's middle edge upwards, so its sign is $s$.
3. For a slot on the right, put a pulse of sign $`-s`$ at $`y_i`$ on column $`H-1`$. This gives the lower left triangle of the cell $`(H-1,y_i+1)`$, with the middle edge used downwards. Its sign is again $s$. A pulse can give no other full face against a blank column. Consecutive pulse intervals share only a colour-two endpoint.

The lift on column two starts at zero and ends at $`-3+3(1-D)=-3D`$. The lift on column $`H-1`$ starts at zero and ends at the same value. Both are bounded in absolute value by $`3n`$ even with arbitrary ordering of the signs. The seam word has the same end heights and absolute value at most $`W-13n`$ by [the short completion lemma](compact.md). All three words change by at most one at a step.

### Filling the two wide strips

Here is an explicit formula for connecting two such words with no full triangles. Let their common top value be $T$ and the bottom value zero. Use the reference word $`R(y)=\mathop{\rm sign}(T)\min(y,|T|)`$. For a boundary lift $u$ with absolute value at most $a$, at horizontal distance $x$ from its column use

```math
F(x,y)=\min\bigl(\max(u(y),\min(R(y),x-a)),\ \max(R(y),a-x)\bigr).
```

At distance zero this gives $u$. At distance $`a+|T|`$ and beyond it gives $R$. Where $`u=R`$ it always gives that common value. In particular the bottom and top colours stay two. Each input to the minima and maxima changes by at most one along any grid edge, including a diagonal. This property is preserved by minima and maxima. Hence on each triangle at least two integer heights coincide. No triangle in the strip is full.

Apply the formula inwards from both bounding columns of each strip. The combined distance required is at most

```math
3n+(W-13n)+2(3n)=W-4n\le W-2.
```

The strips have widths $`W-2`$ and $`W-1`$. Join the two formulas at a common column already equal to $R$ on both sides. This proves the realization, including the literal halves, all boundary incidences and the absence of other full faces. [Strip.lean](Strip.lean) checks the formula and room inequalities.

## The remaining polynomial

On this single transcript every signed indicator is constant or a literal of one vote, even though the seam word can depend jointly on the votes. The target is a threshold at $`h=\lfloor b/2\rfloor+1`$. Its full multilinear coefficient is

```math
\sum_{i=0}^{b-h}(-1)^i\binom bi
=(-1)^{b-h}\binom{b-1}{b-h}\ne0.
```

This follows by inclusion-exclusion on zero votes and Pascal's identity, as in the [checked alternating coefficient](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/Signed.lean). Pullback to this vote cube cannot raise degree. This forces degree at least $b$ on the chosen leaf.

## Printed scales

Set $`p=\lceil\log_2(H+1)\rceil`$. For each completed instance the seam lift consists of $`O(n+p)`$ constant-slope runs by [the quota construction](compact.md). Store their endpoints, starting heights and slopes. The two pulse columns have $`O(n)`$ runs each. Comparing a height to each interval, adding or subtracting the offset for slopes of magnitude one, and selecting the value costs $`O(p)`$ bounded fan-in gates per interval. Signed heights fit in $`p+O(1)`$ bits. The strip comparisons and arithmetic, fixed boundary cases and reduction modulo three cost $`O(p)`$ more gates. For the latter, scan the magnitude bits with a constant-size remainder state and correct the sign. Thus the label circuit needs

```math
O((n+p)p)\ \text{gates},\qquad
O((n+p)p\log(n+p+1))\ \text{printed bits}.
```

These estimates include hardwired constants and wire names. The input also takes $`O(p)`$ bits for dimensions and $`O(tp)`$ for the supplied list. The circuits can be padded to a common budget. The bound is independent of the number of queries used to produce a transcript. A complete log of $r$ requests and replies would itself take $`O(rp)`$ bits. Only the number of reads and the remaining polynomial degree are measured.

* For $`L=\Theta(n^2)`$ the label circuit costs $`O(n\log(n+1))`$ gates. Even with no supplied faces, the first degree decrease needs all but $`O(n)`$ of the interior seam labels. Reading the complete seam takes polynomially many calls.
* For $`L=4\cdot2^m`$ and $`n=\lfloor m/2\rfloor`$ the side is exponential and $`O(m^2)`$ gates suffice. Every polynomial number of reads leaves the original degree $`2n-1-t`$ for large $m$. The formula covers exponentially many reads too. The result makes no claim that a low-cost circuit for a label also makes its chosen encoding hard to inspect.

## Controls

**Known neutral pairs.** One can fix $g$ additional disjoint pairs, each made of one positive and one negative face in the same half, and give their addresses and signs away before the $t$ other supplied faces. They can be placed in either half. If $`0\le g\lt n`$ and $`0\le t\le2(n-g)-1`$, the corresponding formula replaces $n$ by $`n-g`$. Subtract the pairs for the upper bound. For the lower bound reserve those slots in the construction. Each pair contributes one vote and zero right sum, so the remaining slots use the same proof at the reduced cap. The original width and height bounds suffice. Without any list of neutral pairs the theorem allows arbitrary cancellation.

**No opposite signs within a half.** Under this extra promise all votes agree. If $`D\gt0`$ the right has only positives and the left has no positives, since the left sum is $`1-D\le0`$. For $`D\le0`$ the roles reverse. One supplied face makes the residual degree zero. Without a supplied face $`R_+-L_-`$ already gives the bit. If any interior seam label remains unread, apply the theorem with cap one to force degree one in this restricted case. This distinguishes the threshold decision from requiring all faces to lie on a common side.

## What the earlier routing would reveal

For comparison use the [ordered subdivision of the earlier vote cube](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/signed.md#transfer-to-fixed-full-triangles), with a public pair of possible names per slot, and a fixed pairing of slots. Reserve names so all used ranks avoid the three ranks centred on $`L/2`$. There is room at both scales. Each original edge from $x$ to $y$ is subdivided through high rank $`3L/4+x`$ and low rank $`1+y`$. In the [Section 4.1 staircase and colouring](https://arxiv.org/pdf/2609.23879v3#page=21), vertical tracks are at abscissae $`9u+3`$ for used ranks $u$. Switches move at most three enlarged units sideways, so neither a vertical track nor a switch approaches the seam. Only straight horizontal crossings matter there.

The first segment crosses exactly for a left source, the middle one always crosses at a height determined by the source name, and the last crosses exactly for a right sink. Each crossing has a fixed two-colour trace on the seam at its height and one adjacent height. Candidate heights from distinct ranks are separated by at least nine. Hence each sampled colour is constant or depends on a single vote. Each unsupplied vote can be read at one known candidate height. On this family the optimal degree is exactly $`\max(0,2n-1-t-r)`$. Reading votes gives the upper bound. Fix $t$ supplied votes as in the original threshold cube. Multiplying each leaf polynomial by its path of at most $r$ literal tests and summing gives a polynomial for that cube of degree at most the leaf maximum plus $r$. Its threshold has degree $`2n-1-t`$, proving the converse. The grid constructed above avoids these public crossing locations by realizing many different votes at the same transcript.

[Verification, attribution and limits](checks.md) · [Gap game](gaps.md) · [Short circuit descriptions](compact.md)
