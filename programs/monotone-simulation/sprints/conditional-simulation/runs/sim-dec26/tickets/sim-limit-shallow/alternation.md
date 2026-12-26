# Sharp additive charges at each fixed depth

Use the [original restriction and scoring test](tribes.md) with $V=3v$ and data weights within $v$ of the data midpoint. For each fixed depth $`d\ge3`$ there are polynomial-size read-once monotone formulas on disjoint matching edges whose guards are asymptotically balanced there. On a band of span $s$ in this window the least possible oscillation after adding any increasing function to the mean guard load is

```math
\Theta\left(\frac{s(\log V)^{d-1}}{N}\right) . \qquad (12)
```

A polynomial-size positive helper attains the upper order. This is a sharp result for the displayed examples at the indicated embedding. The familiar product-bias sensitivity scale has a precedent in [Boppana, *The average sensitivity of bounded-depth circuits*](https://www.sciencedirect.com/science/article/pii/S0020019097001312). We need pointwise increments in a fixed graph sampled without replacement and also count surviving inputs under a correlated vertex assignment.

## Parameters and balance

The root is an OR of $m$ copies of a block. All copies and all leaves use distinct slots in one matching. Number the levels inside a block from 1 at the bottom through $d-1$ at the block root, an AND. Alternate gate types. At an AND call one the rare output and at an OR call zero the rare output. At product density $`p_*=7/18`$ write $`q_i`$ for its probability at level $i$. For a growing integer $`\ell`$ set bottom fan-in $`r_1=\ell`$ and $`q_1=\beta^\ell`$, with $`\beta=p_*`$ for bottom AND and $`\beta=1-p_*`$ for bottom OR. For $`2\le i\le d-1`$ set

```math
c_i=\begin{cases}1&i\lt d-1,\\ d+1&i=d-1,\end{cases}\qquad
r_i=\left\lfloor\frac{c_i\ell}{q_{i-1}}\right\rfloor,\qquad q_i=(1-q_{i-1})^{r_i}.
```

Finally put $`Q=q_{d-1}`$, $`\lambda=\ln 2`$, $`m=\lfloor\lambda/Q\rfloor`$, $`t=\prod_{i=1}^{d-1}r_i`$ and $v=2mt$. Thus the formula uses $mt$ leaves on $2mt$ distinct vertices. Every gate has growing fan-in. Both certificate directions have unbounded minimum size, since certifying an AND high or an OR low requires certifying every child and the subtrees are disjoint. Binary expansion costs $`mt-1`$ gates for the guard.

For $`i\ge2`$, $`q_i=\exp(-c_i\ell+o(1))`$ by expanding the logarithm, since $`\ell q_{i-1}\to0`$. With $`c_1=-\ln\beta\lt1`$ this gives $`\ln t=(\sum_{i=1}^{d-2}c_i)\ell+O_d(\ln\ell)`$ and $`\ln m=(d+1)\ell+O(1)`$. In particular $`t^2/V=o(1)`$ and $`\ell=\Theta_d(\log V)`$. For any fixed number of blocks, **every event** has probability within relative $`1+o(1)`$ of its product value at $`p_*`$ under the random matching on a full graph in the window. Use the [sequential pattern estimate](tribes.md#what-the-raw-correction-pays-in-the-third-row) on $`O_d(t)`$ slots, and the density error $`O(1/V)`$ per slot. Since $`mQ\to\lambda`$, Bonferroni truncation at any fixed number of blocks, followed by sending the truncation to infinity, gives guard mean tending uniformly to $`1-e^{-\lambda}=1/2`$.

## Pivotal edges and the correction

Let $`Q(p)`$ be the block probability at variable product density $p$ using the **same integer fan-ins**, so $`Q(p_*)=Q`$. Differentiating the recursion in absolute value gives

```math
\frac{Q'(p_*)}Q=\frac{\ell}{\beta}
\prod_{i=2}^{d-1}\frac{r_i q_{i-1}}{1-q_{i-1}}=\Theta_d(\ell^{d-1}). \qquad (13)
```

The derivative is positive and equals the sum over slots of their pivotal probabilities. Indeed, first give every bit its own bias. The partial derivative is the difference between forcing that bit high and low, and the block is monotone. All slots are equivalent by subtree symmetry. Therefore a particular missing edge added in the data graph increases the mean load by

```math
\frac{mt}{N}\frac{Q'(p_*)}{t}\left(e^{-\lambda}+o(1)\right).
```

To justify the last factor, expose the hit slot. On the remaining vertices impose the within-block pivotal event on the other $t-1$ slots and success of $j$ specified other blocks. For each fixed $j$, the relative pattern bound gives probability $`(1+o(1))(Q'(p_*)/t)Q^j`$. After dividing by the pivotal probability use the two Bonferroni bounds as before. This gives a uniform one-edge increment of order $`\ell^{d-1}/N`$. An increasing helper cannot reduce the rise between comparable endpoints along a chain.

For the matching upper bound use [the positive correction (4)](tribes.md#an-exact-positive-correction), with $t$ slots per block. The mean becomes $`mQ(p)/\rho`$ at the true full density $p$, with $`\rho=1-o(1)`$. Throughout the window each pivotal event has probability $`1+o(1)`$ times its value at $`p_*`$ by the product estimate on $t-1$ slots. Thus $`Q'(p)=(1+o(1))Q'(p_*)`$ uniformly. The mean value theorem gives the upper bound in (12). The helper uses the binary block formula and positive counting cuts and costs $`O(mt+m^2)`$ gates with range $`O(m)`$.

For a fixed positive fraction of such guards in the original scoring rule, even two consecutive central weights exceed a guaranteed margin of order $`\log N/N`$ at $`d\ge3`$. At depth two [matching tribes](tribes.md) allow only constant width under that test. These comparisons are with the oscillation budget. They do not assert that there exists a successful law made solely from the examples.

## Residual dependence

Retain the old three-colour restriction and let $X$ count relevant edges. Put $`a=1/3`$, $`b=1/9`$, $`c=4/9`$ as in [the support calculation](tribes.md#what-is-left-on-the-residual-cube). Write $`\beta_+=c`$ for bottom AND and $`\beta_+=1-a`$ for bottom OR. Then

```math
\mathbb E X=(1+o(1))\,mt\,b\,\beta_+^{\ell-1}. \qquad (14)
```

This grows as a positive power of $V$, since $`-\ln\beta_+\lt1`$ while $`\ln m/\ell\to d+1`$. The rate is much larger than the polylogarithmic slope factor (13).

Here is the detailed comparison. Give the vertices independent colours first. A slot remains relevant precisely when it is free and all sibling subtrees on its path can be made neutral at their respective parent gates. For AND the neutral value is one, tested by setting all free bits high. For OR the neutral value is zero, tested by setting all free bits low. The different subtrees have disjoint inputs, so these tests can be met simultaneously. The two completions have product biases $c$ and $a$, respectively.

Let $`q_i^-`$ be the rare-output probability at level $i$ at the endpoint bias **unfavourable** to that output, $a$ for an AND and $c$ for an OR. Define $`q_i^+`$ at the other endpoint. At level one $`q_1^-/q_1`$ is exponentially small in $`\ell`$, and $`q_1^+/q_1`$ exponentially large. At higher levels,

```math
q_i^-=(1-q_{i-1}^+)^{r_i},\qquad q_i^+=(1-q_{i-1}^-)^{r_i}.
```

The ratios have the same exponential bounds by induction. Indeed $`r_i q_{i-1}^+`$ grows at least exponentially, so $`q_i^-`$ is at most doubly exponentially small. Meanwhile $`r_i q_{i-1}^-=o(1)`$, so $`q_i^+\to1`$. Consequently the independent-colour probability of a marked leaf being free and all siblings **inside** its block permitting pivotality is

```math
b\,\beta_+^{\ell-1}
\prod_{i=2}^{d-1}(1-q_{i-1}^-)^{r_i-1}
=(1+o(1))b\,\beta_+^{\ell-1}.
```

Outside the block we need no other block forced high. One other specified block is forced with probability $`q_{d-1}^-`$ and $`m q_{d-1}^-=o(1)`$. In the balanced vertex partition the probability for the marked block event, and separately for its intersection with **one** such other event, changes by relative $`1+O(t^2/V)`$ using the falling-factorial estimate on at most $4t$ vertices. A union bound thus gives the same asymptotic for the marked leaf. Sum over $mt$ leaves to obtain (14). No simultaneous independence of all the blocks was assumed.

## Checks

[Alternation.lean](Alternation.lean) proves the two disjoint-sibling relevance rules and the cross-multiplied slope recursion using the [pinned setup](tribes.md#checks). Printed axioms are within propext, Classical.choice and Quot.sound. [alternation.py](alternation.py) checks the rule against direct Boolean completions for all 6,561 status patterns of a binary depth-three tree and 300 seeded depth-four patterns. At depth three with $v=16$ its exact mean over balanced partitions is $`108548662696/397914514173`$. It also evaluates (13) at fixed depths three to six for three growing bottom widths with decimal arithmetic. These are finite controls. The asymptotics and application to the score are hand arguments.
