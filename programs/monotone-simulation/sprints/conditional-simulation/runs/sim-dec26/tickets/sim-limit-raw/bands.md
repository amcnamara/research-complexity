# A positive band forced by an arbitrary raw continuation

## Statement

Use native HALF-CLIQUE (HC) with $`N=\binom V2`$ bits and threshold $`\lceil V/2\rceil`$. Suppose that at every sufficiently large order a **single finite input-independent law** of polynomial mean binary size succeeds with probability at least $`(1+\gamma_N)/2`$ on every word of weight in $`[N/3,2N/3]`$. Require at most $`q=\lfloor\log_2 N\rfloor`$ unary NOTs per draw, including input negations, and positive depth-two descriptions of the guards at all frozen prefixes, of polynomial mean total size. All AND and OR costs are binary, with free constants, wires and sharing. Auxiliary descriptions are for analysis. There is **no depth restriction on the positive continuation**.

Choose the fixed exponent $A$ and truncation of [the read experiment](reads.md#experiment), and $`\beta`$ from [(1)](anchor.md#parameters-and-comparison). At target order $v$ put

```math
V=v^{1/\beta},\quad n=\binom v2,\quad R_N=(\log_2 N)^{3/2}.
```

The exponent $`1/\beta`$ is an integer. For some constant $`c_0\gt0`$ depending only on the fixed cost bounds, if $`\gamma_N\ge1/N`$, every band of $d$ consecutive data weights has one exact positive circuit whenever

```math
1\le d\le n+1,\qquad (d-1)R_N\le c_0 N\gamma_N . \qquad (8)
```

One polynomial degree works over all orders and starts. No ordinary size assumption is needed for this implication. A single unrestricted positive predicate allowed in each branch includes the positive continuation of any circuit after all its NOT outputs are frozen. Conversely, all $`2^q\le N`$ supplied continuations can be selected by using each actual NOT input and output as the two polarities of the corresponding answer. The size hypothesis charges the whole supplied representation.

## Restrictions

Use the experiment of [reads.md](reads.md) with $p$ uniform on $`I=[5/32,7/32]`$. Join a forced clique of $`\lceil V/2\rceil-\lceil v/2\rceil`$ vertices to the entire $`b=\lfloor V/4\rfloor`$ pool. Isolate the rest. All completions lie in the middle third since the limiting endpoint weight fractions are $`1/2`$ and $`9/16`$. Call a restriction good when each pool vertex outside $S$ has at most $`v/3`$ neighbours in $S$ and the outside pool graph has no clique of size above $`v/8`$. The failure probability is bounded by

```math
b\exp(-v/72)+b^j4^{-\binom j2},\qquad j=\lfloor v/8\rfloor+1,
```

by Hoeffding and a union bound. This is smaller than every fixed inverse power of $V$. Any pool clique meeting the outside then has size at most $`v/3+v/8\lt\lceil v/2\rceil`$. On good restrictions the HC bit equals the data HC bit on the entire smaller cube.

The assignment $X$ fills the pool initially. Only positions outside $`E(S)`$ are fixed from it in the restricted circuit. The internal part of $X$ is an auxiliary completion to evaluate the read probabilities. Keep the law, masks and data labels independent of the input, and condition on good embeddings only after the estimates below.

**Transcript support.** Let $`T_S`$ be the transcript as a function of the live positions. The mass $`\eta`$ on which it depends on at least two positions is bounded by

```math
\eta\le 2V^{-6}+(qV^{1/100})^2(v/U)^3,\qquad U=\lfloor bV^{-1/8}\rfloor. \qquad (9)
```

This is [the thinning in (4)](../sim-limit-adaptive/reached.md#reached-transitions-only) at `dc9018452b80c90e65647525126fa18dd97fe2f2` with a smaller final $v$. Each actual transcript bit is a fixed-depth signed circuit by taking the OR over prefixes of the AND of the earlier outcomes and the frozen test at that prefix. Total size is polynomial after truncation. At the intermediate uniform $U$-set the [clique switching bound](../sim-limit-shallow/switching.md#iteration-and-the-support-bound) at `9a99866c5e800af2857eca8ea9f3e911494447ee` leaves at most $`V^{1/100}`$ relevant edges per bit outside the displayed failure mass. Then two surviving positions require at least three vertices in a uniform $v$-subset. Fixing all other edges at the same bias in both stages gives the required law. In particular $`n\eta=o(1/N)`$ since the second term after multiplication by $n$ has exponent $`2/100+5\beta-21/8`$ in $V$ apart from logarithms.

## Remove both signs of a literal

Write $`y_S`$ for the restricted draw output. All decisions in this construction are nonuniform on the restricted cube, before an independent uniform vertex bijection labels $S$ with the data vertices.

1. Replace a draw by zero if $`T_S`$ has at least two relevant positions. Also replace it by zero if $`T_S`$ has exactly one and $`y_S`$ depends on at least two positions. Write $B$ for this discard event.
2. On other draws, if $`y_S=x_e`$ for a single position $e$, replace it by zero with probability $`r_e`$, otherwise keep the literal. Here $`r_e`$ is the [normalized read probability](reads.md#which-positions-to-charge) for the auxiliary $X$. If $`y_S=1-x_e`$, replace it by one. Such a fall forces a transcript change, since with the same transcript the output is increasing. In this case $`r_e=1`$.
3. Keep constants. In every remaining case $`T_S`$ is constant, so the restricted continuation is already positive at cost at most the truncated draw size.

These choices only produce positive circuits. Define the signed coefficient $a$ to be $`r_e`$ for a retained rising case before its replacement coin, $`-1`$ for a falling case, and zero for all other cases including discards. At one position the correction is the subtraction of $`a x_e`$ in conditional expectation. Both the rise and the fall are needed to use the signed bound (4). The replacement coin need not be implemented in the final circuit.

To control discards, suppose $`T_S`$ depends on one position $e$ and $`y_S`$ on at least two. Then $`r_e=1`$ at every completion and $`A_e=1`$ in the notation of [equation (5)](reads.md#the-continuation-at-a-queried-edge). Indeed at one fixed setting of $e$ the output still varies. The transcript on that side is exactly $`T(X^{e=i})`$ everywhere, so that continuation varies off $e$. It follows that

```math
\Pr(B)\le\eta+J,\qquad
J=O((n/L)V^{-\lambda}(\log N)^4). \qquad (10)
```

## Compare to the signed sum

On each draw define $`P=\sum_{e\in E(S)}r_e\Delta_e y`$ at the auxiliary completion. We have

```math
|P-a|\le n[B]+\sum_{e\in E(S)}r_e A_e. \qquad (11)
```

On discards use $`|P|\le n`$. On constants or single literals $`P=a`$ exactly. Otherwise the transcript is constant and $`y_S`$ depends on at least two positions. For **each** $e$ there is then a setting of $e$ on which $`y_S`$ still varies. This is a witness for $`A_e=1`$ since the continuation is fixed. Thus all the absolute contributions to $P$ are covered by the last sum. This step controls extra positive changes on queried positions where there is no transcript pivot.

Since $`n=O(V^{2\beta})`$, $`L=\Theta(N)`$ and $`4\beta\lt\lambda`$, we have $`nJ=o(1/N)`$. Equations (9)–(11) give both $`\Pr(B)=o(1/N)`$ and $`\mathbb E|P-a|=o(1/N)`$. The signed estimate (4) therefore implies

```math
|\mathbb E a|\le O\left(\frac nN R_N\right). \qquad (12)
```

All these statements so far precede conditioning. Now condition on good restrictions. The two required bounds on the discard probability and $`|\mathbb E a|`$ are unchanged in order, since $`|a|\le1`$ and the embedding failure mass is smaller than every inverse power. This use of a bounded coefficient is important for a signed estimate.

## From the mean to a fixed positive answer

Label the data positions by the final uniform vertex bijection. For any data word $x$ a distinguished edge of $S$ now has mean value $`|x|/n`$, even if the restricted circuit or the choice of distinguished edge is asymmetric. Write $`Y(x)`$ for the acceptance probability of the **original** law on the good random embedding with these labels. The constructed distribution of positive circuits has mean

```math
Y(x)-\frac{\mathbb E[a\mid\mathrm{good}]}n |x| - e(x),
\qquad 0\le e(x)\le V^{-10}+\Pr(B\mid\mathrm{good})=o(1/N). \qquad (13)
```

The nonnegative loss comes only from truncation and discarding to zero. The law is independent of the embedding before these modifications. Thus $`Y(x)`$ is at least $`(1+\gamma_N)/2`$ for yes words and at most $`(1-\gamma_N)/2`$ for no words. Choose $`c_0`$ so that (8) bounds the magnitude of the drift difference by $`\gamma_N/4`$ via (12). At every large order the mean separation of any yes and no in the band is then at least $`\gamma_N/2`$.

Take $`m=\lceil 2^{10}(n+1)/\gamma_N^2\rceil`$ independent positive draws. Hoeffding and a union bound put the probability of any empirical mean differing from its expectation by more than $`\gamma_N/8`$ below $`2^{n+1}\exp(-m\gamma_N^2/32)\lt1`$. A single fixed list works throughout the band. Separate by an integer count threshold, using a constant in the one-label case. Positive binary prefix counting gives total cost $`O(m(V^A+1)+m^2)`$, polynomial at the data length with one degree. All choices have finite support as circuits, even if $p$ was sampled continuously. The final circuit has no coins or real weights.

## Checks

[Raw.lean](Raw.lean) checks the off-edge witness and extreme fillings, necessity of a transcript change at a fall, the signed replacement, incidence calculation and separation inequality. All six axiom reports are within propext, Classical.choice and Quot.sound under the [pinned setup](anchor.md#comparison-and-checks). [raw.py](raw.py) exhausts constant and one-edge transcripts on a triangle with all compatible independent positive branches, including all independent read weights in $`\{0,1/2,1\}`$ wherever not forced. It checks 810 discards, 162 rising and 27 falling cases and 513 unchanged cases over every completion, plus 10,624 edge marginals at four and five vertices. The restriction, parameter bounds, expectation argument and circuit conclusion remain hand proofs.
