# Why the three qualifications matter

The positive extraction uses a bound on the number of distinct draws and a bound on their joint gate counts. The probabilities need no arithmetic restriction. These examples distinguish the roles of all three parameters. They use the [same success tests](decision.md#one-source-for-all-the-tests) at the original length $N$, with $`Q=\binom N2`$ and $`b_N=1/2+\lfloor N^2/4\rfloor/(N(N-1))`$.

## Two atoms can have arbitrarily little excess

Take two inputs $x,y$ and at least two others. Let $K$ test whether two or more of the others are one. Set

```math
G=K\lor y,\qquad H(z)=K\lor(x\land y)\lor((x\lor y)\land z).
```

The full answer is $`K\lor x`$. At every pivot, $`K=0`$ and exactly one of $x,y$ is one. Broadcasting $x$ is perfect. Broadcasting zero fails on the pivot $`x=1,y=0`$ with the other inputs zero when testing any two of those others. Give the first vector mass $`b_N+\delta`$ and the second the remainder, for arbitrary real $`0\lt\delta\lt1-b_N`$. Both have zero binary cost. Worst success is exactly $`b_N+\delta`$. Thus even two atoms do not supply an inverse-polynomial margin for the **given law**. Discarding the second atom is possible here because the first one is perfect.

## Polynomial support with only a mean budget

Recall the [partition rule](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#from-independent-choices-to-balanced-choices). Put $`A(x)=H(x,0), D(x)=H(x,1)`$. With positions split into $U,V$, take

```math
T_i=A(x\cup\{i\})\quad(i\in U),\qquad
T_i=D(x\setminus\{i\})\quad(i\in V).
\qquad (14)
```

At any pair and pivot the only possible hazards are both endpoints in $U$ for double insertion or both in $V$ for double deletion, at most one of them relevant. The vector price per draw is at most $`NB`$ on a source of binary size $B$.

Use a uniform balanced partition with a fair interchange of the two sides, giving probability $`1-b_N`$ per hazard. This can be done with at most $`2Q`$ atoms. For each balanced partition record the $Q$ indicators of pairs on the same side. Their sum is fixed, so their uniform average is a convex combination of at most $Q$ such points by affine dependence. Indeed with more points, perturb weights along a nonzero affine dependence until one vanishes, keeping weights nonnegative. Finally interchange sides fairly. Thus all the pair probabilities survive.

For $`N\ge3`$, mix this law with an exact positive broadcast at probability $`1/(1+S_0(f))`$. The exact size is finite since a monotone DNF exists. Success is at least $`b_N+(1-b_N)/(1+S_0(f))\gt b_N`$. The mean is at most $`NB+1`$ and support at most $`2Q+1`$. This is unconditional. The maximum can include the full unknown exact price.

If the strict excess is $`\delta`$ on the lifted source of (7), even the mean $W$ gives a quantitative version of [the extraction price (12)](decision.md#joint-cost-and-fixing-the-blocks). From $t$ atoms keep only those of mass at least $`\delta/(2t)`$. Without renormalization each required weighted coverage still exceeds $`b_N`$, since discarded mass is at most $`\delta/2`$. The sum of retained vector prices is at most $`2tW/\delta`$. Use that in the first line of (12) with the original $t$ in the other terms. This version retains an inverse-margin cost.


## Maximum cost with unrestricted support

For a nonconstant answer take a uniform minimal true word $a$ and a uniform maximal false word $b$, independently of each other and of the balanced partition. With words viewed as sets, define

```math
M_a=\bigwedge_{i\in a}x_i,\qquad C_b=\bigvee_{i\notin b}x_i,\qquad
T'_i=M_a\lor(C_b\land T_i).
\qquad (15)
```

Since $`M_a\le f\le C_b`$, these corrections can only shrink the image at a low guard pivot and enlarge it at a high guard pivot. No success is lost. At low pivots at least one minimal true word would force every signal one. At high pivots at least one maximal false word would force every signal zero. Thus [the minterm law](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/calibration.md#an-arbitrarily-small-strict-improvement-costs-little-per-draw) gives strict improvement for $`N\ge3`$ at maximum price at most $`NB+4N-2`$. Use perfect broadcast for constants.

## Exponential support is necessary for this correction rule

Here is a test of whether reweighting alone could compress (15). Allow **any** partition per draw, any dependence of the corrections on the partition and any real probabilities. Even allow the OR of at most $q$ minimal true terms and the AND of at most $q$ maximal false clauses in place of $`M_a,C_b`$ respectively, where $`q\ge1`$. Empty lists are allowed with the usual neutral constants.

For $`N=8r`$, $`r\ge3`$, take two halves of size $`4r`$. Write $a,b$ now for the threshold bits at $`2r`$ in the respective halves. With $`K=[|x|\ge4r+1]`$ and $`L=[|x|\ge4r-1]`$, use

```math
G=K\lor(b\land L),\qquad
H(z)=K\lor(a\land b)\lor((a\lor b)\land L\land z).
\qquad (16)
```

The answer is $`K\lor(a\land b)\lor(a\land L)`$ by cases on $K,L,a,b$. All thresholds have polynomial positive size by prefix counts. This extends [the two-block control](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#from-independent-choices-to-balanced-choices) by making both critical word families large.

For **each** pair $e$, consider these two families, with weights given in order of the halves.

* Low words of weights $`(3r,r-1)`$ avoiding $e$ are minimal true and pivotal. Deletion of any bit kills $L$ while $`b=0`$. Each singleton insertion leaves $`A=0`$, but double insertion forces $K$. Thus (14) fails when both endpoints are in $U$.
* High words of weights $`(r,3r)`$ containing $e$ are maximal false and pivotal. Insertion of any bit forces $K$. Each singleton deletion leaves $`D=1`$, but double deletion kills $L$ and $G$. Thus (14) fails when both endpoints are in $V$.

Each family contains at least

```math
F_r=\binom{4r-2}{r-2}\binom{4r-2}{r-1}
\qquad (17)
```

words. For the low family at least $`4r-2`$ positions remain available in each half. In the high family, after including the pair there are at least $`4r-2`$ free positions per half. The first half needs between $`r-2`$ and $r$ more ones and the second needs $r$ zeros. These give (17), which grows exponentially in $r$.

In a low word only its own minimal true term can change (14) under this rule. All maximal false clauses are one there. In a high word only its own maximal false clause can help, and all true terms vanish. Thus a draw in the relevant hazard can repair at most $q$ words of the chosen family.

For each partition, the number of signed hazards is $`\binom{|U|}{2}+\binom{|V|}{2}\ge2Q(1-b_N)`$. By averaging over signs, pairs and the law, fix one signed pair whose hazard has probability at least $`1-b_N`$. If the support has $t$ vectors, fix one allowed representation of each. When $`tq\lt F_r`$, some critical word for this signed pair is never repaired on that hazard, so its success is at most $`b_N`$. Moreover, averaging over the critical words on the hazard bounds the worst success even with unlimited support.

```math
\text{Strict improvement requires }tq\ge F_r,\qquad
\text{worst success}\le b_N+(1-b_N)\min(1,q/F_r).
\qquad (18)
```

In particular with polynomial $q$ the exponential support cannot be removed within this rule. The positive formula following (16) itself gives a cheap perfect redesign. The support lower bound is confined to the correction rule.
