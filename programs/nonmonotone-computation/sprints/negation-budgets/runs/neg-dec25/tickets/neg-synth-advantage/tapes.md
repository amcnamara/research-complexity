# A conditional family with two different tape thresholds

Use the **same** [margin family](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/family.md) at every tape and every coefficient. Its [review](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md) treats the exact budgets. Assume as there that for all sufficiently large $m$ there are total increasing seeds $`g_m`$ of ordinary size at most $`m^A`$ with monotone size at least $`2^{\xi m}`$ for fixed $`A,\xi\gt0`$. The tape consequences below are additional and conditional. No hardness of approximating a seed is needed.

Fix a source degree $`a\gt1`$ and a positive integer $q$. The family has all inputs essential, size at most $`N^a`$ and at most $`p_0`$ NOTs for all large $N$. Put $`\ell=\log_2 N`$ and

```math
H_*=\ell+\tfrac12\log_2\ell,\qquad s_H=\min(\sqrt H,\ell).
```

Charge at most one NOT in the whole internal circuit. Impose only that its [residual guard](selector.md) after **each** tape fixing has deterministic decision-tree depth at most $q$. The continuation can still use all inputs, and the circuit may be redesigned without any relation to the source. For an integer cap $H$ on independent fair bits the following hold at every sufficiently large length.

* At size $`N^B`$ for fixed $`B\ge1`$, even strict pointwise success requires $`H\ge H_*-O_{B,q}(1)`$. The signed advantage is at most $`O_{B,q}(s_H/N)`$.
* For **each** fixed $`d\ge0`$ and $`C\gt0`$, there is one polynomial size bound for all $`H\ge H_*-d`$ giving signed advantage at least $`C s_H/N`$, even with $q=1$. An external list of positive circuits and negative literals already attains any fixed coefficient of $`\ell/N`$.

