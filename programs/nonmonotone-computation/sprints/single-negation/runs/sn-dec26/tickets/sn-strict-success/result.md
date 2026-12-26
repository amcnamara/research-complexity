# Beating two thirds with one NOT

**RANDOM · saving · candidate. Yes.** If every polynomial-size exact two-NOT increasing family admits pointwise success $`2/3+n^{-c}`$ with one NOT per draw and polynomial maximum size, then removal of the last NOT has a uniform polynomial bound. Polynomial **mean** size suffices. In fact one extremal family with a linear exact source suffices. The converse follows from the shared deterministic reduction. This is an equivalence of open assertions.

The [finite comparison](https://github.com/amcnamara/research-complexity/blob/ab7ec01a3776af3f1bff4f000af7d2adc47abcc5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md) also gives a converse at the level of the actual success improvement, even when three blocks are different. The [same-input comparison](law.md) locates the obstacle to recovering an exact circuit from just one law. Neither needs a common guard, median transcript, prescribed sampler or fixed wiring.

## The cost on one triple

Use total increasing bits and nonuniform circuits of unrestricted depth, sharing and redesign. Each binary AND, binary OR and unary NOT costs one, including input negations. Wires, fan-out, inputs and constants are free. Let $`S_i`$ denote minimum exact size with at most $i$ NOTs. Laws are input-independent distributions of whole circuits, with at most one NOT **on every draw**. The lower bound on success holds on every raw input. The circuits drawn may be nonmonotone.

For an $m$-bit increasing $h$ with $`S_1(h)\le s`$, set $`F_d=\bigvee_{i=1}^d h(x_i)`$ on $d$ private blocks. Let $u$ be the mean size of a law at $`2/3+\epsilon`$ on $`F_3`$, with $`0\lt\epsilon\le1/3`$. Then

```math
\begin{aligned}
S_2(F_3)&\le 6s+86,\\[0pt]
J&=\lceil32(m+1)/\epsilon^2\rceil,\\[0pt]
S_0(h)&\le O\bigl(J(u+1+\log^2(2J))\bigr).
\end{aligned}\qquad (9)
```

The first bound uses the [sum of three ranks and two shared complements](three.md#two-cuts-per-draw). For the last bound the [losing-prefix test](three.md#extracting-one-positive-law) gives a positive law for $h$ with success at least $`1/2+\epsilon/4`$ and mean size at most $`u/2`$. To recall why the strict improvement matters, a failed restriction can spend more than a third of the total guard probability. Three such increases are impossible. On the selected restriction the same two positive cuts per draw separate the two sides in expectation. Draw $J$ independent positive circuits. The probability that some word has at most half correct is at most

```math
2^m\exp(-J\epsilon^2/8)\lt 1/4
```

by [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830). The probability that total size exceeds $`4J(u+1)`$ is at most a quarter by Markov. Fix one good list and compute strict majority with a positive [sorting network](https://doi.org/10.1145/1468075.1468121). This proves (9), including for an arbitrary maximum bound in place of $u$. For constant $h$ take a free constant. For the three-copy family itself $`S_0(F_3)\le3S_0(h)+2`$.

**Finite reverse direction.** Positive exact size $M$ for $h$ trivially gives success one on $`F_3`$ at cost $`3M+2`$. Much less already improves the baseline. A positive law on just one block at $`1/2+\delta`$ yields success $`2/3+2\delta/(27+24\delta)`$ on the OR, with one NOT per draw and at most the old price plus $`6s+86`$ in the same convention. The [weighted three rows](three.md#a-positive-advantage-in-just-one-block-suffices) prove this with support increasing from $t$ to at most $`3t+4`$. The forward transfer to a positive law costs at most $`2t+2`$ atoms. The comparison of excesses has no inverse polynomial premise. That premise enters (9) in the sampling cost.

## Uniformity and the one family that suffices

Let $`W(s)`$ maximize $`S_0(h)`$ over all increasing $h$ with $`S_1(h)\le s`$, over all input lengths. A circuit reaching its output has at most $`s+1`$ distinct raw ancestors by fan-in two and connectivity. Fix unused inputs, or pad by ignored inputs, to take a maximizer $`h_s`$ on $`s+1`$ bits. The maximum exists over finitely many tables, with no algorithm for selecting the table required.

For each positive integer $s$ put $`N=6s+86`$. At length $N$ take the three-copy OR of $`h_s`$ and ignore spare inputs. Use constants at the other lengths. This is one increasing family with $`S_2\le N`$. Its choice is independent of the receiver's degree and success exponent. A law on this padded OR restricts to the unpadded OR by fixing only spare inputs, with its guarantee still measured at $N$. If the law has mean at most $`N^b`$ and success at least $`2/3+N^{-c}`$ eventually, (9) yields

```math
W(s)\le O\left((s+1)^{1+2c}\left((s+1)^b+1+\log^2(s+2)\right)\right). \qquad (10)
```

This works even if $b,c$ and the onset are allowed to depend on the family. For every fixed $`a\ge0`$, substituting $`s=\lceil n^a\rceil`$ gives one exponent and onset valid for **all** $n$-bit sources of size at most $`n^a`$. Finitely many small values of $s$ can be absorbed in the bound. A fixed improvement uses $`c=0`$ in the cost exponent with a constant depending on that improvement. The extremal family is nonexplicit.

There is even a version with essential inputs and a prescribed excess $`N^\eta`$ above $`N-1`$, for any fixed $`\eta\gt0`$. For nonconstant $`h_s`$ retain only its essential variables by fixing the rest. At distinct increasing polynomial lengths $`N(s)`$ large enough that $`N(s)\ge3(s+1)`$ and $`N(s)^\eta\ge6s+87`$, AND the unpadded triple with all the spare bits. Each is essential, as is each retained bit by fixing spare bits high and the other blocks low. Cost is at most $`N-1+N^\eta`$. Set spare bits high to recover the triple. Fill other lengths with AND of all bits. Constant maximizers already have $`W(s)=0`$. This variant is sufficient for a polynomial bound and can change the exponent in (10).

For the converse a uniform polynomial simulation for the last NOT bounds $W$ polynomially by padding to $`s+1`$. The [reviewed deterministic reduction](https://github.com/amcnamara/research-complexity/blob/27f7d4366325376f7429d0f3d2cd3034474b99c3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-adjacent/review.md) gives $`S_1(f)\le s+W(4s)`$ for increasing $f$ with $`S_2(f)\le s`$. Use that exact circuit as the entire law. This uses the retained prefix and majority construction once as a shared input. The deterministic equivalence receives no second claim here.

## What follows for a prescribed family?

| Guarantee | Conclusion under polynomial costs |
|---|---|
| Just $`2/3`$, two-NOT exact source | Automatic with three equal choices of maximum size at most $`3S_2+3`$, by [the earlier deletion](https://github.com/amcnamara/research-complexity/blob/44f132c6f902884f8996470037ebf15b0f01abe0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md#a-constant-independent-of-the-source-budget). |
| $`2/3`$ plus inverse polynomial slack on one bit | Four equal one-NOT choices at $`3/4`$ on the same bit. Mean and maximum polynomial feasibility agree by [the cell test](law.md#from-strictly-above-two-thirds-to-four-equal-draws). |
| Fixed success $`p\in(2/3,3/4]`$ | The same four-choice criterion. Already automatic on $`F_2`$ for every small one-NOT seed. |
| $`3/4`$ plus inverse polynomial slack, including any fixed $`p\gt3/4`$ | [Exact one-NOT recovery](law.md#the-second-threshold-and-the-two-copy-test) on the same bit. On $`F_2`$ this recovers $h$ positively by Cruz. |
| $`2/3`$ plus inverse polynomial slack on the specific $`F_3`$ | Positive exact circuits for $h$ and $`F_3`$ by (9). |
| Bare strict improvement with no rate | Automatic for an increasing two-NOT source under polynomial maximum with unrestricted support, or polynomial mean with four atoms. With polynomial support **and** polynomial maximum, any strict improvement gives the four-choice criterion. [Details and costs](law.md#three-or-four-atoms-at-arbitrarily-small-excess). |

The first failed step on two copies is the attempted charge of the entire guard range. Two increases over a third can fit. The four cheap rows give an actual alternative law, and a universal exact one-NOT conclusion at that success already implies the last-NOT bound. A law for $h$ alone does not supply a law at the same success and budget on $`F_3`$. Plugging the **same** input into every block just recovers $h$. For (9) one needs the guarantee at the independent product, on $3m$ bits or an explicitly larger length. The nonmonotone parity controls in [the second threshold](law.md#the-second-threshold-and-the-two-copy-test) test the inference about ranks only.

## Quantitative control under the sparse matching premise

Only this paragraph of results uses the [reviewed sparse seed and interval split](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#one-sequence-fixed-before-the-sampler). As in [the three-block calculation](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/price.md#a-family-of-increasing-outputs), take unbounded $K$ with $`m=K^{o(1)}`$, $`S_1(h)=O(K)`$ and $`M=S_0(h)\ge K^{2-o(1)}`$. The external input is the [degree-three matching lower bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107). For fixed $`a\gt1`$ pad the triple by unused inputs to $`N=\lceil(CK)^{1/a}\rceil`$ for a sufficiently large constant $C$. This gives $`S_2(F_3)\le N^a`$ and leaves $`M\ge N^{2a-o(1)}`$ on the original block.

* For $`\epsilon\ge N^{-c}`$ with fixed $`0\lt c\lt a`$, any law has mean at least $`N^{2a-2c-o(1)}`$ by (9). Indeed $`J\le N^{2c+o(1)}`$, and the logarithmic term is negligible. Any fixed positive excess gives mean at least $`N^{2a-o(1)}`$. The fixed-success power loss is already in the range of the [05:35:58 comparison](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md).
* With at most four atoms, [equation (7)](law.md#three-or-four-atoms-at-arbitrarily-small-excess) gives mean at least $`N^{2a-c-o(1)}`$ at that varying excess. Any strictly positive excess forces maximum size at least $`N^{2a-o(1)}`$. At $`\epsilon=1/(3(3M+2))`$ the four-atom mean is $`O(N^a)`$ by (8), while every law with at most three atoms still has mean at least $`M/3`$. The four-atom maximum lower bound holds at exactly that same success, input and source. This is a fixed-power separation only.

## Decision

Retain the quantitative equivalence and the support test for independent review. The first missing implication is a polynomial-cost way to obtain **any inverse polynomial improvement** for the extremal triples, or a lower bound against every such law. Positive exact removal and the program's [unbounded-saving obligation](../../../../../../OBLIGATIONS.md) remain open. [Provenance and verification](checks.md) distinguish the prior extraction arguments, the finite converse and the limits of the checks.
