# How much of a shifted computation can survive at a record?

**Supervisor verification · [signed](../../../../../OBLIGATIONS.md) · unrestricted rates Open.** The [hour-four test](small-shift.md) at `4748a37064da48bab74982547bc536078c10d755` forced a minimum child to abandon at least half of a proposed space up to rounding. Suppose the near-cubic ratios $`G(m)\log_2^2(2m)/m^3`$ reach strict record lows tending to zero. On that sequence, with starting cost $M$ and the nominal saving $Q$ chosen below, there is a prefix of $M-Q$ independent readings. Every exact child costing at most $M$ retains only $o(Q)$ dimensions of this prefix. Keeping it all costs $2M-Q-o(Q)$ in total. The key is to apply the record inequality at the size of the derivative.

I also tested sensitivity to perturbations. One arbitrarily small invertible linear change can be chosen simultaneously for all ordinary sublists of a fixed graph. Even granting the changed readings together leaves a large scalar repair cost. Undoing the change **before** computing the readings costs no comparison. These are statements about retention, with no new lower rate for the best redesign.

I used main at `406b8bf2878f91e4dabd81ea953d02fdd3c0aba8`. This hand argument and the new formal components have no independent verdict. Priority is open.

## One change for a fixed family

Use the [unrestricted model](../../../SPRINT.md). For $`n\ge2`$, the target $`h_n`$ is the support function of the binary singles and distinct pairs hull, on all real prices. Count a physical binary maximum once under arbitrary signed affine maps, fan-out, bypasses and full redesign. Scale inputs to infinity along each ray and divide all wires by the scale first. Biases and any uniform bounded absolute error disappear. Every homogeneous reading obtained by linear recombination survives this operation.

Let $R$ denote the space of linear functions of the raw prices. For a space $X$ containing $R$, write $`|X|=\dim(X/R)`$. A graph's signal span includes $R$ and all its readings. Its dimension over $R$ is a lower bound on the comparison count. For a prescribed generated span, skip each dependent comparison in order and substitute at all consumers to achieve equality.

Fix a finite family of continuous homogeneous piecewise linear readings supplied by finite circuits. It may include complete executions, proposed intermediate functions and the scalar itself. Let $Z$ span them together with $R$. Write $q$ for the price with the last single equal to one and all other entries zero. I choose a vector $v$ and a linear form $w$ with $w(v)=0$ and $w(q)=1$. Put

```math
 L_t u=u+t\, w(u)v,\qquad Z_t=\{z\circ L_t:z\in Z\}.
```

This is a shear. Its inverse is $`L_{-t}`$. Thus $`Z_t`$ contains $R$, $`|Z_t|=|Z|`$, and the optimal comparison cost of supplying any prescribed functions together is unchanged if **all** are precomposed by $`L_t`$. Apply the shear to raw prices for one inequality and its inverse for the other. The target for repair stays $`h_n(u)`$, evaluated at the original price.

### Choosing the shear

Take all nonzero linear forms defining possible comparison walls after formal resolutions of the fixed circuits. Off these finitely many hyperplanes each reading is locally linear. An identically zero gap on a cell has equal inputs there. Choose $v$ outside the hyperplanes and off the line through $q$, then choose $w$ with the two prescribed values. Normalize every wall form $a$ by dividing by $a(v)$ so that $a(v)=1$.

The transported wall has form $a+t w$, still one at $v$, and its value at $q$ is $a(q)+t$. Choose $`\rho\gt0`$ so that different values in $`\{0\}\cup\{a(q)\}`$ are separated by at least $`2\rho`$. If there is only one value, any positive $`\rho`$ works. For $`|t|\lt\rho`$ this proves two facts.

* When $`t\ne0`$, no transported wall contains $q$. Every member of $`Z_t`$ is linear on some neighborhood of $q$.
* For distinct parameters $t,u$ in this interval, including zero, no wall of one list is a wall of the other. Equal kernels of normalized forms would imply equal forms, hence $a(q)+t=b(q)+u$. The spacing first gives $a(q)=b(q)$, then $t=u$.

### Why nonlinear readings cannot cancel across parameters

Modulo $R$, the spaces $`Z_t`$ form a direct sum. Take a finite relation with one summand per parameter whose sum is linear. If one summand is nonlinear it has different linear pieces across an open part of some wall. Indeed, the chambers of a finite hyperplane arrangement are connected by crossings of one wall at a time, as seen by a generic line segment between interior points. Identical pieces at every such crossing would give a single linear form by continuity.

