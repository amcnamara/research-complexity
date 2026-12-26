# Quadratic loss even after local recombination

**Structural obstruction for the supplied circuits.** On one family with polynomially many gates per draw, a law of many small draws forces quadratic loss in the inverse slack for an entire class of extraction procedures. The class allows arbitrary weights, adaptive local processing, and different restrictions of different circuits. A new positive circuit has linear size on the same inputs. Thus the lower bound identifies a step that would need to change in a proof by extraction. It gives no counterexample to the unrestricted size inequality.

## Result and exact access restriction

Take integers $`k\ge10`$, $`r=2^k`$, $`t=r^2`$, $`\mu=16k/r`$ and $`\delta=\mu/4`$. There is a total increasing bit $h$ on $`m=2(k+1)(20k^2+1)`$ raw bits with the following properties. Gates are binary AND, binary OR and unary NOT, including input complements. Constants, inputs, wires, depth and fan-out are free. All constructions are nonuniform.

1. The bit has a positive circuit of size $`O(m)`$. A uniform choice from $t$ positive circuits $`P_i`$, each of size $`O(m)`$, succeeds on every input with probability at least $`1/2+\delta`$. Any decoder computing $h$ by the sign of a real polynomial of total degree at most $k$ in the raw inputs and $K$ distinct observed predictions must have
```math
K\mu^2\gt 2^{-20} k. \qquad (1)
```

2. Let $`F=h(x_1)\lor h(x_2)\lor h(x_3)`$ on private blocks. It has a law of at most $`3t+4`$ draws, each of size $`O(m)`$ with at most one NOT. Its worst-input success is at least
```math
\frac23+\epsilon,\qquad
\epsilon=\frac{2\delta}{27+24\delta}.
```
For recovery of $h$, include any of the following observations. Keep one block as the unchanged raw input and set the other two to arbitrary constants, chosen separately for each observation. Read the NOT input $G$, either frozen output $`Z(0),Z(1)`$, or either positive cut $`G\lor Z(1),G\land Z(0)`$ of that draw. Here the output before freezing is $`Z(\neg G)`$. Also allow direct observations $`P_i`$ and the raw inputs. The bound (1) still holds if the decoder is a degree-at-most-$`k`$ polynomial threshold whose **decision** is nondecreasing in the circuit observations at each fixed raw input. Count $K$ distinct indices $i$ used by any observation, including the draw that supplies it. The four auxiliary draws are free for this count. Different positions of the fresh block are allowed. The decoder gets no internal wires of the producers of $`P_i`$.

This includes one nonnegative weighted threshold of arbitrarily many monotone Boolean computations, each making at most $k$ adaptive queries to the observations and raw bits. Expand each path indicator as a product of at most $k$ literals and sum the accepting paths. Repetitions, real weights and unlimited reuse are allowed. Statement 1 even allows arbitrary signs. For any fixed power below two, no polynomial factor in $m$ rescues an upper bound with that power of $`1/\epsilon`$ on the number of indices, since $`m=O(k^3)`$ and $`1/\epsilon=\Theta(2^k/k)`$.

For a cost interpretation, even granting observations as free leaves, a binary circuit implementing the specified decoder as a function of those leaves needs at least $`K-1`$ gates when $K$ indices are necessary. Its output cone must reach at least that many distinct indices and each observed leaf bears at most one index. Identical leaves may be merged using one representative. The counting argument for unbounded fan-in free thresholds only bounds indices. For an actual upper price, reading all $t$ positive predictions and sorting costs $`O(t(m+\log^2(2t)))`$ binary gates. Their majority is exact. The unrestricted circuit can ignore all predictions.

## A moment bound for exact sign decisions

Write signs as $`\{-1,1\}`$. Let $b$ be a uniform label sign. Conditional on either $b$, suppose $K$ observed signs are $`5k`$-wise independent, each of mean $`b\mu`$, where $`0\lt\mu\le1/2`$. If a degree-$`k`$ polynomial $P$ has $`bP\gt0`$ everywhere on the support, then (1) holds. A non-strict threshold on one side can be made strict by a constant shift because the input set is finite.

**Proof.** Suppose $`K\mu^2\le2^{-20} k`$. Use the uniform product measure on the $K$ signs $z$ as reference, denoting its expectation by $E_0$ and its norms by $`\|\cdot\|_p`$. Normalize $`\|P\|_2=1`$ and multilinearize using $`z_i^2=1`$. Conditional expectations of polynomials of degree at most $5k$ are exactly their expectations under density

```math
D_b(z)=\prod_i(1+b\mu z_i).
```

