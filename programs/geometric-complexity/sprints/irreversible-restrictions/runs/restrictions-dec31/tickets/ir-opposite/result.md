# Opposite fixings can keep the same gates through all boundary tests on one side

ADVERSARY · [Signed obligation](../../../../../../OBLIGATIONS.md) · **Open** for unrestricted $G$ and $V$. Author results, pending review.

**Decision.** A minimum on the full price space must change many of its internal choices even on a single constant-output segment. Those changes can occur among the gates kept by both children. Even an optimum subject to all the tests in the one-bit promise below can lose only $`O(m)`$ net gates on either full child, allowing complete redesign. A separate control works on **all prices** at additive cost $`O(m)`$ above any supplied full graph. It controls strict slots and makes no optimality assertion.

| Question | Result and scope |
|---|---|
| What must change with the winning field and all pair prices fixed? | [Common execution, (5)–(9)](wall.md), `0e28cc08bf3cb6ec4893d0fe538f7e24df1ef560`. For polynomial size, actual sign reversals across approaches carry rank $`D_n-O(\log^2 n)`$. |
| What happens on **one** path? | [Grid count, (10)–(14)](paths.md), `9cbd81c137b24889981069e0e4bd7083b73a942f`. At fixed retained prices, a typical test of $k$ split labels reverses $`\Omega(kn)`$ independent strict slots if the strict count is polynomial. With varying pair prices one segment reverses rank $`\Omega(D_n)`$ in a polynomial graph. |
| Can that segment also change many distinct gates after excluding both strict sets? | [Separated probes, (15)–(16)](common.md), `8c7e16c2b3a1cc353ec07178d64f6efac437b894`. Yes under the stated budgets. At counting size and $`o(D_n)`$ exclusions one segment can combine almost full rank with order $`D_n\log n`$ strict oppositions. |
| Do those changes imply permanent savings? | The minimum on the following promise passes these one-bit tests for each designated $x$ with only linear slack over the smaller minimum. The unmet condition is global consistency for **other** winning words. |

## One bit, arbitrary independent fields

