# Exponential price of a row cover with variable shifts

**Candidate for [cover](../../../../../../OBLIGATIONS.md).** One group needs at least the sum below, even if it retains very few rows. This prices an actual list of translations, or groups with completely different lifts. It does not prove that the designer must supply a useful list. Logarithms inside information quantities are natural throughout.

## Result

Take a row family $\mathcal F$ of subsets of $[k]$, with all subsets $B$ as columns. Let $S$ be a nonnegative matrix of nonnegative rank at most $r$. Use the row measure and outside-column law

```math
 p_A=(1/4)^{|A|}(3/4)^{k-|A|},\qquad
 B\sim P_A:\quad B\subseteq[k]\setminus A,\quad
 \Pr(i\in B)=1/3\ \text{independently outside }A.
```

Normalize each retained row by its positive disjoint mean $m_A=\mathbb E_{P_A} S(A,B)$, writing $M(A,B)=S(A,B)/m_A$. Rows of zero mean may be omitted. The probability measure $T_A$ on disjoint columns has density $M(A,B)$ against $P_A$. Define

```math
 \begin{aligned}
 s_A={}&\frac12 \sum_{j\in A}\big(1-\mathbb E_{P_A} M(A,B\cup\{j\})\big)\\[0pt]
 &+\frac34\left(\mathbb E_{T_A}|B|-\frac{k-|A|}{3}\right)
 -D_{\rm KL}(T_A\Vert P_A).
 \end{aligned}
 \qquad (1)
```

Then

```math
 \boxed{\displaystyle r\ \ge\ \sum_{A\in\mathcal F}p_A\exp(s_A).}
 \qquad (2)
```

No hypothesis beyond nonnegativity is used on larger intersections. The singles in (1) are **intersections of size one**, even for large rows. The last two terms account for variation *among disjoint columns*. For disjoint entries constant along each row both vanish. The first term may use the genuine mean on single hits even if some hit values exceed every disjoint value. One may also multiply the original matrix by any common nonnegative column weights before the test, recomputing all of (1).

For a finite menu indexed by $g$, apply (2) to each group. Extend the notation by $s_{Ag}=-\infty$ outside its row set. With $b_g$ factors for group $g$ the total charge satisfies

```math
 \sum_g b_g\ \ge\ \sum_A p_A\sum_g \exp(s_{Ag})
 \ \ge\ \sum_A p_A\exp(\max_g s_{Ag}).
 \qquad (3)
```

The middle expression retains overlap. An empty menu on a row gives zero contribution. For $L$ groups each using at most $b$ factors, the left side is at most $Lb$. This counts copies of factors in the test. It does not infer that different tests spend distinct inequalities of a physical lift.

## A scalar inequality in nats

Define $J(a,b)=a\ln(2a/(a+b))+b\ln(2b/(a+b))$, with zero terms set to zero and $J(0,0)=0$. This is nonnegative by binary relative entropy. For nonnegative $a,b,c,d$ with $ad=bc$,

```math
 J(a,b)+J(a,c)\ \ge\ (b+c-a-d)/2 .
 \qquad (4)
```

For $a=0$ use $\ln 2\ge1/2$. Otherwise divide by $a$ and put $t=b/a$, $u=c/a$, $j(t)=J(1,t)$. The right side becomes $(t-1)(1-u)/2$. It suffices by symmetry and nonnegativity to treat $0\le u\le1$. Set $y=(1-u)/2$. The binary log-sum inequality gives

```math
 j(t)\ \ge\ ty+\ln(2-e^y)
```

by comparing masses $(1,t)$ with probabilities $((2-e^y)/2,e^y/2)$. It remains to show $F(y)=j(1-2y)+y+\ln(2-e^y)\ge0$ on $[0,1/2]$. The value and first derivative at zero vanish. For $0\le y\lt1/2$,

```math
 F''(y)=\frac{2}{(1-2y)(1-y)}-\frac{2e^y}{(2-e^y)^2}\ge0.
```

Indeed $e^y\le v=(2+y)/(2-y)\lt2$ since the derivative of $\ln v$ is $4/(4-y^2)\ge1$. The function $(2-z)^2/z$ decreases up to two on the positive axis, and

```math
 (2-v)^2/v-(1-2y)(1-y)
 = y^2(2-3y+2y^2)/(4-y^2)\ge0 .
```

Use continuity at the right endpoint. This proves (4). Its factor $1/2$ cannot increase for this scalar statement. Take $a=1$, $b=1+x$, $c=1-x$, $d=1-x^2$ and let $x$ decrease to zero. Each $j(1\pm x)$ is $x^2/4+O(x^3)$.

## Disjoint sampling and the information charge

Let $W$ be $k$ independent fair selectors choosing the row or column side at each position, and $U$ another $k$ independent fair bits independent of $W$. Place $U_j$ on the chosen side and zero on the other. This base experiment has independent pairs $00,10,01$ with probabilities $1/2,1/4,1/4$ per coordinate. Its row law is $p$ and the conditional column law is exactly $P_A$.