The elementary eighth-moment bound for a multilinear expansion $`R=\sum_S c_S\prod_{i\in S}z_i`$ is

```math
\|R\|_8^2\le\sum_S 7^{|S|}c_S^2. \qquad (2)
```

Indeed, splitting off one sign, the average of $`(A\pm B)^8`$ is at most $`(A^2+7B^2)^4`$ by comparing coefficients. The triangle inequality in the fourth norm then gives $`\|A+z_iB\|_8^2\le\|A\|_8^2+7\|B\|_8^2`$. Induct on the number of variables.

The change of measure must preserve nonnegativity on the **actual** support. Choose $`a=\mu/(1+\sqrt{1-\mu^2})`$, so $`2a/(1+a^2)=\mu`$ and $`0\lt a\le\mu`$. Define

```math
B_b=\prod_i(1-ba z_i),\quad C=((1+a^2)(1-\mu^2))^K,\quad
V_b=\sum_{|S|\le k}(-ba)^{|S|}\prod_{i\in S} z_i.
```

Then $`D_b B_b^2=C`$ identically. The nonnegative weight $`V_b^2/C`$ has degree at most $2k$. Put $`w=K\mu^2`$. By (2),

```math
\begin{aligned}
\|D_b\|_8&\le e^{7w/2},\qquad
\|B_b+V_b\|_8\le2e^{7w/2},\qquad C^{-1}\le e^{2w},\\[0pt]
\|B_b-V_b\|_8^2
&\le\sum_{j\gt k}\binom Kj(7a^2)^j
\le 2^{-16(k+1)}e^{7\cdot 2^{16}w}.
\end{aligned}
```

The last inequality multiplies each summand by $`2^{16(j-k-1)}\ge1`$ and sums the binomial. Hölder with exponents four, eight and eight gives

```math
\|D_b V_b^2/C-1\|_2
\le 2^{-8k-7}\exp\bigl((9+7\cdot2^{15})w\bigr)
\le 2^{-7k}=\rho. \qquad (3)
```

Write $`T(R)=\mathbb E[V_b^2 R/C]`$ for the positive functional on the actual law, averaging both labels. For $`R=bP,P^2,bP^3`$ the weighted degree is at most $5k$ conditional on the label. Transfer the expectations to $`D_b`$, then use (3) and Cauchy–Schwarz. The reference expectations of the odd expressions cancel between labels. By (2) we obtain

```math
|T(bP)|\le\rho,\qquad
T(P^2)\ge1-\rho\,7^k,\qquad
|T(bP^3)|\le\rho\,7^{3k/2}.
```

But $`2x^2\le x+x^3`$ for every $`x\ge0`$. Apply this at $`x=bP`$ and take $T$. The middle term exceeds $`3/4`$, and both outer absolute values are below $`1/4`$. This contradiction proves (1).

## Small circuits realizing all the quantifiers

Set $`D=20k^2`$. Take $t$ binary linear maps $`A_i`$ from $D$ bits to $k$ bits such that the outputs of any $5k$ maps on a common uniform seed are jointly uniform. To see existence choose independent random entries. For any fixed $5k$ maps, failure means one of fewer than $`2^{5k^2}`$ nonempty row sums is zero, each of probability $`2^{-D}`$. There are at most $`t^{5k}=2^{10k^2}`$ choices. Fix good maps.

Choose independent uniform $`k`$-bit translations $`c_i`$. For seed $x$ let $`R_i(x)`$ be plus one if the integer $`A_i x+c_i`$ is below $`r/2+8k`$, and minus one otherwise. Addition is bitwise modulo two. At fixed $x$ these are independent over translations and have mean $`\mu`$. By [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830), the probability of empirical mean below $`\mu/2`$ is at most $`\exp(-t\mu^2/8)=\exp(-32k^2)`$. A union bound over $`2^D`$ seeds allows one fixed set of translations working at **all** seeds. With the translations fixed, uniform $x$ still gives the specified $`5k`$-wise independence. The desired observations on valid codewords are $`b R_i(x)`$. Each fixed seed has at least a $`1/2+\mu/4`$ fraction correct.

Represent the $`D+1`$ logical bits of seed and label by $`k+1`$ shares each, with their XOR equal to the logical value. Give each share two independent raw bits for its zero and one indicators. A valid word has exactly one high bit in each pair. Let $A$ be the AND of the pairwise ORs and $B$ the OR of the pairwise ANDs. On all inputs use

```math
h=B\lor(A\land\neg g),\qquad
P_i=B\lor(A\land [bR_i(x)=1]).
```

