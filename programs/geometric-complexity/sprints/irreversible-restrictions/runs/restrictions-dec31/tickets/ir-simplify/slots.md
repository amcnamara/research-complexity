# Almost every gate survives simultaneous slot fixing

**Author result for the signed circuit, unrestricted rate open.** On the [sprint target](../../../../SPRINT.md), a rule restricted to fixing slots can fail on **every** short exposure of one supplied graph. Even discarding all linear dependencies of the unmodified projected hinges, as a separate test, can fail. Yet a legal change to a few tied gates creates enough new dependencies to remove essentially everything. The graph below is deliberately larger than a minimum.

## Statement

Fix $`c\gt0`$. For all large $m$ there is one homogeneous circuit of size $M$ computing $`h_m`$ exactly, with

```math
 M\le m^{O_c(1)}(G(m)+1).
```

Count physical binary maxima, with arbitrary real linear maps, signs, depth, sharing and skips. If $G$ is polynomial the supplied family can be polynomial. Use **any** $`1\le k\le c\log_2 m`$, exposed face $F$ and linear projection $`P(F)=C_{m-k}`$. No genericity of the exposing price is needed. A translation can be handled by the known linear term in the price. Then the following hold.

* The number strict at the price is $`O(M/m^2)`$. The projected derivative has hinge functions spanning dimension at least $`M-O(M/m^2)`$ modulo linear functions of the child price.
* Fix any set of binary comparisons to either slot at all their consumers, simultaneously. This includes the strict choices of the derivative and may even override them. Feed $`P^\top u`$ and require the exact child scalar for every $u$. At most $`O(M/m^2)`$ comparisons can be so fixed. This also holds with additive corrections at any wires, provided all correction slopes in child coordinates lie in **one** subspace of dimension at most $`m\lfloor\log_2 m\rfloor`$. In particular a separately built additive scalar repair of $R$ maxima fits if $`R+1\le m\lfloor\log_2 m\rfloor`$. Pay $R$ in full. The bound concerns unchanged linear wiring between old signals apart from slot choices and those additions.
* A different simultaneous substitution is legal and costs at most $`O(M/m^2)`$ gates **remaining**. It can use one replacement maximum or retain an existing one.

The first two tests are separate. Linear compression **after** slot changes is among the redesigns allowed in the third test. Consequently this is a barrier to particular deletion arguments, with no counterexample to the sprint conjecture about minima.

## Color supports

Use the coloring and parameters $`s=m^2,b,K`$ from [the pattern lemma](colors.md). Class zero is blue. Classes $`1,\ldots,s`$ are red. Compute separately the support of each of the $`2^b`$ block patterns, then use trees of maxima to get the class supports $`B,a_1,\ldots,a_s`$ and $`A=\max_j a_j`$.

For a single pattern fix its bits in the score. Read the resulting outside singles, including the adjustments from mixed prices, and all outside pairs into a minimum homogeneous $`h_{m-b}`$ graph. Add the linear contribution of the fixed block, with its coefficient one. One such graph exists at cost at most $`G(m)`$ by the ordinary fixed-bit derivative. This is an existence argument in the physical cost model.

