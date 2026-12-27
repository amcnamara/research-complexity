# Sampling the gates that see two blocks

**MERGE · Candidate hand proof.** Write $`s=n^2`$, $`\ell=\log_2 s`$, $`H=s\ell`$, $`N=2^n`$, $`B=2^m=\Theta(s^2\ell)`$, $`L=N/B`$. All logs below are binary unless marked. Partition the truth table into $L$ blocks by prefix. Let $Y$ be the tables computed on the address bits with at most $s$ gates, charging each binary AND or OR, unary NOT and constant, with free inputs, wires, output choice and fan-out.

Consider exact membership on **all** tables. The outer circuit is a fixed acyclic network of arbitrary deterministic one-bit gates. A pin carries a raw table bit or an earlier answer. Each gate reads raw bits from at most $B$ distinct blocks. There is no other computation. The output may be any designated answer. A raw bit or constant alone cannot decide this nonempty sparse set. Let $Q$ count gates, $W$ count raw pins including repetitions, and $I$ count incidences between a gate and a block read directly by at least one of its raw pins. No local outputs are assumed. We prove
```math
 I\ge (1/2-o(1))LH,\qquad
 \frac{W}{N}\log\!\left(\frac{2I}{\kappa LH}\right)
 \ge (1/4-\kappa-o(1))\ell
 \qquad (1)
```
uniformly for $`1/\log\ell\le\kappa\le1/8`$. This allows arbitrary nesting and reuse, with no limit on the number of earlier answers per gate. The first estimate in (1) is the [supervisor's pair comparison (2)](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md#if-each-gate-touches-few-raw-blocks) before bounding incidences by gate count. The second uses the raw pins as a further constraint.

## A shared word on any large set of suffixes

The [reachable-gate description](https://github.com/amcnamara/research-complexity/blob/17cd902514466798689f3623a3d6b2ea475cf952/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface) gives $`\log|Y|\le H+O(s)`$. Indeed, visit predecessors backwards from the output, numbering gates in order of discovery. With $j$ reached gates there are at most $`2j`$ pins of which $`j-1`$ discover new gates. Encode all types, discovery bits and lengths in $`O(j+\log s)`$ bits and only the remaining $`j+1`$ or fewer references at $`\lceil\log(n+s+1)\rceil`$ bits each. Include the case of an input as output.

Fix two distinct blocks. Take **any** set $D$ of suffixes of size at least $`B s^{-\alpha}`$, $`0\le\alpha\le1/2`$. There are at least $`2^p`$ distinct words supported on $D$ such that the table with that same word on both blocks and zero elsewhere lies in $Y$, where
```math
 p\ge (1-\alpha)H-O(s\log\ell). \qquad (2)
```
All estimates are uniform over the set and pair. This uses the [supervisor's hour-five affine permutation and lookup](https://github.com/amcnamara/research-complexity/blob/e51036c7313338191ccf580de48195489f2ee0e5/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-082444-hour-05.md#make-most-individual-changes-invisible) with a smaller surviving density and a two-prefix mask. We give the costs since losing a constant here could invalidate the pair test.

Apply a uniform invertible affine permutation to the $m$ suffix bits. Use the first $`a=\lceil\ell\rceil`$ permuted bits as a row address. Put
```math
 R=2^{\lceil3\log\ell\rceil},\quad
 M=R\left\lfloor s(1-20\log\ell/\ell)/R\right\rfloor,\quad
 u=\lfloor\ell-6\log\ell\rfloor,\quad g=m-a+1 .
```
The image of each distinct pair is uniform over ordered distinct positions. Hence at each of the first $M$ high addresses, the number of positions in the permuted $D$ has mean $`\mu=|D|/2^a=\Omega(s^{1-\alpha}\ell)`$ and variance at most $`\mu`$ by nonpositive pairwise covariances. Chebyshev and averaging give a permutation for which at least $`M(1-4/\mu)`$ of these addresses have at least $`\mu/2`$ choices. At each such address choose one low part independently and place a one there. Set all other values to zero. The log count is at least $`M(1-4/\mu)\log(\mu/2)`$, giving (2).

Store one enable bit and the low part for each of the first $M$ addresses. This is [the shared multi-output table](https://github.com/amcnamara/research-complexity/blob/bc6afb998f59ca8a81d06f37b6a48d0ecd13f519/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/profiles.md#a-multi-output-table) with $`M\sim s`$ and $`g=\ell+O(\log\ell)`$. Make equality indicators for the $`M/R`$ row groups and $R$ offsets. Partition the offsets into chunks of at most $u$ and form all subset ORs of offset indicators in each chunk, adding one literal per new subset. Use one shared empty zero. For each output bit in each row group OR one subset per chunk, mask by the group and combine the groups. Unstored rows are disabled. Compute the affine map with charged Boolean gates, compare the low part, test the enable and mask by the disjunction of the two prefix equalities. Total cost is bounded by
```math
 O((M/R+R)m+m^2+n)+\lceil R/u\rceil 2^u+1
   +g(M/R)(\lceil R/u\rceil+1)
 \le Mg/u+O(s/\ell)\le s .
```
In the final step $`g=\ell+\log\ell+O(1)`$, so the slack in $M$ absorbs the overhead. The lookup is shared inside **one** inner witness. The two blocks never require separate data stores. At $`\alpha=0`$ this also verifies the payload size used for the first comparison in (1).

## What an accepting transcript forces

Call blocks $i,j$ nonadjacent when no gate reads raw positions from both. Let $`a_i`$ count gates with raw pins in block $i$, and $`w_i`$ the number of such pins. Restrict all data to these two blocks and to the suffixes $D$ in them, with every other raw bit set to zero. Let $T$ be any collection of gates containing all direct readers of these variable positions. Assume it consists only of gates meeting the two blocks. Write $`k=|T|`$.

Record just the $k$ answers at $T$ in topological order. A gate outside $T$ sees fixed raw bits and earlier answers only. Each recorded gate can also use one of the two words. If the transcripts for diagonal inputs $`(x,x)`$ and $`(y,y)`$ coincide, the full run on $`(x,y)`$ agrees with both runs. Indeed, induct on all gates. Fixed raw pins and earlier answers already agree, and at a recorded gate the nonconstant raw pins all come from the same one of the two runs. This also handles arbitrarily many returns of earlier answers. No information is granted about unrecorded gates.

Let $`c_z`$ count the diagonal words in (2) giving transcript $z$. Each of their $`c_z^2`$ ordered crosses is accepted, and crosses for different transcripts are disjoint. Thus
```math
 2^{2p}\le\left(\sum_z c_z\right)^2
 \le 2^k\sum_z c_z^2\le 2^k|Y|,
 \qquad k\ge(1-2\alpha)H-O(s\log\ell). \qquad (3)
```
For all suffixes take $`k=a_i+a_j`$. If $`I\ge LH`$ the first assertion of (1) already holds. Otherwise at most $`BI/2=o(L^2)`$ pairs are adjacent, since a gate touching $j$ blocks contributes at most $`jB/2`$ pairs. Summing (3) over nonadjacent pairs then gives
```math
 (L-1)I\ge (1-o(1))\binom L2 (H-O(s\log\ell)).
```

## Randomly retaining gate answers

Assume $`W\le N\ell`$, since otherwise the second bound follows at once from the first. Here too $`I\le W`$ and at most $`BI/2=o(L^2)`$ pairs are adjacent. Fix a nonadjacent pair and set
```math
 A=a_i+a_j,\qquad b=(w_i+w_j)/B,\qquad
 \theta=\kappa H/A,\qquad \alpha=1/2-2\kappa .
```
By (3) for all suffixes $`A\ge(1-o(1))H`$, so $`0\lt\theta\lt1`$. Retain each of these $A$ gates independently with probability $`\theta`$. For suffix $v$ let $`d_v`$ count the distinct gates reading its position in either block. Keep that suffix in $D$ exactly when **all** those readers were retained. By the arithmetic-geometric mean inequality and $`\sum_v d_v\le Bb`$,
```math
 \mathbb E |D|=\sum_v\theta^{d_v}\ge B\theta^b . \qquad (4)
```
This is ordinary cell sampling on the raw wiring. Compare [Golovnev, Gur and Shinkar, v3, p. 3, comparison after Theorem 2](https://arxiv.org/pdf/2108.05970v3#page=3). Here the vertices are direct readers, and a hyperedge collects **both** neighborhoods of a suffix. The information bound comes from accepted crosses even though later gates may depend on earlier answers.

The number $k$ of retained gates has $`\mathbb E 2^k=(1+\theta)^A\le e^{\kappa H}`$. Consequently
```math
 \Pr[k\gt 2\kappa H]\le \exp(-(2\ln2-1)\kappa H).
```
Whenever $`k\le2\kappa H`$, (3) implies $`|D|\lt B s^{-\alpha}`$. Otherwise at least $`4\kappa H-O(s\log\ell)\gt2\kappa H`$ answers would be required. This is where one needs the cheap payload on **arbitrary** large supports. Taking expectations and using (4) gives
```math
 \theta^b\le s^{-\alpha}+\exp(-(2\ln2-1)\kappa H)
 \le 2s^{-\alpha},\qquad
 b\log\!\left(\frac{A}{\kappa H}\right)\ge\alpha\ell-1 . \qquad (5)
```
The sampled set is a proof device. All gates outside it still operate, and the tested word is chosen after the sample.

Average over nonadjacent pairs. On the range $`x\gt\kappa H`$ the function $`1/\log(x/(\kappa H))`$ is decreasing and convex. By (5) and Jensen,
```math
 \overline b\ \log\!\left(\frac{\overline A}{\kappa H}\right)\ge\alpha\ell-1 .
```
In these averages $`\overline b\le (1+o(1))2W/N`$ and $`\overline A\le (1+o(1))2I/L`$ by counting each block at most $`L-1`$ times. The errors are uniform since the fraction of adjacent pairs is $`O(B^2\ell/L)`$ and $`W/N\le\ell`$. Substitution proves (1).

## Consequences for the number of gates

Take $`1\le r\le B`$, at most $r$ raw blocks per gate, and at most $`cB`$ pins per gate for a fixed constant $`c\ge1`$. With $`z=Q/L`$ we have $`I\le Qr`$ and $`W\le cBQ`$. Then
```math
 Q=\Omega_c\!\left(\frac{L\ell}{\log(1+r/s)}\right). \qquad (6)
```
For $`r\le s`$ the first part of (1) suffices since $`\log(1+r/s)=\Theta(r/s)`$. For $`r\ge s`$ take $`\kappa=1/8`$. We may assume $`z\le\ell/\log(1+r/s)\le\ell`$. Now the logarithm in (1) is at most $`\log(16r/s)=O(\log(1+r/s))`$, proving (6).

In particular at $`r=\lceil H\rceil`$ take $`\kappa=1/\log\ell`$ and again assume $`z\le\ell`$. The logarithm in (1) is at most $`(1+o(1))\log\ell`$. Hence
```math
 Q\ge \left(\frac{1}{4c}-o(1)\right)\frac{L\ell}{\log\ell}.
```
This coefficient is a lower estimate. The matching order will use more than one raw pin per position.

## Checks

[Cross.lean](Cross.lean) checks the state induction for arbitrary gates after the two-block restriction. It records the charged width, proves the diagonal crossing implication and proves the binary square-sum inequality. Lean 4.19.0 uses `propext` for `length`, `cross` and `diagonal`, and adds `Quot.sound` for `squares`. The reduction to this form, the count of distinct accepted words, the paid lookup, sampling and asymptotics are hand arguments.

[sample.py](sample.py) checked 6,144 sampled sets on 24 interacting networks, 59,068 ordered crosses including 34,430 off the diagonal, 216 fixed-size expectation identities, 96 Bernoulli tests with (4), and all 65,536 supports for 30 affine two-bin partitions of four bits. Allowing one joint equality gate defeats the crossing claim. A conservative finite lookup budget gives only $`0.194H`$ forced answers to three decimal places rounded down at $`\ell=1024`$ for $`\alpha=1/4`$. It exceeds $`H/4`$ at the tested $`\ell=2048,4096,8192`$. No small-parameter threshold is inferred.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing
python3 -B "$P/sample.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Cross.lean")
```
