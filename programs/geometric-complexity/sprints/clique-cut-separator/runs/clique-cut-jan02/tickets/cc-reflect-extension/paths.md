# One list before all label and slot choices

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** The two lists in the [moment collision](https://github.com/amcnamara/research-complexity/blob/3b39d10be21ed8f3940d6f9fa442eee835282831/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features/collision.md) admit a **common shifted Hamming payment** even when the adversary chooses the layout after the left readings. This includes all cross pairs between different layouts. Each left reading is a real signed sum of products of star signs. No cut questions are needed. The same statement holds after adding all signed names of the decoded examples. There is an important row restriction below.

## Quantifiers

Fix $r$, $`k=3r`$ and the [registered width](../../../../MODEL.md#the-registered-test) $`w=dJ`$ per unsigned field. Fix a maximum height $`h_*\ge2`$. Take the union of the following sets **on each side**.

* Use the [paired switches and triple](https://github.com/amcnamara/research-complexity/blob/4ad81628060c2548aa1f9b824088dc55ad30d8ed/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features/twins.md) at every feasible $`m\ge3`$ and $`2\le h\le h_*`$. Allow arbitrary relabelings and injections into the entire common slot pool. Write $`q=2r-1`$, $`L=r(r-1)`$, $A$ the first power of two at least $`128r^4`$, $`R=\lfloor w/(2\log_2 A)\rfloor-3`$, $`D=A^{R+1}`$, $`U=A^{R+2}`$ and $`\ell=w-(R+3)\log_2 A`$.
* With $Y$ as in (10) there, use $Y$ itself or $`2^\ell Y+T`$, where $T$ is an integral genuine array with total less than $`2^\ell`$. Include every permitted signed encoding of these arrays. All fits follow from the digit bounds in (10). The old common positive low field is included.
* The required side has an odd number of complete long paths in the original ring. The forbidden side has an even number, including zero. Genuineness on the first side follows from the [odd cycle identity](../cc-reflect/cycles.md#a-signed-relation-certifying-genuine-rows). On the second side the displayed coloring with split triple has homogeneous loss $`-L`$ before scaling. In the edge formula each coefficient has magnitude at most one, so adding $T$ preserves a strict negative loss.

There is a fixed list of size $`k^{O(h_*)}\mathrm{poly}(w)`$ with one common positive decrease for this entire rectangle. The total number of star products needed to span its left readings obeys the same bound. This is polynomial for fixed maximum height and quasipolynomial through logarithmic height. Taking $`h_*=\lfloor(\log_2 r)/32\rfloor`$ includes the whole collision regime. Neither the labels, placement, height, bits, residual $T$ nor a decomposition are inputs to the list.

## What a star can see

A star sees the full incident fields of a named label, including both sides of every cancellation. Subtract inside the star. For a promised array the unshifted entries are less than $`A^{R+3}\le2^\ell`$. Every star has a positive top entry in $Y$. Hence a maximum at least $`2^\ell`$ selects the shifted case, in which discard $`\ell`$ low bits of every decoded entry. Now read $Y$. Predicates may default to zero on malformed values.

The coefficient of $U$ comes only from $`P_p+\sum_i P_{pi}`$. It is $L$ on pin-variable pairs, zero on variable pairs, $`(r-1)(r-2)`$ on variable-filler pairs and greater than $L$ on pin-filler and filler pairs at feasible sizes. Thus precisely the variables have a single occurrence of $L$. In such a star the other variables are exactly its neighbors with zero top coefficient.

On a variable pair $`ij`$ the entry equals

```math
 2L((q-3)s_{ij}+d_i+d_j)+DL[i,j\in I],\qquad d_i=\sum_a s_{ia},
```

by [incidence conservation](../cc-reflect-features/twins.md#locality-of-the-varying-entries). Let $`e_i`$ count adjacent fixed edges, including a twin edge when present, before switch weights. The low digit divided by $`2L`$ equals

```math
                   2(q-3)[ij\text{ fixed}]+2e_i+2e_j.
```

It detects a fixed edge by comparison with $`2(q-3)`$, since $`e_i,e_j\le 2h+3`$ and $`q\ge2m(t+5h)+3`$ with $t$ the least odd integer at least $h$. A star can count its own $`e_i`$ and then recover $`e_j`$ by subtraction. At each switch digit the two selected pairs have digit $`2L(q-1)`$, and every other variable pair has digit at most $`4L`$, by the four private endpoints. No carry occurs.

Now mark a variable pair as horizontal precisely when

* it is fixed and its two fixed degrees differ, or
* it is nonfixed and some switch digit reaches $`2L(q-1)`$.

Indeed a private endpoint has fixed degree two, an original internal vertex three, a terminal $`2h+3`$ and an unused vertex zero. Twin edges join equal types. Each fixed horizontal outside link goes from a private endpoint to an original vertex. Other fixed horizontal edges are final links from an original internal vertex to a terminal. Every inactive switch reinforces only twin edges. This proves the rule at **one** endpoint. The horizontal edges are exactly two disjoint identical copies of the surviving subdivided graph.

## A scalar from local products

Index taps by all ordered tuples of distinct labels forming potential paths of odd length from seven through $`3h_*+1`$. Denote their number by $M$. Require terminal endpoints, no internal terminal and a horizontal edge at each step. Each vertex can test its type and its outgoing step in its own star. The tap $`u_i`$ is the conjunction of these $`O(h_*)`$ predicates. As a polynomial in their signs it expands into $`2^{O(h_*)}`$ products. Neither path existence as an extra oracle nor one tap summing over unknown vertices is used.

Write $`J(x)=\sum_{i=1}^M u_i(x)`$, a count distinct from the width parameter. Any counted path follows one original terminal-to-terminal route because internal vertices within a sheet have horizontal degree at most two. Completed short paths have length four. A completed long path has length $`3h+[h\text{ even}]`$, always odd and at least seven. Broken routes reach no second terminal. There are two orientations and two copies. Consequently

```math
 J(x)=4\sum_{j=1}^m\prod_{a=1}^h z_{ja},\qquad
 0\le J(x)\le B=4r .
```

Here $z$ denotes the hidden controls only for proving the identity. Required counts equal four modulo eight and forbidden counts equal zero modulo eight. For $`0\le j\le\lfloor B/8\rfloor`$ use

```math
                        f_j(x)=(J(x)-8j)^2-16.                 \qquad (4)
```

All these readings are nonnegative on every required word of the union. Each forbidden word has a reading equal to $`-16`$.

## Exact payment with physical costs

Use binary Boolean gates to compute the star tests and the tap conjunctions, with $g$ gates in all. Put $`H_u`$ for distance on the taps. By the [reverse demand identity](../cc-reflect-features/payment.md#pay-the-network-once), giving each tap one unit, $`H-H_u/P`$ costs $`2N+4g`$ nonnegative products. Here $P$ can be any integer at least every raw demand and at least $`\max(M,16)`$. In particular one may use $`16M2^g`$. Each gate internal to a star uses only star-local row indicators. Each gate combining predicates has row indicators expandable on the signs of a single tuple. Repeated input ports and all uses of shared predicates are charged.

Write $`X_0=J(x)`$ and $`Y_0=J(y)`$. With $`u=u_i(x)`$ and $`v=u_i(y)`$, four nonnegative products give

```math
 \begin{aligned}
 &u(B-X_0)(1-v)+u((1-v)Y_0)+(1-u)X_0v+(1-u)(v(B-Y_0))\\[0pt]
 &\hspace{30pt}= B(u-v)^2-(X_0-Y_0)(u-v).
 \end{aligned}
```

Sum over taps to get $`B H_u-(X_0-Y_0)^2`$. Choose $`j=Y_0/8`$ in (4) by a column indicator. Thus the full payment is

```math
 \left(H-\frac{H_u}{P}\right)+
 \frac{B H_u-(X_0-Y_0)^2+f_{Y_0/8}(x)}{BP}
             = H-\frac{16}{BP}.                              \qquad (5)
```

The count is at most $`2N+4g+4M+\lfloor B/8\rfloor+1`$. One more constant product gives any smaller positive decrease. There is no endpoint assertion here for changes of printing. All left factors are common, including those in (4). The additional signs needed to expand them are contained in products of the tests on at most two tuples, at most $`M^2 2^{O(h_*)}`$ in all besides the star and raw gate signs. Nonnegativity of the *sums* suffices on the specified required words.

All tuples can be generated in $`k^{O(h_*)}`$ operations on indices. Subtraction, digit extraction, counting and comparison in one star require only polynomially many bit operations in $`k,w`$. Thus $`g\le k^{O(h_*)}\mathrm{poly}(w)`$. Demands and the rational multipliers have $`O(g+\log(2MB))`$ bits. The signed expansions use dyadic denominators of $`O(h_*)`$ bits before the common multipliers. Counting and printing all descriptions, or evaluating one endpoint, takes polynomial work in the displayed resources. No randomized search for a layout occurs.

For a direct lift of this rectangle use $`2N`$ input inequalities, at most four graph inequalities per gate and the equation defining $J$. Add $`0\le J\le B`$ and $M$ variables $`p_i`$ with four inequalities each,

```math
           0\le p_i\le B u_i,\qquad J-B(1-u_i)\le p_i\le J.
```

At binary inputs each $`p_i=J u_i`$. Use the $`\lfloor B/8\rfloor+1`$ inequalities $`\sum_i p_i-16j J+64j^2\ge16`$. Coefficients take $`O(\log(2B))`$ bits. This paid lift accepts all designated rows and rejects all designated columns.

## What the collision still implies

Fix this list including all signs used in the expansions **before** applying the collision theorem. Its sign count is below $`\exp(\lfloor r^{1/8}\rfloor)`$ for sufficiently large $r$ throughout the stated logarithmic range. That theorem gives actual lists agreeing on every short joint law of those signs. Mixed moments through the same order agree even on the common left readings by expansion. Nevertheless (5) rules out a single forbidden word passing the [signed affine test](squares.md#what-must-fail-simultaneously), for every designated row set, even with unbounded signed weights. This evidence invalidates the proposed inference from those matching moments on the hard lists.

Extending the required side is substantive. Restoring the removed filler mask $C$ on an even example makes a genuine tie before padding and leaves the entire variable computation unchanged. Also take two disjoint rings sharing the pin, fillers and one triple, with enough variables and slots. Use the same $`3P_p-C`$ once. Make one complete long path per ring and leave each other segment incomplete. Either odd cycle absorbs $C$, so this is genuine. Yet $`J=8`$ and $`f_1=-16`$. The latter defect persists with the old low background and the correct filler subtraction. The common readings of (5) as printed are **invalid on the full required set**.

## Checks

[Paths.lean](Paths.lean) proves the four-product identity with all signs, its finite sum with the selected center, the integral layer gap and the neighbor subtraction. At trust zero the first three declarations use `propext`, `Classical.choice` and `Quot.sound`. The last omits choice. [paths.py](paths.py) uses the earlier bundle formulas with a compact pool of $`2mh`$ slots. It checks all 576 configurations at $`m=3`$, heights two and three, with one shuffled layout per configuration, random legal cancellations and alternating unshifted and positive low fields. It compares the entire horizontal graph with the original edge list. Counts at zero, four, eight and twelve are respectively 27, 27, 9, 1 and 343, 147, 21, 1. It also checks the restored mask and two odd components, and 141 finite residual payments. The driver receives the shift and uses adjacency to skip zero terms. The scale test, uniform tuple enumeration, graph proof, promises and total resource accounting are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
python3 -B "$d/paths.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Paths.lean")
```
