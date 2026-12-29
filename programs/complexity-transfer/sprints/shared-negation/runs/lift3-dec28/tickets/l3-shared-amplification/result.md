# Sharing the price of exactness across projections

**WINDOW · circuit · candidate.** Let $A$ be an arbitrary fixed binary matrix with $n$ ordinary columns and $O(n)$ rows, and fix a target $v$. For all sufficiently large $n$, every integer $`16\le g\le\log_2 n`$ and any one prescribed interval $`[a,a+g)`$ of mask weights, one deterministic nonuniform circuit using only binary AND and OR gates computes
```math
                  [\,v\in\mathrm{span}(A_X)\,]
```
on **every** mask $X$ in the interval. The only inputs are the permission bits, in their original polarity. The total gate bound, including all amplification, is
```math
                    n^{15/4}2^{g+O(u/\log_2 u)},\qquad
                    u=\lceil\log_2(n+2)\rceil .
```
The matrix can have arbitrary enabled nullity. With the [fixed Lift2 family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison), the corresponding single decision on the two **full** closures has
```math
                   K_a(P)\le\ell-L+O_a(1)
                   \qquad\text{for every fixed }a\gt15/4,
          \qquad \ell=\log_2P,\quad L=\log_2\ell .
```
This includes, for example, degree $`31/8`$ on all large orders. The conclusion about degree needs only the first of the three proofs below. The upper bound uses no lower premise. Under the original induced packing, fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree premises the displayed comparison is an equality up to constants. This improves the upper price of reaching the endpoint that [the previous review](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) already gave at degrees above five.

## Three separately checkable bounds

Write $`E(z)=2^{O((\log_2 z)/\log_2\log_2 z)}`$, allowing different absolute constants. The following prices are total upper bounds with the factor $`E(n)`$ or $`E(P)`$ suppressed. The full receiver includes all gates of the raw weight selector.

| Sharing argument | Positive supplier | Direct full receiver | Full receiver through (2) |
|---|---|---|---|
| [Individual coordinate requests](price.md) | $`n^{15/4}2^{3g}`$ | $`P^{15/4}2^{3g}`$ | $`P^{23/4}2^{3g}/g^2+P^3`$ |
| [Change one projected equation at a time](change.md) | $`n^{15/4}2^{2g}`$ | $`P^{15/4}2^{2g}`$ | $`P^{23/4}2^{2g}/g^2+P^3`$ |
| [Also use affine sums and protected routing](labels.md) | $`n^{15/4}2^g`$ | $`P^{15/4}2^g`$ | $`P^{23/4}2^g/g^2+P^3`$ |

