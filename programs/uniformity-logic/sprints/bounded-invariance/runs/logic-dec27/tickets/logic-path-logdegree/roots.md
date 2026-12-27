# Every fixed integer root reaches the same time question

This locates the obstruction immediately above [the subpower algorithm](control.md). Keep the vote threshold $`k=\lceil\log_2(n+1)\rceil`$. For every fixed integer $`r\ge1`$ each of the following degree caps has an inclusive inspector if and only if [the exponential-time clock assertion](upper.md#a-precise-sufficient-time-bound) $H$ holds.

```math
 D=\lfloor k^{1/r}\rfloor \qquad\text{or}\qquad
 D=\lceil k^{1/r}\rceil .
```

In particular the equivalence includes the requested $`D=k`$ at $`r=1`$. It is an equivalence of algorithm existence, without a claim about which side holds. Taking $r$ arbitrarily large brings the obstruction down to arbitrarily small **fixed** powers. No comparison by monotonicity of the caps is needed.

## Upper direction

The [binary certificate](upper.md) still works. Each cap is computable by integer powers and comparisons in polynomial time in $k$ at fixed $r$, is at most $k$, and tends to infinity with a computable onset for $`D\ge C`$. Apply the volume test with this $D$ to get a live part of size polynomial in $k$ whenever the seed fails. All small exceptions are still effectively bounded. The first-witness scan is unchanged.

More generally this upper direction works for any cap tending effectively to infinity, polynomially bounded in $k$ and polynomial-time computable from the binary size. The power in the certificate cost can depend on the fixed cap description. At $`D\le k`$ the upper bound from [the certificate proof](upper.md) applies unchanged.

## Lower direction

Use the [five-arm construction](layout.md) with the following additions. There are still three fixed gate votes, the selector set $I$, and a mandatory frame with $`|I|\ge2`$. Put $`m=D-3`$ at the size under consideration, so any successful reading implies $`m\ge2`$ and $`|I|\le m`$. For that degree the **least possible** value of $k$ is

```math
 Q(m)=(m+c)^r+\delta,\qquad
 (c,\delta)=
 \begin{cases}
 (3,0)&\text{floor},\\[0pt]
 (2,1)&\text{ceiling}.
 \end{cases}
```

Indeed the floor requires $`D^r\le k\lt(D+1)^r`$ and the ceiling requires $`(D-1)^r\lt k\le D^r`$. Expand the fixed polynomial

```math
 Q(m)-(m+3)=\sum_{j=0}^r c_jm^j .
```

Its coefficients are nonnegative integers. The constant term is $`c^r+\delta-3`$, the linear term is $`rc^{r-1}-1`$, and all higher terms come unchanged from the binomial expansion. They count the following additional voters.

1. Add $`c_0`$ new singleton roles. For every $`j\ge1`$ add $`c_j`$ independent lists of $`j+1`$ fresh level roles. In each list require the first level a singleton and each point on every subsequent level to have a parent on the previous level. Make precisely the final level of each list, as well as the singleton roles, eligible like the fixed gate neighbors.
2. For each list add two auxiliary roles. Every nonfinal point needs a neighbor in the first auxiliary role and the root also needs a neighbor in the second. These requirements and all the structure tests in item 1 are mandatory for **every** voter. All the new roles are coded exactly like the old ones, with paths ending at depth $`p+1`$. Here use $`p=s+\max(h,r)+3`$ for the enlarged list of $s$ roles.
3. Every parent in a list has at least three nonchild neighbors. These are the vertex at depth $p$ from its coding path, the first auxiliary neighbor and either a previous-level point or its second auxiliary neighbor. Thus there are at most $m$ children per point and at most $`m^j`$ final points on a list of depth $j$. This uses no assumptions on successful selectors. Shared children can only reduce this bound.

Write $t$ for the number of successful selectors. The resulting inequality is

```math
 Q(m)\le k\le \#\{\text{true starts}\}
    \le 3+t+\sum_{j=0}^r c_jm^j
    = Q(m)-m+t\le Q(m).
```

Consequently $`t=|I|=m`$ and $`k=Q(m)`$. Apply the original [parent and digit proof](layout.md#equality-at-every-parent) and [grid checks](grid.md) without change. These enforce blank acceptance by time $`m^a-1`$.

Conversely realize the extra lists as complete trees of branching $m$ with fresh individual auxiliary neighbors. Each role has at most $`m^{\max(h,r)+2}`$ points at $`m\ge4`$. Indeed the old roles have at most $`9m^h`$ points in total and each new level has at most $`m^r`$. The auxiliary roles for a tree have at most $`1+m+\cdots+m^{r-1}\le m^r`$ points each. The shortest coding depth is now $`\max(h,r)+4`$. Grouping in batches as in [the realization](grid.md#realization-with-the-stated-degree) fits, with maximum degree still $`m+3`$. Every additional list reaches its entire vote allowance.

The new live size is at most $`2+5(p+4)+m+ps\,m^{\max(h,r)+2}`$. For all effectively sufficiently large $m$ this fits at $`2^{Q(m)-1}`$, the first size with $`k=Q(m)`$. Use the ratio argument of [the size proof](grid.md#ambient-size-and-cost) since $`Q(m+1)\ge Q(m)+1`$. The false starts suffice since $`2^{k-1}\ge2k`$ at $`k\ge4`$. All arithmetic here is external to the graph sentence.

## Paying for the larger unary query

To decide the question in $H$ for machine $P$, power $a$ and positive argument $t$, compile the preceding graph sentence at power $ra$, independently of $t$. Take $m$ least with $`m^r\ge t`$. Below the fixed onset use exhaustive bounded simulation. Otherwise query through $`2^{Q(m)-1}`$. Its binary length $`Q(m)`$ is $`O_r(t+1)`$ because $`m\le t^{1/r}+1`$. The unary query and the graph inspector together therefore take $`2^{O_{P,a,r}(t+1)}`$ time.

Acceptance by $`t^a-1`$ ensures a graph there. Any positive query implies some acceptance since every qualifying graph enforces the computation checks. In fact its parameter is at most $m$ by strict increase of $Q$. For a positive query enumerate all branches in increasing step count through $`t^a-1`$, stopping on acceptance. This fixes possible overshoot. If this scan starts there is a fixed first acceptance time, so its total enumeration work is bounded for the fixed machine. Otherwise reject. Reject zero separately. For $`r=1`$ there is no overshoot at this stage.

## Controls

[rootcaps.py](rootcaps.py) implements the extra roles and full two-variable checks on top of [the compiler](compiler.py). It verifies 4,064 coefficient budgets and both adjacent degree changes for roots one through sixteen, with $`2\le m\le128`$. For $`r=2`$ and $`m=4`$, the floor layout produced 49 eligible voters on 1,854 live points and the ceiling layout 37 on 1,242. Both had degree seven. All eligible points voted, and a center, the empty word and an isolate did not. Deleting a required parent edge defeated the reading at a fixed voter, the disconnected child and a selector. The checks use three representative isolates and compute the enormous padded sizes by arithmetic. Isolated starts cannot pass the frame, and changes among isolates preserve active answers. The proof of the general counting bounds is by hand.

```sh
python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/rootcaps.py
```
