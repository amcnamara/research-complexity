# A sharp case with many genuine mask requirements

The [endpoint bound](endpoints.md) leaves room for a superpolynomial mask list. Here the [implicit construction](implicit.md) realizes that gap **with the chosen raw inputs read only through the decomposition**. In contrast to [the product control](controls.md#block-versus-product), no lifting of an unrestricted positive port on those inputs is used. We first work at constant interval width and then identify the premise for a growing interval.

## Freeze only an interval

Assume eventual ordinary size $`n^A`$ for native HC on $`n=\binom v2`$ labelled edges. Take a central start $w$ and a fixed positive integer $D$, for example $`D=2`$. Put $`h=\lfloor\log_2 v\rfloor`$, choose $h$ vertices $R$, and take the block $`N=\binom R2`$ of $`m=\binom h2`$ edges. In fact the construction works with any $N$ of $`h=O(\log n)`$ endpoints. Use $`p=x\setminus N`$ and write $z$ for the chosen edges inside $N$.

For each $`J\subseteq R`$ let $`E_J=N\cap\binom J2`$ and let $`F_J(p)=F(p\cup E_J)`$. This increasing function on the outside bits has ordinary size at most $`n^A`$ by restriction. An exact factorization on the full cube is

```math
F(p\cup z)=\bigvee_{J\subseteq R}\big([E_J\subseteq z]\land F_J(p)\big). \qquad (7)
```

For completeness take $J$ to be the intersection of a witnessing clique with $R$. For soundness use inclusion of each tested graph in the original graph. This is the endpoint enumeration of [NATIVE](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md), here applied inside a weight split.

For each $`0\le j\le m`$ supply a positive circuit $`P_{J,j}(p)`$ for $`F_J`$ on the outside weights $`w-j,\ldots,w+D-1-j`$. These lie within the outside cube for large lengths. [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives size at most $`n^{D+O(1)}(n^A+1)`$ for each, with output zero below and one above that interval. This is a fixed-degree application for fixed $D$. The argument uses the clipped increasing function $Q$ on an interval $`[a,b]`$. Replace a negative input $`\neg x_i`$ by the OR of $Q$ with that input set to zero and the threshold for at least $b$ ones on the other bits. This lies between the two restrictions of $Q$, so substituting it simultaneously is safe. On a true input a needed negative stays true, and on a false input no false negative literal becomes true. Each replacement requires the clipped lower cofactor on the shorter interval ending at $`b-1`$, bottoming out at a threshold. No extrapolation of this size estimate to growing $D$ is used.

Write the signed answer at the frozen word as

```math
H(p\cup z)=\bigvee_{j=0}^m
 \left([|z|\ge j]\land[|N\setminus z|\ge m-j]\land
 \bigvee_{J\subseteq R}\big([E_J\subseteq z]\land P_{J,j}(p)\big)\right). \qquad (8)
```

The second threshold reads negative literals. The first two tests select the actual inside weight. Thus (7) proves correctness throughout the interval. Outside, with clipping, the answer is zero below and one above. In particular it fails on a bare clique of weight $`\binom k2\lt w`$. Use [the two retained gates](controls.md) and the original circuit elsewhere. This gives a full polynomial ordinary source with a genuine jump, and the proposed width bound concerns its **frozen** answer.

## Exponential in the block versus a path of choices

At weight $w$ every present edge is forced to stay. In a successful mask branch of (1) in [the implicit computation](implicit.md), $`T\cap x=\varnothing`$. The first threshold of (8) needs $`j\le |x\cap N|`$ and the negative threshold needs $`m-j\le |T|`$. They force $`j=|x\cap N|`$ and $`T=N\setminus x`$. The same conclusion holds for negative supports of actual proofs at that jump. Any enabled compatible pair has a history proof containing all of $x$ and an answer proof requiring every absent edge of $N$ negatively. Threshold circuits can use the ordinary monotone prefix recurrence, which cannot certify a threshold with fewer distinct inputs than the threshold.

Every pattern on $N$ occurs at that weight on a true input. Fix a clique on $k$ vertices outside $R$, set the pattern and fill with arbitrary remaining edges outside $N$ and the clique. There is room since $`w-\binom k2`$ and $`n-w`$ are linear in $n$. Two different patterns cannot share a mask or have their pairs covered by a common compatible rectangle, because some present edge on one side meets a required negative on the other. This forces $`2^m=2^{\Theta(\log^2 n)}`$ explicit masks and at least that many compatible rectangles even after thinning.

In the local representation use $h$ Boolean variables for $J$, $`b=\lceil\log_2(m+1)\rceil`$ bits for $j$, and a running exact count with $b$ bits. Carry $J,j$ through the path. The step for $`e=\{u,v\}`$ contains its $`z_e`$, the old and new counts and these global bits. Enforce an increment by $`z_e`$ without overflow and require $`z_e=1`$ if both vertices are in $J$. Start at zero, match the final count to $j$, and require the single corresponding positive port $`P_{J,j}`$. Illegal bit words have test zero. Factors encode these finite relations, so guessing $J,j$ is evaluated by the OR wiring, with no input-selected indices. This factorization computes (8) on all genuine signs. Identity (1) justifies using it even though it need not reproduce individual masked summands.

Each bag has size at most $`h+3b+1`$. There are $`O(m+1)`$ bags and factors, and at most $`2^h(m+1)`$ positive ports of the price above. Count the ports, both signed thresholds in the supplied source, and the implicit circuit separately. The former source and the latter circuit each have one polynomial bound for fixed $A,D$ and a fixed coefficient in $`h=O(\log n)`$. The outer count of (2) is paid even if the internal running counts are available. Thus the upper and lower tests match in the order of endpoint count and the maximum order of the logarithm of a forced mask list. This is a saving against enumerating the written masks. Other representations, including a direct positive circuit for a fixed band, need not materialize them.

## A stronger consequence for growing intervals

At one fixed degree, the assumption of positive outside ports for (8) on growing intervals follows already from positive HC on some growing central interval at **every sufficiently large native length**. To see this, the [single-variable projection of LIMIT, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) puts each $`F_J`$ into the larger native HC at an order $V$ satisfying $`V\ge256`$ and $`64(4n^A+2n+4)\le V`$. Use the same polynomially bounded $V$ for every $J,j$. The local records of the ordinary circuit agree on shared wires. An input bit is needed only on the link to the value-one record, so each outside variable occurs exactly once. All other edges are fixed, with enough spare links to translate **any** starting weight to the given central start. No negated raw bit is used by the projection.

Let the available positive width there be $`D'`$. Shorten to $`D=\min(D',\lfloor n/10\rfloor)`$ and choose $`w=\lfloor n/2\rfloor`$ here. Each required outside interval fits and its projection stays in the available band. Thus all $`P_{J,j}`$ are polynomial at one degree, with optional clipping by positive thresholds. The same path proof now applies for growing $D$. Conversely any such implicit description on growing central intervals gives positive HC on those intervals by (4). Hence for bounded-logarithmic endpoint sets this representation condition for some growing band is equivalent to positive band existence, under the ordinary hypothesis and permitting polynomial changes of ambient order and degree. The fixed-width example does not establish either side for growing widths.
