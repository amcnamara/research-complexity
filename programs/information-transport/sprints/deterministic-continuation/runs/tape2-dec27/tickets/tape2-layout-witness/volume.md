# Completing a restriction at its exact row weights

**A cost for any specified mixture of revealed zeros and ones.** Use [the literal experiment](literals.md). All logarithms are binary. In row $u$ fix $`r_u`$ literals, including $`a_u`$ ones, on an arbitrary set of positions. Assume feasibility at the prescribed weight $`h_u`$. Define

```math
I=\sum_u \log\frac{\binom Q{h_u}}{\binom{Q-r_u}{h_u-a_u}}.\qquad (2)
```

This is minus log probability that a uniform mask with those row weights passes those particular fixed tests. It measures the reduction in the number of possible arrangements. It is defined even if there was never any random choice of mask.

**Claim.** Every such restriction admits a completion giving a full MCSP YES if

```math
E_0+I\le D-25S\ell. \qquad (3)
```

One may always replace the seed row cost $`E_0`$ by $`T=Q^2`$. The argument preserves the original table off the designated chunks and every prescribed row weight and literal on them. This strengthens the sparse correction test when a profile puts many constraints on the possible completions. For instance in a half-full row asking for one particular bit costs just one logarithmic unit. Specifying the single one of a weight-one row costs $`\log Q`$.

## Shared completions for short intervals

Write $`w=2^{2\ell}`$ and $`v=L-16\ell`$. For large $n$ the length $w$ divides $Q$. Work inside a block of $w$ columns. For an interval of length $m$ with target weight $b$, let $U$ be the number of words of that weight and $C$ the number agreeing with the prescribed literals. Thus

```math
U=\binom mb,\qquad C=\binom{m-r}{b-a},\qquad J=\log(U/C)
```

for $r$ tests containing $a$ ones. Empty intervals have $U=C=1$. Always use feasible targets.

For **each interval and each target weight**, there is a list of $`2(w+1)2^v`$ words of that weight covering all restrictions there with $`J\le v`$. Draw that many independent uniform words of the given weight. Each eligible restriction is hit on each draw with probability at least $`2^{-v}`$, so the expected number missed is at most $`3^w\exp(-2(w+1))\lt1`$. Fix a successful list. This is an existence argument for small circuits. Neither randomness nor a list is given to a machine.

Decode the low $`2\ell`$ input bits into column indicators. For each word on a list make the OR of its indicated one positions within the interval. That wire is zero outside the interval. There are $`O(w^2)`$ intervals, $O(w)$ weights each and at most $w$ gates per OR, including a shared zero for empty patterns. The total dictionary cost is

```math
O(w^5 2^v)=O(S/L^6).
```

The same wires can be used in every block of every row. The next step allocates the target counts and shows why only a few such wires have to be chosen for each block.

## Split without losing the weight constraint

**First, align to blocks.** In a row with $`q=Q/w`$ blocks, every feasible word has a vector of block weights. There are at most $`(w+1)^q`$ vectors. Choose the most frequent among feasible words. For its component restrictions the product of the $C$ counts is at least the row's feasible count divided by $`(w+1)^q`$, since after fixing the vector the choices are independent. The product of the $U$ counts is at most the row's unrestricted count. Thus the sum of the block prices $J$ is at most the row price plus $`q\log(w+1)`$.

**Next, cut a remaining interval of length $m\le w$.** It has $C$ feasible words for the current target. Choose one such word whose prefix weight at **every** prefix length occurs in at least $`C/(m+1)^2`$ of those words. Indeed there are at most $`(m+1)^2`$ pairs of prefix length and weight. The union of the classes strictly smaller than this bound omits at least one word.

Use this chosen word to specify the weights on both sides of any prospective cut. For any such cut, append subscripts $1,2$ to the counts for the two parts. Then

```math
U_1U_2\le U,\qquad C_1C_2\ge C/(w+1)^2,\qquad
J_1+J_2\le J+2\log(w+1). \qquad (4)
```

In particular the second inequality counts the entire prefix-weight class, including all admissible choices of prefix and suffix.

Take the **longest** prefix whose price $`J_1`$ is at most $v$. The first bit fits. If this prefix leaves a remainder then extending by one bit fails. The numerator can increase by a factor at most $w$ by the adjacent binomial ratio. The denominator cannot decrease, since every formerly admissible prefix of that weight can append the chosen next bit. Therefore $`J_1\gt v-\log w`$ even though no monotonicity of $`J_1`$ was assumed. Fix one dictionary wire for the piece. It satisfies the literals and has the chosen weight. It need not reproduce the particular word used to find the cut.

On the remainder **choose afresh** at its inherited weight. By (4), each nonfinal piece decreases the remaining price by more than

```math
v-\log w-2\log(w+1)\ge L-23\ell
```

eventually. A final piece of a block requires no such decrease. The sum of all weights is preserved. This works when all bits are determined, when none are determined, and when some row is full or empty.

## Count gates on the completed table

There are at most $`M/w=O(S/L)`$ blocks. In a block OR its wires at one gate per nonfinal piece. Even though pieces have different lengths, each wire already tests its own column interval. Decode the row labels and high block index by comparisons costing $`O_\mu(Qn)`$ in total, then mask and combine at constant cost per block. Set the mask to zero off these labels. Including dictionary preparation in the **circuit size**, the cost is at most

```math
\frac{I+(M/w)\log(w+1)}{L-23\ell}+O_\mu(S/L)
\le\frac I{L-23\ell}+O_\mu(S/L).
```

Add the [seed lookup](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md#a-simultaneous-circuit-for-a-mask-with-different-row-weights) at $`E_0/(L-18\ell)+O_\mu(S/L)`$, the affine evaluation at $`O_\mu(Qn^2)=o(S/L)`$, the XOR and first-half mask, with even two paid constants. Under (3) the margin $`2S\ell/(L-23\ell)`$ absorbs all additive terms. This proves the claim.

## Method and scope

[Chashkin, 2024, Theorem 5.1 and Lemma 5.1, p. 180](https://keldysh.ru/papers/2024/mvk/mvk2024_152.pdf#page=30) treat partial functions with bounded numbers of ones **on the specified domain** and covering ternary patterns. [The general partial synthesis comparison](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/PartialSynthesis.html) charges a De Morgan extension on arbitrary specified inputs. [SOURCE's earlier certificate comparison](https://github.com/amcnamara/research-complexity/blob/634415628c3886ea3e13ea2584b607c4524f1f36/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/marker.md#size-of-a-rejecting-certificate) used that freedom. Here a feasible extension must have a given weight **after filling** each row, and the unmodified part of the table must agree with the planted word. The proof adapts local coding by sampling in that weight class and budgeting the loss at each new cut. No priority claim for the covering or synthesis method is needed.

[Volume.lean](Volume.lean) proves the simultaneous choice outside small classes and the multiplicative decrease corresponding to (4) and the nonfinal price. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `common`, and `propext` and `Quot.sound` for `split_charge`. [volume.py](volume.py) tested 10,467 rows with 12,758 nonfinal pieces. The tiny cases exercise all feasible ternary specifications through length seven, using 20 finite dictionaries with greedy covers. Larger cases use exact ratios and test the partition prices. The dictionary existence argument, connection to circuit size and asymptotics above remain by hand.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness
python3 -B "$d/volume.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d/volume.md"
```