Constants may also depend on the fixed family. Thus $`H_*-H\to\infty`$ excludes every polynomial eventually even for strict success, and $`H=o(\ell^2)`$ excludes every polynomial eventually at any fixed positive coefficient of $`\ell/N`$. Both onset statements allow the degree to change with the requested fixed constants. Exceeding the onset by any fixed amount does not supply a single degree for all coefficients, by [the external obstruction (11)](schedules.md#a-single-conditional-control-against-coefficient-drift).

**Contrast with unrestricted guards.** The [exact budgets and internal switch](universal.md#decision) give any fixed coefficient of $`\ell/N`$ on this very family with $L-r+O(1)$ coins, where $`L=\lfloor\ell\rfloor`$ and $`r=\lfloor\log_2 L\rfloor`$. A tape cap below $L-r$ by an unbounded amount eventually makes strict success impossible at polynomial cost by (11) and the dyadic grid. Hence the coefficient and strict-success thresholds split when the residual guard is restricted. These statements concern **existence** across all circuits for this family.

## A list of any small linear size

Recall the parameters $`K=2^{L-r}`$ and, for $`i_0\le i\le r`$,

```math
T_i=K/2^{4i},\quad D_i=\lfloor L/2^i\rfloor,\quad
m_i=2^{3i}D_i-1.
```

The family ORs $`T_i`$ private copies of $`g_{m_i}`$ per group, then ORs a positive essentiality term. Fix **any** $`R\ge1`$ and $`\varepsilon\gt0`$ and set $`D=\lceil RL\rceil`$. We construct a list of length $`J\le\varepsilon N`$ whose signed count of correct minus incorrect votes on each input is at least $D$. All votes are positive circuits or single complemented variables.

Choose a sufficiently large fixed group index $`j\ge i_0`$. Group the essentiality term and all groups with $`i\lt j`$ into one positive circuit. Each of these seed ballots has $`O_j(\log N)`$ inputs, so a positive truth-table DNF suffices. Include $D$ votes of this circuit. For each ballot in a group $`i\ge j`$, apply [sliding votes](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md#from-bands-to-votes) at width $`D_i`$ and repeat its list $`z_i=\lceil D/D_i\rceil`$ times. For a ballot value $f$ each repetition has length $`2m_i+D_i`$ and contains $`m_i+D_i f`$ ones. **Every** clipped interval is available at polynomial cost by [the local band estimate](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/family.md#a-single-source-price), which is independent of its starting weight. The shortened intervals at either end obey the same bound by the same subset count or by extending and clipping.

Write $`U=\sum_{i\ge j}T_i z_i m_i`$ and $`V=D+\sum_{i\ge j}T_i z_iD_i`$. At this point the length is $2U+V$, with exactly $U$ ones on no inputs and at least $U+D$ ones on yes inputs. Append $V-D$ constant ones. The claimed margin follows at length

```math
J=2U+2V-D .
```

Since $`z_iD_i\le D+D_i=O_R(L)`$ and $`KL\lt2N`$, we have $`U=O_R(N\sum_{i\ge j}2^{-i})`$ and $`V=D+O_R(N\sum_{i\ge j}2^{-4i})`$. Choose $j$ large enough, independently of $N$. This proves the list assertion. For fixed $j$ the length is also $`\Omega_j(N)`$ eventually by group $j$ alone. Nothing in this construction claims a polynomial exponent uniform in $j$.

## Spending the coins

For $`H\ge128\ell`$, use (14) of [the selector comparison](selector.md) with this list and $m$ the largest even integer at most $`\min(H/2,\ell^2)`$. As in [the calculation for middle agreement](entropy.md#from-middle-agreement-to-internal-advantage), the extra tape fits. With $`\varepsilon=1`$ take $R$ sufficiently large for coefficient $C$.

For $`H_*-d\le H\lt128\ell`$ take the largest even integer $`h\le\min(H,H_*)`$. The central layer of the $h$-cube has at least $`2^h/(4\sqrt h)\ge c_d N`$ words at all large lengths, by the center estimate in [the window construction](selector.md#a-window-of-positive-events). Use a list of length at most $`c_d N`$. Assign its entries to different central words and fill the other central words with balanced constants up to one vote. Outside the central layer, output the upper-side indicator $`[|R'|\gt h/2]`$ on the $h$ fair bits $R'$. The two outer regions balance exactly.

For each assigned central word test the AND of its high positions. On the central layer this identifies it uniquely. Form the positive guard by ORing the upper-side indicator with the OR of these tests masked by the selected guard. Use the same masking and upper-side indicator for the continuations, sharing the one NOT as in [the switch](selector.md#one-shared-switch). Each residual guard is constant or a single input. This costs polynomial size even with a separate test per central word. Advantage is at least

```math
(D-1)/2^h\ge(D-1)/(N\sqrt\ell).
```

Since $`s_H\le\sqrt{128\ell}`$, choosing $R$ large enough for $C$ suffices. This gives a common size exponent for the two ranges.

## Why strict success already costs the first threshold

Suppose $`H\lt2\ell`$, as otherwise the strict lower bound holds automatically. For a label $`g_{R'}`$ take its accepting fraction on uniform data. This is one of $`2^q+1`$ values. For each value take one representative coin word per distinct label with that fraction. These representatives form an antichain. Comparable tapes give ordered functions, and equal fractions then force equality. Any antichain has size at most $`\binom H{\lfloor H/2\rfloor}`$, since a uniform permutation chain hits each member at weight $w$ with probability $`1/\binom H w`$ and hits at most one. Thus all labels together use at most

```math
2^q(2^q+1)\binom H{\lfloor H/2\rfloor}
```

data variables. We show they must use $`\Omega_{B,q}(N)`$.

Take $i$ fixed so large that $`\xi 4^i/2\gt B+6`$. Eventually $`T_i m_i=\Theta_i(N)`$, since $`m_i/\ell\to4^i`$ and $`K=\Theta(N/\ell)`$. If the label union has fewer than $`\xi T_i m_i/4`$ variables, one ballot in this group has fewer than $`\xi m_i/4`$ exposed coordinates. Restrict to this ballot alone, turning the essentiality term off. On each exposed coordinate choose a value preserving at least half of the quantity “monotone size plus two”. Indeed for an increasing bit $f$,

```math
M(f)+2\le (M(f_0)+2)+(M(f_1)+2)
```

by $`f=f_0\lor(x\land f_1)`$, where $M$ is monotone size. Thus the final slice has size plus two at least $`2^{3\xi m_i/4}`$. Every guard is now constant for each fixed tape, so each output has a positive implementation of size at most $`N^B`$. Count the outputs over all $`2^H\le N^2`$ tapes and take strict majority. This gives the slice at cost $`O(N^{B+2}+N^4)`$, impossible eventually. The union must have linear size.

Consequently $`2^H=\Omega_{B,q}(N)`$, then the central binomial upper bound $`O(2^H/\sqrt H)`$ gives $`H\ge H_*-O_{B,q}(1)`$. The binomial upper follows already by summing the central $`\lfloor\sqrt H/8\rfloor+1`$ comparable point masses as in the window estimate, or using the next even length for odd $H$.

## Why higher advantage costs more

The bound $`\gamma=O_B(\ell/N)`$ already follows from (11) by freezing all coins. Suppose $`\gamma\ge1/N`$ and $`H\ge1`$, since smaller positive advantages are covered by the stated bound and zero tapes were excluded above. Use the heavy labels from [(16)](entropy.md#entropy-of-the-residual-guard). Fix a group $i$ with $`\xi 4^i\gt B+9`$. Discard whole ballots meeting any variable of a heavy label. There are at most $`2^q\sqrt N=o(T_i)`$ such ballots. Keep the other ballots in this group and set everything else low. The restricted target is the OR of at least $`T_i/2`$ disjoint copies. All heavy labels are now constant guards.

Take $`J'=\lceil16(N+1)/\gamma^2\rceil`$ tape samples. Fix a list retaining signed advantage at least $`\gamma/2`$ and using at most $`4\theta J'`$ light labels by [the sampling bound](calibration.md#external-mean-to-exact) and Markov, with the zero-mass case immediate. Replace the NOT by a constant in each heavy draw. In (4) the guard count is now at most $`4\theta J'`$, so the resulting width is at most $`8\theta/\gamma`$ at positive cut cost $`P=O(N^{B+3}+N^6)`$. By [Fathi, Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9), the same width must be at least

```math
(T_i/2)\,w_P(g_{m_i})\ge T_i/2
```

since $`M(g_{m_i})\gt P`$ eventually. Hence $`\gamma\le16\theta/T_i=O_{B,q}(s_H/N)`$ by (16). This proves the bound at all large lengths, with $i$ fixed **after** the target degree. The seed premise remains external, and no lower bound here applies to unbounded residual depth at this tape scale.
