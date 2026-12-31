# Which simultaneous bypasses count at a bit restriction?

Fix one graph for [the unrestricted contact](restriction.md), both output names, the bit, side and center $c$. A bypass at a binary maximum redirects **all** uses to one selected input. First bypass every strict maximum to its winner at $c$. Also allow a fixed set of the tied maxima to be bypassed, one choice per physical gate, all at once. Retain any other tied maxima. After projecting apply the literal-zero, identical-input maximum and reachability rules of [the bit test](restriction.md#the-entire-set-of-centers). Charge all physical survivors including additions. Only the parity classes and required equality must be preserved. The old response on that boundary may change.

Write $`U_P,V_P`$ for the two wires in the **unprojected** graph with this complete list $P$ of bypasses. Its failure set in base prices is

```math
              E_P=\{y:U_P(h_d(y),y)\ne V_P(h_d(y),y)\}.
```

Consider the affine slice through the base price $`c_y`$ that fixes the $d$ discarded single and pair fields at their center values. Call this slice $`T_c`$.

**Exact local test.** The projected graph passes the residual contact if and only if

```math
                  c_y\notin\overline{E_P\cap T_c}.                         \qquad (13)
```

At a generic center in the relative interior one may remove $`T_c`$ from this formula. The generic set works simultaneously for **all** bypass lists of this graph. This criterion involves the closure of failures for the chosen **joint** change. Even a constant loss on the number of surviving gates would spoil the proposed iteration, so no enlargement is used.

## Proof

Center-compatible choices preserve the value of every wire at the center by induction. The new formal sets are subsets of the old, hence retain height purity. The apex direction is kept. On a sufficiently small ball around the center, the strict inequalities persist and all winning output terms belong to the original center winners. This is uniform on the ball by finiteness. For sliced perturbations the apex increments are exactly the smaller support on the free directions, including at ties. Thus any disagreement in the projected graph gives disagreement on a whole short ray in the slice. Conversely if the projected graph agrees everywhere required, on that ball the expansions into the center value and the directional response give equality throughout the sliced boundary. This proves (13).

For generic $c$, exclude all equalities between original formal output terms, including across outputs, whose hyperplanes do not contain the normal span in [equation (2)](restriction.md#the-entire-set-of-centers). All center-winning output terms have the same restriction to this span, including after any compatible bypasses. Split an arbitrary increment into an increment on that span matching the discarded fields and a projected increment. In the notation of (2), a discarded increment $(t,u)$ takes apex increment $et$, free single increments $-e u$, and zero free pair increments in the first component. Subtract it from the original increment for the second component. All retained words and the apex change by the same amount on the first component. Therefore in a neighborhood the required boundary condition on the second component is precisely the residual one. In both outputs the first component contributes the same scalar to all retained terms and cancels from the difference. Any local agreement on the slice now gives local agreement without the slice. No center perturbation changing an already chosen tied arm has been assumed.

## What this criterion rules out

* At the canonical center let $z$ be a discarded pair field with value zero. On a supplied pair use $`U+\max(0,z)`$ and $`\max(V,V+z)`$. Bypassing the second maximum to $V$ still gives contact in the slice. Arbitrarily close original boundary points with $`z\gt0`$ lose equality. This shows why the generic proviso matters for **a specified bypass**.
* Use instead a free single $z$ zero at the canonical center. With these same two expressions, bypassing either adjustment alone to its unadjusted value fails. Doing both together succeeds. In the other direction, give the first wire the larger of two separate copies of $`\max(0,z)`$ as its adjustment, keeping the second wire as above. Either copy can be replaced by zero. Removing both fails for positive $z$. These are tests of the quantifier, with no minimality claim.
* Every maximum in a true minimum must have **each arm necessary somewhere** on the full prescribed boundary. Otherwise one bypass would preserve the contact at lower cost. More precisely, after forcing either slot, a nonempty open set of base prices must give unequal outputs. This follows by continuity of the changed outputs. It gives neither a witness near every bit center nor a common price for different gates. Even when extra agreements make local preservation of values expensive, (13) tests only equality of the two **new** responses.

## A sufficient implication and its falsifier

Let $`\Delta_d`$ be the largest number of physical gates removed among **all size minimizers**, all choices of bit, side and center, and the lists satisfying (13) with the stated cleanup. This is an integer maximum even with a continuum of centers. Outcomes are in the finite set from zero through $J(d)$ and ordinary restriction is always available. It counts whole removed nodes once, including previously shared nodes rendered unreachable. Define $`r_d=\Delta_d/J(d)`$ for $`d\ge2`$. Then

```math
 J(d-1)\le J(d)-\Delta_d,\qquad
 \log J(n)\ge \log J(1)+\sum_{d=2}^n-\log(1-r_d)
             \ge \log J(1)+\sum_{d=2}^n r_d.                              \qquad (14)
```

Thus $`r_d\ge c d^{-1+\eta}`$ eventually suffices for the proposed growth. More generally a cumulative lower bound of order $`n^\eta`$ suffices, with no assumption that every dimension is good. Each step restarts from an actual minimum. No accounting across incompatible prices within one level is involved.

The missing statement is that for some minimum there is a large **joint** deletion whose failure set misses the center locally. A falsifier of the requested pointwise bound in this model must, for each proposed $`c,\eta`$, exhibit arbitrarily large lengths at which **every** minimum, bit, side, center and compatible bypass list losing that fraction has failures accumulating as in (13). A smaller gate count under another valid redesign could still bypass this test. An unrestricted falsifier independent of cleanup would be lengths with $`J(d-1)\gt (1-cd^{-1+\eta})J(d)`$ with the same quantifiers. None of the enlarged examples certifies this.

A polynomial upper bound on $J(n)$ along a sequence would force $`\sum_{d\le n,\ d\ge2}r_d=O(\log n)`$ on that sequence. In particular, for any fixed $`c,\eta\gt0`$, among dimensions from $n/2$ through $n$ at most $`O(n^{1-\eta}\log n)`$ could meet the pointwise gain. The remaining dimensions would resist **every** permitted choice. This is a consequence under the hypothetical upper bound only.

## Checks and scope

[Exact checks](local.py) cover 12,500 scalar chart identities and 324 checks of the joint bypass patterns. [Lean](Local.lean) checks the coordinate split, common scalar cancellation, equality on a positive ray via a nonzero step and the physical subtraction with no overhead. The local finite-neighborhood criterion, the simultaneous quantifiers and the asymptotic consequences are hand arguments. This concerns restrictions of supplied graphs only. No search for a witness or procedure for evaluating the target is used.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue-cuts
python3 -B "$d/local.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Local.lean")
node graph/github_math.cjs "$d/local.md"
```
