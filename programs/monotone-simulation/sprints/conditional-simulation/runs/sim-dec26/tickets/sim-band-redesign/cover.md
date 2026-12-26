# A bound on how many programs can share tests

## Setup

Use [the array (7)](array.md) for an increasing $m$-bit ballot $g$, with one change to permit blocks of $a$ cells. Take $`p=m+1`$, $`a\ge1`$, $`b=ap^3`$. Use $`ap^2`$ buckets of $p$ positions each. Retain $`r=\lfloor v/32\rfloor`$, $`c=\lfloor v/(32b)\rfloor`$, $`J=rc`$, and the hypotheses $`32b\le v`$, $`4(2m+4t+2)\le v`$. The section count is still at most $`6b`$ vertices since each bucket or high choice count increased by a factor of $a$ and the other counts increased by at most that factor. One cell has collision probability at most
```math
\binom p2\frac{p-1}{ap^3-1}\le\frac{1}{2a}.
```
Thus in a block of $a$ cells, at least half of the tuples of arbitrary injections are good in every cell. Write $`\mathcal P`$ for the good single-cell programs. Use $`H=\lfloor J/a\rfloor\ge1`$ blocks in a fixed order, and leave any extra cells at zero with fixed programs. A full program $`\sigma\in(\mathcal P^a)^H`$ answers $`F_\sigma`$ on all the data bits $X$ of those blocks.

