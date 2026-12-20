# One input field suffices for the feedback gap

**COINS · j20-coins-single · 20 December 2026.** Take one fair iid input bit per site. On each site Bob observes a blank with probability one half and otherwise sees **that same bit** through independent crossover of probability $`q=2^{-2048}`$. The two conditional observation rows are distinct and strictly positive. There exists a uniformly polynomial-time, triply transitive target with exact product proper projections and density between one half and three halves relative to the reference. A sublinear initial feedback word and one reply bit attain zero TV, while the optimal sublinear one-way TV tends to one quarter. We score only the joint input and report, averaging out the actual observations. The lower bound permits unrestricted redesign, private randomness and unlimited independent seed. Lengths are worst case.

[The earlier efficient construction](j20-coins-explicit.md) at `a4c5fc4a0` used a separate independent input word hidden from Bob. Here granting him even a noisy label at every site leaves only $`nh_2(q)`$ bits of conditional entropy before any message. This is enough for the answer test because the remaining noise has a product structure. The granting is used for the **prediction bound** only. The simulator itself has no access to missing labels.

## Geometry and target

Keep the [projective instance](j20-coins-primitive.md#a-sufficient-geometric-condition) of `f4c225555`. For primes $s$ use $`k=s+1`$, $`e=\lfloor 3k/(8\log_2s)\rfloor`$ and $`n=s^e+1`$, with $e$ positive and growing. The $n$ projective sites over $`\mathbb F_{s^e}`$ admit the sharply triply transitive fractional linear group $G$. The $`N=\binom n3/\binom k3`$ images of the prime subline are the edges. Distinct edges intersect in at most two sites. Use the same [sparse orbit encoding](j20-coins-explicit.md#the-same-experiment) $`J(a)`$ of edges with at most $`k/32`$ reveals under mask $a$, with a special overflow when more than $`B=\lfloor 2^{23k/64}\rfloor`$ such edges occur. Its bit length is $`h=1+B\lceil\log_2(N+1)\rceil=o(n)`$.

Write $X$ for the input, $W$ for the entire noisy field and $A$ for the independent fair reveal mask. Bob observes $`A,W_A`$. The reference report has the same observation channel with a fair extra bit $`C_i`$ per site. Let $`X^*`$ be the least word in the $G$-orbit of $X$. For $r$ the largest power of two at most $`n/2`$, take two successive chunks $u,v$ of $r$ bits each from the start of a word $x$. In the parent's binary tower field put

```math
f(x,j)=\langle\mathrm{bin}(u^{j+1}),v\rangle_{\mathbb F_2}, \qquad 0\le j\lt2^h .\qquad (1)
```

For the reported mask $`\widehat A`$ take conditional density relative to the reference

```math
1+\tfrac12(-1)^{\sum_i C_i+f(X^*,J(\widehat A))} .\qquad (2)
```

The two canonical arguments preserve all group symmetries. Summing away any one tag cancels the change, proving normalization and the proper projection claim for every input. Absolute density difference one half gives the no-message TV upper bound of one quarter. Bob sends $`J(A)`$. Alice replies with (1) on the canonical word and received index. Bob copies his observation and chooses uniform tags of matching parity with probability three quarters, opposite parity otherwise. This produces (2) exactly, including the overflow case.

These operations retain the [uniform polynomial bounds](j20-coins-explicit.md#uniform-operations-and-checks) of `a4c5fc4a0` for recognizing lengths, constructing the design and binary tower, orbit minimization, exact conditional mass evaluation and generation. The exponent increment uses at most one extra bit for repeated squaring. There is no advice. The feedback protocol needs no seed. Computation and descriptions of competing one-way codes are unrestricted.

## A product-posterior estimate

The shift by one in (1) matters for the next bound. [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3, 25 September 1997 version](https://johanhastad.se/almostindep.pdf#page=10) analyze the powers starting at exponent zero on two uniform field words. On a noisy posterior, exponent zero selects one coordinate of $v$ in our basis. Its absolute sign bias is $`1-2q`$, independent of length. Uniform cancellation by averaging over $v$ cannot be assumed.

Fix any $`0\lt q\lt1/2`$ for this estimate. For every observation center $w$ write $`P_w=\mathcal L(X\mid W=w)`$. This is the independent crossover law from $w$. For any **fixed** site permutation $g$, take the chunks $u,v$ from $gx$ under $P_w$. They remain independent, each bit having smaller mass $q$. For any nonempty set $S$ of distinct indices, put

```math
P_S(z)=\sum_{j\in S} z^{j+1},\qquad b=1-2q .
```

The polynomial is nonconstant and every fiber has size at most $`2^h`$ by the root bound. Given $u$, the absolute mean over $v$ of the product of answer signs is $`b^{\mathrm{wt}(P_S(u))}`$, by independent crossover in the binary basis. Choose an integer $`t\ge1`$ with $`b^t\le q/2`$, depending only on $q$. Every atom of $u$ has mass at most $`(1-q)^r`$. Jensen and grouping by the polynomial value give

```math
\begin{aligned} \left|\mathbb E_{P_w}\prod_{j\in S}(-1)^{f(gX,j)}\right|^t &\le \mathbb E_{P_w} b^{t\,\mathrm{wt}(P_S(u))}\\[0pt] &\le 2^h(1-q)^r\sum_{z\in\mathbb F_{2^r}} b^{t\,\mathrm{wt}(z)} =2^h\big[(1-q)(1+b^t)\big]^r . \end{aligned}\qquad (3)
```

The base in brackets is at most $`1-q/2`$. Since $`r\gt n/4`$ and $`h=o(n)`$, there is a constant $`c_q\gt0`$ such that the absolute bias is at most $`\exp(-c_q n)`$ for all sufficiently large lengths. The bound is uniform over centers, fixed permutations and nonempty sets. It need not hold for a permutation chosen using $X$. The moment order $t$ is used only for proof.

## Arbitrary posteriors after communication

Let $U$ be independent shared randomness, $M$ a possibly randomized one-way message of worst length $`o(n)`$ and $`F=(W,U,M)`$. On a record take $`Q=\mathcal L(X\mid F)`$. Use natural logs for KL and entropy in bits. We have

```math
\mathbb E_F D_{\mathrm{KL}}(Q\Vert P_W) =(\ln2)I(X;M\mid W,U)\le(\ln2)H(M\mid U)=o(n).\qquad (4)
```

In particular $`H(X\mid F)\ge nh_2(q)-o(n)`$. The reference for the comparison in (4) must retain the noisy center. Comparing directly with a uniform word would already lose $`n(1-h_2(q))`$ bits before any message.

Fix $`0\lt\epsilon\lt1/2`$. List all indices where a preferred answer to $`f(X^*,j)`$ has conditional probability greater than $`1/2+\epsilon`$ given $F$. Suppose at least $n$ indices are listed. Choose $n$ of them in a set $I$ and signs $`\eta_j`$ so that $`\eta_j(-1)^{f(X^*,j)}`$ is positive on agreement. Fix $`0\lt a\le\min(1/16,\epsilon/2,c_q/2)`$. For each permutation in $G$ and for the canonical choice consider

```math
T_g(x)=\prod_{j\in I}(1+a\eta_j(-1)^{f(gx,j)}),\qquad T_*(x)=\prod_{j\in I}(1+a\eta_j(-1)^{f(x^*,j)}).
```

For each fixed record, expand over subsets and use (3). For its center $w$,

```math
\mathbb E_{P_w} T_g\le1+e^{-c_q n}(1+a)^n\le2,\qquad \mathbb E_{P_w}T_*\le \sum_{g\in G}\mathbb E_{P_w}T_g\le2|G|.
```

The second inequality uses positivity and that the canonical word is one placement. We pay the group order on the entire product once. Under $Q$ each aligned sign has mean greater than $`2\epsilon`$. The [log test](j20-coins-explicit.md#bounding-the-posterior-list) gives

```math
D_{\mathrm{KL}}(Q\Vert P_w) \ge \mathbb E_Q\ln T_*-\ln\mathbb E_{P_w}T_* \ge n(2a\epsilon-2a^2)-\ln(2|G|) \ge na\epsilon-O(\log n).
```

Here $`\ln(1+z)\ge z-2z^2`$ for $`|z|\le1/2`$, and $`|G|=n(n-1)(n-2)`$. The first inequality follows by comparing $Q$ with the normalized law proportional to $`T_* P_w`$. By (4) the probability of a list of size at least $n$ tends to zero. The list and guesses may depend arbitrarily on the noisy word and message, even when the latter couples all the bits.

## Transfer to observable TV

Return to $`q=2^{-2048}`$ for the label test. The [blank count and factorial moment bounds](j20-coins-primitive.md#a-sparse-prediction-cannot-cover-the-blanks) apply unchanged. Conditional on $F$ the actual mask remains iid fair. Put $`\mu=N2^{-k}`$. With high probability there are at least $`3\mu/4`$ completely blank edges. The probability that a nonoverflow placement of any listed index contains $`\mu/4`$ of these, on records with fewer than $n$ indices, is at most $`n|G|2^{-k\lfloor k/4\rfloor/4}=o(1)`$.

Test nonoverflow, at most a fraction $`1/32`$ of incorrect labels on every edge with more than $`k/32`$ reported reveals, and parity agreement in (2). These involve only input and report. The [parent missing-label estimate](j20-coins-primitive.md#the-input-report-test) still forces at least $`\mu/2`$ blank edges inside the reported active set, except with vanishing probability on passing the label test. In detail, by conditional subadditivity (4) pays a fixed positive divergence at each site whose posterior mismatch with $W$ falls below $`q/2`$. Thus the expected number of these sites is sublinear. By transitivity and independence of $A$ given $F$, only $`o(\mu)`$ blank edges in expectation have more than $`k/256`$ such sites. For each fixed actually blank edge reported outside the family, its $`v\gt k/32`$ guesses use no missing noisy labels. Conditional on $`U,M,A,W_A`$, Bob's tape and $X$, the missing noises are still fresh. Given the same decoder record and all $W$ instead of $X$, the input posterior is exactly $Q$. These are precisely the two conditionings of the parent bound, independent of whether the input has any extra field. It bounds the conditional chance given the decoder record of passing that edge with at most $`v/8`$ marked guesses by $`2^{-63v}+2^{-qv/8}`$. Summation over the blank edges gives expected count $`o(\mu)`$. No conditioning on the chosen list is used in this summation.

Consequently the probability of passing nonoverflow and label tests with a listed index tends to zero. Given $F$, actual mask and decoder tape, the proposed parity and index are fixed, and the input posterior is unchanged. Off the list the parity matches with probability at most $`1/2+\epsilon`$. The whole test has probability at most $`1/2+\epsilon+o(1)`$ under the code and $`3/4-o(1)`$ under (2), whose main marginal is exactly the parent's. Taking $`\epsilon\downarrow0`$ gives the sharp one-quarter lower bound.

## Scope and checks

The relevant change is removal of the hidden answer field. The crossover is a fixed positive constant. The proof gives no uniform claim as it tends to zero, or when labels are noiseless. Full permutation invariance and exact iid targets remain separate questions. The local comparison covered the orbit proof and bias test above. The primary powering guarantee concerns raw uniform inputs. Equation (3) supplies the product-posterior step used here. Independent review and priority remain open.

[Python](j20-coins-single.py) reuses the [uniform field and geometry implementation](j20-coins-explicit.py), implements the one-input mass and generator and checks 3840 posterior products over all eight-bit centers, the exponent-zero failure, 768 aligned tests with a randomized message and 256 tag samples. The posterior controls use crossover one quarter so their sums are easy to verify exactly. [Lean](j20-coins-single.lean) checks the weighted fiber bound in (3) and the cost of selecting a placement using the input under `propext`, `Classical.choice` and `Quot.sound`. Polynomial degree, conditional probability, complexity and asymptotic arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-single.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-single.lean)
```
