# One charged list of partitions from random erasures

Use [the fixed layout (1)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) and [the guarded Boolean experiment (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test) at bbc1b946b. I give the conversions explicitly since a mean over masks can be much smaller than any fixed constant.

## Parameters and hypothesis

Keep the standing hypothesis of eventual polynomial ordinary size for native HALF-CLIQUE. The following implication uses an **additional** hypothesis on the supplied representation. The argument from there is combinatorial.

At old order $v$ let $`k=\lceil v/2\rceil`$ be the clique order and $`r=\binom v2`$ the number of edge labels. At physical order $`V=v^p`$ for the same permitted fixed exponent use

```math
 N=\binom V2,\quad w=\lfloor N/2\rfloor,\quad
 g=\lceil\sqrt{\log_2 N}\rceil,\quad q=w+g .
```

Fix the old weight $a$, nonempty subfamily of true old words at that weight, one signed circuit of size $S$ and its polynomial menu. The circuit rejects all false graphs at $q$ on this layout. Take a single subset $G$ of at least an inverse-polynomial fraction of the subfamily. Choose all these data before drawing any masks. For every $`x\in G`$ let $`F_x(T)`$ be the actual acceptance probability under (40). Suppressing more live negative rails can only decrease it by the same-copy coupling. Proofs can change after the suppression.

For fixed $`A,C\gt0`$ and nonnegative integer $`s=O(g)`$ write

```math
 \alpha=2^{-Ag},\quad \delta=N^{-C},\quad
 t=s+1,\quad h=g+t .
 \qquad (7)
```

Require for every $`x\in G`$ and every $`|I|\le g+s=h-1`$ that $`\mathbb E F_x(I\cup T_\alpha)\ge\delta`$, with independent rate $`\alpha`$ on the remaining labels. Nothing is required about joint successes for different $I$. The quantifier putting $G$ before $I$ is important.

## From one erasure to all of them

Use $`\kappa`$ of (2) in [the probability bound (3)](spread.md). Choose

```math
 B=\left\lceil g\kappa (2e\kappa)^{g/t}\right\rceil,
 \qquad \lambda=g/B,\qquad Q=(B+1)^g .
 \qquad (8)
```

Assign each old label a colour independently and uniformly in $`[B]`$. Colour classes are blocks and can be empty. For every fixed set of exactly $g$ colours, its union is **exactly** a rate $`\lambda`$ product erasure. Every smaller union is contained in one of these. For each given $`x\in G`$ the chance that any erasure $E$ of at most $g$ blocks has $`F_x(E)\lt\delta/2`$ is at most

```math
 \binom Bg (\kappa\lambda)^h
 \le (e/\lambda)^g(\kappa\lambda)^{g+t}
 = (e\kappa)^g(\kappa\lambda)^t\le 2^{-g}.
 \qquad (9)
```

Use $`\binom Bg\lambda^g\le(1+\lambda)^B\le e^g`$. No independence between erasures enters this union bound.

Call a partition good for $x$ if no such failure occurs. Fix $`r+1`$ partitions with at least one good for **each** word in $G$. The probability of missing any word in independent draws is at most $`2^r 2^{-g(r+1)}\lt1`$. Thus one list suffices, even though its successful member can depend on the word. If only a constant fraction of $G$ is needed, one partition retains at least $`1-2^{-g}`$ of its mass for any fixed law on it.

For the square-root logarithmic gap, $`\log_2\kappa=Ag+2\log_2 g+O(1)`$ by (2). Thus for $`t=\Omega(g)`$, including arbitrarily small fixed positive ratios, we have

```math
 \log_2 B=Ag\frac{g+t}{t}+O(\log g),\qquad
 \log_2 Q=O(g^2)=O(\log N).
 \qquad (10)
```

This is [condition (14)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/blocks.md) since $`\log N=\Theta_p(\log r)`$. The coefficient in (14) and the polynomial price can depend on the fixed lower bound for $`t/g`$. No uniformity as that bound goes to zero is asserted.

## Actual local gates

For the fixed partition and each $E$ OR together

```math
 K=\left\lceil 2(r+1+\ln Q)/\delta\right\rceil
 \qquad (11)
```

independent draws of [the copy (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure) for $E$. Each draw fixes the menu guess $`c,J`$ with $`c\notin J`$ as in (40), the positions and marks. At most $`2^r Q`$ pairs of old word and erasure with $`F_x(E)\ge\delta/2`$ need to pass within this partition. The probability of any miss is at most $`2^r Q\exp(-K\delta/2)\lt1`$. Fix successful strings of draws separately for each partition. This is ordinary nonuniform existence. No test for goodness and no selector for proofs, words or random masks is used in the circuit.

For clarity, a data group has $`D=2d`$ positions. It represents one old high bit above $d$ highs. On input $y$ of tested weight, require $`y_c=1`$ and $`|y\setminus J|\ge a`$. Use $`d+1`$ uniform highs in group $c$ and suppress both rails at $g$ uniform distinct zeros there. There are $`d-1\ge g`$ zeros eventually. Use $d$ uniform highs and fixed genuine rails in each group of $J$. Use $d$ fixed highs and one live position elsewhere, all drawn as in (24). Its rails are $`(y_i,0)`$ on $E$ and both supplied signs off $E$. All fixed unmarked rails are genuine. Keep the same $`r-a`$ high dummies and the same unused reserve.

With honest signs off $E$ and the guards true, the represented word is $`y\setminus J`$ and the physical weight is $`w-a+|y\setminus J|`$. If $y$ is false of weight at most $`a+g`$, turn on $`a+g-|y\setminus J|`$ of the marks in group $c$. This is between zero and $g$. The group stays above threshold and the word is still false. Genuine rails of this weight-$q$ input dominate the supplied rails, proving rejection by each copy separately. Upper soundness was required only at exactly $q$. For the required true words at weight $a$, these are precisely the experiments of (40).

[Simultaneous.lean](Simultaneous.lean) checks the cancellation in (9), the finite union argument and the final order of the label tests. In `fixSample` take uniform finite draws, using a common denominator if necessary, and the integer part of the corresponding count bound per required event.

## One positive circuit

For each partition apply [the positive construction (15)–(16)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/blocks.md#proof-and-price). Here are the gates that make the local signs usable.

* Set $`M_1=1+(g+1)Q^2`$. Hash block counts by a linear form modulo $`M_1`$ that is injective on nonnegative increment vectors of total at most $g$. There are at most $Q$ such vectors. For two distinct vectors a differing coefficient has at most $g$ collision values after the others are fixed, so some choice works.
* For all hashes, flag feasibility of a size-$a$ subword with that hash and compute two flags for each bit, whether some feasible subword includes it and whether some omits it. The positive recurrence over coordinates tracks selected size and hash, skipping freely or taking a coordinate with its positive input. Repeat with each coordinate forced to be taken or skipped. All output hashes together cost $`O(r^3 M_1)`$ binary gates.
* At each hash AND feasibility with every local erasure answer using the two flags off the erasure and raw positives on it. OR over hashes, then over partitions. On a good low word the true hash has only the word itself feasible, so all these tests pass in a good partition. On a false word in the range, each feasible hash forces the same vector of **counts removed** from the word, by injectivity on increments. The at most $g$ blocks with positive removals give one erasure outside which the flags are honest. Its rejection kills that hash even if all other erasures pass. Below $a$ feasibility fails.

Counting the ORs, guards, duplication and wires under the binary AND, binary OR, unary NOT basis, with wires, fan-out and constants free, gives old price

```math
 O\left((r+1)\big[r^3M_1+M_1QK(S+r^2+1)\big]\right) .
 \qquad (12)
```

Every NOT including an input sign in the original size is charged. The conversion uses the signed DAG with positive gates on supplied rails, so the result on old inputs is positive. The choice of a successful partition is implemented by the OR. The price does not multiply by the number of challenges, proofs or successful masks.

Apply the [guarded reverse lift](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md#in-the-other-direction). Require at least $d$ highs per data group and all prescribed high dummies. At the exact upper weight this leaves at most $`a+g`$ highs beyond the data and dummy minima. Apply the old answer to the threshold bits. Extra cost is $`O(rD^2+r)`$ and, for the full positive count interface on a matching of size $`M=\lfloor V/2\rfloor`$, [the optional decoder (13)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md#substitute-without-changing-proof-prices) costs $`O(N^2+M^7)`$. The lifted entry wins every lift of $G$ with **zero negative matching leaves**. The old positive circuit is also directly usable for the greedy covering argument over remaining subfamilies.

[Finite checks](transfer.py)
