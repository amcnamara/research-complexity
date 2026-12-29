# One residual answer with partial replay

**MERGE · reuse · candidate.** Keep [the fixed experiment, rank and price convention](guard.md) and [both reviewed local predicates](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Write $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. All claims use the labelled ordered split family, singleton charge at the first core vertex, both full closures and zero error. Only the raw ports are inputs. Depth, wires, constants and fan-out are free. Pay once for every physical AND, OR and NOT, including input complements. A residual of $u$ binary gates and $k$ unary NOTs is correct on $`U\cap Z,V\cap Z`$. Put $s=u+k$, $`k_0=\lceil\log_2 m\rceil`$, $`h=\max(k,k_0)`$, with $`R=\lfloor|x|/w\rfloor`$, $`w=\lfloor c\ell\rfloor`$ and $`m=1+\lfloor P/w\rfloor`$. Use the fixed positive constant of the reviewed construction. In the conversion below there is no test for membership in $Z$.

## Direct sufficient test on a supplied circuit

Choose $b$ of the old NOTs closed under taking NOT ancestors. Equivalently use a prefix of some topological order. Keep their complete input computations. For the rest of the residual **follow both orientations only where needed**, starting at the answer in positive orientation. At a removed NOT switch orientation. At a binary gate propagate the current orientation to both children, dualizing the operation in negative orientation. Stop at a kept NOT, for which both wires will be supplied. Stop also at any positive subcircuit of the raw inputs that one elects to treat as a single observation. Raw inputs are observations by default. Keep any original binary gate once in ordinary orientation. Let $`D\le u`$ count the additional dual binary gates visited, merging all requests for the same gate. This rule works also for a kept producer used elsewhere. If visited in negative orientation, its kept NOT already supplies the desired wire.

Let $q$ count the distinct observations reached in negative orientation. Let $g$ count the distinct binary gates with both a kept NOT ancestor and a kept NOT descendant. Count the original graph, including every bypass. With

```math
 H=\max(b,\lceil\log_2(m+q)\rceil),\qquad d=\lceil\log_2(H+1)\rceil
```

one full separator has at most $H+3$ NOTs and

```math
 u+D+(2d+2)g+O(P^{7/2}) \qquad (q=O(P),\ H\le\ell+O(1)).
 \qquad (1)
```

In particular for $`q=O(2^h)`$ and $`g=O(s/L)+o(P^8/L)`$ this gives $h+O(1)$ NOTs and $`O(s)+o(P^8)`$ gates. Here $`k\le\lceil\ell\rceil`$. A large raw producer can feed the retained and removed parts simultaneously. Arbitrarily expensive adjacent layers after the cut may use **all** $P$ raw inputs positively, any changing sets of the earlier producers in either orientation through their supplied pairs, and arbitrary sharing. Only the additional negative entrances are counted. Even a negative entrance may be a shared positive function of all ports. There is no bound on the number of uses or the number of changes across interfaces. In the special case $b=0$ omit the interval search entirely, using just $H$ NOTs.

For (1), compute $T$ counting the $q$ observations by positive threshold gates. Combine $Y=R+T$ with the first $b$ old producers by the [interval algorithm](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/interval.md), using $H$ in place of its word length. That algorithm only needs positive thresholds of the second argument. From the final flags for $Y$ and the positive thresholds of each summand return both $R$ and $T$. On the selected sum, lower bounds on its two summands adding to the sum force equality. Recover each observation complement as in [the count construction](guard.md#build-the-circuit), then finish all expensive layers once per requested orientation in circuit order. All temporary replays stop inside the chosen prefix. This argument preserves the old decision everywhere in this special case. The [review of the interval calculation](https://github.com/amcnamara/research-complexity/blob/370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) covers the earlier parent only. The optimization and applications here are separate.

## Use just the demands of the signed answer

A more general test can replace $q$ by a smaller number $A$ measuring the conflicts that must be resolved. This allows **all** raw ports in negative orientation too, subject to a condition. Give a formal positive slot $`y_i`$ to each requested complement. Evaluate the resulting positive answer circuit in the slots with the retained signals true. Use any witnesses of sufficiency as in [the slot rule](guard.md#expose-the-requested-complements). Let $`P_i`$ be the positives in the remaining promise on which a one is required in this slot. Let $`N_i`$ be the negatives there on which zero is required. These sets are only for designing and verifying the circuit. They need no recognition gates.

Prepare groups $a$ of positive veto tests $`V_{aj}`$, $`1\le j\le q_a`$. Each test is computed by a paid positive circuit **before** the search from the raw ports. Within a group let $`t_a=\sum_j V_{aj}`$. Assign each group an offset $`o_a\ge0`$ and an integer budget $`1\le d_a\le q_a`$. Form

```math
 \begin{aligned}
 A&=\max\big(\{0\}\cup\{o_a+d_a:a\text{ a group}\}\big),\\[0pt]
 \delta(x)&=\max\big(\{0\}\cup\{o_a+\min(t_a(x),d_a):t_a(x)\gt 0\}\big).
 \end{aligned}
```

This maximum is a positive unary computation. In particular a group with no active test contributes zero even at a large offset. Use the common sum $`Y=R+\delta`$, with $J=m+A$ possible indices. The interval search on $Y$ and the retained NOTs uses $`H=\max(b,\lceil\log_2 J\rceil)`$. At the end recover $`R,\delta`$ from the selected sum by the same pair of lower bounds.

For each slot allow any list of terms. A term names a group $a$, test $j$ and a trigger $T$. A trigger is a paid positive circuit in raw and already recovered signals. These may include any retained wires, the rank flags and both local results. It cannot use any still unresolved slot or a dependent gate. The following three conditions are sufficient.

1. Cover $`P_i`$ by subsets of the firing sets of the listed triggers. For a covered point $x$ of a term require $`V_{aj}(x)=0`$ and $`t_a(x)\lt d_a`$.
2. At that covered point require $`\delta(x)\le o_a+t_a(x)`$.
3. On every $`x\in N_i`$ where the trigger fires require $`V_{aj}(x)=1`$.

Here and below the covered set of a term can be smaller than its firing set. A simple way to check condition 2 is to draw an edge from group $a'$ to a different group $a$ if a test of $a'$ fires on a covered point for $a$. On an acyclic graph take $`o_a`$ to be the largest sum of preceding budgets on a path to $a$, zero at a source. Then all other contributing groups have value at most $`o_a`$. This charges the largest path sum including its terminal group. Interacting tests in both directions can instead share a group, charging only one plus the maximum number active at its own covered points. Empty groups can be dropped.

For the term supply the AND of its trigger with the following common wire, using the count with test $j$ removed.

```math
 I_{aj}=\bigvee_{t=0}^{d_a-1}
     \left([\delta\le o_a+t]\land[t_a-V_{aj}\ge t]\right).
```

OR these terms to obtain $`y_i`$. On a covered point take $`t=t_a`$. On a required negative where the trigger fires, the count excluding the active veto is $`t_a-1`$. A successful term would require $`t\lt \min(t_a,d_a)`$ and $`\delta\le o_a+t`$, contrary to the contribution of this group. Thus the slot witnesses hold, even if all other slots are inconsistent. Return

```math
 F_-\lor(F_+\land\text{signed answer}).
```

Outside $Z$, $`F_+`$ is true on all required positives and $`F_-`$ false on all required negatives, so the local results alone settle those cases. This proves the full decision. Neither the gates of the discarded signed computation nor its record must be reported. The construction works identically if an explicit positive answer circuit of a different known price is given in place of the orientation procedure.

## Literal cost

Let $B$ be the reviewed local binary price after removing the selector but retaining the weight thresholds. Let $C$ count all added veto, observation and trigger gates, with sharing and without counting an original gate twice. Let $p$ count terms, $K=m(A+1)$ and $J=m+A$. The following extra binary price includes dummy constant gates. Every sum indexed by $a$ is over groups.

```math
 \begin{aligned}
 W={}&\sum_a\left(2q_a^2+2q_a(q_a-1)^2+d_a+q_a(2d_a-1)\right)\\[0pt]
 &+2A+2K+(J-1)+K+(K-m)+(K-A-1)+2p .
 \end{aligned}
```

* Pay for the full and leave-one-out threshold tables in each group as in [the earlier layout](guard.md#literal-price). Bucket the unary tests $`[t_a\ge i]`$ for $`1\le i\le d_a`$ at $`o_a+i`$ with one OR per entry starting from zero. Pay $A$ ORs to accumulate suffixes for the cuts of $`\delta`$. Pay another $A$ ORs for the prefixes of the recovered flags giving $`[\delta\le j]`$ for $`0\le j\lt A`$.
* Compute all $K$ lower corners of the two summands. With one OR per corner starting at zero, bucket by their sum, then $J-1$ ORs for suffixes, using constant one for threshold zero. This supplies the search. On return pay $K$ ANDs of corners with corresponding sum flags and reduce by OR for both sets of flags. Both reductions use nonempty rows.
* Each $`I_{aj}`$ costs $`2d_a-1`$ gates. Each term uses two gates starting the output OR at zero. Empty lists give zero.

With $`b\gt 0`$ let $E$ be [the exact overhead](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/price.md#flags-and-lookups) for length $H$ and $J$ ranks, including the $H+3$ NOTs. Set

```math
 Q=\sum_z\#\{0\le j\lt H+3:\ \max(0,j-d-3)\lt i(z),\ f(z)\le\min(H,j+d)\}.
```

Use the last retained NOT ancestor $i(z)$ or zero and the first retained NOT descendant $f(z)$ or $H+1$ for every binary gate $z$ in the retained computations. The earlier price gives $`Q\le(2d+2)g`$. All other binary gates are downstream or independent and cost nothing in $Q$. If $b=0$ use $`E=4(2^H-1)`$, $Q=0$ for the direct selector. In either case this gives the sufficient literal inequality

```math
 u+D+Q+B+C+W+E+2\ \le\ P^8,
 \qquad
 P^8-s\ \ge\ D+Q+B+C+W+E+2-k .
 \qquad (2)
```

The two forms are equivalent. For (1) take a single group of the $q$ observations as vetoes, offset zero, $`d_a=q`$, with one constant-one trigger per slot. If $q=0$ use no groups. Then $C=0$ for existing observations, $A=q$, $`W=O(P^3)`$ and $`E=O(P^3)`$. More generally $`\sum_a q_a=O(P^2)`$, $`p=O(P^4)`$ and $A=O(P)$ give $`W=O(P^6)`$ even with the separate tables. Charge $C$ independently. This leaves room for polynomially many distinct tests despite a small height. At saturation none of these asymptotic estimates substitutes for (2).

## Examples of the hypothesis

**Grouped weights.** Split raw ports into blocks of length about $`\ell^\beta`$ for a fixed $`\beta=1/2`$ or $1$. In block $B'$ choose $a$ between one and the block length minus one. Suppose a negative literal at a raw slot there need only supply one on positives where this block has weight exactly $a$. Allow every negative demand. Use the trigger that the other ports of this block number at least $a$ and the veto that the whole block has weight at least $a+1$. One veto works for every slot in the block. Pool all vetoes in one group with the full group budget. This costs $`A=O(P/\ell^\beta)`$ even when all $P$ slots occur, every port is active somewhere and different blocks are required together. If one permits a bounded list of counts per block, use a term and a veto per count, with the same order of cost. All threshold tables together cost $`O(P\ell^{2\beta})`$ for bounded lists. No slot is required to have a simple set of demanding inputs.

Without the covering condition a single missed count suffices for failure. A demanded one below $a$ misses the trigger and one above $a$ hits the veto. In contrast, the [single global count](guard.md#count-conflicts-on-a-grid) on the raw observations can charge $`\Omega(P)`$ even on the stated pattern. Hold one block at count $a$ with the slot zero for a one demand, or at $a+1$ with the slot one for a zero demand. Vary the ballast arbitrarily outside this block. Each successive pair of total weights in the same rank over a linear interval then forces a strict step. This is a comparison of demand specifications. It does not assert such witnesses for a small residual separator.

**Changing sets of earlier gates.** If a retained prefix has $b$ NOTs, any later signal before the first removed NOT can be made a positive test by fixing all $b$ earlier NOT outputs. Compute its positive circuits on all $`2^b`$ settings, select the complement after the search by triggers on the known earlier word, and pool each resulting observation as above. For $r$ signals this crude choice can cost $`r2^b`$ tests and $`2^b`$ copies of the relevant intervening gates. It works if those prices fit, for example with a short prefix and small conditional interfaces. An unrestricted signed computation after those signals may have any size charged in (2). The general statement does not require using this expansion.

## Check the conversion

[The two actual input pairs](raw.md) require different new NOT inputs even though the old records agree. This tests the reading of raw ports at the two target scales. Run the local checks from the root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers
python3 -B "$d/conversion.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Bridge.lean"
)
```

[conversion.py](conversion.py) loads the [original replay](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/replay.py) with its file digest checked. It verifies the charged tables, flags, counts, resets at empty groups, clipping and slot obligations. The 504 layouts give 31,744 cases, including 3,968 with nine changing layers of forty binary gates each, one common producer and actual restored inputs. Sixteen toy input pairs agree on weight and retained producer bits while producing different physical histories. The graph example and asymptotic price are hand proofs.

[Bridge.lean](Bridge.lean) checks the two summands, coverage, suppression by an active test, suppression for an entire list, the branch identity and the effect of a changed summand on the decoded history. The axiom reports use none for `covered`, just `propext` for `branch`, and `propext` and `Quot.sound` elsewhere with `Classical.choice` additionally for `summands`. The proof of the wiring order, covering hypotheses and price are outside these checks.