Here $g$ is a positive computation of the negative label on valid pairs. The bracket is implemented positively on valid pairs too. To compute an XOR keep both signs using four binary AND and two binary OR gates per step. Swapping the two signs is free. Integer comparison with a fixed word uses a linear scan. Evaluate the shares once, then $k$ linear forms of length $D$. The sizes are $`O(m)`$ per circuit. Invalid words give one when $`B=1`$ and otherwise zero. The positive computation of the positive label in place of $`\neg g`$ computes $h$ on all raw inputs. This proves monotonicity, gives the small redesign and supplies a one-NOT source with the particular guard needed below.

If a degree-$`k`$ threshold uses raw inputs as well, fix $b,x$ and average its polynomial over independent uniform share vectors of the indicated parities. Each monomial mentions at most $k$ shares, counting either or both rails. Their marginal law is independent of $b,x$. The observations are fixed. The average therefore has the same strict required sign and is one degree-at-most-$`k`$ polynomial just in the observed signs. Now take a uniform seed and apply (1). The proof allows all raw inputs in the decoder.

## Transfer to the one-NOT law on three blocks

Use the [three weighted rows and four auxiliary rows](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#a-positive-advantage-in-just-one-block-suffices) with the designated first block and the exact one-NOT sources just given. To specify the wires, write $`g_i`$ for each guard, $`L_i=g_i\lor H_i(1)`$, $`D_i=g_i\land H_i(0)`$ for its positive cuts, with $`H_i(z)=B_i\lor(A_i\land z)`$. Here $A_i,B_i$ denote the validity tests on block $i$. In a main draw take a uniform prediction $P$ on block one, put $`a(v)=2(P\land v_1)+v_2+v_3`$ in integer arithmetic, and set

```math
U=\begin{cases}3&\text{all guards high},\\[0pt]a(g)&\text{otherwise},\end{cases}
\quad W=1+a(L),\quad Q=\bigvee_iD_i .
```

For a uniform $`j\in\{1,2,3\}`$ output

```math
Q\lor[W\ge j+3]\lor([W\ge j]\land\neg[U\ge j]).
```

The earlier vote calculation gives success at least $`2/3`$ everywhere and at least $`2/3+2\delta/3`$ when the first block wins. With probability $`8\delta/(9+8\delta)`$ use instead the [four-row three-quarter law](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#two-cuts-per-draw) for the OR of the other two blocks. Use the auxiliary rows with equal probabilities. This gives the stated success guarantee at maximum size $`O(m)`$, with all gates above the producers charged. To see that the excess is also $`O(\mu)`$ on some word, take both other blocks all zero. They have low guards, since both signs of every share parity are then zero. The four extra rows reject at score zero. On a valid first-block winner, the main row acceptance fraction conditional on $P$ is $`(1+2P)/3`$. Averaging over uniform seeds gives $`(2+\mu)/3`$, so some seed does no better.

On a valid fresh block $`g_i=[b=-1],L_i=1,D_i=0`$. At any fixing of the other blocks every exposed observation is a positive Boolean function of that negative label indicator and at most one $`P_j`$. This includes the guard $`[U\ge j]`$, both frozen answers and both positive cuts. For the four auxiliary rows the only data needed are positive cuts built from the two exact guards and their $L,D$ bits, so the same assertion holds. Replace the negative indicator by zero. On winners nothing changes. On losers this can only lower each observed bit and preserves rejection by the decoder's monotonicity in those bits. Each resulting tap is now constant or the prediction itself. Substitution keeps degree at most $k$, so statement 1 proves statement 2.

## Verification and boundary

[Moments.lean](Moments.lean) proves transfer of the three weighted moments from matching monomials through degree $5k$ and the final moment inequality on finite lists with integer weights and polynomials. It allows repeated coordinates and clears a common denominator in the last comparison. The real change of measure, norm estimates, choice of maps, threshold separation and gate prices are hand proofs. The printed axioms use only `propext` and `Quot.sound`.

[moments.py](moments.py) checks 18 perturbed product laws differing in the very next moment, an independent toy realization with 161,051 seeds and 1,024 joint distributions through five observations, and 6,300 restricted tap tables. The toy uses a smaller separate parameter choice. It checks all inputs in its domain. The asymptotic construction is by existence.

```sh
~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true Moments.lean
python3 -B moments.py
```

This example allows the true answer to be computed by a different positive circuit on the raw inputs. Even a positive computation of parity on the label shares followed by the validity tests escapes the claimed restriction. A lower bound on all positive redesigns would require an additional argument.
