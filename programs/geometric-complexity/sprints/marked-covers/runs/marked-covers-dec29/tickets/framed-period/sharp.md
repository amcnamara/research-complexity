# The least universal period for five sheets is 60

A **universal period** $P$ allows a change by $P$ signed half-twists in any one two-strand slot of any based oriented knot plat, preserving endpoint permutation. It then allows changes by arbitrary multiples, by iteration. We require preservation of based $S_5$ actions on the $1/15$ filling, with the peripheral and word guarantees of [the transport proof](period.md).

**Theorem.** The possible positive periods are exactly the multiples of $60$. The necessity holds even if we require only the permutation of strands and the **number** of actions. Sufficiency for filled actions follows from the $A_5$ case of the transport proof. No condition on the output geometry is imposed in this minimality statement.

## A family with three adjustable slots

Use six strands with adjacent caps at both ends. Number generators from one and read from top to bottom in the convention of [the transport proof](period.md). Put

```math
C=R_2 R_3 R_4 R_5 R_3 R_4,\qquad
K(d,p,q)=\mathrm{plat}\big(C\,R_1^{-1} R_2^d R_1\,R_1^p R_2^q\,C^{-1}\big).
```

Take $d$ divisible by $30$ and $p,q$ positive odd. The three variable powers are separate slots. Orient the top ports alternately down and up, starting down. The braid $C$ sends the geometric tuple

```math
(a,a^{-1},c,c^{-1},b,b^{-1})\longmapsto
(a,c,b,b^{-1},c^{-1},a^{-1}).
```

Each moving inverse label passes under whole adjacent inverse pairs, with product one. All downward paths through $C$ are trivial here. Since $C$ bijects the top cap tuples with this displayed set, the bottom caps hold precisely when the first three labels return to $(a,c,b)$ before $C^{-1}$. The inverse then has trivial paths too. The three left strands are oriented down in the middle braid, with crossing-free returns at the right. The two odd powers induce one cycle, visiting starting positions $1,3,2$ in that order. This proves the diagram is a knot. The oriented writhe contributions of $C$ and $C^{-1}$ cancel, leaving $d+p+q$, even.

Write $[D]$ for the indicator of a divisibility condition. Then

```math
\begin{aligned}
N(p,q)&=[3\mid p][5\mid q]+[5\mid p][3\mid q]+[5\mid p][5\mid q],\\[0pt]
\#\mathrm{Hom}\big(\pi_1(K(d,p,q)(1/15)),S_5\big)
 &=1+120[d\equiv30\bmod 60]N(p,q).
\end{aligned}
```

All nontrivial actions in this count are transitive with trivial relabeling stabilizer.

## The color test and the missing path test

