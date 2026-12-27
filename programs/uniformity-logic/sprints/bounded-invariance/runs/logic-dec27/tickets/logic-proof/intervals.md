# A local bound on mistaken approvals

**PROOF · candidate refinement of the [translation theorem](proof.md).** Count errors on intervals whose upper endpoint is a power of the lower one. This gives a test of the uniformity requirement even when there is no total bound on mistakes in a description. A sublinear allowance along a subsequence suffices to recover exact soundness. A positive linear lower bound permits an unconditional fallible test, even one making only finitely many mistakes on each description. The latter conclusion concerns the premise alone and does not settle p-optimality.

## Error model

Keep the same paths through $2i$ vertices, fixed compiler, unary bounds and budget with eventually polynomial lower growth of its prefix maximum as in [the statement](proof.md#statement). For one clocked producer $d$, $`I_d(i)`$ denotes agreement through $i$ comparison bits. It is downward closed. A global good description has $`H_d=G`$ as functions. Keep exactly the same timely-approval requirement (1) on good descriptions. Approvals still come from one partial deterministic test, and are counted by **distinct indices**, regardless of how late they arrive.

Instead of a total count bound, fix a total computable positive integer function $e$ on the nonnegative integers, common to all descriptions. Require that for every $d,i,m$ at most $e(m)$ false approvals ever occur in

```math
 W_m(i)=\{j\ge i : j+2\le (i+2)^{2^m}\}.
 \qquad (4)
```

The shift includes $i=0$, and $`W_0(i)=\{i\}`$. Each increment of $m$ squares the shifted upper endpoint. There is no monotonicity or efficient computation assumption on $e$.

**Conclusion.** The following integer alternatives cover every such $e$.

| Condition on the allowance | Existence of this fallible test |
|---|---|
| For each positive integer $D$ some $m$ has $`D(e(m)+1)\le m`$ | Equivalent to a p-optimal proof system for TAUT |
| For some positive integer $R$ every $m$ has $`m\lt R e(m)`$ | Unconditional |

The first condition is $`\liminf_{m\to\infty}e(m)/(m+1)=0`$. Indeed, arbitrarily large $D$ force $`m\ge2D`$ and make the ratio small, and a sufficiently small ratio at large $m$ absorbs the extra one. The two integer conditions are incompatible by taking $D=R$. If the first fails at $D$, then $`m\lt D(e(m)+1)\le 2D e(m)`$ always, so take $R=2D$. If $e(m)=0$ for any $m$, start (4) at each candidate $i$ in turn. Since $i$ belongs to its own interval, no false approval is then permitted. The zero-error case is already covered by [the original proof](proof.md).

## Recovering a trustworthy approval

On input $(d,i)$ try $`m=0,1,\ldots`$ in increasing order. Put $`C=(i+2)^{2^m}`$. Compute $e(m)$ and run the proposed test at all indices in $`W_m(i)`$ for $C$ steps each. Approve if more than $e(m)$ indices approve. Otherwise continue. Every such approval is safe. If $`I_d(i)`$ were false then the entire interval would be bad, contradicting the allowance.

For a good description choose $D\ge1$ such that the polynomial in (1) satisfies

```math
 p_d(u+1)+3\le (u+2)^{2^D}
 \quad\text{for all }u\ge0.
```

The choice is only for the proof. Start at $`u_0=i`$. Given $`u_s`$, take an approval at $`j_s\ge u_s`$ by time $`r_s\ge j_s`$ with $`r_s\le p_d(u_s+1)`$, then put $`u_{s+1}=r_s+1`$. This forces distinct indices. Induction gives

```math
 u_s+2\le (i+2)^{2^{Ds}}.
```

Choose $m$ with $`D(e(m)+1)\le m`$. After $e(m)+1$ grants, every index used belongs to $`W_m(i)`$ and every required time is below $C$. Thus one fixed $m$ works for **all** starting indices on this good description. Searching the finitely many levels through that $m$ has polynomial cost in $i+1$ for that description. This includes constructing the endpoints, all simulations and the finitely many computations of $e$. The program never needs the exponent of $`p_d`$.

We have a partial guard with zero false approvals and timely approval at each index on good descriptions. On globally bad descriptions it could run forever. Dovetail it with the independent enumeration of the first bad word length from [the totalization proof](proof.md#a-partial-test-gives-a-total-one), at the level of machine steps. In particular do not finish an unbounded level before giving that enumeration time. The measured translator in (2) then applies unchanged. Conversely p-optimality supplies the zero-error test, which meets (4).

## Why a positive linear allowance is different

Choose $R$ in the second alternative. Check only at the lengths $`a_s`$ given by

```math
 a_s+2=2^{2^{Rs}},\qquad s=0,1,2,\ldots.
 \qquad (5)
```

At such an index $j$ approve exactly when the [logarithmic truncation](proof.md#finitely-many-mistakes-without-a-computable-allowance) finds no disagreement through $`\lfloor\log_2(j+1)\rfloor`$. At all other lengths stay silent. This is one algorithm for the chosen allowance. Existence of $R$ suffices, with no uniform choice from codes of $e$ asserted. Membership in (5) is decidable in polynomial time on unary input by two power-of-two checks and divisibility of the second logarithm by $R$.

For a good description every scheduled index approves. The first is zero and $`a_{s+1}+2=(a_s+2)^{2^R}`$, so the first scheduled index at or above $i$ is at most $`(i+2)^{2^R}`$. This proves (1), including the cost of testing there. If the description is bad with first failure $t$, all approvals cease at indices $`j\ge2^t-1`$.

In any interval (4) meeting the schedule take its first and last scheduled indices $`a_s,a_{s+n}`$. Then

```math
 (a_s+2)^{2^{Rn}}=a_{s+n}+2
 \le(i+2)^{2^m}\le(a_s+2)^{2^m}.
```

Hence $`Rn\le m\lt R e(m)`$. Even the number of **all** scheduled indices there is $`n+1\le e(m)`$. This proves the allowance without needing to know which answers are wrong. For all sufficiently late first failures $t$, the next scheduled index is at most $`(t+2)^{2^R}`$ and still below $`2^t-1`$. It is a false approval. The construction really can err despite meeting the coverage rule.

For example $`e(m)=1+\lfloor\sqrt m\rfloor`$ gives the equivalence. The allowance $`1+\lfloor m/100\rfloor`$ admits the unconditional test with $R=100$. These are not two proven complexity classes. They are two conclusions about the strength of a performance guarantee on a proposed inspector.

## Endpoint checks, reuse and scope

[Intervals.lean](Intervals.lean) proves the integer alternative, absorption of a polynomial into a fixed number of squarings, accumulation of distinct timely approvals and the safe decision rule. `fixed_window` quantifies the level before the starting index. `slot_step` and `sparse_bound` check the opposite construction's recurrence and count between its first and last hits. The machine implementations, bit and simulation costs, limit argument and translation to proof systems are hand arguments. With the pinned Lean 4.19.0 toolchain all five printed declarations use only `propext`, `Classical.choice` and `Quot.sound`.

[The finite controls](windows.py) checked 3,800 intervals including shifted endpoints, 152 attaining the scheduled count at a scheduled start, 275 sequences at the limiting deadline and 128 choices of $D$ for both the square-root example and a nonmonotone allowance that falls to one only at selected powers of two and small indices. Run from the repository root.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof
python3 -B "$d/windows.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true -j1 "../$d/Intervals.lean")
```

**Precedent.** [Meßner and Torán, author manuscript dated 6 August 1997, Theorem 3.1](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/opt-proof.pdf#page=6) already use double exponential thresholds and unary padding for a sufficient condition for p-optimality under an almost-tally time assumption. Compare [Theorem 8 in the conference version](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/messnertoran.pdf#page=6). They test finite soundness at selected thresholds. Here the comparison concerns a deterministic test allowed to approve wrong bounds, with errors counted throughout each interval. The time hypothesis from their theorem is unused. See the [source and coverage notes](proof.md#comparison-and-decision). Searches for sparse lengths, finite errors and partial proof-system simulations leave priority open.

The [independent path review](https://github.com/amcnamara/research-complexity/blob/f723814c0a84eacce9954c19c6f286c8179c73e3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/results/logic-check-path.json) covers the opening path statement alone. It gives no verdict on these sparse changes, approvals, or the measured simulation.

**Decision for review.** Check the statement with its quantifiers in that order. In particular, the fixed level in the first argument may depend on the good description, while the budget is given independently of that description. The count has to control the whole interval, even when false approvals concentrate just after the first failure. The proof gives a boundary between an equivalence and an unconditional construction of a weaker premise. To obtain an actual obstruction one would still have to rule out a guard in the first regime, even with arbitrary per-description polynomial times. The [mass example](mass.md) cannot do this. The [prefix comparison](prefix.md) prices the same square-root allowance when counted only from zero.
