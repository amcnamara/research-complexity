# Shorter paths by remembering some second children

**WIDTH · sharing · candidate.** The [basic simulation](simulation.md) controls size even when irrelevant variables reappear. It can spend a long time rechecking the same inputs. In the same nonuniform model, a different choice of masks gives this tradeoff.

**For polynomial-size NNF with semantic overlap one, for every fixed $`\epsilon\gt0`$ there are exact NBPs of polynomial path length and size $`2^{O(n^\epsilon)}`$.** This also holds for $`h=O(\log(n+2))`$. The polynomial exponent can depend on $`\epsilon`$ and the circuit size exponent. Here $n$ is the full input count. In a print application substitute $N$ for $n$. This is a separate guarantee from the quasipolynomial size bound. Simultaneous polynomial size and length in general remains open in this investigation.

## Paths and states

Keep $`s,a,r,h,b,D`$ as in [the basic bound](simulation.md#statement) and write $H$ for total physical depth in edges. If $`r\le b`$ a single table suffices. Otherwise put

```math
 z(B)=|B|-h,\qquad z_0=r-h,\qquad
 m=b+1-h,\qquad R=z_0/m.
```

Choose a real parameter $`F\ge2`$. In every configuration the active mask has mass $`z=z(B)\ge m`$. Keep OR steps, direct table evaluation and inlining of small first children unchanged. At a remaining AND with children ordered as before, let $`B_u=B\cap E_u`$, $`B_v=B\cap E_v`$. Write $`z_u=z(B_u)`$ and $`z_v=z(B_v)`$. Then

```math
 m\le z_u\le z_v,\qquad z_u+z_v\le z.
```

Call $u$ first with $`B_u`$. On success, enter $v$ with $`B_v`$ **if** $`z_u\ge z/F`$, and otherwise with the original $B$. Both choices are valid by the support identity. In the latter case call the edge to $u$ exceptional. All mass claims apply to actual recursive jobs. Inline table tests are just local operations.

Maintain an ordered list of addresses with a left or right mark. A left mark means a pending second job, as before. A right mark means the program shrank the mask on entering the second child and still uses that restriction. Save the left mark on the first call. When discharging a job, discard trailing right marks and pop the last left mark if any. If none remains, accept. At the popped AND replay the earlier marks, recover the two children and the threshold comparison, and append a right mark precisely in the case of a second-child shrink. Discarding the suffix and computing the target are wiring choices in the nonuniform program. They require no scan at run time.

Each mark lies on the current physical dependency path. Starting at the root, a mark determines the next active mask from the current mask and the address by intersecting with the indicated child's support. The order of ports is recomputed before that intersection. Unmarked edges preserve the mask. Pending jobs and their masks therefore remain determined by the list. Right marks carry no outstanding obligation. The [decreasing work potential](simulation.md#traversal) and the proof of exact acceptance apply unchanged.

At any marked step the new mass is at most $`(1-1/F)z`$, by the ordering for first children and by the threshold for second children. Thus the program size is at most

```math
 O\left(2^b s\sum_{j=0}^{J}2^j\binom{a}{j}\right),
 \qquad J=\min\{D,\lfloor\log_{F/(F-1)}R\rfloor\}.
 \qquad (1)
```

The set of marked addresses fixes their order, and their marks add at most one bit per address. In particular no separate masks are stored in the index.

## Counting visits on a program path

For any one execution, form its tree of visited jobs. A job has one successor at an OR or a tail after a successful inline test. At a large AND its first child and any subsequently entered second child are siblings. A direct test at the end of a job has no children. A failed execution may omit second children. The entry of each child follows a single physical dependency, so the height is at most $H$ even when returning to many ancestors. Occurrences in this tree count **time**.

For jobs at distance $`\ell`$ from the root with exactly $i$ exceptional edges on their ancestry let $`W_{\ell,i}`$ be the sum of their masses. At a branch the nonexceptional children use at most the parent's mass in total. An exceptional child, if present, uses less than $`1/F`$ times the parent's mass. Thus, with negative indices interpreted as zero,

```math
 W_{\ell+1,i}\le W_{\ell,i}+W_{\ell,i-1}/F,\qquad
 W_{\ell,i}\le z_0\binom{\ell}{i}F^{-i}.
```

The second inequality follows by Pascal's identity starting with $`W_{0,0}=z_0`$. Each job has mass at least $m$, and each exceptional edge reduces mass by a factor greater than $F$, so $`i\le q=\lfloor\log_F R\rfloor`$. Each visit takes $`O(b+1)`$ arcs including its local tests and exit. Summing the bounds on visits over distances, using $`\sum_{\ell=0}^H\binom{\ell}{i}=\binom{H+1}{i+1}`$, gives path length at most

```math
 O\left((b+1)R\sum_{i=0}^{q}\binom{H+1}{i+1}F^{-i}\right).
 \qquad (2)
```

If $`b=O(\log(n+2))`$, $`s=n^{O(1)}`$ and $`F=\max\{2,n^{\epsilon/2}\}`$, then $`q\le 2/\epsilon`$ for $`n\ge2`$. Hence (2) is polynomial. Also $`J\le F\ln R`$ since $`-\ln(1-1/F)\ge 1/F`$. The base-two logarithm of (1) is $`O(\log(n+2)+n^{\epsilon/2}\log^2(n+2))=O(n^\epsilon)`$. This proves the stated tradeoff. For a fixed $F$, (1) remains quasipolynomial and (2) can be used with the actual count of exceptional edges in place of $q$ if smaller. In particular a bounded such count suffices for polynomial length in that size regime.

## When the original traversal spends quasipolynomial time

Fix $`h=0,b=1`$. Start with a two-bit AND. An instance of height $j$ uses two disjoint instances of height $`j-1`$. Call the right one $B$ and conjoin one extra fresh input to the left one to obtain $A$. At this node form

```math
 U_0=A,\qquad
 U_i=(B\land U_{i-1})\lor(\overline B\land U_{i-1})
 \quad(1\le i\le k),\qquad
 G=B\land U_k .
 \qquad (3)
```

Here $`\overline B`$ is just the OR of the negative literals in the right instance. Inductively each instance is the conjunction of its inputs, and every $`U_i`$ equals $A$. The two references to $`U_{i-1}`$ and all references to $B$ are physically shared. This gives zero semantic overlap at every AND. Use $`n=3\cdot 2^j-1`$ inputs and fix $`k=n`$ at **all** levels. Size is $`O(n^2)`$.

On the all-ones word the basic simulation first calls $B$ and returns to $`U_k`$ with all variables of the instance still active. At every wrapper only the first OR alternative can succeed. There the smaller child is again $B$, strictly, since $A$ has one additional position. It is evaluated again with its entire support. The tail keeps the same mask. Finally the execution reaches $A$, tests its padding bit and enters the left instance with all its positions active. Extra active positions outside an instance have no effect on these choices. Thus the number of base AND visits is exactly $`(k+2)^j=2^{\Theta(\log^2 n)}`$ on every successful traversal of this input. This also forces that many distinct states by acyclicity.

Use the second-child rule with $`F=3`$. At the output of an instance whose right child uses $`p\ge2`$ positions the active mask contains at most $`2p+2`$ positions. This holds at the root. The threshold passes since $`3p\ge 2p+2`$. The first call therefore uses exactly the right support and the second exactly the left support including the padding position. Every wrapper in that second call tests $B$ or $`\overline B`$ on empty active support, by a constant table, keeping the same mask. The tail entering the left instance has just its one extra padding position. This proves the mask bound inductively. The two wrapper alternatives join with the same list of marks at $`U_{i-1}`$. Each recursive instance now has just one entry context and the same holds for its internal wrapper gates. Tests on empty support are inlined. Program size is $`O(n^2)`$ and there are just $`2^j`$ base visits on the successful input. An arbitrary redesign can simply test all input bits in linear size.

## A limit on choosing one global threshold

Here the rule, including $`b=1`$ and using the exact essential sets, is fixed. The choice of $F$ may depend arbitrarily on the whole DAG. For every positive integer $j$ and large integer $`\ell`$, one polynomial-size DAG of semantic overlap zero on $`n=\Theta(\ell^j)`$ inputs forces **either** more than $`n^j`$ base visits on an accepted input **or** $`2^{\Omega(\ell)}`$ different remaining functions at one physical gate. Both bounds apply before arbitrary redesign.

For the first part use (3) at each internal vertex of a full $`\ell`$-ary tree of height $j$. Again the leaves are two-bit conjunctions. Now $B$ is one child and $A$ is the conjunction of all other children, with no padding. Use $`k=n`$ after counting the additional positions below. This part has $`2\ell^j`$ inputs. If $`F\lt\ell`$, the second-child shrink fails at the top and at every wrapper, since the right instance has just a $`1/\ell`$ share or less of the active mask. On all ones the same forced choices result. Counting only recursive visits through copies of $B$ already gives at least $`(n+1)^j`$ base visits. Each such call restores the whole support of its instance on entry.

For the second part take $`p=\lfloor \ell/4\rfloor`$, three new core bits and fresh triples $`(x_i,t_i,s_i)`$, $`1\le i\le p`$. Write $K$ for the test that all core bits are zero. Modify the [projection control](comparison.md#a-separate-route-through-projected-functions) as follows, with $`\overline T_i`$ written as an OR of negative literals.

```math
 \begin{aligned}
 T_i&=t_i\land s_i,\qquad C_i=\overline T_i\lor\neg x_i,\\[0pt]
 P_0&=K\land\bigwedge_{a=1}^p\neg x_a,\qquad
 Z_i=K\land\bigwedge_{a\lt i}C_a\land\bigwedge_{a\gt i}\neg x_a,\\[0pt]
 Q_i&=P_{i-1}\lor (x_i\land Z_i),\\[0pt]
 P_i&=(T_i\land P_{i-1})\lor(\overline T_i\land Q_i).
 \end{aligned}
```

As before $`Q_i=Z_i`$ and $`P_i=C_i\land Z_i`$. Join $`P_p`$ and the first part by a disjoint outer AND. The full length is $`n=2\ell^j+3p+3`$. The first part has at most linearly many tree nodes, each costing $`O(n)`$ even with a fresh negative OR and all the wrappers. The second costs $`O(p)`$ by prefix and suffix sharing. Overall size is $`O(n^2)`$.

The outer AND calls the smaller $`P_p`$ first with mask size $`3p+3\le 2\ell`$. This happens for **any** threshold, so the analysis of the first part also applies after that call, with either the whole root mask or the support of the first part. Take all core and $x$ bits zero and the whole first part true. When $`F\ge\ell`$, each choice AND inside $`P_i`$ must test the two-position term first, since the other side still contains at least the three core sites. The threshold passes since $`2F\ge 3p+3`$. Consequently entry to the second job intersects with its support. The direct $`P_{i-1}`$ choice keeps $`x_i`$. The $`Q_i`$ choice drops it and continues to $`P_{i-1}`$ by its first alternative. That alternative is forced since the dropped $`x_i`$ is read as zero. Each lower-index triple is still active until its own choice.

All $`2^p`$ settings of the $`T_i`$ are possible. At $`P_0`$ the resulting remaining predicates, after fixing the pending first part true, are $K$ times the different conjunctions of retained $`\neg x_i`$. They are distinct even as functions on the full original inputs. Thus merely merging equal remaining functions cannot remove this cost. A redesign exploiting past observations, changing the schedule or changing the implementation is outside the assertion. Indeed testing the base bits of the first part, $K$ and all the $`C_i`$ gives a linear-size deterministic program.

Taking fixed $j$ greater than a proposed polynomial path exponent forces size $`2^{\Omega(n^{1/j})}`$ for this rule on the displayed family. Alternatively take $`\ell=2^j`$ as $j$ grows. No single choice of factor for each such DAG gives both quasipolynomial size and polynomial path length on that sequence. This identifies a failure of a particular conversion, while leaving more adaptive simulations open.

## Arithmetic check

[Duration.lean](Duration.lean) proves the shrink factor for both marks and the scaled mass bound and summed visit bound per exceptional count, for integer $F$. The layer recurrence and minimum mass per visit are hypotheses, justified by the job tree argument. The combinatorial construction, counting the exceptional edges, the real parameter version and both controls are hand proofs.
