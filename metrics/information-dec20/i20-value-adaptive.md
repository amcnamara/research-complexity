# The analyst's second choice can cost communication

**VALUE · i20-value-adaptive · 20 December 2026.** Seat 3, starting at `94341c458`. With an irrevocable first answer in both models, a stochastic ternary channel allows zero communication at TV $`1/2`$ for every hidden fixed continuation. An analyst who chooses the continuation from the first answer forces a strictly positive rate at the same error. A single fixed decision tree on triples of positions proves the lower bound.

## Two causal interfaces

Use [sequential exceptional positions](i20-value-sequential.md) at `e97a1336a`. Alice sees the arbitrary state word $`x^n`$. Bob alone has independent side observations from rows $`A_{x_i}`$. A single message of fixed length is sent before any request. Private coins and unlimited independent shared randomness are free. All alphabets are finite. Bob receives position $i$ and returns its alternative letter $a$ irrevocably. Then the analyst supplies position $`j\ne i`$. Bob returns its alternative letter $b$ and the baseline word on the remaining positions. The ideal experiment uses independent report draws, with rows $C$ for the alternative and $B$ for baseline.

In the **fixed** interface the analyst commits to $j$ before seeing $a$ and keeps it hidden until the second step. In the **adaptive** interface the analyst can use any rule $`j(a)`$. Only answers are visible to the analyst. The procedure is not disclosed to Bob. Compare the entire transcript with the ideal law in TV after averaging coins and observations, with limsup error at most $`\varepsilon`$ uniformly over state words and procedures. Deterministic analysts suffice by convexity. Given such a procedure the positions are determined by the answers. Rates allow $`nR+o(n)`$ bits. Logs are base two.

## An exact zero-rate test

Suppose the observation and baseline are constant. Write $`m=|\mathcal V|`$ for the number of alternative letters. Use either of the families of distributions on $`\mathcal V^2`$ below:

```math
\begin{aligned}
T_{x,s}(a,b)&=C_x(a)C_s(b) &&\text{fixed},\\[0pt]
T_{x,(s_c)_c}(a,b)&=C_x(a)C_{s_a}(b) &&\text{adaptive}.
\end{aligned}
```

In each family let $w$ range over the displayed state assignments. Define

```math
r=\min_Q\max_w\mathrm{TV}(T_w,Q).
```

Here $Q$ ranges over all distributions of the two answers. The smallest limsup error at rate zero, **including sublinear messages**, is $r$. More precisely, with $`g=2`$ in the fixed case and $`g=1+m`$ in the adaptive case,

```math
R\ge \frac{2}{g\ln2}\,[r-\varepsilon]_+^2. \qquad (1)
```

To attain radius $r$ simply sample the pair from the minimizing $Q$ before either request and return its entries in order. This works for every choice of positions, even when distinct answers lead to the same second position. For the converse, finite convex minimax supplies a probability law $`\lambda`$ over assignments such that $`\sum_w\lambda_w\mathrm{TV}(T_w,Q)\ge r`$ for every $Q$. Pack $`N=\lfloor n/g\rfloor`$ disjoint groups of $g$ input positions. Draw their assignments $`W_i`$ independently from $`\lambda`$. Fill leftovers arbitrarily. Always ask the first site of the chosen group, then its second site for the fixed model or the site indexed by $a$ among the other $m$ sites for the adaptive model. The same rule works on every assignment.

For each group $i$ let $`O_i`$ be the two answers in a hypothetical execution using the common message and coins, and $`Q_i`$ its unconditional distribution. At each positive-probability assignment the conditional output law given $`W_i=w`$ is within $`\varepsilon_n`$ of $`T_w`$, where $`\varepsilon_n`$ is worst-case error, by averaging over the other groups. Thus

```math
r\le\varepsilon_n+
\mathrm{TV}(P_{W_i O_i},\lambda\otimes Q_i)
\le\varepsilon_n+\sqrt{(\ln2)I(W_i;O_i)/2}.
```

Each $`O_i`$ uses only the message $M$, group index and coins $D$ independent of the assignments before encoding. Independence of the groups and conditional subadditivity imply

```math
\sum_i I(W_i;O_i)\le\sum_i I(W_i;M,D)\le I(W^N;M,D)\le\log|\mathcal M|.
```

Combining gives (1). This proof never grants the analyst extra alternative positions. The disjoint groups define a source distribution and several separate tests of one message.

## A strict example

Take three states and three alternative letters labeled $`0,1,2`$. The rows of $C$ are

```math
(0,0,1),\qquad (0,2/3,1/3),\qquad (1/3,1/3,1/3).
```

The two radii and attaining answer distributions, with rows indexed by first answer, are