The meridian normally generates. As in the [archived filling calculation](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/unmarked-icosahedral-fillings.md#L13-L25), sign is trivial on a homology sphere, so every image lies in $A_5$. A meridian of order three or five has centralizer in $A_5$ of the same order. Its commuting longitude has fifteenth power one, impossible in the filling relation. Thus, apart from the trivial map, all three meridians are double transpositions.

For involutions $x,y$ put $h=xy$. The iterated update is $R^j(x,y)=(xh^j,yh^j)$ because the product is invariant and $xh=y$. In particular $R^{30}$ returns every involution pair in $A_5$. The subword $R_1^{-1} R_2^d R_1$ returns $(a,c,b)$ pointwise. It places $a,b$ next to each other for the middle power, with $a$ passing over $c$ on the way in and on the way out. For the two remaining powers, the first port must be restored by $R_1^p$ alone, hence the second also returns before $R_2^q$. Closure is therefore equivalent to

```math
(ac)^p=1,\qquad (cb)^q=1. \qquad (2)
```

Here is the raw product of the closed tour without the inserted subword. On a pair fixed by an odd power $r=2n+1$, its two physical paths $D_1,D_2$ satisfy $D_1D_2=x$. Indeed (1) of [the transport proof](period.md) gives

```math
D_1=x^n h^n x,\qquad D_2=y^n h^n .
```

The last overlabel is $yh^{2n}=x$. For $n$ even, $h^n x h^n=x$. For $n$ odd the product is $x h^n x y h^n=x h^{2n+1}=x$. This computation works for involutions in any group.

Denote the two paths of $R_1^p$ by $U_1,U_2$ and those of $R_2^q$ by $V_2,V_3$, indexed at the top of each power. Starting at $a$, the total is

```math
U_1 V_2 V_3 U_2=U_1 c U_2=a U_1 U_2=1,
```

since $U_1^{-1}aU_1=c$. In particular $T=U_1V_2$ takes $a$ to $b$ by $T^{-1}aT=b$. Even writhe makes the raw total the preferred longitude for these colors.

Reinsert $R_1^{-1} R_2^d R_1$. Its path on $c$ still cancels. If $60\mid d$, both other paths are trivial. Otherwise $d\equiv 30\pmod{60}$. Put $h=ab$. The two inserted products on $a,b$ are $a h^{15}, b h^{15}$ by the transport proof. For odd order of $h$ they are $a,b$, giving total $aT b T^{-1}=1$. The remaining case is order two. Then $a,b$ are distinct commuting involutions, the products are $b,a$, and the new total is

```math
bT a T^{-1}=a. \qquad (3)
```

Indeed $a,b$ have the same fixed letter, since one must preserve the unique fixed letter of the other. They belong to the Klein four on the other four letters. The even permutation $T$ fixes that same letter. Its conjugation permutes the three nonidentity elements of the Klein four cyclically, since the action of $A_4$ factors through its quotient by that four-group and $T^{-1}aT=b\ne a$. Hence $T a T^{-1}=ab$. This proves (3) without assuming that the whole centralizer in $S_5$ is abelian. For example $(12)$ and $(13)(24)$ both centralize $(12)(34)$ and fail to commute.

Thus the filling equation $a\lambda^{15}=1$ holds precisely in case (3). A concrete tuple for $K(30,3,5)$ is

```math
a=(12)(34),\qquad c=(12)(35),\qquad b=(13)(24).
```

The very same colors on $K(0,3,5)$ fail the filling equation. This is a failure of a pure color period on a closed knot.

## Counting and forcing all factors

Choose $a$ in $15$ ways and $b$ in two ways commuting with it and distinct. Condition (2) excludes all $c$ fixing their common fixed letter, since one of $ac,cb$ would have order two. A remaining $c$ swaps that letter with one of four others and pairs two of the remaining three. Its latter edge belongs to exactly one of the three matchings $a,b,ab$. For each matching there are four such $c$. A shared edge gives product order three. With different fixed letters and no common edge the two matchings form an alternating path on five vertices, giving product order five. The possibilities for the orders of $ac,cb$ are consequently $(3,5),(5,3),(5,5)$ with four choices each. This proves the formula. Each image contains a five-cycle and a double transposition. The former is transitive and its centralizer is its cyclic group. No nontrivial power of the cycle commutes with the involution. This proves freeness of simultaneous relabeling.

Now $K(30,3,5)$ gives $121$ actions. A universal $P$ must be even by wiring. Each failure below would leave only the trivial action after changing a single slot by a multiple of $P$.

| Missing factor | Change from the example | Reason |
|---|---|---|
| $4\nmid P$ | $d\gets 30+15P$ | $60\mid d$ |
| $3\nmid P$ | $p\gets 3+10P$ | Neither three nor five divides $p$ |
| $5\nmid P$ | $q\gets 5+6P$ | Neither three nor five divides $q$ |

This forces $60\mid P$. The argument does not demand that a competing dictionary use the same generators or preserve internal colors.

## Exterior refinement

The same least period $60$ works for **all exterior** $S_5$ actions if one asks to preserve both peripheral elements and printed words. More generally let $F$ be a common multiple of the orders in $A_k$. Then $2F$ works for exterior $S_j$ actions for all $j\le k$ on knots. Every geometric meridian of a knot has the same sign character, so $ab$ is even. Also $g^{2F}=1$ for every $g\in S_j$. At $2F$ twists both colors return and the two raw paths are $a^{-F},b^{-F}$. In oriented travel each contributes $u^{-F}$ at its ordinary meridian $u$, including for a reversed strand. Moving these through the prefixes to the front contributes $m^{-2F}=1$ in total. The writhe change is a multiple of $2F$. Apply the same argument from either exterior. This gives the full correspondence in [the transport proof](period.md) except for equality of the two separate raw paths. The lower bound follows since peripheral preservation would give the filling correspondence.

For **separate** raw paths on all exterior actions the least period at five sheets is $120$. Necessity beyond $60$ already follows on a cyclic coloring with a four-cycle meridian, where each strand undercrosses $30$ times in $60$ positive half-twists and retains a nonidentity square. The larger period in the transport proof removes even this change. On filled actions the separate paths already agree at $60$.
