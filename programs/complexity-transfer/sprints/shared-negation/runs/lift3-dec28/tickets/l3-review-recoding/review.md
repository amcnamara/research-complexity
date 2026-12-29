# Recoding the full NOT record on arbitrary positive chains

**Confirmed for every fixed bound in $`2^k=O(P)`$.** Write $`2^k\le CP`$ eventually, with $C$ fixed. The [pinned construction](https://github.com/amcnamara/research-complexity/blob/b57c6cb161fdc32106d56ea9fa0f0b3d7d9a8308/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-cube-agreement/interval.md) with $t=k$ gives a single separator with $k+1$ NOTs and at most

```math
 s+1+2\lceil\log_2(16k)\rceil u+O_C(P^2)
```

gates. Every nonempty simultaneous constant replacement of NOT outputs breaks correctness. On every strictly increasing coordinatewise chain of at least $`\varepsilon P`$ positives of raw weights in $`[v,4v]`$ and for every choice of $d$ distinct new NOT gates, the number of patterns of their **actual inputs** is at least

```math
 \frac{\varepsilon}{2C+6/7}\,2^d,\qquad 1\le d\le k+1.
```

The literal $`P^8`$ cap follows under the proposed little-o assumption. **A constant depending only on the chain fraction across arbitrarily large choices of $C$ is impossible.** The distinction matters if $`\Omega_\varepsilon`$ is read as imposing that extra uniformity.

The [parent summary](../../results/l3-cube-agreement.json) concerns a growing saving and installed socket faces. Its [full construction](../l3-cube-agreement/result.md#what-changes-under-re-encoding) allows $`2^k=O(P)`$. I derive the all-chain statement below from (7)–(10) in [the interval proof](../l3-cube-agreement/interval.md). The proof uses neither a face nor unit weight increments. There is no verdict here on transforming fewer than $k$ old gates, subsequent pruning, the same-count variant or the traversal converse.

## Two promised inputs at opposite extremes

Keep the [ordered split experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), labels, split trees, requests, matching and first-core singleton charge fixed. There are $P=16v$ raw ports. The positives are all supersets of coherent rows and negatives all subsets of common table columns with the prescribed local parities. The decision is deterministic, nonuniform and exact on the closures, free elsewhere. Count each physical binary AND or OR and unary NOT once, including input complements. Write $s$ for the original total size and $u$ for the number of binary gates having both a NOT ancestor and a NOT descendant. Take any topological order of the $`k\ge1`$ NOTs. Let $p$ be the integer of their input bits, first bit most significant.

Increasing the raw word cannot decrease $p$. At the first different gate all previous NOT outputs agree and its remaining computation is positive. Take $a$ to be the minimum $p$ on positives and $B$ the maximum on negatives. Put $`L_0=\min(a,B)`$ and $`z=\min(B,\max(L_0,p))`$. The constants are nonuniform. On the promise $`p\lt z`$ forces rejection and $`p\gt z`$ forces acceptance. This includes $`a\gt B`$, when the interval collapses.

A positive attaining $a$ can be reduced to a coherent row of weight $v$ without changing $p$. Enlarge a maximizing negative to a full column. Each two-entry table is affine on the address bit. A vertex incident to a nonzero slope has eight permitted tuples. With all slopes zero it has either zero or sixteen. Pair up empty vertices, leaving at most one unmatched. For each pair toggle the offsets on a path joining them. Only the endpoints change their parity demands, so this only adds tuples. Connectedness suffices. The enlarged negative has weight at least $`8(v-1)\ge4v`$, and still has $p=B$.

## What the physical NOT inputs encode

Use $`N=2^k`$, $`h=k+1`$, $`b=\lceil\log_2(16k)\rceil`$ and $`D=2^b`$. With $w$ the raw weight define

```math
 \begin{aligned}
 A(x)&=x+\sum_{t=0}^{k-1}\lfloor 2^t/D\rfloor\lfloor x/2^t\rfloor,\\[0pt]
 W_0&=3N/2,\qquad Q=W_0-A(B)+A(L_0),\\[0pt]
 q(w)&=\left\lfloor Q\min(3v,\max(0,w-v))/(3v)\right\rfloor,\\[0pt]
 Y&=A(z)-A(L_0)+q(w).
 \end{aligned}
```

Each bonus term is nondecreasing and at most $x/D$. Thus $`Q\gt7N/16`$ and $`0\le Y\le W_0`$. At the two promised witnesses $Y$ equals zero and $`W_0`$, respectively. At a split on digit $i$ the score jumps by at least $`1+\lfloor 2^{k-i}/D\rfloor`$ from the corresponding term and the base increment. Rounding $z$ down to its first $r$ bits loses at most twice the discarded suffix in score. Larger scales are unchanged and each smaller scale loses at most the suffix divided by $D$. These are the inequalities in the earlier [score audit](../l3-review-residual/Code.lean), valid here since $`D\ge k`$. Write $`Y_r`$ for the result after this rounding, flooring the score difference at zero before adding $q$.

Starting at $L=0$, for $`0\le j\lt h`$ use

```math
 \begin{aligned}
 r_j&=\min(k,j+b),\quad e_j=
 \begin{cases}2^{k-r_j+1}-1&r_j\lt k,\\[0pt]0&r_j=k,\end{cases}\\[0pt]
 W_{j+1}&=\lfloor W_j/2\rfloor+e_j,\quad m_j=W_j-W_{j+1},\\[0pt]
 c_j&=[Y_{r_j}\ge L+m_j],\quad L\gets L+c_jm_j.
 \end{aligned}
```

Each nonzero scaled error $`2^{j+1}e_j`$ is below $4N/D$ and there are at most $k$ of them. Hence $`2^jW_j\lt2N`$ at all depths, so $`W_h=0`$. Also $`W_j\ge2^{k-j}`$ through $j=k$ by integer halving. Thus $`W_{j+1}\lt N/2^j\le W_j`$, making every increment positive. The invariant $`L\le Y\le L+W_j`$ advances on yes by the one-sided estimate and on no by $`m_j-1+e_j\le W_{j+1}`$. In particular the sum of taken increments is exactly $Y$. The witnesses force the all-zero and all-one histories because the increments sum to $`W_0`$.

Let $`G_j(x,q)`$ denote the integer of the first $j$ answers on word $x$ clamped to the same interval. It is nondecreasing in both arguments by the first different answer with identical past. The first $`r_j`$ bits of $x$ determine $`G_{j+1}(x,q)`$ for fixed $q$, since rounding down commutes with clamping if the endpoints are also rounded. For fixed word and threshold, comparing a history to that threshold costs a monotone raw weight test.

### Realizing these comparisons without extra complements

Cut the old NOT outputs. Call the resulting incoming producers $`R_i`$ and their substitute outputs $`S_i`$. With the true virtual supplies $`S_i=1-z_i`$, the old positive gates may compute different values from the originals. The following check handles precisely this difference.

For a pair $R,S$ and tail $F$ use $`(R\land S)\lor((R\lor S)\land F)`$. Folding back from the end lets the first equal pair override the entire suffix. For the known virtual prefix before digit $i$, let $x$ be its last extension with bit $i$ zero. Produce the virtual digit as one if $`x\lt L_0`$, zero if $`x\ge B`$, and otherwise fold earlier raw pairs into $`R_i`$. Until the old and virtual prefixes first differ the raw producers are exact. At that first difference two ones mean the old word is greater, two zeros smaller. With no difference the current producer tests the split directly. This gives $`[z\gt x]`$. The same fold of all raw pairs into the cut output gives a bit $F$ equal to the old decision if $p=z$, and the required constant on either outside range.

History and virtual prefix flags branch by AND with the corresponding one and zero wires. Before round $j$ permanently recover through $`l_j=\max(0,j-b-1)`$. Finish through $k$ at depth $h$. For each new permanent digit, at its split $x$ and current history $r$, use zero if $`x\lt L_0`$, one if $`x\ge B`$, otherwise $`[G_j(x,q)\ge r]`$ as supply. On a genuine path this is $`[z\le x]`$. The forward implication for $`z\le x`$ follows from monotonicity. On the other side an equal history would enclose the two scores in the same interval. Their gap exceeds its width because $`2^{k-i}/D\ge 2N/2^j\gt W_j`$ at early settlement, and final width is zero. Each lookup is gated by both flags, even for constant answers.

For the temporary pass on a genuine history $r$, the test $`\Phi(x)=[G_{j+1}(x,q)\ge 2r+1]`$ at $x=z$ is the next answer. At each split through $`r_j`$ pair the virtual producer with the tentative supply $`\Phi(x)`$. Use permanent producer values through $`l_j`$. In later gates use permanent supplies through that index and tentative ones thereafter. Extend the tentative flags by the comparison pairs. While all earlier pairs are opposite the prefix is correct and the producer gives the true digit. Two ones force yes, two zeros no, by monotonicity of $`\Phi`$. Fold the comparison pairs into $`\Phi`$ at the tentative prefix padded by zeros. This terminal is needed only when all pairs are opposite, when the high bits suffice. The internal raw fold and the comparison fold play separate roles.

Each answer is the actual input of one new NOT. Right branches use the answer and left branches its NOT output. Every variable lookup ORs the conjunctions of the two flags and their hardwired threshold tests. At the end OR over flagged virtual words $x$ and histories $r$ with entry

```math
 [G_h(x,q)\gt r]\lor([G_h(x,q)\ge r]\land F).
```

On the unique genuine pair this gives $F$. Exposing the new NOT outputs leaves **only positive logic**, including all flag and comparison gates. No special behavior of an arithmetic operation on inconsistent flags has been assumed.

## A direct test of simultaneous replacements

An independent argument avoids induction on the first damaged history. Fix the raw input. Expose all new NOT outputs as independent Boolean supplies. The vector of their incoming values and every final virtual flag are monotone in the supplies. The actual supplies after any replacements and recomputation form some vector in this cube.

- On the positive witness the genuine supplies are all ones and the inputs all zeros. No supply vector can raise an incoming bit. A replacement by zero therefore kills both branches at its level and the final OR rejects.
- On the negative witness the genuine supplies are all zeros and the inputs all ones. No supply vector can lower an incoming bit or erase the genuine virtual word flag. A replacement by one opens a left branch. Take that branch and right branches everywhere else. This history is live and strictly smaller than the genuine maximum, so the strict part of the final entry accepts.

Any nonempty replacement fails. A mixture fails on **both** witnesses. This is a property of the stated wiring with all uses changed and all other gates retained.

## All long chains, including skipped weights

On comparable words the clamped score and offset are each nondecreasing. Equal full histories imply equal $Y$, so both contributions agree. In $`[v,4v]`$ the endpoint weights $w,w'$ of one fiber then satisfy $`Q(w'-w)\lt3v`$. Distinct elements of a strict chain have distinct integer weights. Thus at most $`\lceil3v/Q\rceil`$ of them realize a single history, regardless of jumps. No socket installation or goodness assumption enters.

There are $`2^{h-d}`$ possible full histories per pattern on any $d$ specified positions. The maximum number of visits to that pattern is at most

```math
 2^{h-d}\lceil3v/Q\rceil
 \le (2N+6P/7)/2^d .
```

Dividing the chain length by this bound and using $`N\le CP`$ gives the claim, simultaneously for all chains and choices of positions. In particular the positions may be chosen after seeing the chain.

**Limit of uniformity.** Start at a coherent row and add one port at a time through weight $4v$. This gives $3v+1$ positives and works for $`\varepsilon=1/8`$. For each fixed integer $`m\ge1`$, take $`k=\lceil\log_2 P\rceil+m`$. An admissible initial circuit exists by OR-ing the conjunctions for all coherent rows and padding with redundant NOTs. This decision rejects every negative by odd total charge. The padding can feed the output through disjunctions masked by zero. Even under size slack one can pad the [reviewed polynomial-size separator](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md). Each such family satisfies $`2^k=O(P)`$. At $d=k+1$ **any** recoding realizes a fraction at most $`(3v+1)/(2^{m+1}P)`$ of the possible words on this chain. This rules out a common positive constant as $m$ ranges without bound. If $`2^k=o(P)`$ as in the parent's growing-saving application, taking $C=1$ eventually suffices.

## Gate count and cap

Build each old binary gate once permanently after its latest NOT ancestor settles. For a gate with last ancestor index $i$ and first NOT descendant index $f$, make a temporary copy only if $`l_j\lt i`$ and $`f\le r_j`$. A missing ancestor means the gate is already permanent. With no descendant it is needed only for the final computation. Each binary predecessor of a copied gate has no later first use and no later last dependency, so it is present in this pass or already permanent. Copies are shared by all consumers in that pass, regardless of the number of possible prefixes. Since $`i\lt f`$, the round must satisfy

```math
 i+1\le j+b\le i+2b .
```

Thus each of the $u$ eligible physical gates costs at most $2b$ extra copies. Replacing $k$ NOTs by $h$ adds one gate.

All raw weight thresholds cost at most $P(P+1)$ binary gates by inserting one input at a time into a unary count. A lookup for prefixes of length $i$ and histories of length $j$ costs $`O(2^{i+j})`$, including conjunctions, constants and the OR. Summing over all prefixes per round and all rounds costs $`O(2^{h+k})`$ by two geometric sums. The permanent lookups and the final table fit this bound too. Flag expansions and raw and comparison folds add $`O(h2^k+k^3)`$ gates. Inputs, constants, wires, depth and fan-out are free. This gives the stated price. Since $`u\le s`$ and $`b=O(\log_2\log_2 P)`$, the total is $`o(P^8)`$ if $`s=o(P^8/\log_2\log_2 P)`$. The price alone gives no such slack at $s=P^8$.

## Checks and comparison

I previously reviewed this run's merge, scores, windows, cover, formulas and faces, projections, band selector, residual replay and two-use bound. I knew the earlier shift question, first-difference guards, weighted search and copying by layer. The pre-disclosure test focused on skipped weights, padding, mixed simultaneous edits and uniformity in the hidden constant. All 14 pinned files including the result matched their recorded hashes.

Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-recoding/verify.py` from the root with the pinned Git object and local Lean libraries available.

- [Independent implementation](check.py) evaluates physical gates in parallel across tests on the complete five-vertex graph with singleton charge. Its original separator checks all 1,024 coherent assignments. The examples include a singleton clamp, a 770-gate shared section between NOTs, consecutive NOTs and dead padding. Across three circuits 4,158 unedited evaluations and all 978 nonempty replacement assignments passed, including 784 mixed edits with both witnesses failing. These small examples settle at completion. Separate scalar tests checked 24,492 projections on chains of weights, including skipped weights, and 4,096 carry splits through 64 digits, 2,865 before the final depth.
- [Extremes.lean](Extremes.lean) proves both endpoint implications given positivity and the terminal rule, the distance inequality given equality of sums, and the copy window. Lean 4.19.0, Mathlib `c44e0c8ee`, trust zero, warnings as errors. The endpoint lemmas report no axioms, `sameHistory` uses `propext` and `Quot.sound` and `copyWindow` additionally uses `Classical.choice`.
- [The runner](verify.py) repeats the pinned `interval.py` tests. They passed 13,336 ordinary and 6,328 edited endpoint evaluations, 2,208 widths, 28,596 settlement inequalities, 12,183 ordered inputs and 21 longer passes with 273 first faults. These are logical tests. The general physical construction, witness calibration, projection count and asymptotics are hand proofs.

The [earlier shift](https://github.com/amcnamara/research-complexity/blob/6b215e7386dd6cc2b8730e9df485eb579194f08b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-cert/shift.md) and [clipped grid](https://github.com/amcnamara/research-complexity/blob/6b215e7386dd6cc2b8730e9df485eb579194f08b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-spread/grid.md) address spread with linear worst-case replay in $k$. The [residual search](https://github.com/amcnamara/research-complexity/blob/62290ffd3f8260f650550fa122e46995b6976dba/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/interval.md) supplies the weighted score method. Here the calibrated offset and the reductions in width enable the one-extra-NOT budget and two opposite extremes.

[Fischer, April 1996 revision, Theorem 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=20) allows the input inversion budget. [Amireddy, Jayasurya and Sarma, v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) controls monotone query height. [Kardeş, v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) provides fixed savings for monotone families. These statements do not certify spread and sensitivity of the particular wires.

I searched the program and historical indexes lexically and semantically for transcript spread, negation complexity and monotone queries. The historical index flagged staleness. I checked references and citations for `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `2301.00136` and `10.1007/978-3-030-58150-3_23`, plus `2612.00464` and its arXiv DOI. S2AG CS v2 dates to 10 November 2026 with citing years from 2020, Crossref links July 2026 and arXiv metadata through 25 December. The December preprint lacked an S2AG record and had five citing OpenAlex entries in the 26 December update. I did not reconcile all publication versions. Priority remains open.
