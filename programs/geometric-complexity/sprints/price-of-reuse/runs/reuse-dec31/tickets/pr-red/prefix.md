# Escaping on one prefix costs fewer bits than erasing the addition

**RED · [faces](../../../../../../OBLIGATIONS.md) · author result.** For the signed permutation addition $Z$ of [the face test](faces.md), losing order $`\log\log n`$ bits is necessary and sufficient **in the worst case** to escape its two numerical ceilings on a single prefix of a signed principal projection. Erasing the entire addition costs order $`\log n`$. Here escape means some initial bodies permit a score above benchmark order. There is no assertion that every initial pair permits it. In the example both scores are cubic and the installation cost is cubic as well.

Throughout, $`D=n(n+1)/2`$. Start with any real lifts of $Q$ and $`Q+C_n`$ in the [full model](../../../../SPRINT.md). Append $Z$ on each side at cost $L$ per side, $`L=O(D\log D)`$. Use the scale $M$ of [section 1](faces.md) covering the elementary readings on both bodies **before** this last addition. Keep all crosses.

## 1. A ceiling even when only the exceptional data change

Take any common exposed face with a signed principal projection onto $`C_k`$. This reads the edges on retained sign labels, allowing sign changes and a choice of reference. Take one register layout, one price tree with one price per node and one fixed prefix up to a register stage. Allow arbitrary presentations, all sibling masks and payloads at that stage, all valid original witnesses and splits, and all choices of terminal columns. The result even holds without requiring positive witnesses. Set $`d=2\lfloor k/6\rfloor`$, $`r=\lceil\log_2(d+1)\rceil`$, $`m=\lfloor k/3\rfloor`$, with the ordinary register of $r$ bits.

By [section 4 of the face test](faces.md) there are at most $`O(4^{n-k})`$ exceptional sign labels in a set $J$. Assume at least two bits of the current register avoid $J$. Let $j$ be the number of exceptional **data** labels. On every finite list of these comparisons,

```math
                E(A)\le 4(L+m2^j),\qquad P(A)\le 2(L+m2^j).         \qquad (13)
```

These are the reciprocal energy and packing of [the addition lemma](addition.md). The bounds are uniform over choices of the face, tree and prefix. Different trees' prices at the same node cannot be mixed in this argument.

To prove (13), fix the decompositions of all end points. Write $B$ for the whole loss table of $Z$, so $`0\le B\le A`$. On the sublist where $`2B_{ee}\ge A_{ee}`$ use the existing $L$ products from $Z$. This costs at most $`4L`$ and $`2L`$ in the respective ceilings.

On the residual sublist let $`c_e`$ be the sum of the current stage's payload coefficients through the start of comparison $e$ in its cumulative price, including the paying payload. The old loss is at most $`M c_e`$ by the common prefix. Thus $`0\lt A_{ee}\le 2 M c_e`$. Each residual end mask agrees with its start outside $J$, since any other change forces the order reversal of [section 2](faces.md).

Group this sublist by the starting payload and the start mask restricted to $J$. For two indices $e,f$ in such a group there are only two cases.

* Equal start masks give identical start prices. Hence $`c_e=c_f`$ and $`A_{ef}=A_{ff}`$.
* Otherwise the start mask of $e$ and the end mask of $f$ differ outside $J$. The same two-slot swap gives $`A_{ef}\ge M c_e`$ on this **cross**.

Consequently the product

```math
                 U_{ef}=c_e\,\frac{A_{ff}}{2c_f}
```

is dominated everywhere on the group and pays exactly half of each diagonal. Its zero extension is still dominated. This gives the remaining terms in (13) by the principal sublist rule. The division by $`c_f`$ matters when prices are on different scales.

