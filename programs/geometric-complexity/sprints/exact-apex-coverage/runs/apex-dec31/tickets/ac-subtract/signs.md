# Both signs are needed after shared uses cancel

Fix any exactly covering graph in the [apex model](../../../../SPRINT.md), with $g$ physical maxima. This test concerns the comparisons that actually change slope on the wall. It requires no bound on the dimensions of their suppliers.

**Consequence.** If $g$ is polynomial in $k$, there is a relative open patch of a simple wall on which **every** comparison of distinct tied singleton input slopes, on **every** coherent choice of earlier active inputs, sends net loads of each sign to $`\Omega(k/\log k)`$ distinct earlier maxima. The counted input slots must each be strictly slack at some test price. One comparison alone may serve the entire patch. The result also gives an exponential lower bound on the number of sets needed to describe one sign of the active slots, even with a choice of sign at each price. It does not bound unrestricted graph size at this rate.

## Which comparisons and prices?

Use the [limiting prices](endpoints.md#limiting-prices-without-any-fixed-margin) for a face at $u$ with $n$ free representatives, where $`4\mid n`$ and $`n\ge4`$. In particular, take $`n=4\lfloor k/4\rfloor`$ and fix the remaining bits to zero, with $`u=0`$ when $`n=k`$. On this face call the full apex directions $`H_X=e-c_{x(X)}`$. For $`r=n/4`$ use the same finite rows $`w_A=u+\tau v_A`$, indexed by $`A\subseteq[n]`$, so that

```math
       \langle w_A,H_X\rangle=\tau(|A\cap X|-r)^2 .                        \qquad (1)
```

Take $`\tau\gt0`$ sufficiently small that strict exclusions at $u$ persist on every row, both for the target and in every wire. Call the pairs with $`|A\cap X|=r`$ marked. Each such $`w_A`$ is approached by generic simple wall prices $w$ for $`x(X)`$.

At $w$ call a maximum eligible if both input faces are singletons with **distinct** slopes attaining its value. The first nonpoint maximum in any topological order is eligible. Count all eligible maxima. Orient each comparison with its higher slope in the height coordinate first, and let $D$ be the first input support minus the second. Genericity gives

```math
               D(w)=0,\qquad \nabla D(w)=\lambda H_X,\qquad \lambda\gt0.   \qquad (2)
```

A slot is a physical input incidence of a maximum, two per maximum, with slack equal to the parent support minus that input support. Tight means zero slack. Near each $`w_A`$ take a fixed open neighborhood where every slot tight at any price there is also tight at $`w_A`$. This follows by continuity and finiteness. In particular $`D(w_A)=0`$ for an eligible comparison at $w$ in this neighborhood. Let $Z$ consist of all slots tight at **every** $`w_A`$.

## Net loads on physical slots

For an oriented comparison fix all earlier maxima in topological order, with supports $`F_j`$. Expanding only additions and collecting repeats, write

```math
 \begin{aligned}
       D(v)&=b(v)+\sum_j d_j F_j(v),\\[0pt]
       \delta_\alpha(v)&=F_i(v)-r_\alpha(v)-\sum_j N_{\alpha j}F_j(v)
                          \qquad (\alpha\text{ an input of }i).
 \end{aligned}                                                          \qquad (3)
```

Here $`b,r_\alpha`$ are linear forms, $`d_j`$ are signed and $`N_{\alpha j}`$ are nonnegative integers supported on $`j\lt i`$. The $`\delta_\alpha`$ are nonnegative slacks. All indices in the second line are strictly earlier than the oriented comparison.

Take **any** coherent trace at $w$, choosing one tight slot of each earlier maximum once for all uses. In reverse order give maximum $j$ the signed load

```math
              a_j=d_j+\sum_\alpha \theta_\alpha N_{\alpha j} .
```

Set $`\theta_\alpha=a_j`$ on its chosen slot and zero on the other. All uses at $j$ have been combined before this choice, including shared positive and negative uses. The trace returns a slope of each input exposed at $w$ by induction. Those two slopes are unique by eligibility. Thus the linear form $`b+\sum_\alpha\theta_\alpha r_\alpha`$ has slope $`\lambda H_X`$, independent of the trace. Substitution in (3) and exchange of finite sums now give, at **every** price $v$,

```math
              D(v)-\lambda\langle H_X,v\rangle
                       =\sum_\alpha\theta_\alpha\delta_\alpha(v).           \qquad (4)
```

In particular an earlier maximum cannot contribute both signs on this trace. This uses the signed cancellation principle of [the common matrix of gap slopes](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-chains/reuse.md#2-a-common-matrix-of-gap-slopes) and [fixed features at a common price](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-183002-common-price.md#2-fixed-features-for-the-signed-graph). Here the features are the two nonnegative input slacks of each physical maximum. The observation is a local comparison at arbitrary simple contacts.

## A finite bound for sets of tight slots

A record specifies an oriented physical comparison, a sign, and a set of earlier slots $M$. Fix an arbitrary list with $`H_-`$ negative and $`H_+`$ positive records. A record serves a marked pair if at **some** generic simple contact in the chosen neighborhood the comparison is eligible with the indicated orientation, and for **some** coherent trace there,

* all slots of $M$ are tight at $`w_A`$,
* $`M\cup Z`$ contains every slot carrying nonzero $`\theta_\alpha`$ of the specified sign.

The set may contain extra slots. There is no requirement to use the same trace across contacts or to choose the same sign. Write $`\gamma=1/(8\cdot58^2)`$. The fraction of marked pairs served is at most

```math
          (n+1)\left[H_-2^{-n}
              + H_+\left(16g\exp(-\gamma n)+2^{-n}\right)\right].            \qquad (5)
```

To prove this, group served pairs by any serving record. Use the full product of all rows and all columns occurring in a group. Every such row satisfies $`D(w_A)=0`$. For each column $X$ keep **one** of the group's traces there, with its own $`\lambda_X`$ and loads $`\theta_{\alpha X}`$. For every pair in the product, even if unmarked, (4) gives

```math
             -\lambda_X\tau (|A\cap X|-r)^2
                   =\sum_\alpha\theta_{\alpha X}\delta_\alpha(w_A).          \qquad (6)
```

All terms of the recorded sign vanish throughout the product, since the slots in $`M\cup Z`$ are tight at every row in it.

* For a negative record the right side is nonnegative. Every pair must be marked. By orthogonality of the sign matrix $`((-1)^{|A\cap X|})_{A,X}`$ the product has at most $`2^n`$ pairs. This case needs no forbidden-intersection theorem.
* For a positive record, negate (6) and use the column factors $`\max(-\theta_{\alpha X},0)`$. The left side becomes a positive column scaling of the square table. There are at most $`2g`$ nonnegative rank-one terms. Their positive rectangles cover precisely the off-level pairs in this product. By [the endpoint count](endpoints.md#3-charging-the-rectangle-from-a-single-endpoint), using [Karamanlis and Dodos, Theorem 1.1](https://doi.org/10.1017/fms.2025.10067) and the sign matrix, this product has size at most $`4^n(16g\exp(-\gamma n)+2^{-n})`$.

Sum the two bounds and divide by at least $`4^n/(n+1)`$ marked pairs. This proves (5). The argument charges each slot once in the factorization even when the two inputs of the eligible comparison have many shared ancestors. An exact common additive contribution cancels in (3) or in the reverse sum.

## Consequences and limit

When $`\log(1+g)=o(n)`$, a list serving all marks must have $`\exp(\Omega(n))`$ records. For example, if there were always a list of polynomial size in $`g+k`$ serving all marks with $`n=4\lfloor k/4\rfloor`$, (5) would give $`g\ge 2^{\Omega(k)}`$.

For a direct consequence take all sets of at most

```math
                  q=\left\lfloor\frac{n}{10^6\log(2g+1)}\right\rfloor
```

slots per comparison, orientation and sign, with natural logarithms. For each sign at most $`2g(2g+1)^q`$ records suffice by padding a sorted list with a blank symbol. Thus (5) is $`\exp(-\Omega(n))`$ when $`\log(1+g)=o(n)`$. Outside this fraction of marked pairs **every** eligible comparison at **every** generic contact in the neighborhood for that word, on **every** coherent trace, has more than $q$ loads of each sign outside $Z$. Otherwise take just the slots of the deficient sign outside $Z$. They are tight at $w$, hence at $`w_A`$, so the pair was served. One nonzero slot per maximum gives distinct physical predecessors. The simple wall has a nonempty relative open patch of these contacts by finiteness of the exceptional hyperplanes. This proves the opening consequence. It remains true arbitrarily close to the corresponding multiple tie.

There is also a simultaneous exclusion. A maximum with a point face at $u$ cannot supply any counted slot. Every slot tight at $u$ then has that same unique slope and stays tight on all rows by the choice of scale. Every other slot stays strictly slack there. Now prescribe a family of earlier maximum polytopes whose edge directions together are covered by polynomially many subspaces of dimension at most $`(1-\epsilon)d`$, for fixed $`\epsilon\gt0`$. The [two restrictions](endpoints.md#first-exposure-and-the-extra-height-direction) give $u$ with point faces for the whole family and $`n=\Theta(k/\log k)`$. For polynomial $g$ one patch therefore requires $`\Omega(k/\log^2 k)`$ distinct earlier maxima of each sign **outside the family**, on every eligible trace. This last refinement alone uses the signed partition input.

The condition concerns net signs of actual comparisons. Compare the [ordered coefficient test and its adverse example](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/levels.md), which use conic representations in a selected chamber. Several simultaneous witnesses or a single last maximum cannot avoid (5) by changing traces. Exponentially many unrelated breaks introduce no extra terms per slot. The [approximation control](caps.md) fails at eligibility, where an exact tie and a nonzero slope difference are both essential. The remaining gap is that even a polynomial number of earlier maxima allows exponentially many different tight sets. No bound making a small list sufficient, or forcing a separate physical payment for each set, follows from this count.

## Verification

Earlier project evidence is pinned to `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The [Lean file](Signs.lean) checks transposition, the signed identity given the balance equations, the common set implication and both sign reductions. All five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Trace geometry, the rectangle argument, external forbidden-intersection estimate and asymptotics are outside the file. This is an author argument pending independent review.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Signs.lean")
node graph/github_math.cjs "$d/signs.md"
```
