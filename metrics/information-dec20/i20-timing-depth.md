# Any diverging question depth restores the report rate

TIMING · `i20-timing-depth` · 20 December 2026 · starting revision `025f2264e`

Even a decoder told the full list of questions after the message needs the common-report wire rate when the number of questions tends to infinity. It suffices to request a random set of coordinates. The proof permits unrelated responses to different lists and correlated failures on the requested coordinates. At fixed positive error the receiver information can be smaller by the success factor.

## Model and result

Use the [prior-summary model](i20-timing-summary.md) at `563ad1246`. Alice knows an arbitrary state word $`x^n`$. Bob alone receives independent observations from the rows $`A_{x_i}`$. A single fixed-length classical message comes **before** the public questions. Allow independent shared coins of unlimited size and arbitrary local randomness. There are no further messages. Each question is an event on a report word. The target answers every question by membership of a single word drawn from $`\prod_i B_{x_i}`$. All one-letter alphabets are fixed and finite.

Take worst TV over input words and all question lists of length $k$, comparing the joint answer law after averaging observations and coins. Let $\beta$ equal one minus this error. The bounds also hold if questions are adaptive or sequentially disclosed. They do not require a common report across lists. Price $b$ bits of wire by log message alphabet size. Write $J$ for the supremum over input priors of the received information about the word given Bob's observation and independent shared seed, in bits.

For $`|\mathcal Z|\ge2`$ report letters put $`r=\lceil\log_2|\mathcal Z|\rceil`$, $`l=\min(n,\lfloor k/r\rfloor)`$. For $`l\ge1`$ there is a finite experiment-dependent $K$ such that

```math
\beta\le2^{-l(R-b/n)_+^2/K^2},\qquad
J/n\ge\beta R-O_{A,B}(1/\sqrt l).
\qquad (1)
```

Here $R$ is the [COINS common-report rate](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) at `e42652db9`. It is the maximum over priors $\pi$ of the minimum $`I(X;F\mid Y)`$ among random response maps $`F:\mathcal Y\to\mathcal Z`$ drawn given $X$, independent of $Y$ given $X$, with $`F(Y)\mid X=x`$ distributed as $`B_x`$ for every state. A singleton report alphabet is trivial.

Thus for any $`k_n\to\infty`$ and fixed $`0\lt\varepsilon\lt1`$ the optimal wire and information rates are $R$ and $`(1-\varepsilon)R`$ respectively. They are simultaneously attainable. Use the vanishing-error common-report code at rate approaching $R$, with a shared switch that abandons on a fraction approaching $\varepsilon$ from below. If the code error is $`e_n\lt\varepsilon`$ take abandonment probability $`(\varepsilon-e_n)/(1-e_n)`$. The inactive message is fixed, using the same wire. The receiver conditions on the switch. The same code without abandonment works at vanishing error. This is a depth distinction since [fixed-depth sequential questions](i20-timing-fixed.md) can cost strictly fewer wire bits at every positive error even for fair ternary erasure. At depth proportional to $n$, (1) recovers the exponential scale of [the full-report converse](i20-coins-strong-general.md) at `6fd1be078`.

## Sampling and conditioning on overlap

Use base-two information throughout. Fix a maximizing prior $\pi$ and denote the input-observation and input-report pair laws by $`P=\pi A`$ and $`P_*=\pi B`$. Under the original law $`P_0`$ use input law $`\pi^n`$, seed $C$, message $M$ and $`T=(C,M)`$. For a general shared seed interpret conditional formulas by integrating over it. The finite input, observation and message alphabets suffice. In particular no private coins are added to the seed when pricing $J$.

Independently of $`(X^n,Y^n,T)`$, sample a uniform $l$-subset $S$ of the coordinates. Ask the $r$ identifying bits for every position in $S$, padding if needed and remapping unused answers to fixed symbols. Call the result $`Z_S`$. Given the sampled set, the decoder depends on $`T,Y^n`$ and private randomness. There is no $`Z_{S^c}`$ in the experiment.

For each $s$, intersect the actual $`(X_s,Z_s)`$ law given $`S=s`$ with $`P_*^{\otimes l}`$ by taking pointwise minima. The mass is at least $\beta$ by convexity of TV, averaging the other input letters. Lift this sublaw to the full record using its actual conditional probabilities. Average with the original uniform weights on sets and normalize **once** to get $Q$. Its normalization mass $`\alpha\ge\beta`$ may be assumed positive. Set $`a=\log_2(1/\alpha)`$ and $`t=a/l`$. Then

```math
Q\le P_0/\alpha,\qquad
D(Q\Vert P_0)\le a,\qquad
D(Q_{S,X_S,Z_S}\Vert P_{0,S}\otimes P_*^{\otimes l})\le a .
\qquad (2)
```