Take **any** probability $\nu$ supported on the retained rows. Extend $N(A,B)=(\nu_A/p_A)M(A,B)$ by zero on other rows. This scaling applies also off the disjoint layer. The mean of $N$ in the base experiment is one. Reweight the joint law of $W,U$ by $N$ and call it $\mathbb P$. Under this law draw a factor index $K$ proportionally to its contribution in a decomposition of $N$ into $r$ nonnegative products, with null cases ignored. The law of $(A,B)$ is $\nu_A T_A(B)$. The relative entropy from the base on $(W,U)$ is

```math
 D_{\rm KL}(\nu\Vert p)+\sum_A\nu_A D_{\rm KL}(T_A\Vert P_A).
```

This follows directly by averaging $\ln N$ on positive mass. Thus $k\ln2-H(U\mid W)$ is this cost **minus** the relative entropy of the new selector marginal from the fair selectors. It is at most the displayed cost. Conditional subadditivity gives

```math
 \ln r+D_{\rm KL}(\nu\Vert p)+\sum_A\nu_A D_{\rm KL}(T_A\Vert P_A)
 \ \ge\ \sum_j\big(\ln2-H(U_j\mid W,K)\big).
 \qquad (5)
```

Here $I(U;K\mid W)\le\ln r$. No independence of the bits after reweighting is assumed.

Fix $j$ and $W$ off $j$. For a single product let $a,b,c,d$ be its averages over the other **base** bits with the pair at $j$ set to $00,10,01,11$ respectively. The last is hypothetical. The remaining bits are split into independent row and column sets by the fixed selectors. Consequently $ad=bc$. Given the other selectors, the unnormalized masses for this index and the row selector at $j$ are $a/4,b/4$ for the two bit values. For the column selector they are $a/4,c/4$. These are weights relative to the **base** probability of the other selectors. Their contribution to the entropy deficit in (5) is exactly $(J(a,b)+J(a,c))/4$.

Sum (4) over products and average over the other selectors with their base weights. Write $\mathbb E_{j,xy}$ for the base experiment on the other coordinates with pair $xy$ inserted. The right side of (5) is at least

```math
 \frac18\sum_j
  (\mathbb E_{j,10}N-\mathbb E_{j,11}N+
   \mathbb E_{j,01}N-\mathbb E_{j,00}N).
 \qquad (6)
```

For the first difference, rows containing $j$ receive weight $4p_A$ before row scaling. The disjoint mean is one after normalization. The second difference gives weight $4p_A/3$ to rows missing $j$. On such a row, if $m_1,m_0$ are the respective means of $M$ conditional on $j$ present or absent in $B$, then

```math
 m_1/3+2m_0/3=1,\qquad
 m_1-m_0=\tfrac92\left(T_A\{B:j\in B\}-\tfrac13\right).
```

Combining the differences and moving the column relative entropy to the right proves

```math
 \ln r+D_{\rm KL}(\nu\Vert p)\ \ge\ \sum_A \nu_A s_A .
 \qquad (7)
```

If the row set is nonempty, take $\nu_A$ proportional to $p_A\exp(s_A)$. Substitution cancels the mean score on both sides and proves (2). The empty family is immediate.

## Randomized selection

Let $G$ be a group drawn conditionally on the row with arbitrary probabilities supported on feasible choices. With $(A,G)$ so drawn, sample $B$ by $T_{AG}$ and draw the compatible selectors as under the base law given $A,B$. This is the same reweighting within each group as above. Average (5)–(7) by group, **retaining** the selector relative entropy that (5) dropped. With $p_W$ the original fair law and $\nu$ the marginal row law, this gives

```math
 \mathbb E\ln b_G+D_{\rm KL}(\nu\Vert p)+I(A;G)
 \ \ge\ \mathbb E s_{AG}+D_{\rm KL}(\mathbb P_W\Vert p_W)+I(W;G).
 \qquad (8)
```

For constant disjoint rows $B$ and $W$ are independent of $G$ given $A$, so the information price $I(A;G)-I(W;G)$ is exactly $I(A;G\mid W)$. It is at most $\ln L$ and need not pay for independent private randomization. In the general case (8) uses the actual group-dependent column laws. The unconditional price $I(A;G)$ is always safe after dropping the selector terms. For any finite menu, $\mathbb E\ln b_G+I(A;G)\le\ln(\sum_g b_g)$ by relative entropy against probabilities proportional to $b_g$. This recovers the count price. There is no free choice of the group as a function of both indices.

## Comparison

[Braun and Pokutta, ECCC TR13-056 revision 5, Theorems 4.1 and 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=11) supply the selector and product argument for the two prescribed levels. The [Lemmata treatment, CommonInfoSubmatrixUDISJ](https://lemmata.iol.berlin/common-information-unique-disjointness/) already prices arbitrary retained row and column sets at a fixed gap. The [earlier repair](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits/repair.md) at `08de8e0e83ea4a07980b7536e2396b2e87ec15d0` and [review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/information.md) at `101bed1895664ae761600546a7259a7725367672` handle varying gaps with missing mass or payment motion. The calculation here replaces the Hellinger step by (4), uses actual disjoint mass as a change of measure and optimizes the row distribution. It needs no external rank bound. Priority is open.
