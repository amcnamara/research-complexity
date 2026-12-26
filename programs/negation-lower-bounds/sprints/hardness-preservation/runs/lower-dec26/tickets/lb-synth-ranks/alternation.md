# An exact width test by alternating laws

**For HOST.** A lower bound against one scalar rank can be tested without naming a rank or asking the circuit for auxiliary answers. It suffices to alternate laws on true and false inputs with small **directed** gaps in the order of the list. At polynomial prices this test is also necessary, with the same integer width and with arbitrarily small inverse polynomial error after changing the price exponent. This applies to a single predicate. There is no requirement of disjoint subinstances or even of ordered couplings between successive laws.

The starting observations are the score cuts and alternating list of [Fathi, v1, Lemmas 7 and 12, Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), the directed comparison of [Sheshadri, v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30), and the signed gap compiler of [Artsemyeu, v1, Theorems 1.2–1.3](https://hexagonmath.org/pdf/2612.06086#page=2). Here each **position** has its own law and the opponent chooses both a transition and a test. Thresholding the resulting counts in order gives the converse. This is a candidate deduction. Priority and independent review are open.

## Finite statement

Let $h$ be any nonconstant Boolean function of $m$ bits. Let $`w_s`$ be the least integer $`u\ge0`$ admitting one function $`r:\{0,1\}^m\to\{0,\ldots,u\}`$ for which **every** cut $`[2r+h\ge i]`$ has a positive circuit of size at most $s$. Use infinity if impossible. The even cuts force $r$ to be nondecreasing. Circuits are nonuniform binary AND and OR DAGs with constants, inputs, wires and reuse free. Charge every gate once. Every cut must be right on the entire cube. They may use different gates.

Set $`t=2u+1`$. Choose any list $`P_0,\ldots,P_t`$ of probability laws, supported on yes words at even indices and no words at odd indices. Define

```math
D_s(t)=\min_{(P_i)}\ \max_{1\le i\le t,\ G\text{ positive of size }\le s}
\big(\mathbb E_{P_{i-1}}G-\mathbb E_{P_i}G\big).
```

One common list faces all tests. Each law in the interior is used on **both** adjacent links. Every maximizing test can depend on the link. The minimum exists by compactness. A joint law on alternating tuples gives the same game value, since only marginals enter and any list has a product coupling.

For every integer $`b\ge1`$, set $`R=64(m(t+1)+1)b^4`$. We have

```math
\begin{aligned}
w_s\le u &\ \Longrightarrow\ D_s(t)\ge 1/t,\\[0pt]
D_s(t)\ge 1/b &\ \Longrightarrow\space
w_{S}\le u,\qquad S=Rs+2R^2+t .
\end{aligned}
\qquad (1)
```

In the second line $S$ even buys all the cuts together. The exponent four gives a convenient sampling allowance. The hand proof works with $`R=8(m(t+1)+1)b^2`$ too. The width $u$ need not be one less than a power of two.

## Proof

Let $`C_i=[2r+h\ge i]`$. Then $`C_0=1`$, $`C_{t+1}=0`$, and $`C_i(x_i)=C_{i+1}(x_i)`$ whenever $`h(x_i)=1`$ at even $i$ or $`h(x_i)=0`$ at odd $i$. Indeed the score and the index have opposite parity. On every allowed tuple,

```math
\sum_{i=1}^t\big(C_i(x_{i-1})-C_i(x_i)\big)=1 .
\qquad (2)
```

Take expectations. Some link has drop at least $1/t$, proving necessity.

For the converse play a finite game. Rows are all alternating tuples. Columns are pairs $`(i,G)`$ with payoff $`G(x_{i-1})-G(x_i)`$. Under the second premise of (1), finite minimax gives a single mixture of columns with expected payoff at least $1/b$ on **every** row. Draw $R$ columns independently. A payoff is in $`[-1,1]`$. By Hoeffding, the probability of nonpositive total payoff on some row is at most

```math
2^{m(t+1)}\exp\!\left(-\frac{R}{2b^2}\right)\lt1.
```

Fix a successful list. This uses external randomness only for existence.

Let $`H_i(x)`$ count the accepting samples assigned to link $i$, with $`H_0=H_{t+1}=0`$. Put

```math
a_i=\min_{h(x)=1-(i\bmod 2)}\big(H_{i+1}(x)-H_i(x)\big),\quad
p_0=0,\qquad p_{i+1}=p_i+a_i\quad (0\le i\le t).
```

The minimum total payoff equals $`p_{t+1}`$. Indeed regroup by word position and choose each word independently to attain its minimum. In particular $`p_{t+1}\gt0`$. Restricting the game to tuples already linked by inclusions would invalidate this independent minimization.

Take $`A_i(x)=[H_i(x)\ge p_i]`$. Signed thresholds outside the count range just give constants. We have $`A_0=1`$ and $`A_{t+1}=0`$. On each word of the required sign at position $i$, $`A_i=1`$ forces $`A_{i+1}=1`$ by the minimum inequality. Let $`j(x)`$ be the index just before the **first** failed test. Then $`0\le j\le t`$ and $`j\bmod2=h`$, since failure after the opposite parity was forbidden. Consequently $`j=2\lfloor j/2\rfloor+h`$. All its cuts are positive prefix ANDs of the $`A_i`$. This proves existence of one rank. The proof needs no circuit for the minima.

Each sampled test costs at most $s$. For $l$ samples at one link all count thresholds cost at most $`2l^2`$ binary gates by successively updating the unary counts with one AND and OR per entry. Summing the squares costs at most $`R^2`$. At most $t$ further ANDs give all prefixes, establishing (1). No search over column lists is part of the circuit. The exact deterministic result charges no auxiliary cofactor values.

## The requested quantifiers

Use [HOST's parameters and equation (3)](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md) with $`L=\log_2 n`$, $`m=\Theta(L^2(\log_2 L)^3)`$ the fixed prime and $`h=h_m`$ the fixed K3 seed. Interpret powers as integer gate caps by rounding down. For each fixed $A$ take price $`s=n^A`$. The following are equivalent.

1. For every fixed positive $A$ there is $`\kappa_A\gt0`$ with $`w_{n^A}\ge\kappa_A m/L`$ at all sufficiently large $n$.
2. For every fixed positive $A,B$ there is $`c_{A,B}\gt0`$ such that, for all sufficiently large $n$, there is an alternating list of $`2u+2`$ laws at $`u=\lfloor c_{A,B}m/L\rfloor`$ with every directed gap at price $`n^A`$ smaller than $`n^{-B}`$.

For 1 to 2 choose $`b=\lceil n^B\rceil`$. The cost in (1) is polynomial at a **single** exponent independent of the choice $`0\le u\le m`$. Apply 1 at that larger exponent, then choose $`c_{A,B}`$ smaller than its width constant. The contrapositive of (1) gives 2. In reverse, $`t=n^{o(1)}`$ so (2) rules out width at most $u$ at the original price. The assertion for one $B=1$ already suffices in this direction. Every implication works along the same selected lengths.

For a **fixed proposed width sequence** $`u(n)=O(m/L)`$, a polynomial price exists eventually exactly when for some constants $A,B$ every list has one directed gap of at least $`n^{-B}`$ at price $`n^A`$ eventually. The readout of a single score uses at most $`\lceil\log_2(u+1)\rceil`$ NOTs. A bound at this integer can allow more rank values than requested. The converse in (1) avoids that rounding loss. An order-$`m/L`$ lower bound with a degree-dependent constant is compatible with a polynomial upper bound of that same order.


## The increase in price matters

Use three-bit majority, $s=1$, $u=1$ and $t=3$. Then $`D_1(3)=1/3`$. For the upper bound in the game alternate the uniform two-set law and the uniform singleton law. Each literal, two-input AND and two-input OR has forward gap $1/3$ and nonpositive reverse gap. Constants have zero gap. For the lower bound on the first link alone, the sum of the three literal gaps is at least one on **every** list since each yes word has at least two ones and each no word at most one.

Nevertheless no width-one rank exists at price one. Its three cuts would be nested with alternating sum equal to majority. The first must accept every pair. If it is constant one, the second must accept zero, leaving the entire task to the third. Otherwise the first is an OR of two literals. Both corresponding singletons are false positives, so the second must cover both and be below the first. This forces equality everywhere by monotonicity. In either case the third would have to read three inputs with at most one binary gate. This strengthens the [earlier majority price check](https://github.com/amcnamara/research-complexity/blob/d00267032db4e1cd899f41b58ea21a8d60600b89/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-mean/comparison.md) to the exact alternating threshold for three links.

Run `python3 -B alternation.py` here. [The check](alternation.py) enumerates all eleven price-one functions and all 154 nested triples for majority. Across 1,414,140 two-bit function and count-list pairs of lengths one, three and five, 96,956 pass the positive-drop premise. Of these, 2,792 use a negative prefix threshold and 61,083 have raw replies out of order on some input. The test checks the nested prefixes and score parity, and compares minimum total drop to the independent minima directly through length three. These examples do not establish the general minimax argument.
