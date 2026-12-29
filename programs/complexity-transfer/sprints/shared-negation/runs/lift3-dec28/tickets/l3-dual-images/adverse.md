# One matrix with opposite last extensions

**PRIOR · compare · adverse test.** Can the future right sides have linear projected rank even in the stated matrix class with a small final annihilator? Yes, on a common prefix with two completions forcing opposite decisions. The [image construction](images.md) keeps linear rank in the list of names and pays only for the dimension within each name. A premise that the whole list lies in a short common linear space would fail.

Use [the exact parameters](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`M=16P`$, $`h=g`$, $`16\le g\le\log_2P`$ growing and $`m=M+2g`$. Choose a coordinate space $H$ of dimension $`s=M-1-g`$ in $`\mathbb F_2^m`$ and two different coordinate vectors $u,w$ outside it. Form the following $`2M`$ ordinary columns and one mark.

* $`M-1`$ common columns are independent uniform draws in $H$.
* Include the two columns $u,w$.
* $`M-1`$ further columns, called fillers, are independent uniform draws in the entire space.
* The mark is $`t=u+h_0`$ for one independent uniform draw $`h_0\in H`$.

### All global conditions hold together

The common columns span $H$ except with probability at most $`2^{-g}`$ by union over nonzero forms there. The number of coordinate subsets of size through $`M/32`$ on $`2M+1`$ positions is below $`2^{M/3}`$ eventually, as in [the support estimates](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#uniform-properties-of-a-chosen-matrix).

A fixed nonempty short column sum vanishes with probability at most $`2^{-s}`$. If it uses anything besides $u,w$, its projection on $H$ is uniform, and a nonempty sum of $u,w$ alone cannot vanish. For any row functional nonzero on $H$, the bits on the common and filler columns are $`2M-2`$ independent fair bits. The probability of some short such word is at most $`2^{m+M/3-(2M-2)}`$. For a nonzero form killing $H$ use just the $`M-1`$ fair filler bits and at most $`2^{m-s}`$ choices, for a bound $`2^{m-s+M/3-(M-1)}`$. This includes the all-zero word and hence gives full row rank.

Delete $u,w,t$ temporarily and project the rest onto $H$. The resulting $`s\times(2M-2)`$ rectangle has independent fair entries. At $`b=\lceil3\sqrt M\rceil`$ the chance that any subcollection loses more than $b$ from the smaller dimension is at most $`4\cdot2^{2M-b^2}`$ by [the rectangular estimate](images.md#simultaneous-events). Consequently every original subset $J$ has rank at least

```math
 \min(s,\max(0,|J|-3))-b
 \ \ge\ \min(m,|J|)-(3g+1)-3-b
 \ \ge\ \min(m,|J|)-P-3g-b.
```

The combined failure probability tends to zero. Fix a realization satisfying all the requirements.

### Two masks and one long prefix

Take all common columns and **one** of $u,w$ as enabled. The weight is $M$, rank $`M-g`$, nullity $g$ and annihilator dimension $`3g`$ in both cases. Choosing $u$ gives a hit and choosing $w$ a miss. The disabled bits consist of every filler and just the other special column. Process fillers first. With the [dual representation](images.md) and $`G=[B\mid t]`$, for any ordinary subset $J$ one has

```math
 \mathrm{rank}(A_J)=|J|-m+\mathrm{rank}(G_{\bar J})
```

where the complement includes the mark. Indeed the kernel on $J$ consists of the row words supported there, with unique row parameters. For the fillers alone this gives rank $`M-1-m+s+2=M-3g`$. Adding the disabled $w$ leaves that rank unchanged since $t$ lies in $`H+\langle u\rangle`$. Adding the disabled $u$ raises rank by one since $`H,w,t`$ already span both special directions modulo $H$. The two cases exercise the dependence and increment branches on the same old data. The dual target is absent for the former and present for the latter. Swapping the entire Boolean circuit returns the original two signs.

Use the first and second blocks of $`j=\lfloor M/3\rfloor`$ fillers. Each block of dual ordinary columns has rank at least $`j-P-3g-b=\Omega(M)`$ by the complementary rank formula and the global rank condition. At the end of the first block let $r$ be the true prefix rank. The future columns of the second block projected by $`C_{[r]}`$ have rank at least $`j-P-3g-b-f`$ except with probability at most $`4\cdot2^{-f^2}`$, with $f$ as in the trial. Apply the rectangular estimate to that fixed second span, at the fixed first rank. This extra event can be intersected with the trial events by a union bound. At the very same prefix all unit names beyond $r$ and the zero name restrict to zero, giving linearly many equal right sides. Both the large rank and these coincidences are harmless in the induction. Nothing needs to identify or deduplicate the equal names. The proof allows arbitrary partial fibers at incorrect states, including repeated uses of the same name in different sums.

This example checks the hypothesis on the actual dual promise. It gives no general lower bound for compression. [masks.py](masks.py) separately checks gatewise dualization with empty conjunctions and disjunctions allowed, including all four-bit ordinary masks and all images of two binary row parameters in the five positions. It uses tiny support expressions to test the two polarities. No such expression is charged or needed in the scalable circuit.
