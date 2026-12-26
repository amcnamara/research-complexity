# What a cheap proof forces on the fixed filling

Use the assumptions and exact layout of [TABLE at 09cc567bc, (19)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md#the-test). Here and below the ordinary premise is eventual polynomial ordinary size for native HALF-CLIQUE (HC). The elementary lift arguments do not need this premise.

At old order $v$, write $`k=\lceil v/2\rceil`$ and $`r=\binom v2`$. Take fixed $`\gamma\gt0`$ and integer $`p\gt\max(2,2/\gamma)`$. At the physical order the parameters are

```math
V=v^p,\quad N=\binom V2,\quad M=\lfloor V/2\rfloor,\quad
w=\lfloor N/2\rfloor,\quad g=\lceil\sqrt{\log_2 N}\rceil,\quad q=w+g,
```
```math
D=2\left\lfloor\frac{M}{2(r+1)\lceil\log_2 V\rceil}\right\rfloor,\quad
d=D/2,\quad b=\lfloor M N^{-\gamma}\rfloor .
\qquad (1)
```

Inside the same matching of size $M$, use $r$ data groups of size $D$, a reserve of size $D$ and $r$ dummies. Keep all other bits of the layout fixed. The old word has a one at $i$ exactly when data group $i$ has more than $d$ highs. The physical predicate equals HC of this old word, whatever the reserve and dummy values. There are $`w-rd-r`$ fixed ones. An old word $x$ of weight $a$ lifts to independent uniform $`d+x_i`$ highs in the groups, the first $`r-a`$ dummies high and the reserve low. The lift has weight $w$.

A signed DAG is positive on both input rails. Require rejection of every false graph at weight $q$ on this layout. A genuine proof uses one child at OR and both at AND. On a true lift it is cheap if at most $b$ **distinct** matching negatives occur. Any read or bypass rule must be implemented in the price. All bounds use binary AND and OR, charge every unary NOT including input signs, and allow free constants, wires and fan-out. We permit the full [positive decoding of (8)–(13)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md) and arbitrary subsequent depth. For this frozen outside its valid weight interval starts at the weight of the matching in a low lift.

## Correction to the earlier reserve estimate

I incorrectly asserted $`D/(r+g)\to\infty`$ for this whole range in [the earlier (20)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md#the-test). When $`p=3`$ or $`4`$ is allowed, that ratio tends to **zero**. In particular there need not be room in the reserve alone for $`a+g`$ marks. The valid estimates needed here are

```math
D=\Theta(v^{p-2}/\log v),\qquad
g/D=o(1),\qquad
b/D=O(v^{2-2p\gamma}\log v)=o(1/g).
\qquad (2)
```

In particular $`D\ge b+g`$ eventually. The exponent conditions imply $`p\gamma\gt2`$. Neither the construction of the outside graph nor the test requires any change.

To repair the earlier projection for **all** such $p$, keep its one marked live position per data group. Give this position rails $`(y_i,0)`$ on the old input $y$ and set $d$ uniform other positions high with fixed genuine rails elsewhere. Mark just $g$ uniform reserve positions with both rails zero. Keep the dummies as in the lift. Add the positive guard $`[|y|\ge a]`$, at most $`O(r^2)`$ binary gates by threshold recurrence. For $`a\le |y|\le a+g`$ the resulting positive word has weight $`w-a+|y|`$. Turn on $`a+g-|y|`$ marked reserve positions to reach $q$. The original rails are dominated and the threshold word remains $y$. Every false $y$ in this range is rejected. The guard covers the entire lower range.

For a fixed true old $x$ of weight $a$ the presented positives still have the lift law. Given that lift, one live zero in each zero group is uniform among its $d$ zeros. A proof selected just from a successful lift loses a negative with probability at most $`(2+g)b/D=o(1)`$ by the union bound. Thus **for every distribution** on the old yes words of weight $a$, success probability $`\rho`$ on its lifts implies a fixed positive copy of size $`S+O(r^2)`$ covering mass at least

```math
\big(1-(2+g)b/D\big)\rho
\qquad (3)
```

if the entry has size $S$. The earlier greedy argument (22) now uses this guarded price. This repairs the proof with the original exponent range. The common-degree equivalence remains conditional on the local premise.

## In the other direction

If a positive old answer covers mass $`\lambda`$ and rejects all false words of weight at most $`a+g`$, apply it to the old threshold bits. Guard by requiring at least $d$ highs in **every** data group and all the prescribed $`r-a`$ high dummies. At $q$ this leaves at most $`a+g`$ highs in excess of these minima. The threshold word therefore has weight at most $`a+g`$. The entry rejects every required false graph, also when the upper counts are very uneven. It wins mass $`\lambda`$ on lifts with zero negative leaves. This costs the old answer plus $`O(rD^2+r)`$ gates using unary threshold recurrences, plus the optional $`O(N^2+M^7)`$ decoder overhead once. Thus the coverage rates themselves match up to (3) and these polynomial changes in price.

## A deterministic constraint on every cheap proof

Let $P$ be the distinct positive leaves of one cheap proof on a lift of $x$. Write $`P_i`$ for those in data group $i$ and let

```math
z(P)=\{i:|P_i|\gt d\}.
\qquad (4)
```

Then $`z(P)\subseteq x`$ and **$`z(P)`$ contains a $k$-clique**. For each old high group outside $`z(P)`$, delete just one high absent from $P$. The threshold word becomes exactly $`z(P)`$. At most $a$ deletions were made. The $a$ initially low dummies together with the reserve have at least $`a+D-b\ge a+g`$ positions avoiding all requested negatives. Add exactly the number deleted plus $g$ among them. The same proof still accepts at $q$. Upper soundness forces (4) to be true.

This test uses both kinds of ignored positions already present. There is no need to modify any fixed link. [Force.lean](Force.lean) verifies the trimming and exact completion. Apply `force` with the set of old high groups, keeping the other groups unchanged, and with both kinds of ignored zeros in its available set.
