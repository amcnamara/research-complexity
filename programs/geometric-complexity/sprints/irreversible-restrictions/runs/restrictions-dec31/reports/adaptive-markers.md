# When the probes are chosen after the graph

**Supervisor adverse test · [signed](../../../../../OBLIGATIONS.md) · Open.** A single equivalent graph can make even an adaptively chosen list lose the entire nonlinear part of a smaller support on an open set. This concerns **final correction with the mixed readings fixed**. Changing the inputs of the old copy internally defeats the example for free.

The [checked prefix](../tickets/ir-check-lists/review.md) at `c1a800900120086390a9e19579d1fa20d8e64c04` addresses a specified spanning list. The [small-excess example](../tickets/ir-scalar-repair/slice.md) at `ea1ced1f92e5018cdc6cdf42065513df7b2a72cf` charges the cost of freezing the signals on a slice. I use its differentiation argument. Here the graph is chosen **before** selecting weights from the whole grid. The second construction also tests [differences of lists](balanced.md) at `37fdd6cf4531be66690d4f4fc518513fe0c49dbd`. None of these earlier reviews covers the following argument.

## Statement and cost

Let $G(m)$ be the minimum number of physical binary maxima computing the support $h_m$ of all binary singles and distinct pair products at every real price. Allow arbitrary shared signed affine maps, depth, fan-out and raw bypasses. The scaling limit removes biases and uniformly bounded absolute error. Start with any exact homogeneous graph of cost $M$. Write
```math
 k=\lceil2\log_2(m+1)\rceil,\quad n=m-k,\quad
 p=\lfloor n/2\rfloor,\quad b=\lceil p\log_2(m+1)\rceil .
```
Use $p$ retained labels $x$, the remaining retained labels $y$ and a binary register $Z$ with low bit $z$. Choose $d$ labels from $y$ and one further selector in $y$. Put $`D_d=d(d+1)/2`$. Each weight $`a\in\{0,\ldots,m\}^p`$ has center in the relative interior exposing the completions $`Z=a\cdot x`$, as at the square $`-(Z-a\cdot x)^2`$. Every retained word has a completion. Thus each ordinary derivative on child directions with zeros in all register prices computes $h_n$ simultaneously for all real child prices. The same is true at the zero base.

At each gate mix the base and probe operations, on the current two inputs, with one real coefficient per probe and the compensating base coefficient. This is [the gate rule](../tickets/ir-minority/mixture.md) at `8be8fb880225435466488cd68ab1913381ec0090`. Use one fixed combination for all child prices. Give the final repair all raw prices and every mixed signal, with arbitrary new computations and sharing, requiring only the scalar $h_n$. Its cost $R$ counts new maxima. There are two versions of the graph.

* **Ordinary sublists.** Add $`K=2D_d+4`$ maxima. Take any number of probes anywhere on the relative interiors above. If their coefficients sum to more than one, then $`R\ge G(d)`$. In particular every sublist of size at least two with unit coefficients fails the cheap final repair test below, regardless of the choice of weights.
* **Signed lists.** Fix a positive support budget $r$. Add $`K=2D_d+O(rb)`$ maxima. Now choose one center per used weight sufficiently near its square, allowing generic choices for the enlarged graph. Combine repetitions of the same center. For any choice of at most $r$ distinct weights and **arbitrary real coefficients**, either all probe coefficients vanish except possibly one in $[0,1]$, or $`R\ge G(d)`$. This includes cancelling pairs of lists with total probe weight zero. In the first case every linearization occurs at a comparison strict at one common probe, since the sum of strict coefficients must equal one. The restriction to one center per weight matters.

### What this rules out

Let $Q$ count all linearizations in the supplied graph including those in the new prefix. With all other slots charged, the proposed child costs $`M+K-Q+R`$. At $`M=G(m)`$ the net loss is $`Q-K-R`$. At a different starting cost subtract its excess over $G(m)$ as well. In the fixed-reading model the following obstruction applies even if the final repair is interleaved without changing any of its available signals.

