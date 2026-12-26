# How many exceptional words can the simulation tolerate?

**SYNTH · obstruction · candidate.** On native HALF-CLIQUE the first-order count per central weight has the same exponent as the number of yes words. On sufficiently wide spans there is also a matching order for the **logarithm of the ratio** of yes words to errors, with one common size cap. The conditional implication to K3 is unchanged in status. No growing NOT saving has been derived from ordinary size alone.

## Exact statement

Use $`N=\binom v2`$ labelled edge inputs, clique threshold $`\lceil v/2\rceil`$, binary logs, single-output nonuniform circuits, binary AND and OR, and all unary NOTs including at inputs. Gate count is size. Constants, wires and fan-out are free, and depth is unrestricted. Let $`Y_w`$ count the native yes words at weight $w$.

For each central weight $`w\in[N/3,2N/3]`$ in a selected list, fix an exceptional set of size $`E_w`$. Outside it require success at each word with probability at least $`(1+\gamma)/2`$ under the same finite input-independent law of mean size $S$. A draw is positive or its only NOT negates an AND of two distinct edges. Let $`\mu`$ be the latter probability. Write $`w_-,w_+`$ for the extreme weights, $`H_*=1+w_+-w_-`$. Require

```math
\varepsilon=\gamma-2\mu(w_+-w_-)/N\gt0,\qquad
E_w\le 2^{N(I(w/N)-\delta)},\qquad
I(p)=\tfrac34 H_2((4p-1)/3)
```

for any fixed $`\delta\gt0`$, with $`H_2`$ binary entropy. In fact it suffices to require success on **lower yes and upper no** outside the two exceptional sets. Every other promise can be dropped.

For some $`\alpha_\delta\gt0`$ and all sufficiently large $v$, take **any** increasing $r$-bit source with ordinary gate size $s$ satisfying $`4s+2r+2\le\alpha_\delta v`$. Every consecutive block of at most $`H_*`$ source weights has one exact circuit with **zero NOTs**, of size $`O(D(S+1)+D^2)`$ for $`D=\lceil128(r+1)/\varepsilon^2\rceil`$. The law, projection and sample are external existence witnesses. The resulting gate count includes all copies and thresholds. Draw-dependent success sets with only a bound on the number of errors per draw would change the premise.

| Evidence | What it supplies |
|---|---|
| [Projection, (1)–(6)](projection.md) | Relabelling alone can leave a whole bad orbit. Balance expected edge incidences with at most $N$ relabellings. Choose one nested order of filler positions that works for all of them at once. A safe bad word identifies its prefix set. There is no union charge for $`2^r`$ inputs. |
| [Rate, (7)–(12)](rates.md) | For an initial compatibility graph of order $`u_0`$ the sufficient allowance is $`Y_w2^{-B(u_0+1)v}`$. The uniform worst absolute first-order exponent in the middle third is $`3H_2(1/9)/4`$. The all-no answer loses precisely $`Y_w=2^{NI(w/N)+O(v)}`$. |
| [One-sided control, (13)–(16)](control.md) | One polynomial positive circuit keeps every yes word with at most $`Y_w2^{-Lv\log v}`$ false positives per central weight, for each fixed $L$ at its own degree. |
| [Endpoints, (17)–(22)](endpoints.md) | One order supplies the two proof images. A fixed prefix between them suffices inside the circuit. Under the sparse matching premise even two distant weights force many errors at one end. |
| [Signed bounds and reversals, (23)–(25)](signed.md) | For arbitrary signed circuits the fixed-gap premise forces $`d=O_A(2^q\log N)`$ selected weights at size $`N^A`$ and $q$ NOTs, also for the pointwise two-thirds law at per-draw caps. For any exact design at a fixed polynomial degree, distant weights force two large sets on which every cross pair is strictly reversed in transcript rank. |

## Sharpness at a common budget

