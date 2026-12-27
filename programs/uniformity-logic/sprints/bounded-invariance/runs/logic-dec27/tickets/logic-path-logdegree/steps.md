# What if the degree reaches the threshold only at selected lengths?

The comparison for [logarithmic degree](clocks.md) extends to nondecreasing caps with arbitrarily long constant stretches. There is a sharp coverage test for transferring between two such schedules by arguments that hold with every charged clock oracle.

## Caps and clocks

Write $k$ for the positive size's bit length, still requiring $k$ votes of each sign. Fix a set $T$ of positive integers with membership decidable in polynomial time on unary input. Define

```math
 d_T(k)=\max(\{0\}\cup\{m+3:m\in T,\ m+3\le k\}).
```

Take the cap $`D(n)=d_T(k)`$. It rises to the full threshold at the selected bit lengths and stays constant between them. The shift by three pays for the [three fixed gate positions](layout.md#equality-at-the-gate).

Define $`H_T`$ as [the clock assertion](upper.md#a-precise-sufficient-time-bound) $H$ on selected arguments. Given $`P,a,1^m`$ with $`a,m\ge1`$, reject if $`m\notin T`$, otherwise decide whether the blank machine $P$ accepts by step $`m^a-1`$. One deterministic algorithm must run in $`2^{O_{P,a,T}(m+1)}`$ time. Reject zero separately. In particular $`H_{\mathbb N_{>0}}=H`$.

**Claim.** Existence through a unary horizon has a uniform polynomial inspector per fixed sentence exactly when $`H_T`$ holds. This includes finite and empty $T$. The claim still holds for any fixed unary polynomial-time cap $`D(n)\le k`$ meeting these two conditions.

1. At every $`n=2^{m+2}`$ for $`m\in T`$, the cap is $`m+3`$.
2. At all sizes, $`D(n)\le\max(d_T(k),G(n))`$ for some nonnegative $G$ with $`\max(2,G(n))=k^{o(1)}`$.

This includes a cap set to $k$ at the selected endpoints and to $`\lceil\log_2(k+1)\rceil`$ elsewhere. The argument needs no modulus for $G$ or even an algorithm for computing it. The tests use $T$ and $D$.

**From the inspector to the clock.** Check membership first. On selected arguments use exactly [the single endpoint query](clocks.md#the-actual-equivalence-for-logarithmic-degree). Its witness fits at $`2^{m+2}`$. Every earlier witness satisfies the full logarithmic cap as well and therefore implies acceptance by the requested time. Emitting the fixed sentence once and paying for the unary query works as before.

## Why the endpoints suffice in the other direction

Use the rank $q$, volume $V$ and seed bound $C$ of [the control proof](control.md). Choose an effective $`d_0\ge\max(7,C+2)`$ such that for every $`d\ge d_0`$,

```math
 2^{d-1}\ge\max\{d(C+1)+2,\ V_{q-1}(d)+d+3\}.
```

For example replace the volume by $`(q+1)d^{q-1}`$ and use the [polynomial ratio bound](grid.md#ambient-size-and-cost).

Suppose a witness occurs at $n$ with $`d=d_T(k)\ge d_0`$ and $`D(n)\le d`$. There is already a witness at $`n'=2^{d-1}\le n`$ with cap and vote requirement $d$.

* If a seed exists, build the copies directly at $`n'`$.
* Otherwise the number $M$ of live points is at most $`V_{q-1}(d)`$ by the seed necessity argument applied with degree bound $d$. Keep the live graph and exactly $`n'-M`$ isolates. There were at least that many, and this count is at least $`d+3`$. All answers are preserved since both isolate counts are at least three. Isolates all give the same sign, which they still supply at least $d$ times. The opposite sign had at least $`k\ge d`$ live representatives. This is one common graph at the selected endpoint. Its new labels are arbitrary.

The remaining sizes admit direct uniform tests through the horizon $U$. For $`D(n)\le d\lt d_0`$ use the [reviewed fixed-degree algorithm](../logic-check-degree/review.md) at the actual degree. For $`D(n)\gt d`$ use the [subpower algorithm](control.md). On this subsequence $`D(n)\le G(n)`$, so the direct exceptional searches still have a finite total cost per fixed description. Scan the positive sizes through $U$ for these two cases. All arithmetic, cap evaluations and writing costs are polynomial in $U$ for fixed descriptions.

For the other sizes we need only detect a selected endpoint through $U$. Compile one blank machine guessing a unary $`j\ge1`$, checking $`j\in T`$ and running [the binary certificate](upper.md) at size $`2^{j+2}`$ with cap $`j+3`$. This endpoint has precisely that cap. The entire test takes polynomial time in $`j+1`$, with an effective bound including the finite exceptions and the fixed membership algorithm for $T$. Thus one can choose an integer $a$ making its work at most $`j^a-1`$ for every $`j\ge2`$. The machine and $a$ are fixed before the horizon. A fixed polynomial bound for computing the chosen schedule may be hardwired, with no need to obtain it from a program index.

If $`1\in T`$ and $`8\le U`$, check the first endpoint directly. If there is any selected $`j\ge2`$ with $`2^{j+2}\le U`$, call $`H_T`$ at the largest such index $m$. Finding it by a scan needs only polynomial work in the bit length of $U$. A negative answer excludes every selected endpoint with $`2\le j\le m`$. A positive answer certifies existence of some genuine endpoint, possibly too large. Filter it by increasing exact-size search through $U$ at the actual caps. The first finite witness bounds the cost of that scan per description whenever it is called. Since $m$ is at most the bit length of $U$, the call fits polynomial time in $U$. This proves the claim. No corresponding reduction from **exact** size to these endpoints has been used.

## When one schedule covers another

For two such sets $`T,R`$, consider the condition that there are positive integers $`c,t_0`$ such that

```math
 \forall t\in T,\quad t\ge t_0\ \Longrightarrow\ \exists r\in R,\quad r\le ct\ \land\ t\le r^c . \qquad (1)
```

Then $`H_R`$ implies $`H_T`$. For selected $t$ large enough, find such an $r$ by scanning up to $ct$. Ask $`H_R`$ about the same machine at $r$ with power $ca$. The deadline $`r^{ca}-1`$ covers $`t^a-1`$, and the time cost is $`2^{O_{P,a,T,R}(t+1)}`$. Filter a positive answer by increasing-depth search up to the true deadline, again bounded by the first acceptance time for this machine. Check small $t$ directly. The constants in (1) concern the fixed schedules only. No performance bound on the given inspector is required.

For example, if $`R=\{2^{2^j}:j\ge0\}`$, each $`t\ge2`$ has an earlier selected $r$ with $`t\le r^2`$. Thus even these sparse increases give exactly $H$. In contrast the sequence starting at four and iterating $`r\mapsto2^r`$ fails (1) for $`T=\mathbb N_{>0}`$. For any fixed $c$, take $`t=r^{c+1}`$ between consecutive sufficiently large terms. Its next term exceeds $ct$, and the preceding term has $`r^c\lt t`$. Both schedules are decidable in polynomial time on unary inputs by clipping the next term above the input.

## A converse for all-oracle transfers

Use exactly [the charged membership model](barrier.md) for both clock problems. The implication from (1) works unchanged with shared oracle access. Conversely, if (1) fails, there is a **recursive** oracle $A$ with $`H_R^A`$ true and $`H_T^A`$ false. The following length choices address a possible loophole. An inspector may submit queries involving *arbitrarily large powers* of earlier selected arguments.

Write $`j=1,2,\ldots`$ for stages. Before assigning raw bits define a computable sequence $`t_j\in T`$ as follows, using the failure of (1). Set $`F_0=1`$. Choose the least $`t_j`$ with

```math
 t_j\gt\max(4j+10,F_{j-1}),\qquad
 \forall r\in R,\quad r\le jt_j\ \Longrightarrow\ r^j\lt t_j .
```

Use budgets $`F_j=2^{jt_j}`$ and raw lengths $`l_j=\lfloor t_j^2/2\rfloor`$. Each search terminates. Computing the sequence uses only the two schedules. In particular there is no dependency on unassigned oracle replies.

As in [the column construction](barrier.md#a-recursive-oracle-between-the-two-time-bounds), reserve leading zero for raw words. Give a formatted address the leading one, three self-delimiting fields for a machine $P$, a positive power $b$ and a positive $`r\in R`$, then exactly

```math
 W(b,r)=2^{C_b r}\quad\text{zero bits},\qquad C_b=b t_b+1.
```

It returns the answer to acceptance by $`r^b-1`$ of the indicated source with the same oracle. All malformed formats fail. This is well founded because $`r^b\le 2^{br}\lt W(b,r)`$. Formatted replies depend only on raw words of length at most $`r^b-1`$, even through further formatted queries. The inspector for $`H_R^A`$ tests membership in $R$, computes the constant $`C_b`$ at fixed $b$ and prints the address in time polynomial in $`|P|+r+W(b,r)`$ plus fixed setup at that power. This meets the required bound. The very large setup costs are paid.

A formatted query reachable within $`F_j`$ steps has $`C_b r\le jt_j`$. Thus $`r\le jt_j`$ and **$`b\lt j`$** since $`C_b\gt jt_j`$ for $`b\ge j`$. By the choice of $`t_j`$ we have $`r^b\le r^j\lt t_j\lt l_j`$. This protects length $`l_j`$ even from a query choosing a different power and an adaptively chosen program.

Visit deterministic candidates $`J_i`$ on a computable schedule with $`0\le i\le j`$ and every index repeated infinitely often, for example $i$ equal to the exponent of two in $j$. Use the [same column sources](barrier.md#a-recursive-oracle-between-the-two-time-bounds) $`P_i`$. At stage $j$ run the unsettled candidate on $`P_i`$, **power two**, and $`1^{t_j}`$ for $`F_j`$ steps with all unfrozen raw bits zero. The choice of $`t_j`$ ensures

```math
 F_{j-1}\lt l_j,\qquad l_j+2\le t_j^2-1\le F_j,\qquad
 l_j-i-2\gt jt_j .
```

After a negative answer turn on one unread raw word of length $`l_j`$ in that column, possible by the last inequality. The source can now accept by the deadline. Direct queries and all formatted replies remain unchanged. After a positive answer leave the column empty. A completed wrong answer settles the index. On timeout leave it unsettled. Freeze all raw bits through $`F_j`$ in every case, including stages visiting settled indices. The simulation is finite and the frozen bounds grow without limit, so the raw table and hence the whole oracle are recursive.

A correct candidate times out infinitely often on the same source at the fixed power two with budgets $`2^{jt_j}`$, contradicting $`H_T^A`$. In particular with $R$ empty every infinite schedule $T$ can be defeated at some oracle. With $T$ all positive integers, an $R$ missing arbitrarily large intervals in the sense of (1) can have its own clock bound while the unrestricted $H$ fails. Thus (1) exactly characterizes implications between these **clock assertions holding for every shared oracle**. This does not classify the truth of the unrelativized assertions or introduce an oracle into a graph sentence.

## Checks

[Schedule.lean](Schedule.lean) checks the trim counts given the live bound, the covered deadline and the protection of a fresh raw length given the format cost and gap inequalities. The endpoint transfer, recursive oracle, diagonalization and complexity arguments are by hand. [schedule.py](schedule.py) checks 8,778 trim boundaries, 147,438 deadline cases and 4,000 format budgets in individual gaps. In 200 examples replacing $`C_b`$ by $b$ would let an earlier selected argument at a large power reach beyond the protected length. The test uses individual gaps, with no attempt to materialize the recursive sequence of frozen tables.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree
python3 -B "$p/schedule.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Schedule.lean")
```