```math
\begin{aligned}
r_{\rm fixed}&=1/2,
&Q_{\rm fixed}&=\frac1{18}\begin{pmatrix}0&0&1\\[0pt]0&1&3\\[0pt]1&3&9\end{pmatrix},\\[0pt]
r_{\rm adaptive}&=14/27,
&Q_{\rm adaptive}&=\frac1{27}\begin{pmatrix}0&0&0\\[0pt]0&1&4\\[0pt]3&6&13\end{pmatrix}.
\end{aligned} \qquad (2)
```

Substitution verifies the upper bounds on the nine fixed and 81 adaptive rows. For a short reproduction, with the integer table $`H=3C`$ and either numerator matrix $K$ with denominator $d$, compute

```math
\max_{x,(s_a)}\frac{1}{18d}
\sum_{a,b}\left|d H_{x,a}H_{s_a,b}-9K_{a,b}\right|,
```

requiring all $`s_a`$ equal for the fixed test. The integer maxima are 162 and 252 respectively.

For the fixed lower bound partition the answer set into $`\{22\},\{12\},\{21\}`$ and the remainder. These events have respective probabilities $`1,2/3,2/3,2/3`$ on state pairs $`00,10,01,22`$. Any proposed center must assign at least these masses minus its radius to the four disjoint events. Summing forces radius at least $`1/2`$.

For the adaptive lower bound use the following **one** rule and three disjoint events. Query the first site of a triple. If the answer is one, query the second site. Otherwise query the third.

| Class | State triple | Event on answers | Ideal probability |
|---|---|---|---|
| 0 | 000 | 22 | $1$ |
| 1 | 101 | 12 or 21 | $`8/9`$ |
| 2 | 212 | All remaining answers | $`2/3`$ |

In class one, the first answer one selects a certain second letter two, and the first answer two gives another chance of letter one with probability two thirds. The total is $`2/3+2/9`$. In class two the contributions for first answers zero, one and two are $`1/3,2/9,1/9`$. Summing the three required masses minus the radius forces $`r_{\rm adaptive}\ge14/27`$. The first answer is used to choose between just two possible continuation positions.

There is also a direct positive rate bound. Choose independent uniform classes in disjoint triples. Classify each group by the event in the table. The mean success in the ideal test is $`23/27`$, so at TV $`1/2`$ the classifier succeeds with probability at least $`19/54-o(1)`$, above chance $`1/3`$. Under the product of the class and answer marginals it succeeds with probability exactly $`1/3`$. Apply binary data processing to the event of correct classification and sum over triples as in (1). With $`D_2`$ denoting binary relative entropy in bits,

```math
\boxed{R_{\rm adaptive}(1/2)\ge \tfrac13 D_2(19/54\Vert1/3)\gt0
=R_{\rm fixed}(1/2).} \qquad (3)
```

Even strictly positive alternative rows suffice. Mix each row with uniform mass $`1/1000`$. The fixed table still has maximum error $`1/2`$, and the same adaptive classification mean minus $`1/3`$ is $`258889/500000\gt1/2`$, by exact substitution.

## Controls and scope

For deterministic alternative rows, arbitrary observations and arbitrary baseline, adaptive and hidden fixed errors agree for **each** causal protocol at every length. At a fixed input the ideal first answer is a single value $`a_*`$. Overlap is supported on that answer. There both actual and ideal transcript probabilities agree with those for the fixed continuation $`j(a_*)`$ since the decoder knows only the requests so far. Taking worst cases proves equality, including after optimizing the wire.

For the stochastic binary control from [the previous sequential comparison](i20-value-sequential.md#a-strict-gap-with-binary-letters), take $`A_x(1)=x/3`$, $`C_x(1)=(2+x)/3`$ with constant baseline. Both causal interfaces have zero-rate error $`26/135`$. The earlier entropy and causal table lower bound used only fixed continuations. Its causal table attains that error on all adaptive tests as well. We recheck its eight state assignments. The [general posterior framework](i20-value-subsets.md) is unnecessary for (1)–(3).

[Gutoski, v4, Section 3, Definition 1](https://arxiv.org/pdf/1008.4636v4#page=12) compares interaction strategies through a tester optimization. Here the protocol itself is optimized under a reusable wire budget. The independent-group argument converts a finite separation of families of target laws into a communication lower bound against every encoder. This does not require quantum operations or tester access to private data.

[Python](i20-value-adaptive.py) checks the rational centers, the partition events, the positive-row perturbation and the binary control. The candidate centers came from finite linear programs. The exact replay uses only standard-library arithmetic. [Lean](i20-value-adaptive.lean) proves both partition lower bounds and the classification advantage arithmetic using only `propext`, `Classical.choice` and `Quot.sound`. The minimax argument, information bound, protocol comparison and limit are handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-adaptive.py
file="$PWD/metrics/information-dec20/i20-value-adaptive.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The strict comparison leaves the exact positive adaptive rate in (3) open.