All three are uniform in the width range. Taking the [direct transfer](transfer.md#direct-identity-padding-for-a-lower-fixed-degree) with $`D=1+\lfloor P/g\rfloor`$ uses at most $`\lceil\log_2 D\rceil=\ell-\log_2 g+O(1)`$ physical NOT gates. Its one shared selector feeds identity permissions beside the fixed port columns. Wires, constants, inputs, fan-out and depth are free. The graph, split and singleton charge are fixed before the circuit. No output or favorable gate from a regional decision is assumed.

* At $`g=\lfloor\ell/32\rfloor`$ even the first bound costs $`P^{15/4+3/32+o(1)}=o(P^{31/8})`$. In general choose $`0\lt c\le1`$ with $`3c\lt a-15/4`$ and $`g=\lfloor c\ell\rfloor`$. The last bound permits $`c\lt a-15/4`$. The exponent is fixed as the saving grows.
* At $`g=\lfloor\sqrt\ell\rfloor`$ the midpoint $`\ell-L/2+O(1)`$ costs $`P^{15/4+o(1)}`$ directly. Any slower divergent width saves $`\log_2g-O(1)`$ at that same power. There is no subsequence or additional mask restriction.
* For [exactly (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) take $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`n=2M`$ and interval start $M$. The [prescribed transfer](transfer.md#the-exact-central-problem-and-its-prescribed-price) retains all three matrix conditions, the two signs and the promised nullity range. At $`g=\lfloor\ell\rfloor`$ the second and third supplier bounds are respectively $`P^{23/4+o(1)}`$ and $`P^{19/4+o(1)}`$. Both fit $`o(P^6g^2)`$. Hence (2) gives $`o(P^8)`$ including its own repetitions even at this unscaled width. The direct receiver at that width costs at most $`P^{19/4+o(1)}`$ by the last row.

## How the sharing works

The new cost is in **what each projection stores**. The number of actual versions still exceeds linear order. At a surplus dimension $`s=n^{1/4+o(1)}`$ use $`\Theta(n/s)`$ common random sequences. Each has $`p=s n^{o(1)}`$ versions obtained by independently mixing overlapping row blocks. For a fixed mask, only the common sequence must be onto and injective with $s$ rows of slack. The version estimates then give high probability of small loss at the exact rank. Per sequence we tolerate fewer than $s$ defective replies on each protected read.

Call the long base image $`Z=CY`$. A version stores a moving boundary of $`O(s)`$ coordinates plus one bit of a product code per $s$ coordinates of $Z$. A rank increment needs **one** new boundary coordinate. Before decoding, the senders must all be talking about the receiving vector. Merely using a common right-side name fails. The [first alignment](scan.md#ask-for-one-new-coordinate) adds the receiving auxiliary contribution and the difference on the boundary. The [second alignment](change.md#changing-one-equation-with-positive-gates) re-expresses the sender's short tables under the receiver's projection. Both give agreement on the early and boundary coordinates, which identify the underlying image. Every good sender gives safe flags on a wrong guess and exact flags on the true path. Positive decoding preserves these distinct guarantees. There is no selection of a trustworthy trial by the input.

The balance in the physical price is $`n^4/s+n^3s^3`$ before width and subpolynomial factors. The first term pays the reduced long tables. The second pays every ordered pair of versions, all short translations and the moving indices. The scan [updates one input at a time](scan.md#update-at-a-single-permission). The improved estimate does not rely on batching input transitions.

## Failure tests and next decision

[One simultaneous mask construction](pressure.md) defeats any fixed choice of up to $`\lfloor s/u^3\rfloor`$ representative versions in every outer trial, with both signs available. The first failed premise of that shortcut is coverage of the true terminal rank by those representatives. In the actual circuit the allowed exceptional sets can depend on the mask. The same note proves tolerance of additional version-local errors, even one live-state failure per sequence, under an explicit fault budget. A general physical lower bound is not implied.

[Reproduction notes](checks.md) cover 18 local Lean statements and five finite controls. The [prefix replay](checks.md#which-boundary-the-next-equation-reads) found a failure if the old coordinate is dropped too early at equality in the bandwidth bound. The two actual mixing stages give strict slack, so the stated scan passes this test. The [attribution comparison](sources.md) identifies prior inputs, including separate contributions to the last width improvement. The full claims remain hand proofs with independent review and priority open. The most consequential first check is the one-coordinate response on an underestimated count with different active versions and possible silence. Then check the cost of selecting the corresponding group and boundary once per sender. The second and third rows have additional claims about changing the projected equations and routing. No estimate here settles the literal degree $`15/4`$, proves a universal simulation for arbitrary increasing functions or implies a class separation.

A distinct next question is whether one can cut the $`s^2`$ factor in the short translation price to $`s^{1+o(1)}`$ per ordered pair and name, with the same error exponent and both flag guarantees. This would require avoiding the repeated processing of all $`O(s)`$ boundary coordinates during $`O(s)`$ replacements. If the entire short computation including variable indices met that target, the balance would become $`n^4/s+n^3s^2`$ up to the width and subpolynomial factors. Taking $`s=n^{1/3+o(1)}`$ would predict degree $`11/3`$ before the width factor. That reduction is open.
