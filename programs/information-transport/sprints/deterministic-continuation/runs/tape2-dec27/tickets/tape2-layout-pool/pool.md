# Keep almost all the bits of each interval

**LAYOUT · joint selection lemma.** One can choose the constants of [MOTION's density proof](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md) so that, outside original seed mass $`2^{-\Omega_\mu(H)}`$, there is a **single** product of possible alterations on a **single** set of $M$ positions with

```math
32Z\le M\lt32Z+H\le33Z,\qquad
\log_2|\mathcal P|\ge M-Z/512. \qquad (1)
```

All its words preserve the prescribed work for every included machine. This is before removing the YES words. In particular any further exclusions totaling at most $`2^{M-Z/128}`$ words per good seed still leave at least $`2^{M-Z/512-1}`$ genuine negatives for large $n$. The earlier lower estimate $`2^{M/2}`$ alone would not justify that subtraction.

## Marginal and protected work

Keep the **exact** [field planting](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes), including its coefficient order, padding and basis. All logs are binary. For fixed rational $`0\lt\mu\lt1/8`$ and sufficiently large $n$, use

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log S\rceil,\quad Z=SL,\\[0pt]
Q&=2^{\lfloor(\log Z)/2\rfloor-8},\quad d=\lceil4/\mu\rceil,\quad
t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

The first half is $`0^B`$. In the suffix the low argument $x$ in a chunk with polynomial $p$ selects $`U_{x,p(x)}`$ in $`Q^2`$ independent fair bits. Each chunk uses distinct seed cells and two chunks meet in at most $d$ seed cells. Denote the whole planted table by $P$. Its [lookup circuit](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#law-and-costs) uses at most $`S/4096+o(S)`$ gates. The whole YES catalogue has size at most $`2^{8Z}`$. Use binary AND, OR and unary NOT, free input, output selection and fan-out. Free constants give the larger catalogue bound. Two paid constants fit in the circuit. Requiring a negative outside the free-constant catalogue works for both conventions.

Use the [sprint machine](../../../../SPRINT.md#target-and-failure-tests) with full-domain deterministic exact decision. Fixed control and alphabet, one head on a blank two-way work tape, forward pausable input in increasing binary order, permanent marker, no clock, supplied length, reset, advice or feedback. Drain early decisions with a frozen work tape and verdict. Charge all steps through halt. Work moves count unit displacements. The cut after the advance off the zero half precedes any suffix inspection. Each machine has one actual common configuration there, including all its preparation.

Enumerate padded descriptions as in the density proof. Index $i$ allows at most $`2^i`$ states and as many work letters. At each length include all exact deciders for either convention with $`i\le n`$ and $`j^{13}\le t`$, where $j=Ci$ for one sufficiently large integer $C$. This inclusion is semantic. The existential distribution need not be generated efficiently. Each fixed decider is eventually included. For every included index, each mixture in (1) and the reference planting have one of the following properties in the same machine.

* Both reads from the common cut to marker arrival cost at least $`R=\lfloor Bt/j^{12}\rfloor`$ moves.
* The reads have the same move count below $R$. Each run then pays at least $`D_i=\lfloor BH/j^{10}\rfloor`$ post-marker crossings on the original read span, with a cap per edge as in the density proof. For a fixed linear YES read cap its common changed-site conclusion also survives.

Here $`D_i`$ denotes the return target, distinct from the mask scale $Z$. Since $`D_i\ge R`$ and $`t=\Theta_\mu(\sqrt S)`$, both executions cost $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ moves after the shared cut, before adding any preparation cost. In particular the guarantee when *both reads are expensive* will survive further selection. The argument uses the global stops of density.md. No local persistence refinement is needed.

## Retune the two losses separately

Fix $`\alpha=2^{-16}`$ before choosing $C$. The same proof allows any sufficiently small **fixed** positive $`\alpha`$ with the corresponding change of (1). Here are the dependencies, since a loss tending to zero with $n$ in the motion constant would change the conclusion.

1. Keep [the load-dependent widths and stops](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#one-width-per-observed-read). With $p$ the observed read moves through the stop, use $`a=1+\lfloor p/B\rfloor`$, $`W=j^4aH`$, $`V=j^3W`$. In particular $`V\le2Q^2/j^5`$, $`V/H\le2t/j^5`$, $`p/W\le B/(j^4H)`$. The preliminary discard of overused tiles in [Surviving intervals](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#surviving-intervals) can keep its original constants. That discard uses a separate $V$-advance catalogue argument with two join snapshots. It needs only the old half-rate pattern count, loses $o(B)$ input positions outside the old exceptional event, and imposes no half-rate loss on the intervals used below. Split intervals and exposed stops cost at most $`(n+1)H+2B\sum_i j^{-4}`$. Keep total discards below $B/4$.
2. In [the repeated record estimate (5)](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#cost-after-repeating-the-records), divide by $B$. The upper bound is
```math
o(1)+O_\mu\!\left(\sum_i\left[j^{-9}+i j^{-7}+
 (i+\log(2j)+1)j^{-7}+i j^{-4}\right]\right).
```
The four terms cover repeated read visits, clipped return lists, sparse exterior differences and cropped visits charged once per input interval. Coding constants can be held fixed as $C$ increases, using $O(n)$ header fields for the actual widths and positions. For instance $`j^{13}\le t`$ and $`V\le 2Q^2`$ bound all such fields. Since $j=Ci$, take $C$ large, then $n$ large, to make this less than $`\alpha/8`$. At most $`B/(8H)`$ intervals can have a joint description longer than $`\alpha H`$. At least $`B/(2H)`$ whole intervals remain.
3. For each **fixed string** describing an interval $J$ and its affected tiles, let $E$ be the union of other input positions consumed by those tiles across all included machines. These sets are determined by the description, before looking at the random seed. The fresh coordinate estimate of [the joint count](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#one-choice-of-edits-works-for-all-the-readings) gives at least
```math
H\left(1-d/t-6d\sum_i j^{-5}\right)\ge (1-\alpha)H
```
coordinates of $J$ distinct there and absent on $E$. Indeed each relevant tile meets at most $`3V/Q`$ chunks and $J$ consists of whole chunks. Enlarge the same fixed $C$ to satisfy this second small-loss requirement.

Condition only on the seed cells used on $E$. Every particular pattern on $J$ has conditional probability at most $`2^{-(1-\alpha)H}`$. For this description and fixed side value let the available patterns be those attained by some planting with that description and side value. If their number is below $`2^{(1-3\alpha)H}`$, the conditional probability that the description occurs is at most $`2^{-2\alpha H}`$. Average over side values, then union over fewer than $`2^{1+\alpha H}`$ short strings. Thus outside additional original seed mass $`2^{1-\alpha H}`$ all retained intervals on the actual reference have the higher rate. There is no conditioning on the adaptive record having occurred.

## Simultaneous mixture

Take $`m=\lceil32Z/H\rceil`$ nonconflicting intervals as in the pinned proof. Greedy selection succeeds since each rules out at most $`1+2t\sum_i j^{-5}`$ intervals and $`B/(Zt)\to\infty`$. Fix choices by a common order. Each pattern uses a single donor seed across the relevant machines. Joint side agreement protects the other letters, and different chosen intervals never replace the same tile in one machine. Read stops protect the exposed letter, permitting changes to the unread tail. The [replay argument](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#why-the-records-suffice) uses identical port data, including pauses, and the same tape after the zero half. A halt short of the required targets would accept every mixture, impossible by the catalogue bound. Ignoring sites and edges incident to substituted tiles costs at most $`m(W+2)`$ sites and $`m(W+1)W`$ clipped moves, respectively, exactly the [vanishing losses](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#protecting-the-original-sites) on the original witnesses.

Each interval has $H$ positions. Thus $M=mH$, and the log size of the product is at least $`(1-3\alpha)M`$. Inequality (1) follows from $`3\cdot33/2^{16}\lt1/512`$. All mixtures are on that one support, with XOR relative to $P$ a bijection. Their masks need not be uniform over any profile. Subtract the YES catalogue and the stated further exclusions directly in cardinality. On exceptional seeds keep the first true NO obtained by varying the first $33Z$ suffix letters, which exists by the catalogue. No seed is deleted.

This is a hand refinement of the two losses in the cited candidate. It uses its stopped replay and site proof as dependencies. The old lexicographic negative is not assumed to have any further property.

## Dependency checks

I reran the pinned density observer and both Lean files in that ticket. The 3,072 histories included 826 span and 2,246 site records. The finite budget test had 12 schedules and 54,873 sampled read costs with the original thresholds. The five read lemmas and the common collection lemma use only subsets of `propext` and `Quot.sound` in Lean 4.19.0. These tests check the inherited argument. The arbitrary fixed loss and changed counting thresholds above are hand estimates.

```sh
base=88b02dc751164c35f1865fda3d3afd40f1f328b7
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density
git show "$base:$d/verify.py" | python3 -B -
for name in Adaptive Density; do
  git show "$base:$d/$name.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true --stdin)
done
```