Choose a point $y$ in the open part of the wall off all other distinct walls in the relation. For sufficiently small $`h\gt0`$ apply

```math
                  f(y+h v)+f(y-h v)-2f(y).
```

Every other summand gives zero. For the chosen summand the difference of the two linear pieces is a nonzero multiple of the normalized wall form, since they agree on that wall. Its value on $v$ is nonzero, so the displayed test gives a nonzero result. This contradicts linearity of the sum.

In particular a fixed graph and its shifted copy can share **no** nonlinear reading by recombination even as $`t\to0`$. This is compatible with identical cost and identical wiring after the input map. This direct sum concerns functions on one domain. No cost has been added across different restrictions.

## An exact graph chosen after the perturbation

Let $`Z_*`$ be the algebraic sum of all $`Z_t`$ with $`0\lt|t|\lt\rho`$, excluding zero. Each of its elements uses a finite sum and is linear near $q$. No common radius of linearity for the whole family is needed.

For any exact graph of the original $`h_n`$ with signal space $X$ and cost $B$, including a graph chosen after the shear, put $g=G(n-1)$. Then

```math
                   |X\cap Z_*|\le |X|-g\le B-g .                 \qquad (1)
```

To see this, vary only the price coordinates on the first $n-1$ labels around $q$. At increment $z$ on those coordinates the target is $`1+h_{n-1}(z)`$. Right differentiation at zero in all directions, modulo linear forms, gives a linear map $`\pi`$ on readings, killing $`Z_*`$. As in the [slice bound](retained-space.md#what-an-exact-redesign-must-give-up) at `a01653772a186b41578304cfaf87e71b725326b8`, strict comparisons pass the winning derivative. Ties use one maximum shared across consumers. Substitute any derivative dependent on earlier ones modulo raw linear forms. This computes $`h_{n-1}`$ in a single graph using at most $`\dim\pi X`$ comparisons. Rank and nullity give (1).

Even if every function of $`Z_*`$ were granted to a subsequent graph, at least $g$ extra comparisons would be needed. Only finitely many granted readings are used. Each has zero image modulo linear forms and each new comparison adds at most one image dimension. Conversely computing the target afresh costs $G(n)$. The sharper upper price $g+1$ in [the earlier example](small-shift.md#the-exact-scalar-within-one-comparison) uses a particular nonlinear control. I do not assume that price for a shear.

## What can be chosen before the sublist?

Fix the original graph and the [ordinary weighted probes](../tickets/ir-check-lists/review.md) reviewed at `c1a800900120086390a9e19579d1fa20d8e64c04`. Use the common zero extension of raw child prices, the all-tied base and lists of at most $`\lfloor n/2\rfloor+1`$ probes with unit weights and the compensating base coefficient. For fixed size, even varying the centers gives only finitely many directional computations. Each old comparison either ties, passes the first input or passes the second. Include every such execution and all the resulting ordinary sublists in the family **before** choosing $v,w$.

In particular include each actual averaged gap $`\bar g_i`$, its positive part and the readings obtained by running the mixed operations on their current inputs. The latter readings may differ from the averages. Use the [shift convention](../tickets/ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals) at `89754e41e1547341321780aa8361183a4a5e91d9`. With $`H(x)=\max(0,x)`$, the choices

```math
 \tau_{i,t}(u)=\bar g_i(L_tu)-\bar g_i(u),\qquad
 H(\bar g_i(u)+\tau_{i,t}(u))=H(\bar g_i(L_tu))
```

are arbitrarily small changes of the actual proposed inputs on the unit ball, simultaneously for every listed choice. The finitely many piecewise linear functions have a common finite Lipschitz bound, and $`\|L_t-I\|\to0`$. The allowed size of $t$ can depend on the graph and the length. This is no uniform absolute error allowance on all real prices.

With these changed functions supplied for free, (1) still forces $g$ further comparisons for the exact scalar. Supplying the proposed functions themselves costs exactly what it cost before the linear change, by invertibility. Their implementation is not free in the original model. In particular this argument does **not** assume that the averaged proposals have full rank or that they can be generated in the nominal surviving slots. If a chosen collection has rank $r$ over raw and generation cost $c$, a joint graph retaining those functions and returning $`h_n`$ costs between $r+g$ and $c+G(n)$. Auxiliary functions in a redesigned implementation need not be retained.

This operation acts on proposals only. The actual directional identities for $`h_n`$ are evaluated at the original input. In [the test of changes within a normal span](normal-displacement.md) at `0eb544f11706cc468ce36c82f0343030692038f2` the new prices preserve the scores on every winning word. A shear need not do so. Adjoining arbitrary unshifted readings, including the original scalar, invalidates the flatness premise.

## The next smaller size at the same record

Take $M=G(m)$ at a strict record low of $G/f$ and let $`n=m-k\ge2`$. The [record comparison](../../../SPRINT.md#the-test-at-a-hard-length) holds at **every** smaller size. In particular

```math
 g=G(n-1)\gt M-\eta,\qquad
 \eta=M\left(1-\frac{f(m-k-1)}{f(m)}\right).
```

For any exact child of cost at most $M$, (1) implies $`|X\cap Z_*|\lt\eta`$. A directional graph exposing the complete smaller problem meets that budget. The same improvement applies directly to the nonlinear example in [hour four, equation (3)](small-shift.md#the-exact-scalar-within-one-comparison).

For $`f(m)=m^A`$ and each fixed integer $`A\ge4`$, $`\eta\le A(k+1)M/m`$. For $`f(m)=m^3/\log_2^2(2m)`$ take $`k=\lceil2\log_2(m+1)\rceil`$. Along strict record ratios tending to zero,

```math
 \eta\le 3(k+1)M/m=o(m^2/\log_2 m).
```

Use the [first crossing](../tickets/ir-check-block/review.md#6-shifted-proposals-on-a-minimum-at-records) checked at `3bd5bbdf5f84740c121d6008cdb0ef6e2a7517ef`. An ordinary sublist reaches a fixed positive multiple of $`m^2/\log_2 m`$ positions strict exactly once. Each upward jump is at most one probe's strict count, bounded by $`M-G(n)\lt\eta`$. Thus the count at first crossing satisfies $`Q=\Theta(m^2/\log m)`$, $`\eta=o(Q)`$ and $Q=o(M)$ by the [counting baseline](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. Even with all nonzero shifted lists combined, a child of cost at most $M$ can retain only $o(Q)$ independent dimensions over raw prices.

### A fully charged prefix

For a separate test of sharpness, take **one** directional graph on the selected list, included in the finite family. After compression its cost $d$ satisfies $`M\ge d\ge G(n)\gt M-\eta`$. For sufficiently large records there is room in this graph to take the first $p=M-Q$ independent hinge readings. Precompose those readings by one $`L_t`$ with $`0\lt|t|\lt\rho`$. They still have rank and generation cost exactly $p$ over raw.

Use these hinges in order at the $p$ surviving slots. Each specified shift is the desired gap minus the actual averaged gap. Compute the desired gap directly from raw inputs and earlier readings. The average cancels algebraically, and the nonzero hinge multiplier at a surviving slot can be undone by a signed linear operation. This implementation charges all $p$ comparisons. Here smallness applies to the change from the chosen directional prefix. Its difference from the averaged proposals need not be small.

Let $J$ be the minimum cost of retaining this prefix by recombination and computing $`h_n`$ on the same input. Equation (1) and a separate replay of the directional graph give

```math
 2M-Q-\eta\ \lt\ p+g\ \le\ J\ \le\ p+d\ \le\ 2M-Q .
```

The same bounds hold for the $p$-dimensional prefix in [the earlier record substitution](small-shift.md#substitution-into-the-actual-record-test), using its own derivative inequality. The width of this interval is $o(Q)$, and at cost $M$ the required discard is at least $p-o(Q)$.

**What fails.** A downstream repair guarantee that is required to persist under all sufficiently small changes of the frozen proposals can fail even for one common linear change. There is no corresponding lower bound for a designer allowed to undo that change upstream. Feeding $`L_{-t}`$ before the sheared prefix restores the original prefix at no comparison cost. Continuing the chosen directional graph costs $d$ in total. It is exact, but the record still requires at most $`\lfloor M f(n)/f(m)\rfloor\lt G(n)`$. There is no implication for a best unshifted design or for the two-lift minimum $V$. No incomparable restrictions have been charged together.

## Verification

[SharedShear.lean](SharedShear.lean) proves the inverse, evaluation and normalization identities, separation given spacing, isolation by a finite difference, the rank inequality for a possibly infinite family given the derivative premises and two budget implications. [shear_checks.py](shear_checks.py) uses exact rational arithmetic on three labels. It checks 28 score walls at five parameters and all 19,600 entries of the second-difference test. The arrangement, derivative implementation, finite family of executions and asymptotic application are hand proofs. No verdict transfers from the linked reviews.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SharedShear.lean")
python3 -B "$d/shear_checks.py"
node graph/github_math.cjs "$d/shared-shear.md"
```