Set $`d=\lfloor m/\log_2^{3/4}m\rfloor`$, $`T=m^2/\log_2 m`$ and in the signed version take $`r=o(m/\log_2^2 m)`$. Then $`K=o(T)`$ but in the indicated adverse cases the [reviewed counting bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives
```math
             R\ge G(d)=\Omega(m^2/\sqrt{\log m})=\omega(T).
```
In particular no such combination with $`Q=O(T)`$ pays for itself. This is a conditional statement about the range of the **actual** $Q$. A larger deletion budget may behave differently. The signed version permits $`r=O(m^{2/3})`$ but need not cover the largest lists in the prefix-preservation argument. Its overhead can exceed the $`m^{4/3}`$ nominal guarantee there. If a combination preserves every operation of this entire prefix at the base, it cannot meet the adverse condition in the theorem.

## The slice and the short construction

Write $`H(s)=\max(0,s)`$ and let $L$ be the positive part of the selector price. We will make a control $E$ identically zero on the parent. For each of the $D_d$ group prices $v_i$, pass to the old graph only
```math
                         H(v_i-E)-H(-v_i-E).                         \qquad (1)
```
Keep all other prices unchanged. Equation (1) equals $v_i$ on the whole parent. At every probe the selector and all group prices vanish. Indeed the words with $`x=0,Z=0`$ and arbitrary $y$ tie with the empty word. Taking zero, singletons and doubletons in $y$ proves the assertion. Both maxima of (1) therefore tie at every probe and at the base.

In child space set the selector price to one, allow group prices $v$ to vary, and zero all others. The target equals $`1+h_d(v)`$. Suppose the mixed control depends only on the selector on this slice and has value $`E\gt 0`$. Then for $`|v_i|\lt E`$ both hinge outputs in (1) vanish and the entire old copy receives a constant input. All mixed signals on this box are affine in $v$, including the raw slots. Differentiate a correct final repair at $`v=0`$ in every direction. Strict winners are free and ties use one shared maximum each. This gives one exact graph for $h_d$ costing at most $R$. No lower bound on the radius of the box is needed.

For the short construction write $`\beta=H(-w_z)`$, $`s=\min(L,\beta)`$ and $`E=H(s-L)`$. Use one comparison per minimum. At a probe $`w_z\lt0`$ because the word turning on just $z$ loses strictly to the empty word. The minimum passes $L$ strictly there. In the mixed execution the input to $\beta$ is zero, so its output is zero under every operation. The base minimum gives $`\min(L,0)=0`$. Thus for total probe coefficient $t$ we get $`s=tL`$ and $`E=H((t-1)L)`$, since this last hinge ties at all centers. This proves the first claim including its cost.

## Distinguishing signed combinations on the entire grid

Give a weight the integer label $`j=\sum_{i=1}^p(m+1)^{i-1}a_i`$. Choose a prime $`2^b\lt q\le2^{b+1}`$ by Bertrand's postulate. For every $`0\le j\lt 2^b`$ form a binary vector $B(j)$ consisting of the $b$ bits of $j$, followed by the $`b+1`$ bits of each least nonnegative residue $`j^i\bmod q`$ for $`2\le i\le r`$. Use a leading one in $`C(j)=(1,B(j))`$.

**Independence.** Any $`l\le r+1`$ distinct columns $C(j)$ are linearly independent over the reals. Combine the bits by place value and keep powers zero through $`l-1`$. The resulting integer square matrix reduces modulo $q$ to a Vandermonde matrix on distinct elements. Its determinant is nonzero modulo $q$, hence nonzero over the reals. This is ordinary interpolation. The role of bit expansion is to let a single strict choice transmit one entry.

**Preparing the controls.** Use only register and register-pair prices, with
```math
         \alpha=\tfrac12\sum_{i=1}^p (m+1)^{i-1} w_{x_i z},
         \qquad \beta=H(-w_z).
```
At the square they are $`j,1`$. Decode $b$ digits from the most significant down, starting at $u=\alpha$. At digit $i$ set
```math
 t_i=u-(2^i-1/2)\beta,\qquad
 z_i=\min(\beta,H(4t_i+\beta/2)),\qquad u\gets u-2^i z_i .
```
Take $`g=\min(\beta,\min_i H(4|t_i|-\beta/2))`$. If $`g\gt 0`$, every $z_i$ is zero or $\beta$, encoding some integer in range even on arbitrary parent inputs. On $`|\alpha-j\beta|\lt \beta/8`$ with positive $\beta$, these are exactly the digits of $j$ times $\beta$, and $`g\gt 0`$. Indeed each residual is within $\beta/8$ of its integer multiple, with at least $`3\beta/8`$ to each tested threshold. This gives the required neighborhoods before making any choices of probes.

The following fixed comparison circuit expands scaled digits into all scaled bits of $B(j)$ with $`O(rb)`$ comparisons. For scale $`c\gt 0`$ and digits $`x_i\in\{0,c\}`$ set $`v=\sum_i2^i x_i`$. Repeatedly form
```math
                   w=\sum_{i=0}^{b-1}2^i \min(v,qx_i).
```
Since $`0\le v\lt qc`$, this multiplies the old residue by the encoded integer, with scale $c$ unchanged. Extract the quotient of $`w/c`$ by $q$ in $b$ descending digits by the threshold rule above with scale $c$, thresholds $`(2^i q-1/2)c`$, subtracting $`2^i q`$ times each scaled digit. All residuals are integer multiples of $c$. The quotient is less than $`2^b`$. The remainder becomes the new $v$, whose bits follow by the ordinary rule on a copy in $`b+1`$ steps. All these are signed linear maps and binary comparisons. At scale zero with zero digits the output is zero. No division of inputs occurs. On arbitrary inputs every extracted digit stays in $`[0,c]`$ for nonnegative scale.

Use this expansion at scale $\beta$ on the decoded digits, calling the result $Z_i$ including the initial digits. Form
```math
               s=\min(L,g),\qquad Y_i=\min(L,\min(g,Z_i)).
```
At genuine parent inputs either $`s=0,Y=0`$ or $`Y=s B(j)`$ for one integer in range. This follows by the guard when $`g\gt 0`$ and by nonnegativity otherwise.

**A vanishing check.** Let $P(s,Y)$ be the same expansion from the initial $b$ coordinates of $Y$, at scale $s$. Set
```math
 E= H(-s)+H(s-L)+\sum_i \min(|Y_i|,|s-Y_i|)
                     +\sum_i |Y_i-P_i(s,Y)| .                         \qquad (2)
```
This is identically zero on genuine inputs, costs $`O(rb)`$ and needs no group price. Every internal gap in (2), including the expansion, ties at every probe because $L,s,Y$ vanish there. The entire check therefore runs unchanged on the mixed values. Even on arbitrary real inputs, $`E=0`$ implies $`0\le s\le L`$, each entry is zero or $s$, and for $`s\gt 0`$ the entries equal the scaled code of the integer in the first $b$ digits. In particular a nonintegral intermediate input in the expansion cannot cause a false acceptance.

All raw inputs of the register controls are zero on child directions. Every mixed operation of these controls yields zero there. At probe $j$ the outer minimum producing $s$ passes $L$ strictly. The one producing $Y_i$ passes $L$ strictly on a one bit and ties on a zero bit. The tied value on the current inputs is zero. Thus on the slice where $L=1$ the mixed readings satisfy exactly
```math
                      (s,Y)=\sum_j \lambda_j C(j).                   \qquad (3)
```
If (2) vanishes, (3) is zero or $`s C(j_*)`$ for some integer $`j_*`$, possibly even outside the weight grid. Apply independence to the support and that one additional integer. The zero case forces all coefficients zero. The other case forces one coefficient $s$ at $`j_*`$ and all others zero. Otherwise $`E\gt 0`$ and (1) proves the repair lower bound. This proof allows negative, arbitrarily large and arbitrarily close-to-cancelling coefficients. The open box may depend on them.

## First missing implication

The [strict record comparison](../../../SPRINT.md#the-test-at-a-hard-length) requires at least $`G(m)(1-f(n)/f(m))`$ net saving on one actual child. A sufficient target for each fixed degree $A$ is $`AkG(m)/m`$, or a fixed fraction of $G(m)$ at all large minima for the stronger iteration. No such estimate follows here. The inserted controls can all be discarded **before** the old copy, restoring the group prices by raw bypasses. That costs no comparison. The mixed old copy may still be wrong, but this particular obstruction disappears. Taking a single ordinary derivative of the old graph always gives the full child, with only that derivative's saving after charging the construction. Therefore a proof still has to bound the cost of an internal correction or a redesigned child at a genuine minimum. Neither the unrestricted rate for $G$ nor the separate two-lift rate for $V$ changes.

**Attribution and scope.** The slice and the use of tied checks build on the cited author constructions. The modular powers are a Vandermonde independence argument. The finite bit circuit and its use to test adaptively chosen mixtures are supervisor work, with priority open. The [earlier stability comparison](2026-12-31-161230-hour-one.md#review-prior-work-and-verification) still applies. The register depends on retained word bits and the actual graph sees real price inputs with raw bypasses. No disjoint stable Boolean block hypothesis is used.

**Verification.** [AdaptiveMarkers.lean](AdaptiveMarkers.lean) checks the prime choice, real independence after the bit rows have been combined, the cap and mixed minimum, and both behaviors of (1). Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. The decoding, global wiring, slice argument and growth estimates are hand proofs. [Exact tests](adaptive_checks.py) use a three-bit grid with three probes, three powers and one group coordinate. They check 2,016 ordinary inputs, 3,696 signed combinations and 3,304 detections, including 504 with zero total. The 153 maxima in this test implement the prefix alone. These checks do not certify minimality or the full proof. No independent review is claimed.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/AdaptiveMarkers.lean")
python3 -B "$d/adaptive_checks.py"
node graph/github_math.cjs "$d/adaptive-markers.md"
```
