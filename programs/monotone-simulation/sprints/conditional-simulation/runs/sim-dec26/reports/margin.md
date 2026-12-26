# How much spare rank does one extra NOT buy?

**Supervisor deduction for `family`, pending independent review.** Assume the [fixed K3 source](2026-12-26-095218-startup.md) has ordinary size at most $`n^A`$ eventually for one fixed $A$. Write $`C_q`$ for minimum exact single-output size using at most $q$ NOTs. Count every binary AND, binary OR and unary NOT, including at inputs, once per gate, with free wires, constants and fan-out. Keep unrestricted depth and nonuniformity. Use binary logarithms. At every sufficiently large length let

```math
L=\log n,\quad w=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad
j=\lfloor\log(Q/m)\rfloor,\quad t=2(2^j-1),\quad
\tau=\log\log m,\quad \sigma'=n\tau/L .
```

Here $m$ is the least prime above or equal to $`L^2(\log L)^3`$, and $t$ counts the identical disjoint seed ballots. Keep the original seed choices and all ignored inputs. For any fixed $`\eta\gt0`$ and integer $`1\le q=O(L)`$ with $`2^q\ge\eta\sigma'`$, put $`S=C_{q-1}(H_w)`$ for native HALF-CLIQUE on the actual root. Then

```math
C_q(H_w)\le C_q(F_n)\le O(q(S+1))+n^{1+5/(8\eta)+o(1)} . \qquad (1)
```

If $`2^q/\sigma'\to\infty`$, the last term can be $`n^{1+o(1)}`$. Thus the total in that case is at most $`S n^{o(1)}`$. ROOT also identified the shared reverse-sort step after receiving SYNTH's result. The explicit estimate for one extra NOT here combines their arguments with GLOBAL's accounting. It gives no small graph at the new budget.

[GLOBAL, lower-dec26, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md) uses scale $`n\log L/L`$. The first bound there even allows a single matched length without an eventual source assumption. Compare here under the common eventual assumption. The new sufficient scale is smaller by a factor $`(\log L)/\tau\to\infty`$. The scale required to test the degree-specific lower witness is still smaller by order $\tau$.

## Spending the spare levels

Fix the graph circuit, padding to $`q-1`$ NOTs with constant inputs if necessary at added cost at most $q$. Its NOT inputs in topological order encode an integer $`h\in[0,G-1]`$ with $`G=2^{q-1}`$. There are $G$ levels of spare width in a rank with $`2^q`$ values. Choose

```math
d=\left\lfloor\frac{m-1}{\lfloor G/t\rfloor+1}\right\rfloor,\qquad
D=d+1,\qquad u=\lfloor(m-1)/D\rfloor .
```

Assign seed $i$ rank $`r_i=\lfloor\max(0,|x_i|-1)/D\rfloor`$. Its zero input has rank zero. Use $u$ internal thresholds per seed. For any positive integer $a$,

```math
t\lfloor(m-1)/a\rfloor\le G\ \Longleftrightarrow\ d\lt a,
\qquad dG\lt tm\le 2Q\le n/8. \qquad (2)
```

The equivalence follows by dividing first by $t$, then comparing $`m-1`$ with $`a(\lfloor G/t\rfloor+1)`$. The strict bound follows from $`G\lt t(\lfloor G/t\rfloor+1)`$. Thus $`tu\le G`$ with the smallest common positive thickness of this form. In particular $`d\lt L/(4\eta\tau)`$.

The [new seed estimate, ROOT (1)–(3)](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) applies because each accepting polynomial image has size at most $`k=O(\sqrt m)`$ and the [ordinary seed restriction](../tickets/sim-root-restrictions/restrictions.md) costs $`m^{O_A(1)}`$ at the same parameters. A mask can clear many present bits while preserving one such image. Counting the present bits cleared apart from the queried bit yields a strict extra loss on each rejecting branch. This permits sharing by the set of masks already used and the remaining weight, even when masks overlap.

