# A single simulated step at an inspected time

Assume [the cut identities](cuts.md) and [the time reading](time.md). We use the [conditional reading lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md) and [transport through head motion](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md) at one time or a consecutive pair. Here is the precise reduction, since attaching a time to **every** observed root by a separate path would exceed our budget.

## Conditional limits

For sufficiently large $j$ set
```math
 \begin{aligned}
 J&=j+2,\quad L=2\lceil\log_2(6s+1)\rceil,\quad
 t_*=\lceil\log_2(j+2)\rceil,\quad m=\lceil(j+1)/t_*\rceil,\\[0pt]
 a&=10^5\big(J+1+(m+20)(L+1)\big),\qquad A=3a,\qquad k\ge10a .
 \end{aligned}
```
Here $k$ is the available level. The inventory is conditioned on observations through $`k-1`$. Retain a positive base transcript $B$ containing the initial vertical path from [the time proof](time.md). Allow $`4(J+1)`$ names **total** in $B$. Later this includes some observed decision tags and at most one additional time reading. The larger constants replace the numerical allowances in the earlier lemma. No bound on the number of all physical positions is relaxed.

## Experiments at a time

To test time $u$ under any fixed external transcript containing $B$, sum over first-column names $z$ with $`\tau(z)=u`$, including the horizontal prefix reading. This has mass one and remains normalized with any additional ordinary observations in budget. A tuple of roots in this row is tested by tying each to $z$. To sum over such tuples, include this **same** reading of $z$ just once. The comparison of a tuple to $z$ is already in its joint law.

* After fixing the reading and comparisons, the row has mass $s$ and one first, one last and one head per tape in conditional mass. Every horizontal comparison uses [the tied-row calculation](cuts.md#horizontal-comparisons). The decision which way to take a strip is local, by testing for the cut. No time reading is needed in its intermediate rows.
* For a move to the next time include $`vz`$ with its reading as well. Summing first on the target or first on the source gives the same correspondence by the inverse joins and $`\tau(vz)=u+1`$ off the wrap. Tied roots transport to the next tied row and back. Horizontal order is preserved in each comparison. Thus any one tuple sum has the one-step change of variables of [the earlier proof](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md#the-one-step-comparison), with the external conditioning **unchanged**.
* When a representative at this time is already fixed by its reading in a summand, a fresh unit-mass selection of the same index agrees with it. Two such readings cannot differ by [index comparison](time.md#compare-computed-indices). Given a name its path is deterministic from the successive answers. Thus fresh normalizations at stronger conditionings, including ones retaining the reference used for the earlier sum, give the required same-row calculations. There is no projection of a single law on all times.

## Transfer of the tape assertion

Start with a genuine deterministic prefix of the machine after fixing its previous decisions. At time $u$ the invariant means that on all supported readings with $B$, the state and the symbol at each head at that time are the true ones. For each tape use two stacks ordered away from its head. Require agreement with the deterministic stack for length and nonblank count under every positive conditioning containing $B$ through total size $A$. Through total size $a$ also require the following moments to agree for $`0\le\ell\le m`$,
```math
 M_\ell(f)=\sum_{i=0}^{N-1} f_i\binom{N-1-i}{\ell},
```
with $N$ nonblank sites, in order starting with index zero. Features are one, the indicators of individual nonblank letters, and the number of all nearer sites. In the laws count a nonblank pivot and $`\ell`$ ordered distinct farther nonblanks, dividing by $`\ell!`$. For the last feature include one arbitrary nearer cell in that stack. These are nonnegative sums over ordinary names with the common row reading. The earlier [actual marker bound](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers) is
```math
 N\le K(j+1)(1+\log_2(j+2))^6
```
for an effective constant $K$ along every genuine prefix of these physical scans. It counts the two buffers with at most $b$ simulated tapes, $`b+H+2`$ slots per tape and $`b+1`$ bits per field, the records, unary intervals, scratch and tracks. Here $b$ is the length after the leading bit of $j$ and $`H\le j`$ the inner bound on valid inputs. Validation, conversion, failed branches and holds are included. This is a statement about the **comparison computation**. There is no sparsity assumption on the laws.

At time zero the invariant holds for every such $B$ by the initial checks and the row mass. Suppose the invariant holds and that every possible tag at time $u$ prescribes the same action. The common tag within the row can be tested against each head separately, so the action is enabled and its moves are legal. If this is a final stop it must accept. Otherwise the invariant holds at the next time. To see the latter, the only steps of the numerical argument needing interpretation here are the following.

1. A wrong top can be retained with the **one** time reading, head, neighbour and comparison strips. Choose up to $m$ nearest nonblank pivots successively by extremizing the horizontal key over supported extensions with the reference fixed. Distinct compared keys cannot tie. The larger count limit gives the exact binomial factors at these retained pivots even after including the nearer cell for the position feature. Each other pivot excludes the entire prefix from its possible farther choices. This gives precisely [the short-prefix inequalities](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#expose-only-a-short-prefix). The position feature detects a background top versus a nonblank top. For $`N\le m`$ the last required binomial identity reads the first coefficient directly, with the case $`N=0`$ following from zero count. For larger $N$ the [polynomial bound](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#separating-the-first-coefficient) rules out the discrepancy at the [effective cutoff](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#an-effective-cutoff). Thus the physical neighbour is forced on any supported comparison by restriction.
2. Transport each tuple one step with both references, adding the head and its destination. Only the old head writes. A move pops the forced neighbour on one side and pushes the written letter on the other. A stay changes only the head letter. Reindexing single-cell sums first proves the length and marker count through $A$. On either stack the change from shorter to longer for a constant or letter feature $f$ is $`f_*\binom{N}{\ell}`$, where $N$ counts markers on the shorter stack and $`f_*=0`$ on background. Indeed the extra site has all shorter-stack markers farther from it. Sum successively using the count after each choice. The position feature gains $`M_\ell(1)`$ of the **shorter** stack, since each old pivot acquires one possible nearer cell. On a pop recover the new constant moment first. These are the [same numerical identities](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md#identities-for-the-sums) through $a$. They complete the step.

In particular this implication does not assume that the law is deterministic at later choice times. It only uses common action at the tick being advanced. The initial guess choices are fixed through End in $B$.

## Cost check

The prefix for a wrong top adds at most $`20(J+1)+(m+20)(L+1)`$ retained names to $B$ before invoking a moment through $a$. The extra choices in any individual summand, with head and time references and strips, add no more than this amount to a conditioning through $a$ before invoking a count through $A$. At a conditioning through $A$, allow
```math
 20(J+1)+2000(3m+40)(L+1)
```
further names for order, one-step and time tests. This covers two simultaneous time readings, both directions of trial strips, local inverses and an additional disputed comparison. The paths across an entire horizontal prefix test one local update at a time. The sum with $A$ fits strictly below $`10a`$. Tapes may be tested separately with the same indexed tag. No observation of these experiments must be retained at the next tick. What passes from one step to the next is the assertion about **all** external conditionings through the same two limits.