**Crucial property of this wiring.** Resolve the pattern graph in *any* way, even inconsistently with every input. The resulting raw linear slope has the prescribed fixed coordinates, some real outside singles, and mixed entries equal to the fixed bit times the corresponding outside single. Its mixed spin matrix, using the affine map of [the lemma](colors.md#applied-to-every-complete-child), is $`tv^\top`$ for the fixed spin pattern $t$ and some real $v$. No claim about its outside pair entries or membership in the hull is required. A resolution of the class trees always selects a pattern of that color.

## A simultaneous identity

Form

```math
 X=A-B,\qquad Y_j=\left[a_j-\max_{\ell\ne j}a_\ell\right]_+ .
```

At most one $`Y_j`$ is positive. Set $`C=2^b(G(m-b)+1)+s^2+2s`$, an upper bound on all comparisons outside the array below, including the final minimum. Indeed the class trees and the red tree together need $`2^b-2`$ comparisons. Computing the individual excluded maxima directly and taking the positive parts uses $`s(s-1)`$ more. The final minimum uses $`s-1`$ by negation. Take $`t=C`$ columns per row, reusing the letter $t$ henceforth for this count. Choose positive weights $`\mu_{ji}`$ summing to one in each row and centered offsets $`d_{ji}`$ with $`\sum_i\mu_{ji}d_{ji}=0`$. Define

```math
 J_{ji}=[X+d_{ji}Y_j]_+,\qquad S_j=\sum_i\mu_{ji}J_{ji},\qquad
 H=B+\min_{1\le r\le s}\ \sum_{j\ne r}\lambda_{rj} S_j,                  \qquad (3)
```

where each list $`(\lambda_{rj})_{j\ne r}`$ is positive with sum one. The same $`S_j`$ is shared at every use. By convexity each $`S_j\ge[X]_+`$, with equality whenever $`Y_j=0`$. Some omission therefore attains $`[X]_+`$, and $`H=\max(A,B)=h_m`$ on the whole space. In particular

```math
 st\le M\le st+C=(s+1)t.
```

The base values of **all** class supports agree at any admissible exposing price. Indeed every class has winners by [the exclusive vertices](colors.md#applied-to-every-complete-child). Thus every $`J_{ji}`$ ties. After differentiating and projecting, (3) still holds with the class supports of the projected class winners in place of the full supports. All other comparisons together number at most $C$.

## One choice of weights, even against a later projection

Use independent variables for all but the last weight of each probability list, filling in the last by subtraction from one. Use additional variables $`e_{ji}`$ and take $`d_{ji}=e_{ji}-\sum_p\mu_{jp}e_{jp}`$. Choose these finitely many variables algebraically independent over the field generated over the rationals by the old pattern circuits' coefficients. The field is countable, so successive choices in any specified open box are possible. Use positive weights as above and offsets nonzero, distinct within each row and arbitrarily small. These are open requirements, possible by picking small distinct $`e_{ji}`$ and avoiding equality of any one with their weighted mean. The required smallness is proved next. Neither the face nor the projection enters the coefficient field.

### Independence before any slot change

Here use the projected class supports. For each red class $j$ expose the exclusive red-blue edge in [the lemma](colors.md#applied-to-every-complete-child) with no interior projected words. At that price $`X=0`$, $`Y_j\gt0`$, all other $`Y_\ell=0`$. On a short segment crossing the tie, only these red and blue vertices compete. Their difference is nonzero, so $`X/Y_j`$ ranges over an interval about zero with $`Y_j`$ still positive.

There is a common lower bound on the interval radius at a given $m$. For fixed $F,k$ retain just the tuple of images of the finitely many words in $F$. Such tuples form a compact set. They lie in a product of child hulls, satisfy the closed linear realizability condition and hit each child vertex, a finite intersection of finite unions of closed conditions. These conditions suffice for equality of hulls. The two strict opposite endpoint signs, strict positivity of $`Y_j`$ along a chosen compact segment and a slightly smaller ratio interval persist on a neighborhood of each tuple by continuity. Take a finite subcover, then the minimum over the finitely many faces, sizes and rows. This argument does not bound coefficients of $P$ off the face. Choose the offsets inside that radius.

Any linear relation among all $`J_{ji}`$ on the child, restricted to the segment and divided by $`Y_j`$, gives a zero combination of $`[z+d_{ji}]_+`$ and $`[z]_+`$ on the interval, where $`z=X/Y_j`$. The latter term combines all other rows. Each nonzero distinct offset gives its own slope jump, forcing every coefficient of row $j$ to vanish. Repeat for each row. Thus the array has rank $`st`$. Passing modulo the $`D_{m-k}`$ raw linear functions loses at most that many dimensions, proving the first assertion.

### Joint slot changes, including signed reconvergence

Suppose two different rows have an array comparison fixed to the same slot type, either zero or the gap input. Other fixes anywhere are arbitrary. Allow the corrections in the statement, with finitely piecewise linear signals and common slope space $U$. For an independent repair circuit the direct gap-input rows and one linear output row span all its slopes by substitution, giving the stated $`R+1`$ allowance. In general all paid gates in the corrections must be subtracted from savings.

Take **all** parent words $x$ of $F$ mapping to child vertices, the set $T$ of [the lemma](colors.md#applied-to-every-complete-child). For each choose a full-dimensional open child region exposing that vertex with all surviving choices and correction pieces fixed. Such a region exists by finite refinement of its open winning cone. Resolve persistent ties consistently on the region. Freeze this one mask per word. Write $`Z_x`$ for the formal raw parent slope in that mask, setting the added signals to zero **after freezing**. This includes a single chosen omission $`r(x)`$ in (3). Each appearance of a shared label uses the same choice. By linear substitution in the mask,

```math
 P(Z_x-p_m(x))\in U,\qquad
 \mathrm{rank}\,[Z_x-p_m(x)]_{x\in T}
 \le D_m-D_{m-k}+\dim U\le mK.                                        \qquad (4)
```

Indeed all signed paths from added signals combine in $U$. A translation, if used, cancels in the difference. Brackets in (4) collect the displayed columns. We do not assert that the masks still occur after removing the added signals.

Now forget $P$ and $U$. Every minor of order $`mK+1`$ in (4) is a polynomial over the fixed coefficient field, since the words are binary and masks have been frozen. Its vanishing at the generic weights is a polynomial identity. Hence the rank bound persists under **every simultaneous specialization**, even when the originally chosen projections, words, corrections and masks depend on the generic coefficients. Only the original rank bound uses them. In particular no assumption that the same projection kills the specialized columns is made.

Specialize once as follows.

1. In both rows with a common forced slot, concentrate all their $`\mu`$ weight on one such comparison. Set every $e$ to zero.
2. For each omission $r$ concentrate its $`\lambda`$ list on one of those two rows different from $r$. This works for *every* omission that any frozen mask uses.

If the forced slot was zero, every specialized formal output is a blue slope. If it was the gap, it is a red slope since $`B+(A-B)=A`$. In the latter case cancellation uses exactly the same blue wire in both places. There is no assumption of positive signs inside the supplied pattern circuits.

Take the mixed spin **difference** map on the specialized columns of (4). Their span still has dimension at most $`mK`$. All specialized slopes have the factorization of the chosen color established above. Apply (1) of [the pattern lemma](colors.md) with this new space and with any opposite color. It supplies a word of $T$ whose mixed discrepancy cannot be in that span, a contradiction.

At most one row can have any forced zeros, and at most one row any forced gap inputs. Thus at most $`2t+C\le3M/s`$ gates can be fixed. This bound counts even disconnected comparisons, which may be fixed arbitrarily. It includes every genuine strict substitution. For successive ordinary restrictions without rewiring, composing the projections and accumulating slot choices gives the same test if the total label budget fits. The nested maximizing face is exposed in the original hull by taking each later pulled-back price with sufficiently small positive weight, successively on the finite vertex set. No losses from different paths are added.

## A legal simultaneous deletion at the same price

Keep the projected class derivatives. Set **all** $`Y_j`$ to zero by their tied zero slots. Then every $`J_{ji}`$ equals the very same $`[X]_+`$, independently of child price, and all the averages and the minimum equal it. Send a single copy to the readout. This costs one comparison if rebuilt, or one retained array entry. The total child cost is at most $`C+1`$. This works through persistent ties and uses the original signed skips at the class inputs. Equivalently strip the whole construction before differentiating. The saving here is real only relative to the supplied larger graph.

For the **slot-only** rule the fraction lost is at most $`3/m^2`$, before deducting any repairs. For every fixed $`A\ge4`$ the required fraction $`1-(1-k/m)^A`$ is at least $`k/m`$, and a fixed positive fraction also fails. The same failure holds for cubic, near cubic and the first diverging test in [equation (2)](../../../../SPRINT.md#the-test-at-a-hard-length), whose required losses are of order $`k/m`$. The **redesigned** child instead loses at least $`1-(C+1)/(st)`$ of this input circuit. This is why the construction says nothing adverse about the best reduction of a minimum. It does rule out recovering the rate solely from pure simultaneous slot choices in all supplied graphs, even if a polynomial promise is inherited. It gives no transfer to arbitrary two-lift representations.

## Verification

[Freeze.lean](Freeze.lean) proves the convex mean bound, the minimum over omissions given the common lower bound and one exceptional row, and the specialization step on a square polynomial minor at an algebraically independent tuple. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. Mask selection, the circuit-to-polynomial translation, geometry, rank by minors and asymptotics are hand proofs. See [the pattern lemma](colors.md) for the earlier formal boundary.

[checks.py](checks.py) uses exact rationals. It checks signed reconvergence, 3,125 input tuples for four red scores and one blue, and a twenty-column evaluation matrix of rank twenty falling to one after the common change. It checks the exceptional pattern calculation on sign-generated lines and planes in five coordinates up to sign flips. A four-column mixed minor with different omissions, offsets and nonbinary substitutes interpolates to $`-16`$ at the forced zero specialization. This tests polynomial substitution, not genericity of rational samples.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-simplify
python3 -B "$d/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Freeze.lean")
node graph/github_math.cjs "$d/slots.md"
```