Use the [sprint model](../../../../SPRINT.md) and [price coordinates](wall.md#one-parent-and-one-actual-child) with $m=n+1$. Write $`L_x(a,J)=a\cdot x+J\cdot p(x)`$, $`A=h_n(a,J)`$, $`B=h_n(b,J)`$, $`H=\max(A,s+B)`$. The two fields are independent, the quadratic prices shared. Put

```math
 d=a-b,\quad u_i=[d_i]_+,\quad v_i=u_i-d_i,\quad
 U=\sum_i u_i,\quad P=\sum_i(u_i+v_i),\quad t=U-s.
```

Choose **any** list $X$ of retained words before the price is given. Require exact values on the union of these sets.

* $`s\le U-P`$ or $`s\ge U`$. These are both entire pointwise dominance regions, including open ambient neighborhoods of **all** the opposite strict fixing centers.
* $`s+B\ge A`$. This includes the entire equality surface with arbitrary prices, cancellations and ties.
* $`L_x(a,J)=A`$ for some $`x\in X`$. For such a first field and pair prices the whole response for **every** second field and offset is required. This includes both sides of the wall and all interior probes for each such unique $x$. It includes full neighborhoods of the tie centers used in the local test.

Write $`G_X`$ for the minimum in this modified problem, keeping all signs, affine maps, depth, skips, fan-out and redesign. All sets are homogeneous, so a bounded uniform absolute error on this promise again reduces to exact homogeneous evaluation by the ray limit. Then

```math
 G(n)+n+1\ \le\ G_X\ \le\ G(n)+3n+1+|X|. \qquad (17)
```

In particular the graph can be required to work for a linear-size list simultaneously. The promise is a counterexample to reasoning from **just** those tests and minimality on their union. It does not replace the all-price requirement in the sprint.

## Two affine majorants of a single cap

For each retained word set $`z_i=(1-x_i)u_i+x_i v_i`$, $`r_i=x_i u_i+(1-x_i)v_i`$ and $`z=\sum_i z_i=U-d\cdot x`$. Thus $`\sum_i r_i=P-z`$. The better of the two full scores for this same word is

```math
 L_x(b,J)+U-\min(z,t).
```

For any nonnegative list $w$ put $`C(w,t)=\min(0,t)+\sum_i\min(w_i,[t]_+)`$. Use the two functions

```math
 D_0(x)=C((z_i)_i,t),\qquad
 D_1(x)=t+z-P+C((r_i)_i,P-t).
```

Each is affine in the binary word. For example the clipped term for $`z_i`$ is $`(1-x_i)\min(u_i,[t]_+)+x_i\min(v_i,[t]_+)`$. The $x_i$ here specify coefficients of word scores. They are never unknown inputs to a comparison.

For $`t\ge0`$, the clipped sum majorizes $`\min(\sum w_i,t)`$. Either one summand reaches the cap or the sum is unchanged. For $`t\le0`$, $C$ equals $t$. Hence $`D_0\ge\min(z,t)`$ with equality when $`z\le t`$. Apply the same bound to the complement using

```math
 t+z-P+\min(P-z,P-t)=\min(z,t).
```

This gives the reverse range of equality for $`D_1`$, so

```math
 \min(D_0(x),D_1(x))=\min(z,t). \qquad (18)
```

At $`t\le0`$ both equal $t$ for every word. At $`t\ge P`$ both equal $z$ for every word. [Caps.lean](Caps.lean) checks the cap inequality, the indicated single-side equalities and (18) for arbitrary finite nonnegative lists with the stated totals.

### Minimum on the promise

Subtract $`D_1`$ in place of the cap in the score and take its support over retained words. This is one supplied smaller scalar on a changed single field and the original $J$, plus the constant term. It is everywhere a lower bound, exact whenever some second-side score attains $H$, and on both dominance regions. Indeed a maximizing second-side word has $`z\ge t`$. Take the maximum with $`L_x(a,J)`$ for the listed words. This proves correctness on the union.

All coefficients of this smaller call are obtained with $n$ positive parts for $u$, one for $`[P-t]_+`$ and two minima per bit. Use $`\min(0,q)=q-[q]_+`$ and $`\min(l,r)=l-[l-r]_+`$. The list costs one maximum per word. All remaining operations are linear and all uses share the same comparisons. This proves the upper bound in (17).

Every full word wins on some open subset of the dominance regions. Consequently the raw rows of a promise graph still have full joint rank. A kernel direction would have to give the same slope on every such subset. Vertex differences span by independence of singles and pairs. At either generic strict fixing the resolved rows on the normal space of dimension $`n+1`$ therefore require at least $`n+1`$ strict slots, as in [the child argument](wall.md#one-parent-and-one-actual-child). Ambient correctness near the center gives the all-price derivative child at cost at most the graph size less those slots. This proves the lower bound in (17).

For $`|X|=O(n)`$, every minimum on this domain thus retains at least $`G(n)-O(n)`$ common physical slots in the two direct derivatives. More importantly, **any** graph returned for the full smaller target costs at least $`G(n)`$. This caps the net saving at $`3n+1+|X|`$ after arbitrary rebuilding. The proof applies also if different descendants are constructed for different centers. No comparison savings are added across them.

### Where the promise first fails

Take $`n\ge2`$ and any $`x_*\notin X`$. Let $`w_i=2(x_*)_i-1`$, $`a=2w`$, $`b=w`$, $`J=0`$, $`s=U-\epsilon`$, $`0\lt\epsilon\lt1`$. Both fields choose $`x_*`$ uniquely. Here $`P=n`$, $`t=\epsilon`$ and $`P-t\gt1`$, so $`D_1=t`$ for **all** words. The returned scalar is $`s+B=A-\epsilon`$, since every listed first-side word loses at least two. The true scalar is $A$. The error occurs arbitrarily close to the equality surface. Interchanging the two fields and subtracting $s$ gives the other orientation of the test. This produces two different promises. Agreement on both whole winning sides in **one** graph is precisely what remains at issue.

## Exact control on all prices

Start with any supplied exact homogeneous parent graph. Write

```math
 L_x(b,J)+U-D_j(x)=c_j+L_x(f_j,J)
 \quad (j=0,1).
```

By (18) the identical parent scalar is obtained by feeding the graph $`(f_0,f_1,J,c_1-c_0)`$ and adding $`c_0`$. The input transformation costs at most $`5n+2`$ comparisons in total, sharing $u$ and using both clipped thresholds. For $`t\ge P`$ it feeds $`(a,a,J,0)`$ with no offset. For $`t\le0`$ it feeds $`(b,b,J,0)`$ with offset $s$. Thus at every strict fixing center in either cone **all old comparisons tie**, since their input is zero. In the child directions $`(v,v,K,0)`$ the two derivative graphs can simply use the identical old graph on $`(v,v,K,0)`$. The transformation can be dropped entirely. Starting with a minimum of size $M$, this gives a graph of size at most $`M+5n+2`$ with an explicit common child of size $M$. A further simplification could be much cheaper.

There is no lower-dimensional factorization of the scalar asserted here. For example when $`\max_i |d_i|\lt\min(t,P-t)`$, the two majorants are $z$ and $t$, so the transformed parent input is exactly the original one. This is a nonempty open region for $`n\ge3`$. In contrast with the [earlier register control](../ir-adversary/register.md) at `58909dc040ae9ef4f75420e75187e8502a796427`, both entire fixing cones for this split are covered. Other splits would need a new argument.

## Several splits in one graph

Choose a specified ordered set of $k$ split bits with $`m=n+k`$. At a step, **strict pointwise dominance** of one bit value means that it beats the other for every choice of the remaining bits. For a word of split values, require this successively in the given order after inserting the earlier values. This is an open set of prices given by finitely many strict inequalities. It includes all strictly dominant separable choices with no split-pair couplings and permits nonzero split-pair couplings as well. It need not include every price merely fixing the whole word jointly.

Apply the exact parent transformation to one split at a time, keeping the full number of input coordinates and transferring the accumulated linear-in-the-graph offset to the output. At a successful step the two score lists coincide, equal to the list after fixing that bit. The erased bit has zero single and zero interactions. It stays erased under later transformations since a zero difference gives zero clipped coefficients. Thus one graph works simultaneously for **every** split word on these open cones. It remains globally exact on arbitrary prices and costs at most $`k(5(m-1)+2)`$ extra maxima. On any such center exposing the full smaller problem, all old inputs vanish. The retained price directions with all split terms zero give the same child for every word. This uses actual single and pair coefficients throughout.

There is a matching **promise** version useful for testing redesign. Require the scalar on the union of the following regions for this ordered split set.

1. Any successive strict dominance as above, for all split words.
2. Any price where **some** maximizing word has every split bit one, including ties.
3. Any price where some word of an arbitrary prescribed list $Y$ of full words maximizes.

Use just the $`D_1`$ lower score at each step and drop the processed bit. This never exceeds the maximum over that bit for any fixed suffix. In region 1 it gives equality for every suffix at each stage. In region 2 the suffix of a maximizing all-ones split word remains maximizing at full value after every step, by the exact second-side equality. For region 3 compare the final result with each listed linear score. This uses one supplied smaller scalar and at most $`k(3(m-1)+1)+|Y|`$ further comparisons.

Conversely every full word wins on an ambient open set in region 1. For a given split word the normal space keeping all retained words tied has dimension $`D_m-D_n`$. The retained pair coefficients vanish and the retained singles are determined by the chosen split values and stars. There is a relatively open set of centers satisfying region 1 there, by using large strict split singles and then perturbing. At a generic such center at least $`D_m-D_n`$ slots are strict by the raw rank argument, and the derivative gives the full smaller scalar. Thus this promise minimum $`M_*`$ satisfies

```math
 G(n)+D_m-D_n\ \le\ M_*\ \le\ G(n)+k(3(m-1)+1)+|Y|. \qquad (19)
```

This extension does not assert that the promise includes the whole simultaneous singleton challenge in [the reinsertion test](paths.md#reinsertion-test-with-the-retained-prices-fixed). It tests all indicated fixing choices on one ordered set. For $k=1$ use the stronger closed regions of (17).

## Comparing with the required rate

The [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`G(n)=\Omega(D_n\log D_n)`$. Take $`1\le k=O(\log m)`$ and $`|Y|=O(km)`$. For the modified minimum in (19) every legal child with $n=m-k$ retained labels, at any price and after every repair, has

```math
 \frac{\Delta}{M_*}\le \frac{k(3(m-1)+1)+|Y|}{G(n)}
      = O\!\left(\frac{k}{m\log m}\right). \qquad (20)
```

For any fixed power $`f(m)=m^A`$ the right side required by [the sprint's (2)](../../../../SPRINT.md#the-test-at-a-hard-length) is $`(A+o(1))k/m`$. This applies separately to arbitrarily large fixed $`A\ge4`$ and to cubic. For $`f(m)=m^3/\log_2^2(2m)`$ it is $`(3+o(1))k/m`$, and for $`m^2\log_2(2m)\log_2\log_2(4m)`$ it is $`(2+o(1))k/m`$, by taking log derivatives. A fixed positive fraction is farther away. Equation (20) misses all these tests, even with optimal rebuilding, for the **specified** $k$. The same asymptotic upper bound applies to the fraction of slots strict at the indicated centers in the fully exact transformed graph. No upper bound on net deletion in a fully exact minimum follows.

For that true minimum, [equation (14)](paths.md#which-result-could-pay-for-a-child) gives a costed one-child rule. With $`M\le n^{3+o(1)}`$ a bound below $`(1/2-\epsilon)D_n`$ on the maximum surviving reversed rank there would yield order $`D_n`$ deletion and contradict small cubic records. The promise shows why the scalar values on the equality surface, the complete second winning side, both fixing cones and even all probes for any prescribed $`O(n)`$ first-side winners cannot by themselves force that bound in the corresponding minimum. The exact transformation shows why mere near-minimality cannot force enough strict slots on these cones.

**Reopening test.** Use full correctness for the missing first-side words to control *how many physical gates* must be unavailable on one derivative, or prove a simultaneous further simplification of ties. The local rank alone is bounded by dimension. For every fixed degree $`A\ge4`$, a route to the primary test needs growth up to $`AkM/m`$ net, or a fixed fraction for the stronger goal, along one child. The common gates may reconfigure between probe sets. The earlier [scalar and block obstructions](../ir-adversary/readings.md) restrict a narrow interface. They impose no such bound on the interleaved graph. In particular no losses on opposite choices have been added here.

The unrestricted two-lift minimum $V$ has no resolved binary gate rows given by the model. Neither (10) nor the parent transformation supplies any count of globally tight inequalities after restricting two arbitrary lifts. Its rate remains **Open** separately. No class consequence is drawn.

## Attribution and verification

* [Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, Section 3.1 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download#page=5) count replaced Boolean input variables. Replacement functions may depend on all remaining inputs. A weakly stable gadget can be forced to either value using the untouched coordinates independently of the replaced ones. One evaluation of the restricted composite and a local repair per affected block then suffice for the gate measure. The stronger dependence hypothesis in Theorem 2 also handles charged inputs. Fixing a label of a maximizing word does not supply either forcing assignment for arbitrary real prices. It leaves independent fields and a shared quadratic term. The cap identity is a substitute only on the stated promise for a smaller call. The [previous comparison](../ir-adversary/levels.md#which-stability-mechanism-fails) distinguishes the 17-page ECCC and 20-page author versions and records the conference and journal searches.
* [Iyer, Jegelka and Bilmes, ICML 2013, Section 3 and equation (4)](https://proceedings.mlr.press/v28/iyer13.pdf#page=3) give modular upper bounds from submodular supergradients. For a nonnegative cap on a nonnegative modular sum, the empty-set singleton bound gives the clipped sum used here. Negative caps are constant. The complement computation, joint agreement on the two cones and cost under arbitrary graph reuse are explicit deductions above. No novelty is claimed for modular majorization.
* The historical [strict-source control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [pruning test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) at `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0` warn that an actual backward path can disappear and derivative slot fixes need not preserve the original comparison records. Equations (5) and (10) need only valid forward resolutions and a real scalar kink or a tight face. They permit zero output coefficients on every changed gate at the anchor. A redesigned derivative is charged by its whole size, with no inheritance of its predecessor's paths.
* I compared the program and historical index and original proofs on adjacent edges, slope rank, overlapping orders, wall reversals, visible chains, clipping and one-call stability. The [offline snapshot and coverage limits](wall.md#evidence) apply here too. For the modular bound, the title search found `arxiv:1308.1006` and the preprint DOI `10.48550/arxiv.1308.1006`, 25 S2AG citations and zero references per identifier. No distinct conference DOI was resolved in that lookup. I used the primary PMLR version above. Priority of the combined claims remains open.

[Caps.lean](Caps.lean) checks the two scalar inequalities and identity over finite lists. All three axiom reports on Lean 4.19.0 give only `propext`, `Classical.choice` and `Quot.sound`. [caps.py](caps.py) checks 107,402 small word and threshold instances, including affinity of the actual coefficient lists and the collapsed cones, and 54 scaled families of off-promise gaps. [Other formal coverage](wall.md#evidence) concerns triangular changes and [grid counting](paths.md#checks-and-comparison). All circuit, minimum, genericity and asymptotic applications are hand arguments. No numerical check certifies a minimum.

Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-opposite
python3 -B "$d/caps.py"
python3 -B "$d/bins.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Caps Switch Grid
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