Assume the [sparse matching lower premise](endpoints.md#a-quantitative-obstruction-at-the-same-scale). There are absolute $`A_0,c_0,C\gt0`$ such that for

```math
A_0\log N\le t\le c_0 v,\qquad H_*\ge Ct,\qquad
S+2\le 2^t,\qquad \varepsilon\ge 2^{-t},
```

the best possible $`\min_w\log(Y_w/E_w)`$ over the stated laws and their exceptions is $`\Theta(vt)`$. Count a zero error as infinite log ratio. This applies to any selected list with that span and even just the two one-sided promises, using the corresponding two counts.

Indeed (21) bounds the minimum of $`H_*`$, $v$ and the nonnegative part of the two-end log ratio divided by $v$ by $`C_1t`$. Choose $`C\gt C_1`$ and $`c_0\lt1/C_1`$. This forces the upper bound on attainable accuracy. For the other direction the proof of (13) with excess cutoff $a$ uses size plus two at most $`v^{D_0}2^{D_1a}`$ with absolute $`D_0,D_1\ge1`$. Its proof works for any $`1\le a\le\xi v/2`$ with $`\xi=2^{-20}`$. Only the final choice there specialized to a logarithmic cutoff. Take $`a=\lfloor t/(2D_1)\rfloor`$, $`A_0\ge2D_0`$, and decrease $`c_0`$ to fit the cutoff. Both terms after (16) are $`2^{-\Omega(vt)}`$, absorbing their prefactors. This gives the other direction with a deterministic positive circuit of slack one, even simultaneously on the entire middle third.

In particular for sufficiently large fixed $A$ and $`t=A\log N`$ the loss in log count is of order $`Av\log N`$. The exact threshold constants remain unknown. The one-sided control rules out inferring an arbitrary polynomial exact simulation merely from accuracy at any fixed coefficient of $`v\log v`$ while allowing the polynomial degree to change. The [explicit small-source counterexample](endpoints.md#a-quantitative-obstruction-at-the-same-scale) uses a superlogarithmic span. The status at a logarithmic span remains open.

## What reaches the family obligation?

Take either a common diverging width or at least $`c\log N`$ for some fixed $`c\gt0`$. Suppose such endpoint spans plus one, a fixed entropy gap, polynomial mean size and inverse-polynomial slack hold at **every sufficiently large native triangular length**, with exponents independent of length. There is no ordinary-size assumption on the sender in this direction.

1. For each sufficiently large multiple of four $M$, take $`r=M`$, $`s\le M`$, $`v=\lceil 8M/\alpha_\delta\rceil`$ and $`N=\binom v2=\Theta_\delta(M^2)`$. The theorem gives the [universal middle assertion](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#consequences-with-one-size-degree) for all increasing bits of size at most $M$ on $M$ inputs, starting at $`M/2`$ and truncating width at $`M/4`$. For $`S,\varepsilon^{-1}\le N^A`$ the cost is $`O(N^{2+4A})`$, one polynomial for all these sources and lengths. Even a log ratio at least $`v^{1+\theta}`$ for fixed $`0\lt\theta\lt1`$ suffices via (8) by taking $`v=\lceil M^{2/\theta}\rceil`$. A gap only of order $`v\log v`$ does not pay a compatibility graph of order $M$ by this argument on a polynomial schedule.
2. Now take the [fixed K3 or native family](https://github.com/amcnamara/research-complexity/blob/aa104bf859645c6d4aa6ebab100ad6eb6e89bcae/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md) at its actual length $n$, including ignored K3 bits. Assume its **own** ordinary size is at most $`n^b`$ eventually for one $b$. Use the next multiple of four $`M\ge\max(4n,n^b)`$ and ignore the extra inputs. An interval starting at $l$ of width at most the universal width $`W(M)`$ maps to the middle band by setting $`M/2-l`$ spare inputs high. There are enough spare bits. Partition positive weights into $`K'=\lceil n/W(M)\rceil`$ such intervals. Both families vanish at zero. The [interval composition](https://github.com/amcnamara/research-complexity/blob/5317d5c55cc7b66cc294b479a0da778ce4f657b5/programs/monotone-simulation/STRATEGY.md#unequal-intervals) charges $`\lceil\log K'\rceil`$ unary NOTs, the sum of interval sizes and polynomial selector cost. The resulting degree is fixed. This saves a diverging number of NOTs on the first scale and at least $`\log\log n-O(1)`$ on the second. At the logarithmic scale the latter is compatible with the degree-dependent lower budget. Constants for different degrees cannot be pooled.
3. Conversely, **under native ordinary polynomial size**, the universal assertion at either scale gives an exact positive native band by the same padding. Choose the band centrally. The point law there has $`\gamma=\varepsilon=1`$, $`\mu=0`$, and no exceptions. Thus this exceptional endpoint premise at either scale is as strong as the corresponding universal assertion under that hypothesis. A law only on an unbounded subsequence does not justify step 1 for every $M$.

**First missing implication.** Small ordinary circuits have not supplied the growing-span law with common exceptional sets and (17), even at one fixed rate gap. The obstruction excludes too much width. It proves neither that every diverging width fails nor that such a width exists. No lower comparison between incompatible exponents or class conclusion is used.

## Record and next decision

[Sources and transfer history](sources.md) separates the receiving prediction, actual uptake and published proofs. The matching input is assumed for the accuracy ceiling and counterexample to a polynomial transfer. The finite-law signed extension additionally imports the packed vote theorem. The projection and positive approximation construction do not require either hardness input. There has been no independent review of this ticket. Priority remains open.

The most discriminating independent check would be (13), particularly whether variable vertex membership is handled positively in (14)–(15) and whether (16) counts the two descriptions of every surviving false positive. This check is separate from trying to obtain a growing span from ordinary size.

For replay from the repository root use

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions
for file in fill control endpoints rectangles
do
  python3 -B "$p/$file.py" || exit 1
done
for file in Clean Control Rectangles
do
  ~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$p/$file.lean" || exit 1
done
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

The proof notes specify the finite checks and exactly which statements were formalized. The 13 printed axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The probabilistic estimates, full gate accounting and asymptotic theorems are hand arguments.
