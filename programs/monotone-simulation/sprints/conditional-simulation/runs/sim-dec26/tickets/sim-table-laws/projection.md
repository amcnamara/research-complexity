# An empty challenge suffices across orders

Assume eventual polynomial ordinary circuit size for native HALF-CLIQUE. Here is a reduction of the **extra** supply hypothesis to a single challenge at one weight per larger order. The reduction is combinatorial. It does not derive supply from ordinary size.

Use [the fixed filling (1)–(2)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md), [the guarded copy (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure) and [the actual Boolean experiment (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test). Keep the same fixed integer $`p\gt\max(2,2/\gamma)`$ for fixed $`\gamma\gt0`$. At old order $v$ use

```math
 r=\binom v2,\quad V=v^p,\quad N=\binom V2,\quad
 w=\lfloor N/2\rfloor,\quad
 g=\lceil\sqrt{\log_2 N}\rceil,\quad q=w+g.
 \qquad (1)
```

Each data group has $`D=2d`$ bits with $`d=\Theta(v^{p-2}/\log v)`$. The old bit is one precisely above $d$ highs. For every true word $x$ at old weight $a$, draw its lift $X$ by choosing a uniform set of $`d+x_i`$ highs in each data group $i$, independently between groups. Set the first $`r-a`$ dummies high and the remaining dummies and reserve low. All other bits stay fixed. Thus $`|X|=w`$. The predicate at order $V$ on this layout is exactly the old predicate on the threshold bits. This uses the [graph construction](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md#place-the-graph-before-choosing-any-weight-or-entry) with the corrected estimates from the fixed filling.

## Two uses of the same layout

Apply the proposed supply at **old order** $`v'=V`$. Its old coordinates are all $N$ edges of an order-$`V`$ graph. Its physical order, length, gap and erasure rate are

```math
 V'=V^p,\quad N'=\binom{V'}2,\quad
 g'=\lceil\sqrt{\log_2 N'}\rceil\ge g,\quad
 \beta=2^{-Ag'},\quad \delta'=(N')^{-C}
 \qquad (2)
```

with fixed positive $A,C$. For a nonempty subset $U$ of true old words of weight $a$ at order $v$, take the following product law at order $V$.

* Draw $x$ uniformly on $U$, then draw $X$ by the lift above. This law on true words at weight $`a'=w`$ is even uniform on its support. All words have the same number of lifts and distinct words have disjoint lifts.
* Take $`I'=\varnothing`$ surely. Draw the fresh independent rate-$`\beta`$ set $T$ on the $N$ labels.

Allow one sound polynomial entry and menu for this law with mean at least $`\delta'`$, priced at a common degree in $`N'`$. The entry rejects all false layouts at $`\lfloor N'/2\rfloor+g'`$. The entry is fixed before the draws. Either a product supply as in the question or supply for the empty challenge alone gives this. No assumption on the other challenges is used in this reduction.

Freeze the random guess, positions and marks of this larger copy by averaging over its seed. Keep its two guards. Where a primed copy takes a live coordinate, give it both input rails. This yields a single signed circuit $B$ on the $N$ physical coordinates of (1), positive in the two rails of each variable. Write $`B(X;T)`$ for leaving every positive genuine and setting the negatives indexed by $T$ to zero. The choices in (24) are independent of $T$, including which places have fixed constants. Thus this is **exactly** the masked computation for the frozen seed, with

```math
 p_x=\Pr_{X\mid x,\,T}[B(X;T)=1],\qquad
 \mathbb E_{x\in U}p_x\ge\delta'.
 \qquad (3)
```

In (3) the mask is independent of the lift. Suppressing a negative at an ignored coordinate has no effect.

For every fixed seed, $B$ rejects every genuine false order-$`V`$ graph $Y$ of weight at most $`w+g'`$. If the guards pass, $`Y\setminus J'`$ is still false and has weight between $w$ and $`w+g'`$. Raising $`w+g'-|Y\setminus J'|`$ marked zeros in the primed high group preserves its threshold and makes a false graph at the required primed upper weight. Its genuine rails dominate the entire supplied input to the primed entry. This proves the claim even though primed soundness was imposed only at that exact weight. In particular $B$ is a legal entry at (1), where only false graphs on the fixed layout at $q$ need be rejected.

## A coupling that hides every live negative

Use $B$ in (40) at order $v$ with the $r$ guesses $`(c,\varnothing)`$, one per old label. Put $`F_x^B(E)`$ for this experiment. For every $x$ in (3) and **every** subset $E$ of old labels,

```math
 F_x^B(E)\ge F_x^B([r])
 \ge \frac{a}{r}(p_x-\eta),\qquad
 \eta=r\exp\big(g-\beta(d-1)/2\big).
 \qquad (4)
```

The first inequality is monotonicity on rails. For the second fix a compatible $`c\in x`$. The guard passes at $x$. Under the all-erased copy (24) the positive input has exactly the lift law. Conditional on this lift, the $g$ marks at $c$ are uniform among its zeros. In every other group the live position is uniform among the $`d+x_i`$ highs if $`x_i=1`$, and uniform among the $d$ zeros if $`x_i=0`$. Indeed each of those positions gives exactly one choice of the other fixed highs. These draws are independent across groups conditional on the lift.

Couple this conditional distribution to $T$ as follows. For every group independently order its zero positions by a uniform permutation. For a group with $n$ zeros draw $`H\sim\mathrm{Bin}(n,\beta)`$ independently of all permutations and other counts. Take the first $H$ positions as the hits of $T$ there. The probability of any particular subset of size $h$ is

```math
 \Pr[H=h]/\binom nh=\beta^h(1-\beta)^{n-h}.
 \qquad (5)
```

Draw $T$ on all other coordinates independently at the same rate. Thus its conditional law given the lift is the required product law. In each low group take the **first** zero as the live position. Use the **first** $g$ zeros at $c$ as marks. In every other high group draw the live high independently. These choices have the copy law just computed, even when there are too few hits. No conditioning on the output or even on having enough hits was used.

If every group has at least $g$ hits among its zeros, the all-erased copy suppresses a subset of the genuine negatives suppressed by $T$. A live high already has zero negative. The copy retains all positives and dominates the input of $`B(X;T)`$ coordinatewise. Any acceptance of that input therefore suffices. For each group,

```math
 \Pr[H\lt g]\le e^g\mathbb E e^{-H}
 =e^g(1-\beta+\beta/e)^n
 \le \exp\big(g-\beta(d-1)/2\big).
 \qquad (6)
```

Subtract the union bound even if all failures are successes of $B$. This gives $`p_x-\eta`$ for each compatible guess. The fraction of such guesses is $`a/r`$, proving (4).

The coupling is a proof **separately for each input** of a probability bound on the very same input-independent copy distribution. One can draw the actual circuit by (24) without $x,X,T$ or any successful proof. Conditioning first on success of $B$ could bias the permutations and invalidate such a distribution. The argument above compares the two marginals before fixing any successful copy.

## Consequences at one degree

Here $`g'=O_p(\sqrt{\log v})`$, $`N'=\Theta_p(N^p)`$ and $`\beta(d-1)=v^{p-2-o(1)}`$. Thus $`\eta\le\delta'/2`$ eventually. More generally (4) needs only $`\beta(d-1)\ge 2(g+\ln(2r/\delta'))`$ for this conclusion. Every true word has $`a/r\ge1/8`$ eventually since it contains a clique of order $`\lceil v/2\rceil`$. Equations (3)–(4) imply

```math
 \mathbb E_{x\in U} F_x^B([r])\ge \delta'/16.
 \qquad (7)
```

At least a $`\delta'/32`$ fraction of $U$ therefore has $`F_x^B([r])\ge \delta'/32`$. This one population works for all challenges and all further erasures, a stronger witness than [the population in (7)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/transfer.md#parameters-and-hypothesis). It even works with a common event of accepting copies for all erasures of a given word. The circuit and the menu are on the original layout, though $B$ may be a new entry outside any previously supplied pool.

Alternatively freeze **one** all-erased copy in (7) by averaging. Its only variable inputs are positive old bits. Every false old word $y$ of weight at most $`a+g`$ is rejected. If its guards pass, the represented positive graph has weight $`w-a+|y|`$. Raising $`a+g-|y|`$ marks at $c$ preserves the old threshold word and reaches $q$. Soundness of $B$ and domination prove rejection. The copy accepts at least a $`\delta'/16`$ fraction of $U$.

For a primed entry of size $`S'`$ the cost per positive copy is

```math
 S'+O(N^2+r^2+1).
 \qquad (8)
```

This pays for two weight guards by binary prefix thresholds, high guards, conjunctions and all signs. The two guesses and all positions have been fixed. The menus have polynomial size even if stored, and no search over seeds occurs in the circuit. Constants, wires and fan-out are free. Fixed outside rails may be hardwired. If required at (1), [the positive matching decoder (13)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md#substitute-without-changing-proof-prices) adds $`O(N^2+\lfloor V/2\rfloor^7)`$ once and preserves (4) at the low weight. Any primed decoder is included in $`S'`$.

Repeat on the remaining words at each weight at most $`L=\lceil16(r+1)/\delta'\rceil`$ times. The count left is at most $`2^r\exp(-L\delta'/16)\lt1`$. OR over these copies and over the at most $`r+1`$ possible starts in an old interval of span at most $g$. Every false word in the interval is below or at each start plus $g$, and every true word passes at its own start. This costs at most $`O((r+1)L(S'+N^2+r^2+1))`$ with the same binary basis, including duplication and ORs. It is a single polynomial in $r$ for fixed parameters. In particular this gives all positive bands of span $`\lceil\sqrt{\log_2 r}\rceil`$.

Conversely, positive bands at every large native order include the order-$`V`$ band from $w$ to $q$. Its positive circuit wins (40) on every compatible guess with $`J=\varnothing`$ and every mask. Uniform $c$ costs at most the constant factor above. This supplies even arbitrary joint laws. One may also use the [guarded reverse lift](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md#in-the-other-direction) to return the positive old test to (1).

Thus **across orders with redesign**, the family implication uses neither the linear slack nor a particular nonempty challenge. It uses fresh masks crucially. An ordinary circuit can always give correct values on genuine rails under the standing hypothesis. The missing implication is preservation of inverse-polynomial mean on the partial rails of (3), even just on those lift laws. The reduction gives no such survival estimate from ordinary size.

[Exact finite tests](projection.py) check the conditional live-slot law, the prefix coupling and the guards. The two-witness example also checks that conditioning the slot on prior acceptance can change its law.
