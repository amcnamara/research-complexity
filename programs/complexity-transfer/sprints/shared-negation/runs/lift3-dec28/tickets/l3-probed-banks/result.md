# Sublinear adaptive probes still leave an entire bank without an onto projection

**GUARD · reuse · candidate.** Yes, simultaneous failure is forced. The matrix and mark precede the tree. At one leaf, **the very same bank** fails on both signs at every required weight. There can be exponentially many different banks on other leaves. We also give a size guarantee for a full smaller problem at one leaf, distinguishing this from probing a fixed copy directly.

This is a single change to [the fixed-family result](../l3-outer-family/obstruction.md) at `6d5deabc2ac592b2f2ad3f51c35b5ebc65175914`. Keep [exactly (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Set $`P=16v`$, $`M=16P`$, $`n=2M`$, $`h=g`$, $`m=M+2g`$, with growing integral $`16\le g\le\ell=\log_2 P`$. On the binary augmented matrix $`[B\mid t]`$ require full row rank, weight above $`M/32`$ for all nonzero row combinations and all nonzero column dependences, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ on every column subset $J$. Required signs are those of

```math
 t\in\mathrm{span}(B_T),\qquad
 M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g.             \qquad (1)
```

A deterministic tree knows the matrix and mark, adaptively reads at most $q$ individual permissions of $T$, and at a leaf specifies up to $F$ lists of binary linear forms, arbitrarily correlated. At a cut of enabled rank $r$, the shorter test requires the first $`\max(0,r-s)`$ forms to map that span onto their whole coordinate space. Use integral $`s=\Theta(\sqrt n)`$. We give the selector free computation in this test only. No such advice is an input to the positive supplier.

## Quantitative statement

Put $`d=\lfloor P/64\rfloor`$. It suffices that

```math
              q+2g\le d,\qquad H=F(2s+9g)\lt d.                     \qquad (2)
```

For every sufficiently large order one fixed matrix and mark work for all such trees. At one reached leaf, for each sign and each $`0\le\Delta\lt g`$ there are at least $`2^{d-H}-1`$ masks of weight $`M+\Delta`$, rank $`M-g`$ and nullity $`g+\Delta`$ defeating every selected trial at the terminal cut and at every one of the preceding $s$ positions. Each trial can even order columns differently after the mask is known. In particular $`q=o(n)`$ and $`F=o(n/s)`$ cannot secure a single good trial per word. This includes an arbitrary unbounded factor reduction, on any subsequence.

## A list surviving the probes

In a bottom summand $U$ of dimension $d$ fix $`16d`$ vectors such that for every ordered pair of distinct nonzero functionals $x,y$ more than $d$ positions have values $`(0,1)`$. For independent fair vectors the count $X$ for a pair has binomial law with success probability $`1/4`$. Thus

```math
 \Pr[X\le d]\le 2^d\,\mathbb E[2^{-X}]
               =2^d(7/8)^{16d},\qquad
 2^{2d}2^d(7/8)^{16d}=(8(7/8)^{16})^d\lt1 .                         \qquad (3)
```

Fix a successful list. After deleting **any** at most $d$ positions, the surviving vectors killed by any nonzero $x$ span its hyperplane. Otherwise there is a second independent annihilator $y$ of the surviving vectors in that hyperplane, contrary to the remaining pair witness. Thus a basis of exactly $`d-1`$ positions is available after all deletions, for every normal. We treat positions individually, so repeated bottom parts are allowed.

## The single matrix

Use $`K=M-2d`$ always enabled top units. In addition to $U$, the bottom has a data space of dimension $`d+2g-2`$ and two coordinates with unit vectors $a,c$. The marked column has bottom $a$. Include the following ordinary positions with indicated bottom parts.

* The $`16d`$ positions in (3), and the last $d$ data units in coordinate order for padding.
* Three groups of $d$ positions each with respective bottom parts zero, $a$ and $c$.
* The inner columns and switches described below. Reserve at most $`2d`$ ordinary positions for them. They are all disabled in the first test.

Give every ordinary nonunit position and the mark an independent fair top part. Complete to $`2M`$ ordinary positions by independent uniform full filler columns. Fillers are disabled in all the tests. There are at least $`J_*=2M-K-22d=M-20d`$ fillers.

For clarity, the [fixed-family ambient estimates](../l3-outer-family/obstruction.md#verification-of-the-large-matrix) apply jointly with these bottom parts. There are fewer than $`2^{M/3}`$ short patterns through weight $`M/32`$ by the binomial bound. A short dependence must include a nonunit and costs at most $`2^{-K}`$ per pattern. A prescribed short row word fixes the top functional on the units, leaving at most $`2^{m-K}`$ possibilities, each nonzero one costing at most $`2^{-J_*}`$ on the fillers. This includes the zero word for rank failure. For each subset, eliminate its included units. Its other top entries in the remaining rows are uniform, so a loss of $`z=\lceil3\sqrt M\rceil`$ from the smaller rectangle dimension costs at most $`4\cdot2^{-z^2}`$ by counting killed $z$-spaces on the short side. Sum over at most $`2^{2M+1}`$ augmented subsets. Since $`m-K=2d+2g\le P+3g`$, these vanishing bounds give all three conditions. All inner data below are specified **before** this completion and before the tree.

## Follow one path, then choose the normal

Answer one on the top units and the last $`d-g`$ padding units. Answer zero everywhere else. Let $Q$ be the set of positions asked on this path. In particular every queried hyperplane position is disabled. The replies need only be a partial transcript. They need not by themselves form a promised mask.

At the leaf take the first $`e=M-7g-2s`$ forms in each selected list. Extend each row space to dimension $e$ if needed. Inside the $d$-dimensional dual supported on $U$, membership in one extended row space costs codimension at most $`m-e=2s+9g`$. The intersection therefore supplies at least $`2^{d-H}-1`$ nonzero normals. Choose any one $x$ and enable a basis of its kernel in $U$ avoiding $Q$, using (3). Enable $`g+\Delta`$ unqueried zero-bottom positions and one unqueried position from the group for $a$ or $c$ according to the desired sign. Condition (2) guarantees these choices. Keep all other replies and disable all remaining positions.

The top units absorb all top parts. The rank is $`K+(d-g)+(d-1)+1=M-g`$, and the weight is $`M+\Delta`$. A choice of $a$ supplies the target while $c$ leaves it outside. Each completed mask takes exactly the same path by induction on the adaptive queries. If the depth bound is only on promised words, every answer prefix through $q$ reads already has promised completions by this construction with any normal, even without consulting a bank. Thus the path must terminate by that bound.

All enabled columns are annihilated by $x$. In each extended row space the restriction therefore has rank at most $`e-1`$, also true for the original first $e$ rows. The rank of the enabled span drops by at most $s$ in the last $s$ positions, so every such shorter test reads at least $e$ rows. Each additional row increases rank by at most one. The deficit remains. This works even if forms were originally dependent. Different normals give different masks because the chosen hyperplane basis determines its unique binary normal. This proves (2) without any union over leaves.

## What survives if the tree reads the inner inputs

Here are the reserved positions promised above. For an inner instance use $`P_i`$ a multiple of 16, $`M_i=16P_i\le d/4`$, $`g_i=\min(g-9,\lfloor\log_2 P_i\rfloor)`$, $`b_i=g-g_i`$. Use only indices with $`g_i\ge16`$. Prescribe any smaller instance of (1) at these dimensions. Put its ordinary columns and target $`t_i`$ in the initial $`M_i+2g_i`$ data coordinates. Use the target only in the form of switch columns with bottom $`a+t_i`$. Different instances may overlap in data coordinates. Only one is used at a time.

In place of the first test, answer one on the top units and the last $`d-M_i-b_i`$ padding units. These do not overlap the inner data since $`M_i+2g_i+d-M_i-b_i\le d+2g-2`$. Enable $`b_i`$ zero-bottom positions, the hyperplane basis and one switch, all away from probes, as detailed below. At an inner promised word of weight $y$ and nullity $z$ enable one copy of each selected inner column. Then

```math
        |T|=M-M_i+y,\qquad
        \mathrm{rank}(B_T)=M-M_i-b_i+y-z,\qquad
        |T|-\mathrm{rank}(B_T)=b_i+z.                                \qquad (4)
```

The switch always contributes one rank by its fresh coordinate. The switch $`a+t_i`$ gives the exact inner decision, since reaching $a$ now requires reaching $`t_i`$ on the inner coordinates. Substituting a position with bottom $a$ or $c$ forces true or false respectively with the same count and rank. All these masks obey (1) since $`g_i\le z\le7g_i`$ and $`M_i\le y\lt M_i+g_i`$. Their ranks are at least $`M-7g`$, so the same $e$ and proof apply.

**A designated linear-size copy.** Take $`M_*=256\lfloor d/1024\rfloor`$, one copy of each of its $`2M_*`$ ordinary columns and $d$ copies of its switch. This uses at most $`3d/2`$ positions. Answer each query to a designated inner permission by its actual value, and use the indicated fixed pad and zero replies elsewhere. This partitions the inner promise into at most $`2^q`$ transcript cells. Within each nonempty cell the same bank, normal, unqueried basis, zero positions and switch work for **all** its words. At least one cell retains a fraction $`2^{-q}`$ of the words, or that much mass under any prescribed law. A single probe to a varying designated permission can split this copy across two leaves. Thus the argument does not put the entire original linear-size copy at a single leaf. The two forced signs on each cell are separate controls from the sign-preserving switch.

**Whole smaller problems at one leaf.** Also install levels indexed by $`j\ge12`$ with

```math
 P_j=16\cdot2^j,\qquad M_j=256\cdot2^j,\qquad
 R_j=\left\lfloor\frac{d}{16M_j(j+1)^2}\right\rfloor .               \qquad (5)
```

Keep levels with $`R_j\ge1`$ and eligible width. Give each ordinary column and the switch $`R_j`$ copies. These positions cost in total at most $`(3d/16)\sum_{j\ge12}(j+1)^{-2}\lt d/2`$. The full reservation fits.

Take any level with $`R_j\ge q+1`$. Now answer **zero even on all copies of inner positions**. After obtaining the leaf choose one unqueried copy of each column and of the switch, and the unqueried basis and zero positions as above. Leave precisely those ordinary representatives as free raw permissions. All words of the inner promise lift by this **one restriction** and reach the same bank. Every trial fails on the entire copy, and (4) preserves its answer. If the installed instance has both signs they both survive as genuine inner answers. For instance [the same-rank construction](../l3-outer-family/obstruction.md#nonvacuity-and-interpretation) supplies such legal instances on all sufficiently large levels. No replication is needed in the free inputs of the restriction.

For any $`q=o(n)`$, write $`X=d/(q+1)`$. The largest eligible level has

```math
                 M_j=\Theta\left(\frac{X}{\log_2^2(2+X)}\right)        \qquad (6)
```

eventually. Indeed $`16M_j(j+1)^2\le X\lt16M_{j+1}(j+2)^2`$, so $`j=\Theta(\log_2 X)`$, and both $j$ and $`g_j`$ diverge. The same matrix works before the probe budget is known. For a fixed budget known in advance a single replicated level can instead have $`M_i=\Theta(d/(q+1))`$ by reserving $`q+1`$ copies per position and rounding down to a multiple of 256. Neither estimate asserts optimality of the embedded order. The main bound (2) has no such logarithmic loss.

## Sharp order for the selector and the limit of the conclusion

At square-root surplus a selector guaranteeing even one clean trial per required mask must satisfy $`q+sF=\Omega(n)`$ in the worst case. For sublinear probes the necessary order $`F=\Omega(n/s)`$ is sufficient already without probes by [the clean-event union bound](../l3-outer-family/thresholds.md#full-clean-event-and-its-rank-relaxation). More generally read any $q$ fixed permissions. Each leaf then has at most $`2^{n-q}`$ completions. Independent outer trials fail the full clean event at some prefix on any one fixed word with probability at most $`5(n+1)2^{-s}`$ per trial. Losing a strict majority costs at most $`2^F(5(n+1)2^{-s})^{F/2}`$. Thus $`F=O(1+(n-q)/s)`$ suffices by fixing a bank separately at each leaf. At $`q=n`$ one successful trial can be fixed for the one known word. This establishes the two endpoint orders for this abstract selector. There is no sharp constant tradeoff claimed in the linear probe regime.

The limitation applies to a tree or a computation with merging histories whose choice of bank depends only on that sequence of individual reads and the fixed data. Both permission values are observable at every query. The whole family at a leaf must fail the shorter test on the constructed masks. This includes families intended to have a majority good for the stronger pair of tests. At a missed restriction a correct fallback still has to solve the surviving smaller problem with all nonconstant gates charged, including any useful signals from the missed trials. Exponentially many bad words need not require exponentially many gates.

A computed function of many permissions is outside this query bound, even if it has a short output. Arbitrary word advice can pick a good trial by its index in an unprobed bank of order $`n/s`$ using just $`\log_2(n/s)+O(1)`$ advice bits. It need not be computable from that few individual probes. Likewise an erroneous rank certificate does not imply an erroneous decision. On the first family alone the OR over the $a$ positions gives all its answers on both signs. The first missing implication for a decision lower bound would force correct circuits to require this particular clean event from a small selected bank. No such implication is used. [Physical cost, transfer and checks](checks.md) give the escaping implementations and the comparison.