Fix any interval of $`\ell`$ consecutive ballot weights starting at $l$, with both labels. Let $`\eta\in(0,1]`$ and $s$ be a price per positive test. As in [the separation argument (3)](mass.md#a-sufficient-condition-with-losses), failure of a positive answer of price
```math
Ts+T(T-1),\qquad T=\lceil 8(m+1)/\eta^2\rceil \qquad (8)
```
would supply a single law on ordered yes/no ballot pairs with expected yes-minus-no gap less than $`\eta`$ against **every** positive test of size at most $s$.

## Allow unrelated tests

Let $`\mathcal C`$ be a nonempty subset of the programs. Use nonnegative linear combinations of positive Boolean tests of size at most $s$ on $X$. The mass of a combination is the sum of its coefficients. Real coefficients are allowed since only individual tests will be used in (8).

* For each $`\sigma\in\mathcal C`$ suppose $`A_\sigma-E_\sigma`$ is at least one on yes inputs of $`F_\sigma`$ and at most zero on no inputs. Both terms are combinations as above. No common order is assumed.
* There is one such combination $U$ of mass at most $W$ for this class. It can be written for each $`\sigma`$ as
```math
U=E_\sigma+B_\sigma+e_\sigma . \qquad (9)
```
Here $`B_\sigma`$ is another nonnegative combination, and $`e_\sigma`$ is an arbitrary residual. On changing just one whole block of data its absolute change is at most $`\lambda a`$, $`0\le\lambda\lt1`$. Constant offsets per program are free in this comparison. Bound the mass of $`A_\sigma`$ plus that of $`B_\sigma`$ by $S$ and take $`S\ge W`$.

The rank of any exact signed source fits this model separately in each program. Use $`E_\sigma=r_\sigma`$, $`A_\sigma=r_\sigma+F_\sigma`$ by summing even and odd cuts on its restriction. These cost mass at most $M$ each, where $M$ counts runs of the global order. The issue is **how many programs can share (9)**.

For example take the maximum negative multiplicity of each individual predicate over the class as its coefficient in $U$. Then $`B_\sigma=U-E_\sigma`$ and $`e_\sigma=0`$. This is the useful part of [the supervisor's independent comparisons (1)–(3)](https://github.com/amcnamara/research-complexity/blob/c07c3999b31f7ecac6821f1ed1a402f3d9f4bd44/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-172218-alignment.md#a-different-signed-sum-on-each-layer). There the cost of arbitrary coefficients on placed layers is $`j(\ell-1)C_A+(j-1)C_E`$, in addition to the end charge. For [the mass test](mass.md) the same proof works with expected signed advantage $A$ in place of perfect accuracy, since the actual positive coefficients are chosen before drawing the tuple. With the one ordered score the unit-slope estimate can be sharper. In the present array argument all data words are legal, so **there is no ignored shift or layer transition cost**. Instead we charge the entire range of the negative envelope once along a data chain. There is no maximum positive multiplicity charge across programs.

## Class bound

If the law following (8) exists, then
```math
\begin{aligned}
\beta&=\left(\frac{|\mathcal C|}{|\mathcal P|^{aH}}\right)^{1/H},\\[0pt]
(1-\lambda)\left(\frac{\beta}{2}-\frac{ap}{b}\right)
&\le \frac{\ell W}{(b-p)aH}+\eta S . \qquad (10)
\end{aligned}
```
In particular if $D$ such classes cover all programs one may substitute $`D^{-1/H}`$ for $`\beta`$ on the left. Only one large class is required. Overlaps cost nothing.

Under the strict reverse inequality, (8) works. In using this implication, even the class, the order, the coefficients and the embeddings may depend on the law, with the same uniform bounds. All have to be fixed before the independent draws and substitutions below. There is no need for a computation of the best class on the free input.

## Select a path of programs

Start with the whole class. At block $i$ let $`d_i`$ be the number of distinct block choices still occurring after the previously chosen prefix. Keep a choice with the largest number of completions. This leaves at least a $`1/d_i`$ fraction. After $H$ decisions there is exactly one program. With $`f_i=d_i/|\mathcal P|^a`$,
```math
\prod_i d_i\ge|\mathcal C|,\qquad \frac1H\sum_i f_i\ge\beta . \qquad (11)
```

In each cell of the chosen program mark the position of its enable. These positions stay zero for the whole argument. A block before its turn has all its bits zero. At the end of its turn fill all bits except the marked ones high. At step $i$ every earlier block is therefore disabled in **every** completion of the chosen prefix of length $`i-1`$. Later blocks are disabled by being empty.

Let $`D_i`$ be the increase of $U$ from the beginning to the end of this turn. Nonnegativity of coefficients and positivity give $`D_i\ge0`$ and
```math
\sum_i D_i\le W . \qquad (12)
```
This is a single path for the common $U$, although each turn will test many extensions of a prefix.

## A lower estimate within one turn

Use only the $`b-1`$ unmarked positions of each current cell. Draw independent uniform injections of its $p$ roles into these positions, including choices with bucket collisions. The probability that this tuple occurs among the $`d_i`$ possible next choices is at least
```math
\pi_i\ge f_i/2-ap/b . \qquad (13)
```
Indeed unrestricted injections give mass at least $`f_i/2`$ to the possible choices. In any cell the probability of using the marked position is $`p/b`$. Removing the union of these bad events costs at most $`ap/b`$, and conditioning on their absence can only increase the surviving mass.

For any $`t'=0,\ldots,b-1-p`$, place $`t'`$ extra ones uniformly in the unused unmarked positions of each cell. Freeze these choices. Draw $a$ independent pairs from the law after (8). Start with all their yes words and every enable low. For each cell in order raise its enable and replace its yes word by its no word. End with all their no words and enables high. Each enable step increases every positive test weakly. At each replacement, fixing the other pairs leaves the original law on the current pair. Every test on the array becomes a positive test at the original price on that ballot by substitution.

If the tuple in (13) is available, choose any one of its completions in $`\mathcal C`$ with the earlier prefix. Each replacement then takes $`F_\sigma`$ from one to zero. Indeed all earlier enabled current cells contain no words, the others are disabled, and this cell carries the current pair. The gap bound on $`A_\sigma`$ forces an expected rise of at least one minus its mass times $`\eta`$ for $`E_\sigma`$. The extra term $`B_\sigma`$ can lose at most its mass times $`\eta`$. Sum over the $a$ replacements, counting the enables by monotonicity of these two combinations. The residual in (9) costs only $`\lambda a`$ between the two ends. The expected gain in $U$ is at least $`a(1-\lambda-\eta S)`$.

On **all other injections** we can still price the same transitions for $U$ itself. The gain is at least $`-a\eta W`$. No claim is made about the clique bit there. Thus after averaging the expected gain for each $`t'`$ is at least
```math
a\big((1-\lambda)\pi_i-\eta S\big). \qquad (14)
```

## An upper estimate on the same expectations

Let $`u_z`$ be the expected $U$ when each of the $a$ current cells has an independent uniform $z$-subset of its unmarked positions high. The earlier and later cells remain fixed. This sequence is increasing by taking uniform random chains, and $`u_{b-1}-u_0=D_i`$.

Conditional on each actual data word and its enable, the uniform injection and extra ones give a uniform subset of the corresponding size. The injections used here include collisions as in (13), and the cells are independent. Thus the start of the experiment has expectation at least $`u_{t'+l}`$, and its end at most $`u_{t'+l+\ell}`$. No singleton-weight support is needed. In summing these differences over $`t'`$, each unit rise occurs at most $`\ell`$ times. Hence
```math
(b-p)a\big((1-\lambda)\pi_i-\eta S\big)\le\ell D_i . \qquad (15)
```
Sum over turns, apply (11)–(13), and divide. This proves (10).

The comparison uses [the earlier array sweep](https://github.com/amcnamara/research-complexity/blob/62a87587e96b1345cb5171e85f50133eaaa6bf69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/sweep.md#the-reference-laws). That result charges the range over changed prescriptions at a fixed array, with a particular series of array distributions. Here even large changes across prescriptions are permitted. The negative predicates are shared only within one class, offsets disappear, and (12) still pays once. Independent programming across rows and keeping the earlier enable positions low are what permit the product bound.

## Checks

[Cover.lean](Cover.lean) checks selection of a largest subtree, multiplication of the path bounds, the signed vote inequality and the full sliding-sum inequality for natural numbers. Finite inequalities on rational averages follow by clearing denominators. The expectation argument with real weights above is by hand. Lean 4.19.0 at trust zero reports only subsets of `propext` and `Quot.sound`. [cover.py](cover.py) checked 66,301 finite prefix trees, 240 reserved-position comparisons, 1,012 uniform mixtures and shift bounds, and 6,400 block accounts. The graph use, asymptotics and general separation implication remain hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Cover.lean")
python3 -B "$dir/cover.py"
node graph/github_math.cjs "$dir/cover.md"
```