In particular take $`n-k\le \tfrac12\log_2\log_2 n-C`$ for a sufficiently large absolute constant $C$. Then $`|J|\le r-2`$ eventually by [Kwan and Sauermann, Theorem 1.1](https://doi.org/10.1112/S0010437X25102789) as applied in [the face test](faces.md). Now $`m2^j=O(n^2)`$ and both ceilings have benchmark order. For a union of $p$ fixed prefixes meeting the two-register-bit condition, pay $L$ once and replace $`m2^j`$ by the sum of the corresponding terms over the $p$ prefixes. This need not stay small for large $p$. If a further common summand costs $h$ per side, (4) adds at most $h$ to each ceiling on the indicated comparisons.

## 2. Encode just the active register

Here is a different initial exposure for [the cubic example](escape.md). It uses many fewer spare bits. Use

```math
 R_0=\lceil\log_2(n+1)\rceil,\qquad
 b_0=\lceil\log_2(16(R_0+1)^2)\rceil,\qquad
 k=n-b_0,\qquad H=2^{b_0}-1.
```

Use the same $d,r,m$ on the retained bits. Choose the active register after a common prefix specified below. Represent its bits by $`x_{a_i}`$ for $`1\le i\le r`$. The last $`b_0`$ ambient bits encode just the number

```math
                     \sum_{i=1}^r w_i x_{a_i},\qquad w_i=2i+1.
```

In signed coordinates $`u\cdot z=0`$ is this equation with coefficient $`\sum_i w_i-H`$ on the reference, $`-w_i`$ on the active register and the usual ascending powers of two on the spare digits. All remaining coefficients vanish. Write $P_0$ for its support. Since $`\sum_i w_i=r(r+2)`$, the nonzero absolute coefficients are distinct positive integers below $`2n`$ for large $n$. In particular the reference magnitude is strictly between the largest spare weight and $H$.

Use exactly (6) of [the face test](faces.md), with these $u,H$ and with the corresponding base, perturbation vector and large multiplier. The target face has one completion for every retained word. On $Z$ the initial price has the following strict separations.

* If both labels lie in $`P_0`$, the main term is large and nonzero. The two nonzero perturbation digits separate all these slots by the argument of (6).
* For $`i\in P_0`$ and $`j\notin P_0`$, the only digit on a slot of scale $s$ is $`s u_i`$ in position $j$. These are nonzero and distinct because $`s\in\{\pm4,\pm8n\}`$ and the absolute coefficients are distinct and below $`2n`$.
* If neither label belongs to $`P_0`$, the score is zero.

Thus at the initial minimum every slot touching $`P_0`$ has a fixed rank. The zero slots still allow every permutation among themselves. In particular the projected addition has dimension at least $`\binom{k-r}{2}`$, by swapping opposite slots on each free retained edge.

## 3. Break the remaining relevant ties on a shared prefix

Choose a list of $`O(\log d)`$ masks on the data bank so the containment signatures of **all singletons and unordered pairs** are distinct. A signature records, at each mask, whether it contains the entire subset. Independent fair membership separates two distinct such subsets with probability at least $`1/4`$ per mask. Indeed a singleton inside a pair and two pairs with one common element each give probability $`1/4`$, and disjoint subsets give at least that much. A union bound with $`\lceil16\log_2(d+1)\rceil`$ masks suffices. Append two full masks to ensure at least two nonzero readings for every signature. Use a different earlier register for each mask in this prefix. There are $`t=\lfloor k/(3r)\rfloor`$ registers available, enough for this list and the active register.

Among the initially tied slots the only edges the active stage can read are data pairs and data-payload pairs. The earlier elementary prices separate **each** such slot from **every** other initially tied slot.

* On a data pair, its signed coefficient at a payload is one quarter of its containment indicator and twice that at closing. The closing signatures identify the pair.
* On data label $i$ and payload label $y$, the signed coefficient at the payload $y$ is minus one quarter of the singleton indicator for $i$, and zero at other payloads and at closing. The singleton signature and the position of the payload identify this edge.
* Each such sequence is nonzero at two or more stages. An edge involving an earlier register can be read at only one earlier stage, and the other unused edges give zero. Distinct signed scales on an identified edge are separated by any nonzero reading.

Here no complements are needed. The coefficient calculations follow by substituting $`x_i=(1-z_i)/2`$ in the bit display. Each first difference in the sequence fixes the slot order for all successive minima. In detail, any permutation still available with a reversed strict order can exchange those slots without changing preceding readings and improve that one. The face of surviving permutations is obtained by sorting within the previous ties at each step. Thus **every surviving point of the added face has the same value at every active reading**. It contributes zero to all crosses between siblings, irrespective of which later leaves supply the columns.

## 4. Keep the original switches through the prefix

Install the midpoint polytope of [the affine-source test](midpoints.md) for this face and layout. In the construction (7)–(11) of [the cubic example](escape.md), use the new completions at the initial face. Zero still completes to zero. Set $`q=\lfloor(d-1)/15\rfloor`$, $`N=q^3`$. Use the same feature banks, start and end masks, hit codes and payloads, now at the active stage. For the words $`c_0,c_y`$, set every earlier register to the corresponding count on that word's data. All their earlier readings are zero, and their active readings are unchanged. Keep later masks empty.

One correction is necessary for the vectors $`v_y`$ in (9). For a prefix mask at stage $h$, let $`a_{hy}`$ be the payload value on the uncorrected vector. It is independent of the payload label because the projected vector uses only data pairs. Its closing value is $`2a_{hy}`$. Let $`i_h,j_h`$ denote the two register bits of weights one and two at stage $h$. Replace

```math
           v_y\ \longmapsto\ v_y-\sum_h (a_{hy}/2) D_{i_h j_h}.    \qquad (14)
```

Here $`D_{ij}`$ is the displacement on the initial face projecting to the bit pair unit, formed from the completed pair and two singleton words. Its initial price is zero. This particular prefix pair has coefficient two in every payload of its own stage, four at closing and zero in all other stages. Thus the corrected vector ties at zero throughout the prefix, and the active readings are unchanged. The interval direction and both types of simplex vertex of (9) now tie at every prefix step. Whole cumulative prices preserve these ties.

Take $W$ to bound the oscillations of the active **first** payloads on the initial negative face of the background, including the midpoint addition. All chosen background points optimize the common prefix. Hence earlier terms contribute zero on every cross. Choose $`T=4N^2(1+W)`$, build the corrected interval and simplex, then install $Z$ last with $M$ covering all bodies so far. These choices precede the cumulative multipliers.

The nonnegative vertex checks (10) apply unchanged. Choose zero from the new interval and simplex at starts and the corrected $`v_y`$ from the simplex at end $y$. For the positive translated points take interval parameter one, with zero simplex point at starts and the corrected $`v_y+c_y-c_0`$ at ends. Use fixed terminal choices for all other factors. Thus the interval's lower inequality has multiplier one and pays one on every specified probe at the active first payload. The earlier multipliers on this interval vanish. Ordering the ties as consecutive start and end pairs supplies disjoint switches with their original witnesses. The corresponding negative simplex coordinate can pay the full unit demand. One column per end works at all prices.

By section 3 the permutation contribution is zero on the **whole** selected table. Formula (11) and both lower scores $`N/2`$ follow. The total budget remains $`s+4N+6+2g+2L`$ from (7) with $s$ the input size and $`g=O(D)`$. It fits the cap eventually on a hypothetical benchmark input, and it spends cubic order regardless. A point with the positive word simplex is an unconditional, expensive starting pair. The direct facet replacement still removes the switches at exponential cost. The same ordinary ceilings hold before this coded restriction. None of these cases yields a stronger bound on $`V(n)`$.

## Checks and limits

[Prefix.lean](Prefix.lean) checks the dominated product, exact diagonal fraction and two correction identities with trust zero in Lean 4.19.0. Only `propext`, `Classical.choice` and `Quot.sound` occur. [Exact controls](prefix.py) at $`n=2200`$ test 1,024 register words, 92 mixed digits, 1,012 two-label protected slots, 265,356 signatures, 71 prefix stages, 1,917 corrections and all 729 crosses for $`q=3`$ as a smaller bank choice. There are also 108 product controls. The geometry and asymptotic bounds are hand proofs using the stated external inputs. No independent review or priority claim.

A large loss of dimension in the added face is unnecessary. What matters here is fixing every direction **read by the chosen stage** while leaving enough room for the old columns. The lower bound in section 1 concerns a single prefix of a single tree on a principal projection. It does not extend by assertion to arbitrary affine projections, arbitrary pooling of individually small certificates, or every lower bound a redesigned lift might give.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-red
python3 -B "$d/prefix.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Prefix.lean")
```
