# An unconditional subexponential upper bound for the exact one-copy table

Supervisor · tensor-prices-jan01 · 1 January 2027 · [slack and pin](../../../../../OBLIGATIONS.md). Supervisor synthesis at `f89def7da647f3c54042bb723052d6b0b5f8561e`. **Candidate proof, pending independent review of the transfer.**

For the [direct objectives](../../../TRANSFER.md#1-the-actual-table), $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$, there is one physical body per size satisfying

```math
 \begin{aligned}
 a&=\mathrm{xc}(Q_{\rm phys})\le \exp(O(\sqrt r\log(r+2))),\\[0pt]
 b&=\mathrm{rank}_+(S_{Q_{\rm phys}})\le r^{O(1)},\\[0pt]
 f&=\eta=e=d .
 \end{aligned}
```

The last line concerns fractional support, dominated weights and exact term count **on contacts**. The polynomial width in the second line pays **every entry exactly**, for arbitrary real probability mixtures, all words, ties and all actual losing vertices. The first line is the expensive part. This gives the earlier rate for $`B`$ without a preprint assumption and rules out a linear exponential lower bound for $`B`$. It leaves the $`2^{\Omega(\sqrt n)}`$ target possible. There is no such upper inference for $`V(C_n)`$.

## The missing hypothesis in the earlier upper bound

The [previous closeout](../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-174251-closeout.md) retained a hypothesis from Black et al., V4. The [trace review](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/review.md#live-prefixes-suffice) assumed polynomially many small polyhedral systems in one outer body $`H`$. On **every** touching facet they must expose a sequence of binary data until the residual vanishes. At every open winner there must also be a preimage with all declared steps active. A sign subdivision on the actual prices alone would leave this premise open.

I use the residuals in [ESCAPE `0472b75f2`](../tickets/tp-escape/flags.md#3-a-polynomial-lift-refining-all-the-required-signs) and [TUPLE `27815582f`](../tickets/tp-tuple/tuple.md#5-supplying-the-comparison-geometry). [CHECK `53953758a`](../tickets/tp-check-contacts/review.md) verified the former contact result, including nonuniform simultaneous success. Neither the contact verdict nor the prior trace verdict covers this combination. The extra step here forces the signals by lower bounds on two branch flows. It uses the gate balance of [SWITCH](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/gates.md#1-exact-cost-on-gate-choices). This avoids a separate support-body intersection for each signal. Only the existing fixed word losses enter.

## One outer body

Write $`w`$ for the pair frequencies of masks. A word has loss $`w^\top a_x`$ and $`b_x=r(r-1)a_x`$ is integral. Indeed the mass functional is the pair sum divided by $`\binom r2`$ and singleton frequencies are incident sums divided by $`r-1`$. Use $`H_0=2dU`$ with $`U`$ a power of two exceeding both $`(n+2)^2`$ and $`d!\,2^{k(d-1)}`$, with polynomial bit length. Thus $`\|b_x\|_1\le H_0`$. The second bound includes all the flag walls as in [the contact check](../tickets/tp-check-contacts/review.md). Set $`C=16H_0+2`$.

Use the construction of ESCAPE with accuracy $`1/(4C)`$ in the rational approximation step. Specifically, for a scale $`A=\|R\|_\infty\gt 0`$ round $`R/A`$ to a dyadic mesh of step at most $`1/(4CJ)`$, where $`J`$ bounds the denominator in [Lenstra, Lenstra and Lovász, 1982, Proposition 1.39, p. 525](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11) at this accuracy. This established result is used as in the pinned proof, on rational data of polynomial bit length. Exact digit endpoints give integral $`q\ge1,v`$ and

```math
 R'=qR-Av,\qquad \|R'\|_\infty\le A/(2C).
```

In particular zero coordinates stay zero and extremal coordinates vanish by integrality. Use $`d`$ rounds. At zero scale all signals in a round are zero. Take the polynomial list of offset strings supplied by the contact argument. Its proof uses failure probability at most $`1/4`$ per string for each fixed input, then a union bound over representatives of at most exponentially many sign patterns in a polynomial exponent. Changing the accuracy as above preserves polynomial bit lengths and the same offset failure estimate. The list works for all real inputs, including ties. Each binary output $`t`$ for $`q,v`$ is a homogeneous signal in $`[0,A]`$. Signed place values and selection of the positive and negative parts of coordinates make the residual equation exact at endpoint outputs.

Retain all binary maxima, adding the following **distinct occurrences** even if a comparison appears redundant.

* For every output bit $`t`$ keep $`\max(t,0)`$ and $`\max(A-t,0)`$.
* For every round keep $`\max(C\|R'\|_\infty-A,0)`$ and $`\max(\|R'\|_\infty,0)`$.
* Add $`\max(w_j,0)`$ for every pair coordinate so the resulting outer body is full dimensional.

As in the comparison proof, split each signal into a difference of convex pieces and cross-add the negative parts before each maximum. This preserves branch **gaps**, since the two inputs receive the same offset. After linear substitutions the convex maxima have values

```math
 y_i=\max_{b=0,1}\Big(l_{ib}^\top w+\sum_{j\lt i}m_{ibj}y_j\Big),\qquad m_{ibj}\ge0 .
```

With $`g`$ maxima, use one lift of $`H`$ with $`2g`$ inequalities. Its variables and projection are

```math
 s_{ib}\ge0,\qquad
 \sum_b s_{jb}=1+\sum_{i\gt j,b}m_{ibj}s_{ib},\qquad
 z=\sum_{ib}s_{ib}l_{ib}.
```

Totals are bounded by reverse induction and are at least one at **every** gate. Let $`\Delta_{ib}`$ be the gap from the actual maximum to branch $`b`$. Direct summation gives

```math
 \sum_i y_i-w^\top z=\sum_{ib}s_{ib}\Delta_{ib}.
```

Allocating the entire total at each gate to one maximizing branch in reverse order attains zero gap. Thus $`h_H(w)=\sum_i y_i`$. The added coordinate maxima contribute a full cube as a Minkowski summand. The same identity applies at arbitrary normals outside the mask domain.

## Forcing only the live data

For each string and each declared length $`1\le L\le d`$ start a piece inside $`H`$. At every bit gate pair through $`L`$ introduce $`0\le p\le1`$ and impose, on the flows of the respective **zero branches**,

```math
 s_{\max(t,0),0}\ge1-p,\qquad s_{\max(A-t,0),0}\ge p.
```

At every contraction comparison through $`L`$ require zero-branch flow at least one, and impose this on the terminal norm comparison at $`L`$ too. All use **one** lifted point. These requirements cost a polynomial number of inequalities even across all pieces.

At a contact of the projection with any support plane of $`H`$, every positive flow uses a maximizing branch. The two bit comparisons force $`(1-p)t=p(A-t)=0`$. If $`A\gt 0`$, then $`p`$ is binary and $`t=Ap`$. At zero scale $`p`$ may be fractional. The guards give $`C\|R'\|_\infty\le A`$ and the terminal residual vanishes. Require the binary encoding of $`q\ge1`$ at each declared step by the linear inequality on its decoded bits. The signed encodings for $`v`$ are affine in the bits. Consequently every live prefix at any touching normal has the exact recurrence of the trace review. A first zero residual ends the necessary sequence. No later integrality is used.

Conversely, at any strict actual exposure pick a successful string and let $`L`$ be the number of steps through its first zero residual. All declared scales are positive. Select the true bits as $`p`$. At each constrained gate whose zero branch is required it is maximizing, including when tied. Choosing it in the reverse allocation realizes all constraints simultaneously, since the totals are at least one. This allocation projects to the prescribed vertex by uniqueness at the chosen direction. Distinct comparison occurrences ensure there are no competing branch requirements. Thus this step gives exactly the two hypotheses at issue.

## Applying the checked trace implication

For clarity, the cost after these constraints still includes a test at **each** declared prefix. Set $`s=\lceil\sqrt k\rceil`$ and $`h=\lceil7k/s\rceil`$. Use the [trace systems, Sections 2–5](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) and the [shorter depth review](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md) at the previous pin `59c816729`. The hypotheses match as follows.

1. For a true successful exposure the array $`(\prod_{j\le i}q_j)w/A_i`$ at prefix $`i`$ is a positive multiple of the actual law in pair coordinates. Unrolling the recurrence gives
```math
 y=v_i+\sum_{j\lt i}t_jv_j+e,\qquad t_j\ge0,\quad \|e\|_\infty\le1/C .
```
   Here the last error is $`R_i/A_i`$. Thus all true prefixes have the scaled law required for the acceptance argument. The leaf weights on optional subsets of size at most $`s`$ can split each oversized missed trace when its total incidence is at most $`s`$ times the mass with at least three mandatory hits. The depth review proves acceptance at depth $`h`$ for every such leaf predicate, without requiring the converse.
2. At a touching normal the live input bits are forced. The trace systems enforce the exact leaf truth values on binary data using the feasible and infeasible alternatives of the local linear system. The witness bounds there range over finitely many binary inputs. They use no lower bound on a positive real mixture weight. The fixed root accepts only if for each word there is some array of the displayed form with $`b_x^\top y\ge0`$. At the first nonzero $`b_x^\top v_i`$, the earlier pairings vanish and $`|b_x^\top e|\lt 1`$. That integer is therefore positive. Since $`|b_x^\top R_i|\lt  A_i`$, the recurrence gives positive pairing at the touching normal. If there is no such step, termination gives zero. This proves the required sign for every word. Fractional data after termination can only restrict a piece further. The all-live witnesses in item 1 survive every test.
3. The leaf cost is $`k^{O(s)}`$ and the recurrence is at most $`k^2`$ copies of the preceding depth plus $`k^{O(s)}`$ per node. All prefixes, strings and lengths together give $`k^{O(s+h)}`$ inequalities. Take the convex hull of nonempty projected pieces by homogenization, adding one nonnegativity constraint per piece. A zero weight contributes zero in projection since the images are bounded. Write $`Q`$ for the hull.

Every open winner survives. The pure pair vectors span by [the contact triangle](../tickets/tp-escape/flags.md#1-a-triangular-contact-family-for-every-body), so strict exposures are dense and $`h_Q=h_H`$ at all actual prices. At contact with a facet of $`H`$, every positive-weight constituent of a hull point touches that facet. Its normal thus reads every $`a_x`$ nonnegatively. Taking one finite $`\gamma\ge1`$ sufficiently large for every positive facet slack at every vertex of $`Q`$ now gives $`\gamma Q-a_x\subseteq\gamma H`$ for every word, including at new vertices. This is the [earlier facet comparison](../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md).

Embed $`\gamma Q`$ by negating the pair coordinates to obtain $`Q_{\rm phys}`$. Fix one lift preimage in $`\gamma H`$ for each $`\gamma q-a_x`$. Supporting multipliers on this **one** outer lift pay exactly

```math
 \gamma h_H(w)-w^\top(\gamma q-a_x)
 =w^\top a_x+\gamma\big(h_Q(w)-w^\top q\big)
```

with at most $`2g`$ terms. Free equations and unbounded fibers are allowed. No factor is priced by its weight. For any $`q\in Q`$, fix a convex decomposition into vertices of $`H`$. The actual winning region of $`q`$ is contained in the winning region of every positive constituent. Thus each such region lies in one flag simplex. ESCAPE's common $`d`$ coefficients pay all contacts, and the triangle gives the reverse bound. This compares all the tests on the very same physical body.

## Checks and decision

[ForcedBits.lean](ForcedBits.lean) checks the exact flow identity, vanishing of a forced gap, integrality at positive scale and the first nonzero sign step. All four trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. [The seven-gate control](forced_bits.py) checks 10,368 flow gaps, 64 inactive contacts, 1,400 exact payments including 1,168 strict losses and 120 zeros. With only the sign guard and no bit requirement it finds 48 exposed allocations with the wrong sign. In a separate scalar test five fractional choices at inactive scales are harmless. This toy control makes no assertion about lift cost at growing sizes.

I replayed [the trace controls](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/control.py), [the depth controls](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/controls.py) and [the contact seam](../tickets/tp-check-contacts/seam.py) at the report pin. These include a deliberately bad fourth digit producing 120 negative readings and a depth-zero acceptance that fails at depth one. The transfer between the reviewed inputs, the polyhedral argument and the rate remain hand proofs. The closest comparison is the earlier conditional bound. Priority beyond these records is open.

The first missing step for an exact polynomial construction is reducing the inner lift charge while retaining the exposed vertices and avoiding every marked facet. The [separate leaf obstruction](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/leaves.md) applies under its three interval hypotheses. Counting such leaves cannot give a lower bound on arbitrary redesign. The unconditional counting floor on $`B`$, the lower target for $`V`$ and the class obligations are unchanged.

```sh
dir=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports
python3 -B "$dir/forced_bits.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$dir/ForcedBits.lean")
node graph/github_math.cjs "$dir/2027-01-01-forced-bits.md"
```