Here the selected tuples are in increasing index order. Under $Q$ the chosen set can depend on the entire protocol. We must account for this dependence even though its information budget is small.

## Retaining the one-letter decoder constraint

For fixed $s$ use $`U_i=(T,X_{\lt i},Y_{\gt i})`$, and pad unrequested coordinates of the output by a constant. Denote by $`Q^s`$ the conditional law at $s$. Under $`P_0`$ given $s$ the encoder and side word are independent given the input word and the decoder only uses the observation and $T$. Apply [the mixed-sequence entropy identity](i20-coins-strong-general.md#a-mixed-sequence-of-inputs-and-observations), based on [Tyagi and Watanabe v2, proof of Theorem 4](https://arxiv.org/pdf/1805.04625v2#page=12). It gives

```math
\sum_{i=1}^n D\left(Q^s_{X_iY_iU_iZ_i}\Vert P\,Q^s_{U_i\mid X_i} Q^s_{Z_i\mid U_i Y_i}\right)
\le D(Q^s\Vert P_0^s).
\qquad (3)
```

For clarity, the full right side dominates the sum of the input-observation divergence from $`P^{\otimes n}`$, $`I(T;Y^n\mid X^n)`$ and $`I(Z^n;X^n\mid T,Y^n)`$ under $`Q^s`$. After subtracting the cross entropy against $`P^{\otimes n}`$ this sum equals

```math
-H(X^n)+H(X^n\mid T)-H(Y^n\mid T)-H(X^n\mid T,Y^n,Z^n).
```

The middle difference telescopes as $`\sum_i(H(X_i\mid U_i)-H(Y_i\mid U_i))`$. Use subadditivity on the first entropy and chain rule with less conditioning on the last. Expansion gives (3). Padding is purely a device for this identity and requires no accuracy off the sampled set.

Under $Q$ draw an index $I$ uniformly in $S$ conditional on the record and use letters $`X=X_I,Y=Y_I,Z=Z_I`$ and $`U=(S,I,U_I)`$. Drop unselected terms of (3), average and divide by $l$. With $`P'=P\,Q_{U\mid X}Q_{Z\mid UY}`$,

```math
D(Q_{XYUZ}\Vert P')\le t,\qquad D(Q_{XZ}\Vert P_*)\le t .
\qquad (4)
```

Indeed putting the extra tags $`(S,I)`$ in the auxiliary reduces the averaged divergence by $`I_Q(X;S,I)`$ since the conditional law of those tags given $X$ is free to match $Q$. The second inequality follows by product subadditivity and convexity from (2). The [exact-channel repair](i20-coins-strong-general.md#repairing-the-channel-exactly) now yields

```math
R\le I_Q(X;U\mid Y)+O_{A,B}(\sqrt t),\qquad t\le1 .
\qquad (5)
```

Specifically, sample a random map at $U$ for the decoder kernel. Under $`P'`$ its output probabilities differ from the target in TV by $`O(\sqrt t)`$, and the total mass on forbidden input-output pairs is at most $t$ by binary data processing. Any map using a forbidden value on a positive observation at its input contributes at least the least positive entry of $A$ times its encoder mass to that error. Redirect these maps to valid constants, costing $`O(t)`$ TV. The conditional entropy continuity bound in the linked proof on the fixed input alphabet costs $`O(\sqrt t)`$ for both the first change of law and redirection. Mixing $`O(\sqrt t)`$ mass of constant maps at each supported input corrects the remaining deficit exactly using the least positive prior and target entries. Null prior rows can be set directly.

## Charging the sampled information

The elementary bound $`I_Q(X;U\mid Y)\lesssim b/l`$ loses the conclusion when $`l=o(n)`$. Instead attach bounded prices to the original record **before** sampling. Write $`P_{X\mid Y}`$ for the one-letter prior posterior. Define

```math
p_i=P_0(X_i\mid T,X_{\lt i},Y^n)=P_0(X_i\mid U_i,Y_i),
\qquad
d_i=D(p_i\Vert P_{X\mid Y_i}).
```

The equality holds since past observations are irrelevant given past inputs under the original independent law and the encoder never sees the observations. The prices depend only on $`(X^n,Y^n,T)`$, and lie in $`[0,L]`$ for $L$ the largest negative log of a positive prior posterior entry. Their total expectation under $`P_0`$ is exactly $`I_{P_0}(X^n;M\mid Y^n,C)\le J`$.

We first compare the one-letter price under $Q$ to the sampled prices:

```math
I_Q(X;U\mid Y)\le
\mathbb E_Q\frac1l\sum_{i\in S}d_i+O_{A,B}(\sqrt t).
\qquad (6)
```

Let $`q_i=Q(X_i\mid S,T,X_{\lt i},Y^n)`$. Conditioning on the entire side word here is only for the message bound. The chain rule applied to (2) gives $`\sum_i\mathbb E_Q D(q_i\Vert p_i)\le a`$. For any distributions $p,q$ supported on positive cells of a reference $v$ of minimum positive mass at least $`2^{-L}`$,

```math
|D(q\Vert v)-D(p\Vert v)|\le (3\sqrt{|\mathcal X|}+L)\sqrt{D(q\Vert p)} .
```

Use the [root-distance continuity bound](i20-coins-strong-general.md#entropy-continuity-without-a-logarithm) for the entropy and TV for the cross entropy. Average over the selected sites and use Cauchy–Schwarz. This permits replacing $`d_i`$ by $`D(q_i\Vert P_{X\mid Y_i})`$ with error of the indicated order. The average after replacement dominates $`I_Q(X;U\mid Y)`$ by convexity under dropping past observations, then the conditional divergence chain rule. This proves (6).

**Receiver information.** By domination in (2), nonnegativity and the original independence of $S$, the expectation on the right of (6) is at most $`J/(\alpha n)`$. Multiply (5)–(6) by $\alpha$ and use boundedness of $`\alpha\sqrt{\log_2(1/\alpha)}`$. If $`t\gt1`$ the overlap is already below $`2^{-l}`$. This proves the receiver assertion of (1).

**Fixed wire.** First bound the full mean of prices under $Q$. We have

```math
\sum_i\mathbb E_Q D(q_i\Vert P_{X\mid Y_i})
=D(Q_{X^n\mid S,C,Y^n}\Vert P_{X^n\mid Y^n}\mid Q_{S,C,Y^n})+
 I_Q(X^n;M\mid S,C,Y^n)\le a+b .
```

The first term is bounded by (2) using original independence of the set and seed from input and observation. The second cannot exceed the log message count. The same continuity comparison over **all** sites gives

```math
\mathbb E_Q\frac1n\sum_i d_i\le b/n+a/n+O_{A,B}(\sqrt{a/n}).
\qquad (7)
```

It remains to compare the selected and full means **after conditioning on overlap**. Given the base record $`V=(X^n,Y^n,T)`$ put the elements of $S$ in a uniformly random order under both laws. Under $`P_0`$ this ordered sequence is sampling without replacement. The sum of the expected conditional divergences of the successive draws under $Q$ relative to the uniform remaining draws is at most $a$ by (2).

At any partial draw history take the expected final sample mean under uniform completion, using the already fixed prices. It starts at the full mean and ends at the actual sample mean. If the next draw leaves $N$ positions with $j$ further draws required, changing the next price from $x$ to $y$ changes this conditional expectation by

```math
(x-y)(1-j/N)/l
```

when $`N\gt0`$. At $`N=0`$ the next position is forced. Thus the possible next values span an interval of length at most $`L/l`$. The conditional mean drift under $Q$ is bounded above by $`L/l`$ times the TV of the changed draw law from uniform. Sum and apply Pinsker and Cauchy–Schwarz to the conditional divergences to obtain

```math
\mathbb E_Q\left[\frac1l\sum_{i\in S}d_i-\frac1n\sum_i d_i\right]
\le L\sqrt{a/l}.
\qquad (8)
```

Combining (5)–(8) gives $`R\le b/n+K\sqrt{a/l}`$ when $`t\le1`$. Increase $K$ to at least $R$ to cover larger $t$. Since $`a=\log_2(1/\alpha)`$ and $`\alpha\ge\beta`$, this proves (1). The comparison in (8) would be invalid for a message chosen after seeing $S$. It is also important that the prices there are from the original law, since the tilted posteriors can depend on the sampled positions.


## Verification and scope

The [Lean checks](i20-timing-depth.lean) verify the remaining-sample range calculation and the finite conditional drift inequality with half the absolute variation sum. Both report propext, Classical.choice and Quot.sound at trust zero. The information inequalities and applications of the COINS repair are mathematical arguments.

The [Python controls](i20-timing-depth.py) enumerate 28 small full-record laws, including one seed-dependent coordinate encoder and one parity encoder with a common response flip. They check the lifted divergence, mixed conditional posterior identity, seed and message budget, sample drift and receiver domination. Overlaps range from 0.30613 to 0.8725. The shift of the sampled average relative to the full average under the overlap law ranges from about −0.00630 to +0.00463, testing both signs. They use floating-point arithmetic and do not certify the asymptotic statement.

```sh
p="$PWD/metrics/information-dec20/i20-timing-depth"
python3.13 -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The result uses worst-case lists from all events and an encoder unable to see the chosen positions. It leaves other query families, conditional side information at the encoder, and the exact fixed-depth price outside the conclusion. Independent replication and priority are open.
