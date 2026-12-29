# How many earlier settings preserve the same rise?

This test applies to the actual large cones. It also explains quantitatively how [the full decision](selector.md) escapes a strengthening of the lower comparison. We first select a true first difference in a legal order. Only **afterwards** do we vary the earlier outputs to measure how specific that rise was.

## A count with no structural assumption on the omitted bits

Number NOTs from one in any legal order. On a comparable step $e=(x,y)$ whose first different input digit is $i$, write
```math
     {\cal R}_i(e)=
       \{u\in\{0,1\}^{i-1}:F_{i,u}(x)=0,\ F_{i,u}(y)=1\},
         \qquad r_i(e)=|{\cal R}_i(e)|.
```
Here $u$ gives earlier **output** bits directly. The common true setting belongs to this set. To evaluate an alternative, replace only the preceding NOT outputs by the proposed constants, retaining all positive paths, including the true wiring from the **inputs** of those NOTs to later operations. The alternatives need not be attainable. We do not use them as witnesses of a large cone.

For any selected steps of one increasing chain and their true first digits $i(e)$,
```math
                 \sum_e r_{i(e)}(e)\le
                  \sum_{i=1}^k 2^{i-1}=2^k-1 .
                  \qquad (19)
```
For each fixed $i$ the sets at different steps are disjoint. Otherwise the positive function with a single fixed clamp would rise twice. This counts different earlier assignments regardless of any common choice of bits to ignore. The same bound holds if sets are further restricted to attainable earlier assignments. The stronger bound on their full size is useful here.

On [almost every private order](inside.md#what-holds-on-literal-private-orders) at least $`c_0m`$ steps have at least $`c_0m`$ mixed gates in their deciding cone on the private cube, for some fixed $`c_0\gt0`$ depending on the fixed parameters. This set of steps works for all NOT orders. In each order at least half these steps have
```math
                  r_{i(e)}(e)\le 2^{k+1}/(c_0 m).
                  \qquad (20)
```
One physical NOT still accounts for $`\Omega(m/(1+k-\log_2 m))`$ different actual settings on its own $`A_i`$ among these steps, by the same last-positions argument. In particular at the upper endpoint this gives $`\Omega(m)`$ settings with only **constantly many** earlier assignments preserving the rise on each individual step. At $`k\le\lceil\ell\rceil`$ the bound per step is $`O_a(\ell)`$. Thus even a rise preserved by arbitrary changes to only $J$ earlier bits requires $`2^J\le r_i(e)`$. For example every earlier NOT outside $`A_i`$ can be varied at once. The bound applies as well to step-dependent sets of assignments that have no product structure.

Conversely let a class require, in at least one permitted NOT order, that the rises with this much mixing on these private restoration steps admit at least $f(P)$ earlier assignments on average. It suffices to require this on the selected large steps of one of the indicated orders, or uniformly on all large steps of that order. In the latter case there are at least as many. Then (19) gives
```math
          k\ge \ell-L+\log_2 f(P)-O_{a,C}(1).
          \qquad (21)
```
A diverging $f$ gives a growing lower gain. The choices $`\sqrt{\ell}`$ and $`\ell`$ reach the lower midpoint and endpoint up to constants. For a fraction $`\lambda`$ with at least $f$ alternatives including the true setting, use $`\lambda f`$ instead. These implications hold for the original gates with the three lower hypotheses at every fixed degree, also on subsequences where the extra premise holds. In particular one can impose the premise only on steps with large single-cone charge. This differs from bounding how many NOT ancestors a physical gate has independently of the actual inputs.

## A simultaneous test for the linear charge

On [the coordinated chain](inside.md), apply (19) to the $`D_s`$ selected raw steps at a scale. At least half satisfy
```math
                          r_{i(e)}(e)\le 2^{k+1}/D_s .
                          \qquad (22)
```
The corresponding lower consequence for average $f$ on those $`D_s`$ steps is $`k\ge\ell-2L-s+\log_2 f-O_a(1)`$. The loss here is real in this estimate. The number of auxiliary switches is smaller, and we select fewer of them for larger charge.

For the **fixed Cartesian product** we can still demand (22) in [the multiplicity theorem](settings.md), even though its transferred steps need not be on one chain. Here is the extra detail needed for this assertion. Before transfer, keep each column's $`D_s`$ steps. For a record $(u,v)$ of the table, each possible first digit $i$, and each transition $(S,i)$ matching that record, allow the record in $`c_{S,i}`$ only if **some** occurrence in those chains satisfies (22) for that transition. The number $`r_i`$ on a fixed step is independent of how $S$ itself is ordered. It is the count on $`A_i`$ times $`2^{|S|-|A_i|}`$. Eligibility is therefore fixed before testing any secondary mask. The comparison against (22) can be hardwired separately for each transition and record, within the same incidence bound. It requires no circuit for finding the eligible steps.

At any column and in every order, (19) leaves at least $`D_s/2`$ of its steps eligible. These still have distinct pairs of physical producer and actual setting. All the corresponding records remain usable for that column. Run (16) with threshold $`\lfloor D_s/2\rfloor`$ in place of $`D_s`$, ORing the additional failure test with the previous ones. The same polynomial price suffices. At the chosen common private cube, retrieve an eligible actual occurrence for each contributing transition and record. Usability is determined by the two vectors and the trial mask, so any such occurrence gives the same true clamp and the required transferred charge. Pigeonholing the last positions as before gives (15) up to an absolute factor with (22) at **every** counted setting. There is no summation over the transferred steps in (19).

For example at $`k\le\lceil\ell\rceil`$ and $`s=\lfloor\delta\ell\rfloor`$ the linear charge recurs on $`\Omega_{a,C}(P^{1-\delta}/\ell^3)`$ distinct real settings of one producer, each with at most $`O_a(P^\delta\ell^2)`$ assignments preserving its own one-port rise. In particular it is impossible for all such linear-charge first differences to admit even $`P^\eta`$ alternatives for any fixed $`\eta\gt0`$, choosing $`0\lt\delta\lt\min(1/4,\eta)`$. The constant in the linear charge can depend on $`\eta`$.

## The checked selector has exactly one

Test the [single selector at the reviewed pin](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md#a-single-selector) on any comparable pair where the leaf changes. At the first differing digit $i$ all earlier decisions agree. **Exactly one** earlier output assignment supports this rise, even allowing every unattained assignment. The positive branch always uses the computed digit itself and the negative branch uses its NOT output.

To see this, take an alternative and the first earlier level where its supplied NOT output is wrong. Up to that level the one active parent and its computed digit are correct at both endpoints. If the true branch is left, the digit is zero, and the wrong output is zero. Both children are disabled. All subsequent digit inputs are zero at both endpoints. If the true branch is right, the digit is one, and the wrong output is one. Both children are enabled. The extra left interval lies entirely below **both** leaf indices. Its next midpoint comparison is one at both endpoints, forcing the common next digit to one. Its right child remains active regardless of the next supplied NOT output. Iterating down that lower interval forces every subsequent digit input to one at both endpoints. In neither case can digit $i$ rise.

This checks $`r_i(e)=1`$ even at [a quadratically mixed triangular comparison](selector.md#counting-gates-of-one-deciding-digit-directly). The first failed premise of a universal improvement by (21) is thus the extra freedom of earlier assignments at the same rise. The check concerns the specified gates of the actual selector. It does not follow merely from naming leaves by the weight quotient.