With $`J=O(k\log m)`$ masks per dictionary, one complete seed table costs a polynomial in $m$ times $`\sum_{i\le d}\binom Ji`$. The sum is nondecreasing in $d$. Use ROOT's bound at $`\lfloor\alpha L/\tau\rfloor`$ with $`\alpha=1/(4\eta)`$. It gives $`n^{5\alpha/2+o(1)}`$ per table. All $t$ tables, including all local answers and rank thresholds, fit the last term of (1). For a diverging ratio use the same actual $d$ and bound the sum successively by every fixed positive $\alpha$. This yields the vanishing exponent without requiring any uniformity in the constants in $\alpha$.

## Adding the ranks without copying the seed answers at every level

Sort the $`tu`$ internal threshold bits by a binary comparator network. Its descending list is the unary encoding of $`Y=\sum_i r_i`$. Retain all input and intermediate wires. The [bitonic construction and reverse operation in GLOBAL](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#combining-the-ballots) use $`O(n\log^2 n)`$ gates in both directions together. Pad with zeros if needed. An empty list needs no gates.

Read $`T=Y+h`$ bit by bit with exactly $q$ NOTs. Indeed $`T\le tu+G-1\lt 2^q`$. For each bit ask whether $T$ reaches the recovered higher prefix followed by a one and trailing zeros. This returns the bit. Complement it once for later addresses. Use [SYNTH (1), (3)–(7)](https://github.com/amcnamara/research-complexity/blob/7cd90a9660f9dabd5057ff02d15f62c3504cdf4a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md) with $`e=1`$ and tree inputs constant apart from the unary thresholds, so no branch answers enter this step. When $`tu\gt0`$ the comparator uses $`tu+1`$ unary levels and address length $`\lceil\log(G+tu)\rceil=q`$. Thus each test costs $`O(S+n+q)`$. If $`tu=0`$, simply use the original graph circuit and the rank-zero seed answers, with no need for this step or the next.

Use one additional positive pass with the known address $T$. This step requires access to the **actual graph gates**. At position $j'$ of weight $`2^{j'}`$, the substitute for the NOT output is

```math
[Y+H_{\gt j'}+2^{j'}\gt T],
```

where $`H_{\gt j'}`$ is the sum of earlier weighted NOT inputs after substitution. By induction those inputs are truthful. Since the address equals the true total, the displayed test is exactly the complement of the next graph bit. Thus the graph output and both signs of $h$ are available with no further NOT. A black box returning only the comparison bit need not expose these wires.

Both signs of $T$ and $h$ now give both signs of $`T-h=Y`$ by a binary subtractor with both polarities of each intermediate wire. Each fixed-arity truth table costs constantly many positive gates using the two signs. Compare with each index of the sorted list in $`O(q(tu+1))`$ gates to obtain all its complements. For a comparator with inputs $x,y$, maximum $a$ and minimum $b$, recover

```math
\neg x=\neg a\lor(y\land\neg b),\qquad
\neg y=\neg a\lor(x\land\neg b).
```

Reverse all comparators. Mask each local answer by its lower cut and the complemented next cut, with constant endpoints. The first answer is clipped low at weight zero, as required for the seed. Feed the recovered bits through the original majority tree. Every seed table is used once. Total additional cost is $`O(q(S+1)+n\log^2 n)`$. The lower inequality in (1) fixes opposite child endpoints. Every graph edge is essential by taking a threshold clique containing that edge and isolating all other vertices. A connected binary output cone therefore has at least $`Q-1=\Omega(n)`$ binary gates, justifying absorption in the diverging-ratio case.

## Verification boundary

[Margin.lean](Margin.lean) checks the integer test and strict product inequality in (2), and reversal of one comparator. Lean 4.19.0 reports `propext`, `propext` with `Quot.sound`, and no axioms respectively. [margin.py](margin.py) checks 98,304 thickness choices, 38,814 adaptive histories including arbitrary later bits after a wrong substitution, and 8,191 reversed lists using small fixed sorting networks. The circuit composition, size and asymptotics are hand arguments. Neither the new seed estimate nor this combination was part of the [independent ROOT verdict](../tickets/sim-check-transfer/review.md). Test the masking induction and the use of the last graph pass before upgrading this result.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports
python3 -B "$p/margin.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$p/Margin.lean")
```
