# A hard residual face shared by covers and graphs missing every wall

**Decision.** The residual intersection really can expose the whole correlation hull. This remains true with a simple paid aggregate near that face. The same expensive residual and the same exact sum identity on an arbitrarily large fraction of the height interval are compatible with missing **every** generic apex contact. The difference can persist inside an arbitrarily thin prescribed margin even while a single graph has exponentially many extra breaks. The price of the intersection on **globally exact** graphs remains open.

Use the graph, cost $s$, aggregate $P$, base $C$ and pyramid $K$ of [the common-face test](flags.md). At any cost write

```math
 Q(P)=P\cap(P+C-e),\qquad
 \Delta_P=h_P+h_C-h_{Q(P)}-h_K
```

when the intersection is nonempty. The defect is nonnegative by convexity. The [exact subtraction review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md#exact-subtraction) gives $`\Delta_P=0`$ identically exactly for covers. Equality of supports at one price is a weaker condition.

## 1. A normalization of any supplied graph

At any $`k\ge2`$, $`d=k(k+1)/2`$ and power of two $`M\ge2`$, there is a replacement of cost

```math
                    O(s+d\log(2d)+\log M)                                    \qquad (1)
```

with aggregate $A$ and residual $`D=Q(A)`$. It preserves coverage in both directions. If $`Q(P)`$ is nonempty then $`0\le\Delta_A\le\Delta_P`$ pointwise. Translate $A,D$ together so the unique top point of $A$ is zero. Use downward depth $t$, so $`A_t=\{z:(-t,z)\in A\}`$ and likewise for the other bodies. In section formulas identify $C$ with its horizontal copy. Put $`B=10d`$, $`W=\{z:\|z\|_1\le B\}`$. Then

```math
 \begin{aligned}
 A_t &= tW && (0\le t\le M),\\[0pt]
 D_t &= (t-1)W+C && (1\le t\le M),\\[0pt]
 (A+C)_t &= (D+K)_t && (0\le t\le M-1).
 \end{aligned}                                                               \qquad (2)
```

There is no $A$ above depth zero or $D$ above depth one. The top face $`D_1=C`$ costs at least $`(3/2)^k`$ inequalities by [C1](../../../../../../LITERATURE.md). At *each* depth $`1\le t\le M`$, exposing the negative of the first single on $`D_t`$ gives a translate of the face fixing that bit to zero. Indeed the ball factor gives a point. Thus even a single such residual section costs at least $`(3/2)^{k-1}`$, whereas $`A_t`$ has a lift with at most $`2d`$ inequalities from the signed coordinate vertices.

### Physical implementation

Write $`m=\|y\|_\infty`$. For $`b=B,2d`$ form

```math
 Y_b=b\sum_i y_i,\qquad
 R_b=Y_b+\max(a,bm)
     =\max\big(\{Y_b+a\}\cup\{Y_b\pm b y_i:1\le i\le d\}\big).
```

Use a chain starting with $`Y_b+a`$. Every listed form has nonnegative integer coefficients. Use doubling and addition for $`b y_i`$ and sums of prefixes and suffixes for the terms omitting $i$. All partial maximum polytopes have a unique top, and relative to it every slope lies in the cone $`\|z\|_1\le Bt`$ at depth $t$. Keep the smaller pyramid as a separate physical part. Write $`R=R_B`$ and $`Y=Y_B`$.

Replace each price coordinate $u$, including $a$, by two wires

```math
            X_u=\max(R+u,Y+3a),\qquad X_0=\max(R,Y+3a)
```

with shared second wire. Zero uses two copies of $`X_0`$. Add pairs componentwise. At a maximum of pairs $`(x,f),(y',g)`$ use $`(\max(x+g,y'+f),f+g)`$. Every old physical gate is represented just once, including discarded gates. Append a repeated-input maximum $`\max(MR,MR)`$ by doubling and one maximum. This proves (1). The repetition adds a polytope to the accounting sum. It supplies no new strict comparison.

Both slots at each input have top slope corresponding to $`Y+3a`$. After translation to that top, the extra slopes in $`X_u`$ lie in the specified cone. Indeed take the translated $R$ and shift by $`-2e+f_u`$ for the coordinate vector $`f_u`$, or by $`-2e`$ for $`X_0`$. These shifts belong to the cone, including $`f_a=e`$. Paired tops stay identical by induction, so both arms of a represented maximum have the same top. The cone contains all deviations through sums and convex hulls. The repeated-input maximum alone supplies the entire cone up to depth $M$ since its bottom is $`MW`$. Taking all other top points proves the first line of (2).

At depth $t$ the intersection has section $`A_t\cap(A_{t-1}+C)`$. For $`1\le t\le M`$ the second set lies in the first since $`C\subseteq W`$. This gives the second line. For $`0\le t\le M-1`$, every point of $`A+C`$ at depth $t$ belongs to $`D+e`$ by the second line at $`t+1`$. The other inclusion follows globally from $`D+K\subseteq A+C`$.

Let $n$ count gates before the final scaling and repetition. The remaining depth beyond $M$ is at most $`E=n2^n`$ since each earlier wire has first coordinates between zero and $`2^n`$. Given any $`0\lt\eta\lt1`$, take $`M\eta\ge E+1`$. Then $`M-1\ge(1-\eta)(M+E)`$. Thus the equality in (2) can cover at least a $`1-\eta`$ fraction of the full height interval of $`A+C`$, at cost $`O(s+d\log(2d)+\log(1/\eta))`$. Several graphs can use the same $M$ from a common size ceiling. The comparison uses translated depths, with no assertion about the fraction of supporting prices.

### Global defect and coverage

For the original wire $i$ let $`U_i`$ be its support. Define $`r_i=1`$ at inputs including zero and add the two counts at either type of gate, with repetitions. Globally the second slot is $`r_iX_0`$ and the first slot is at least $`U_i+r_iR`$, by induction using $`X_0\ge R`$. Both slots attain the indicated formulas with $R$ in place of $`X_0`$ throughout the region

```math
                              a\le 2dm.                                       \qquad (3)
```

Indeed $`\max(a,Bm)+u\ge3a`$ there for each coordinate $u$ and for zero. The inequalities are strict when $`m\gt0`$. This also holds for arbitrarily negative $a$ since $`u=a`$ then only requires $`Bm\ge2a`$.

Before the top translation, let $Z$ be the sum of the new auxiliary maximum polytopes and $`r_i`$ copies of the polytope of $R$ for each old maximum $i$. This is an accounting identity, requiring no copies of the circuits. The slot bounds show

```math
          P+Z\subseteq A,\qquad h_A=h_P+h_Z\ \text{on (3)},\qquad Q(P)+Z\subseteq D .
```

The last inclusion follows from both defining constraints. Thus $`\Delta_A\le\Delta_P`$ on (3). Outside (3) the smaller pyramid exposes its top. From any exposed point $p$ of $A$, $`p+c-e`$ belongs to $A$ for every $`c\in C`$ by moving in this one summand. It therefore belongs to $D$. As $`p+c\in D+e`$, the defect there is zero. This proves global nonincrease, and in particular preservation of exact coverage.

On every simple wall $`0\le a\le dm`$ with $`m\gt0`$. The auxiliary pyramid chains are locally linear off finitely many proper subspaces of that wall. Their nonzero vertex differences are horizontal or proportional to $`e\pm b f_i`$ with $`b\gt1`$, never parallel to $`H_x=e-c_x`$. The mask is strict, so locally all represented first slots have the original bends plus a linear form and all second slots are linear. If an old generic contact was missed, all old wire faces there were points. This holds on a relative neighborhood, hence still somewhere avoiding all new exceptional hyperplanes. Conversely a nonpoint face at a new generic contact persists on a relative neighborhood, since tied maximizing differences are parallel to $`H_x`$ and the finite strict gaps persist. Such a neighborhood intersects the old generic set away from auxiliary ties. This proves the reverse implication and preserves omission of every generic contact of any one wall. These arguments tolerate many witnesses at once and arbitrary shared suppliers of a last maximum. The [last-maximum control](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) concerns odd switches in a stronger model. No switch count is charged here.

## 2. A simultaneous adverse test

For any integer precision $`b_0\ge0`$, let $`\epsilon=2^{-b_0}`$. For any positive integer $j$ and height fraction as above, a single graph can satisfy (2) and

```math
 \begin{aligned}
 D+K &\subseteq A+C\subseteq D+K+\epsilon B_1,\\[0pt]
 \Delta_A(a,y)&=0\qquad\text{if }|a-h_C(y)|\ge \epsilon\|(a,y)\|_\infty ,
 \end{aligned}                                                               \qquad (4)
```

where $`B_1`$ is the full sum-norm unit ball. Yet all wires have point faces at **every generic simple contact of every word**, including weight zero and one. The graph can also have at least $`2^j-1`$ distinct bends across its wires along a single height line. The cost is

```math
            O\big((d+1)^2(b_0+1+\log(d+1))^2+j+\log(1/\eta)\big).
```

**Shear before normalization.** Use the [reviewed pair graph and displacement theorem](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md#one-graph-at-fixed-precision) at dyadic error $`\delta`$ given by $`b_0+\lceil\log_2(3(2d+1))\rceil`$ bits. Each physical wire uses at most two coordinates. Optionally append the [two-coordinate folds](../../../../TRANSFER.md#failure-test-for-b) on the height and the first horizontal coordinate. This adds to the aggregate and preserves either displacement by leaving the added summand fixed at its exposed point. A single shift in the pair theorem works for each vertex, and exposed points decompose into exposed summands.

Apply $`3T`$ to all slopes, where $`T(h,z)=(h,z+2h\mathbf1)`$. This costs only $`O(d)`$ input additions by substitution of $`3T^\top w`$ at price $`w=(a,y)`$. The vectors $`T^{-1}H_x=(1,-p(x)-2\mathbf1)`$ have full support, strictly more than two coordinates. Hence a nonzero difference at any wire cannot be parallel to $`H_x`$. Inputs and auxiliary additions create no bent wires. This proves the generic omission before normalization.

For clarity let $P$ now denote this sheared aggregate. At any nonzero $w$ use the pair theorem at $`T^\top w`$. For a displacement $u$ in the unit coordinate box use $`T^{-1}u/3`$ in the old box. Pairing with the old price gives $`w\cdot u/3`$. Also

```math
 \|T^\top w\|_\infty\le(2d+1)\|w\|_\infty,\qquad
 \|3T f_r\|_1\le3(2d+1)
```

for every coordinate $r$. For any exposed vertex $p$ this yields both of the following.

* There is a shift $z$ with $`\|z\|_1\le\epsilon`$ such that $`p+z+u\in P`$ for **all** $`w\cdot u\le0`$ in that box, including zero. It is the image of the original signed pivot shift.
* $`p+u\in P`$ without a shift whenever $`w\cdot u\le-\epsilon\|w\|_\infty`$ in the box.

For a coexposed $`c\in C`$, at least one of $`e-c,c-e`$ is inward. With the same shift, $`p+z+c`$ therefore belongs to $`Q(P)+K`$ by the definition of the intersection. Outside the open margin in (4) take $`z=0`$ using the second move. This proves $`0\le\Delta_P(w)\le\epsilon\|w\|_\infty`$ and exactness at the stated margins. At zero the support assertion is automatic. Section 1 transfers both defect statements to the normalized graph. The support bound is precisely the inclusion by separation. The two displacement claims themselves were used **before** normalization.

For the bend count fix $`y_1=c\gt0`$. The $j$ iterations of $`v\mapsto\min(2v,2c-2v)`$ on $`[0,c]`$ give $`2^j-1`$ interior breaks by subdivision into alternating full ramps. In the sheared inputs this interval is $`0\le a+2\sum_i y_i\le c`$, with harmless common scaling by three. It lies inside (3) since $`\sum_i y_i\ge c-(d-1)m`$. At least one positive wire bends at each break of a difference. Adding a convex offset in the first slot cannot remove a positive slope jump. All these bends therefore persist after normalization.

The graph misses contacts even at arbitrarily small *positive base margins*. For instance keep the sign pattern of the single prices selecting a prescribed word, with one magnitude tending to zero and the rest of magnitude one, and zero pair prices. Set $a$ to that word's score. Arbitrarily small relative perturbations within the simple wall avoid all the exceptional subspaces while preserving a positive gap tending to zero. For a fixed graph a missed generic contact makes $`h_A`$ linear in an ambient neighborhood, while $`h_K-h_C`$ has a positive hinge across the wall. Exact subtraction fails there by convexity. Neither (2) nor (4) justifies discarding that hinge.

## 3. The size of the missing lemma

Already with $`M=2`$, on globally exact normalized graphs of size $N$ the residual obeys

```math
                    (3/2)^k\le\mathrm{xc}(D)\le 4N+2^k .                     \qquad (5)
```

The upper bound uses two aggregate lifts and the simplex on the base words. Thus for any fixed $`0\lt\alpha\le1`$ a universal residual charge

```math
      \log_2(1+\mathrm{xc}(D))
            = O\big((\log_2(N+k))^{1/\alpha}\big)                              \qquad (6)
```

on that exact subclass is **equivalent** to $`L(k)\ge 2^{\Omega(k^\alpha)}`$. Indeed apply (6) to the normalization of a minimum cover and use (1) and the lower bound of (5). Conversely $`N\ge L(k)`$ and the upper bound of (5) give (6). In particular a polynomial charge already asks for the full exponential scale. Even an upper bound $`2^{o(k)}`$ for residuals of all polynomial-size exact normalized graphs on an unbounded sequence of dimensions would exclude a polynomial family there. The adverse test refutes this payment from the truncated identities and fixed-precision guarantees alone. It leaves open a payment using the exact global compatibility of the thin missing region.

## Evidence and scope

All project references use `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The [earlier masking argument](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/moves.md#why-the-two-unit-moves-have-different-quantifiers) supplies the paired slots. The two nested pyramids, simultaneous section formulas, pointwise defect comparison and full-support shear here are author deductions. The external lower estimate is [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). No consequence for a computational class follows from these tests.

[Caps.lean](Caps.lean) checks the normed-group section calculation from the sandwich hypotheses, the top identity and inclusion via the apex, and scalar estimates for the mask, shared slots, defect, shear and height fraction. All twelve reports use at most `propext`, `Classical.choice` and `Quot.sound`. The geometry of the graph, convexity arguments, use of the earlier displacement theorem and asymptotic costs are hand proofs. There is no independent verdict or claim of priority.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Caps.lean")
node graph/github_math.cjs "$d/flags.md" "$d/caps.md"
```
