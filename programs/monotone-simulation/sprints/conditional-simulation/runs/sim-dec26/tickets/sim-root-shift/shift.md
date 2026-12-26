# One joint pair with the same deleted positions fixed

**Conditional result on the actual seed.** If a one-step positive supplier exists but the desired rank fails, the hard classes in [ROOT, move (1)–(4)](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#conditional-statement) can be chosen to share **almost the entire large deletion, coordinate by coordinate**. This holds even for the negative upper test and the positive low test. One can simultaneously fix almost an entire minimal true image, present also in the false words, with hardness against positive circuits on the whole observation. The changing part of the image must still have large packings.

## Conventions and precise statement

Use [Kardeş v1, Section 3, (6)](https://arxiv.org/pdf/2612.00464v1#page=6) at $`\varepsilon=1`$. All logs are binary. Set $`L=\log n`$, $m$ the least prime at least $`L^2(\log L)^3`$, $`\lambda=\log m`$ and $`\tau=\log\lambda`$. Keep the specified $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\lambda)`$. The increasing seed $h$ accepts containment of any set of at least $`k/2`$ distinct values taken on the first $k$ field points $`1,\ldots,k`$ by a polynomial of degree below $c$. In particular every inclusion-minimal true word **is** such an image. All sizes below use the [binary basis](blocks.md). Assume eventual ordinary K3 size $`n^A`$ at all lengths.

Let $`r=\Theta(L)`$, $s=r-1$, $d=r+1$. Use one additional positive circuit of polynomial size supplying $`Z(x,u)\subseteq x`$, all unary thresholds of $`a(x,u)\in[0,m+s]`$ and a head $`P(x,u,b')`$ with a single child bit. For $`0\le u\le m+r`$ the child in the hypothesis is the ideal

```math
 B_s(Z,a)=[|Z|+a\gt m+s]\lor([|Z|+a\ge m]\land h(Z)).
```

Require the head with that child to accept **every** true word at $`m-|x|`$ and reject **every** false word at $`m+r-|x|`$. This includes all inputs to all repeated uses. Both head and deletion can depend on $u$. Any nonnegative address increments are allowed, including a bound of two. Ordinary size alone has not supplied this step.

Assume no single polynomial degree eventually buys a rank $`0\le\rho\le O(m/L)`$ with all cuts of $`2\rho+h`$ positive at that price. Fix constants $`K,\alpha,C,J,D\ge1`$ and $`0\lt\eta\lt1/2`$. Write $`b=\lfloor\alpha L/\tau\rfloor`$. At arbitrarily large lengths there are more than $`Km/\tau`$ starts $`Km/\tau\le p\le m-r`$ with the earlier (1)–(4) and all the following properties for the **same pair of laws** at each start.

Follow [the earlier trace](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/repeat.md#the-common-construction) starting at $`X,u_0=m-p`$, with $`(x_{j+1},u_{j+1})=(Z(x_j,u_j),a(x_j,u_j)+1)`$ and $`x_0=X`$. Choose the common step $i$ of the large deletion. Superscripts $+$ and $-$ indicate true and false. Define seven observed words as follows.

| Word | Definition |
|---|---|
| $X$ | Original word |
| $Y$ | $`x_i`$, of weights $`w,W`$ on the two sides |
| $R$ | $`Z(Y,u)`$ at the same $`u=m-w`$ |
| $F$ | $R$ on positives and $`Z(Y,v)`$ on negatives, $`v=m+r-W`$ |
| $T$ | $`x_d`$ on the original trace |
| $U$ | Terminal of a fresh $d$ transitions starting at $`(R,a(Y,u)+1)`$ |
| $V$ | An inclusion-minimal true subset of $U$ on positives, and $U$ on negatives |

Use the full joint observation in (4), augmented by $F$, its address, the fresh trace and $V$. The last field is a device in the separation proof. A circuit accepting a positive row with this field still accepts after substituting $U$ for it. Every named word lies between $V$ and $X$ on both sides and has the original truth value. All named weights are fixed on each side. Every named weight gap, negative minus positive, lies in $`[b+1,r]`$. For $`R,F,T,U,V`$ the upper bound is $s$.

There is a partition into $`B=O_\eta(r)`$ blocks, with at most $7r$ exceptional blocks. Their union $E$ satisfies

```math
 |E|\le\eta m,\qquad
 |E\cap V^+|\le\eta |V^+|,\qquad
 |E\cap (Y^+\setminus R^+)|\le\eta |Y^+\setminus R^+|.
 \qquad (5)
```

For each of the seven words the entire pattern outside $E$ is fixed identically across both classes. In particular all rows have at least $`(1-\eta)|V^+|`$ positions of one common image core present. At least $`(1-\eta)|Y^+\setminus R^+|`$ actual positions are lost in **every** common query and both separate endpoint queries, where $`|Y^+\setminus R^+|\ge p/(2d)`$. The negative losses differ in size from this positive loss by at most $r$. All these are statements about supports of the laws.

All block counts of the named words are also fixed separately on each side. If $`d_{H,j}`$ is the increment from positive to negative for word $H$ on block $j$, then

```math
 d_{H,j}\ge0,\qquad
 \sum_j\min_{H\in\{X,Y,R,F,T,U,V\}} d_{H,j}\ge b+1 .
 \qquad (6)
```

Each named word on **either** side takes more than $`n^J`$ pairwise Hamming-separated values at distance greater than $`\lfloor DL\rfloor`$. In particular on positives there are that many distinct eligible minimal images agreeing off $E$.

For every positive circuit of size $`n^C`$ on the augmented tuple the directed advantage is less than $`n^{-J}`$. Internal prices are raised to include every auxiliary test used below. These claims give necessary conditions. They do not exhibit hard laws on the seed.

## From the original classes to a second terminal

We spell out the order of restriction. We take the [many hard starts argument](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#many-starts-are-needed) at an exponent chosen large enough for the full construction. It uses [short bands](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) on the first $`Km/\tau`$ weights and on exceptional aligned blocks. Fewer hard starts eventually would give a partition of width $`O(m/L)`$ and all its score cuts. Thus on the starts used here even agreement on $`[p,p+r]`$ is hard at that chosen exponent.

For clarity consider the following reversible simplification of a separation task. Given positive bounds $`G_0\le h\le G_1`$ on its rows, keep only the rows with $`G_0=0,G_1=1`$. Insert a separator $H$ there by $`G_0\lor(G_1\land H)`$. For each trace use the two bounds from [the guarded leaf](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#restrict-to-inputs-still-needing-the-terminal). Compose the $d$ heads with their own clips of span $r$. At the leaf with data $z$ and address $l$ return

```math
 [|z|+l\gt m+r]\lor
 ([l\ge m-k+1]\land[|z|+l\ge m+1]\land j),\qquad j=0,1 .
 \qquad (7)
```

The [one-child proof](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/repeat.md#one-child-and-an-arbitrary-positive-deletion) gives the bounds on every starting sum in $`[m,m+r]`$. On the retained rows all heads pass through their child, no exterior clip decides, and every node preserves truth. This follows since a live true parent needs an ideal one, which must be on true data unless the child sum overflows. Overflow would decide at the next clip. Deletion preserves falsity. Both leaf guards pass. Hence $`m+1\le |T|+u_d\le m+r`$ and $`|T|\le k+s`$.

Use [the original split](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#restrict-to-inputs-still-needing-the-terminal) by the first large loss before crossing half on a positive row. We have $`w\ge p/2`$ and $`w-|x_{i+1}^+|\ge p/(2d)`$ by summing to the first crossing. Split positives by this index, the weights and addresses at $`0,i,d`$ and the common query outputs' weight and address. Split negatives at those same stages with the query address fixed by the positive class. Throughout, if the true class has a larger fixed unary label, use that wire. For weights use the short clipped band starting at the positive weight whenever the negative weight is at most $b$ higher, including smaller negative weights. The inputs to these tests must have preserved truth, which we establish before using the weight rule. Each split uses at most polynomially many classes. Gluing is by AND over negative classes for each positive class and then OR over positive classes.

On the remaining pairs $`u\le u_i^+\le u_i^-\le v`$. As in [the low and upper comparisons](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#force-the-same-large-drop-at-a-fixed-address), at $u$ the true head rejects on zero. Its required child one cannot overflow by comparison with the old live step, so $`h(R^+)=1`$ and $`m\le |R^+|+a(Y^+,u)\le m+s`$. At $v$ the false head accepts on one. Thus its ideal bit is zero and both its returned sums at $u,v$ are at most $m+s$. Both false words are subsets of the original false word. By the order rules, their returned addresses dominate the positive address and their weights exceed the positive weight by more than $b$. For the separate tests $F$ use the input $u$ upgraded to $v$ by $`[|Y|\ge w+1]`$, which is a positive binding. Pin the two extra labels for it. This proves (3) of the parent and the weight bounds on $R,F$. Both negative advances and both negative losses are at least $`p/(4d)`$ by the parent calculation since $`p/(4d)\ge r`$ eventually.

Now $`(R,a(Y,u)+1)`$ has sum in $`[m+1,m+r]`$ on both classes. Apply (7) **again**, from this start, and restrict to its undecided rows. Split by the fresh terminal weights and addresses. The same order rules apply. Moreover the fresh start lies below the old node $i+1$ in both fields, on each row. The transition is positive. Thus after $`d-i-1`$ fresh steps the word is a subset of $T$, and further transitions only delete positions. This gives $`U\subseteq T`$. Also $`U\subseteq R\subseteq F\subseteq Y\subseteq X`$.

## Why passing to a minimal support costs no extra gap

On a positive row take **any** minimal true $`V\subseteq U`$, of size $`\ell`$. It is present throughout the fresh trace. Repeat the live progress argument using this witness. At a node of weight $z$ and unary input $l$, let the return have weight $q$ and address $a$. If $`l\ge m-\ell`$, the low test on $V$ needs a child one because the current head rejects on zero. Its retained weight is at most $`\ell`$, so $`a\ge m-\ell`$. Otherwise set $`t=m-l\gt\ell`$. Extend $V$ within the node to a subset of size $t$ including at least $`\min(z-q,t-\ell)`$ of its deleted positions. Positivity keeps those positions deleted on the smaller set at that same address. Its child must fire as before. Consequently

```math
 a\ge l+\min(z-q,t-\ell).
```

Either $`a\ge m-\ell`$ or $`q+a+1\ge z+l+1`$. The first alternative persists once reached. The second cannot hold alone for $r+1$ steps inside a span $r$. For the fresh terminal addresses $`l^+,l^-`$ this proves

```math
 m+1\le\ell+l^+,\qquad l^+\le l^-,\qquad
 |U^-|+l^-\le m+r,\qquad |U^-|-\ell\le s .
 \qquad (8)
```

Enlarge the positive rows by such a $V$ and use $`V=U`$ on negatives. Pin the weight of $V$. This involves no positive computation of a minimal set. Any separator on these extended rows can be run with $U$ wired into the additional input. The positive rows only increase and the negative rows do not change. This substitution is made **after** gluing the splits. All augmented rows have polynomial ordinary membership tests. Minimality is checked by $h$ and the $m$ single deletions, using [the ordinary restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#direct-restrictions-at-length-n). No enumeration of the true supports enters the price.

## Fixing the joint pattern and charging the wires

Choose $`B=\lceil M r\rceil`$ for a sufficiently large constant $M$ depending on $`\eta`$. Assign coordinates to independent uniform blocks, allowing empties. For any fixed set $S$ and any union of at most $7r$ blocks, the probability that it captures more than $`\eta |S|`$ positions of $S$, summed over all such unions, is at most

```math
 2^{B+|S|}(7r/B)^{\eta |S|}.
 \qquad (9)
```

For (5) take the universe, $`V^+`$ and $`Y^+\setminus R^+`$ as the three sets. Each size divided by $L$ tends to infinity. In fact $`|V^+|\ge k/2`$ and $`p/(2d)=\Omega(L\lambda^3/\tau)`$. Thus all three tests pass for one positive row with probability at least one half eventually. If the augmented row length is $u'$ bits, $u'+1$ independent partitions suffice to cover all positive rows by a union bound. Hardwire the list. The property can be checked by ordinary polynomial size even by enumerating the $`2^B`$ block sets. Assign each positive row its first successful partition and glue by OR against the same negative domain. One may use a polynomial list with **further** ordinarily checkable assignment conditions if it still covers every positive row.

Apply [the signed block transfer](blocks.md) to the seven words at that partition. If every restricted promise had a small positive separator of one degree, that transfer, all previous gluing and the two guards would yield a small positive separator for the original interval. In particular the transfer pays for an ordinary description selector on the shared signs, the positive data evaluator, and the additive labels for both sides in all seven words. The number of contexts is never a free multiplier. In a remaining hard context at most $7r$ blocks have a nonzero increment for any word. These give $E$. Outside $E$, both queries lose exactly the same positions on every row since $`R^+=F^+`$ and the patterns of $Y,R,F$ are fixed there. The loss bound follows from (5).

Take in each block the word attaining the least increment in that block. The resulting mixed word has $V$ below it and $X$ above it on each row. Its positive weight is constant and its gap is the sum in (6). The short band would separate if this sum were at most $b$. This proves (6). The selection here is a fixed wiring once the context is specified.

To obtain the laws, fix the internal degree $C'$ to include the requested price, the short bands including their clipped cuts, and [the two ball tests](near.md) at $`e=\lfloor DL\rfloor`$. It can also cover positive preprocessing of every named tuple. If for every pair of laws in a restricted promise there is a size-$`n^{C'}`$ test with directed advantage at least $`n^{-J}`$, [SYNTH (3)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications) gives an exact separator. In detail finite minimax gives a mixture with that expected test difference on every positive-negative pair. Take $`N=\lceil8(2u'+1)n^{2J}\rceil`$ independent draws. The probability of any failed strict vote order is at most $`2^{2u'}\exp(-Nn^{-2J}/2)\lt1`$ by Hoeffding. A threshold between the two sets of vote counts costs $`O(N^2)`$ in addition to $`Nn^{C'}`$. This uses the full row length including annotations. If either class is empty, use a constant.

The exponent for hard starts is chosen **last**. In addition to these prices, buy at most $`2d+O(1)`$ supplier and head copies per trace construction up to constant duplication for the guards, $`O((d+1)(m+r)^2)`$ comparison gates, and polynomially many copies for the fixed labels, positive partitions and gluing. Each binding has its own wires. For each label pair in [blocks (1)](blocks.md#short-labels-of-count-vectors), buy all seven sets of positive tables and the one polynomial description selector and evaluator. All factors have fixed polynomial bounds. No ideal child is evaluated. Thus some restricted promise has laws meeting the stronger test price, or the chosen hard exponent would be contradicted. These are **new laws** on extended rows. Forgetting the extra columns leaves the original (1)–(4) including its trace tests. For unpinned stages one can sum the cuts of weight plus $`(b+1)h`$ as in the parent. Applying (1)–(3) of the ball test to each named word proves the packing assertion.

## A direct test on the deleted positions

For the same laws let $`D_j`$ be the event that position $j$ was present in $Y$ and lost from $R$. For any list of positive tests $`A_j`$ on the whole tuple, each of size at most $`n^C`$, one has

```math
 \sum_{j=1}^m
 \big(\Pr_+[D_j\land A_j]-\Pr_-[D_j\land A_j]\big)
 \le |R^-|-|R^+|-(b+1)+(m+b+1)n^{-J}.
 \qquad (10)
```

Indeed form $`H_j=R_j\lor(Y_j\land A_j)`$. This positive word stays between $R$ and $Y$, with weight $`|R|+\sum_j [D_j\land A_j]`$. All cuts of $`|H|+(b+1)h(H)`$ are clipped short intervals. Pay for all $m$ tests and those cuts in $C'$ and sum the directed inequalities. This proves (10). The event of deletion itself has no free positive gate. Formula (10) already tests a fixed pair of laws without the change of laws in the context argument.

## A genuinely varying coordinate control

Adapt [the original coordinate example](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#why-sizes-alone-do-not-suffice). Take $`h=x_1`$, $`r\ge3`$, $`s=r-1`$ and a start $p$ with $`4rd\le p\le m-r-2`$. Keep the first $s+1$ coordinates and also coordinate $s+2$ if the input address is at least $m-p$. Output constant address $m-1$ with the identity head. Every true word keeps its first bit, while a false word has at most $s+1$ retained ones. Thus the two local tests hold universally, with address increment zero.

Use $p-1$ common ones outside the block. Add position one and position $s+2$ on the true side. On the false side add positions two through $s+2$ and one more outside. The weights are $p+1,p+r$. At $i=0$ the old children have weights $2,s+1$. At $`u=m-p-1`$ they have weights $1,s$. The separate upper test restores the last bit on the false side. The fresh traces stay inside with unchanged data. All $p-1$ common outside bits are lost under every required binding. All the numerical gaps exceed $b$ for $`b\lt s-1`$. Yet position one separates the entire tuple. This control tests the inference from sizes and actual common losses. It gives no supplier or hard law for the K3 seed.

[Shift.lean](Shift.lean) checks the fixed-witness progress, its terminal induction, (8), trace comparison, common loss and mixing under pointwise containment. [shift.py](shift.py) checks 266,176 local endpoints, 66,544 unary changes, 4,431 strict rebindings with 94,038 replay comparisons, 2,424,610 witness steps and 19,683 small tables of increments. The controls use finite increasing bits. The asymptotic claims, gate construction, probability arguments and application to the exact seed are hand proofs.
