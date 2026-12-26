# The cost of a total extension and of a promise

Use exact nonuniform single-output DAGs with binary AND and OR, unary NOT, all gates charged once, free wires, constants and fan-out. The output is increasing on the full cube unless a promise is explicitly specified. Depth and redesign are unrestricted. Write $`S_j(f)`$ for the minimum size with at most $j$ NOTs, and

```math
W(s)=\max_{S_1(f)\le s}S_0(f),\qquad
M(s)=\max_{S_{\rm maj}(f)\le s}S_0(f).
```

Both range over all lengths and total increasing bits. In $`S_{\rm maj}`$ the only permitted NOT is on unweighted majority of **all** raw bits, with ties accepted. Charge the threshold circuit. With no NOT the condition is vacuous. Remove dead gates and ignored raw bits in an ordinary one-NOT source. A connected DAG of size $s$ reads at most $`s+1`$ bits by counting incoming wires. Ignored bits can always be restored after a redesign. The maxima are finite. Start from a source of size $s$ using the NOT, with positive guard $G$. Freeze its output at all uses to zero and one, obtaining positive $`A\le B`$ of at most $`s-1`$ gates each. Then

```math
f=A\lor(B\land\neg G),\qquad S=\{x:A(x)=0,\ B(x)=1\}.
```

Sharing among $`A,B,G`$ is allowed in the source. On $S$ the answer is $`\neg G`$, elsewhere the two branches agree.

## Charging the calls

Suppose positive processing with $a$ ordinary binary gates computes $f$ using $q$ single-output calls on encoded words. Each call is total increasing on its entire port cube and comes with its **own** majority source of size at most $u$, including every gate for its threshold and its private branch computations. The input maps and the final combination are included in $a$. Calls can use any earlier results. Replace them in order by **any** optimal positive realizations, wiring the outputs exactly as before. Then

```math
S_0(f)\le a+qM(u). \qquad (10)
```

All extra raw arguments must be supplied by positive processing, original inputs, constants or earlier outputs. No promise is made to the replacement. If a call uses the NOT on $r$ inputs, its majority needs at least $`r-1`$ binary gates, so $`r\le u`$. Positive-only calls can just be inlined. Thus a polynomial construction of this kind for all sources would suffice with exponent one on $M$. The [lower bound](proof.md) excludes this strategy for common templates using only the two branch evaluations, even if all their positive wiring is free. It leaves open constructions inspecting the individual branch DAGs or exploiting a particular positive rewrite.

## One promised call suffices

For clarity let $`M_{\rm code}(t)`$ use a systematic positive encoding $`E(x)=(x,e(x))`$ and a majority source $J$ promised increasing only on the code. Charge at most $t$ gates for the encoder and source **together**, and at most $t$ encoded bits. Measure the least size of a positive circuit on those bits agreeing there, with no constraint elsewhere besides positivity. Take the worst such cost. Then, for $`p(s)=20(s+2)^2`$,

```math
M_{\rm code}(s)\le W(s)\le s+M_{\rm code}(p(s)).
\qquad (11)
```

Indeed $`J\circ E`$ has at most one NOT and is increasing on the original cube. Apply $W$ and use the systematic inputs to answer on codewords. Conversely, on the $`n\le s+1`$ used bits take

```math
E(x)=(x,G(x)^{n+1}),\qquad
J(x,z)=A(x)\lor\big(B(x)\land\neg[|x|+|z|\ge n+1]\big).
```

Here the power denotes repetition on wires. The $`2n+1`$ independent ports include all copies. On the code majority equals $G$. Compute $G$ once for at most $s$ gates. Charge $`2(2n+1)^2`$ for majority by a prefix table, two frozen copies and three final gates. This fits $p(s)$. Postcomposing any positive solution on the code with $E$ recovers $f$. The positive-only case uses the identity, or satisfies the right side directly. This also gives a single common **promised** call using one site for both replies and no access to internal gates. For example $`A=0,B=G=x`$ on one bit gives constant zero on the code, but $J$ falls from one to zero between $`(1,0,0)`$ and $`(1,1,0)`$.

## Every total completion on that code already pays for a positive rewrite

Let $`K(x,z)`$ be an arbitrary total increasing bit agreeing with $f$ on this code. Give it **any** majority source of size $t$ with positive frozen outputs $`L\le U`$, so $K$ uses $U$ below majority. Then

```math
f(x)= L(E(x))\lor U(x,0^{n+1}),\qquad
S_0(f)\le s+2t+1. \qquad (12)
```

The first disjunct is below the true value. The second is the actual value of $K$ at a low word below $`E(x)`$. It too is safe by total monotonicity. When the code is low the second term is exact, when high the first is exact. If no NOT occurs take both frozen outputs equal. Conversely a positive circuit for $f$ ignoring all $z$ is one possible total extension. This proves a cost equivalence for **the cheapest completion under arbitrary redesign** on these ports. Simply guessing a cheap extension at this code thus asks for essentially the positive rewrite itself.

More generally, for any positive encoding $E$ suppose its low images are covered by $b$ fixed supports of size below the majority threshold. Replace the second disjunct by the OR of $`U(E(x)\cap C)`$ over these supports $C$. Every term is safe and at least one is exact on each low image. Dually, if each high image contains one of $b$ designated high supports, use $`U(E(x))`$ AND the conjunction of $`L(E(x)\cup C)`$. Each version costs at most $`(b+1)t+b`$ beyond the encoder. Intersections and unions with fixed sets only rewire inputs. More generally still, any known list of positive maps to low words below the code, one attaining each low image, works with their joint cost added, and likewise dually. Calls satisfying either condition can all be eliminated in (10) with these costs in place of $M(u)$. The statements charge the low or high covers for the **actual** images including earlier outputs.

## A positive result for different thresholds on different parts of the input

Suppose there are positive maps $`P_1,\ldots,P_a`$ and $`Q_1,\ldots,Q_b`$ of joint cost $v$, with $`a,b\ge1`$. Require

* every true point of $S$ passes some $`P_i`$, and every false point of $S$ fails some $`Q_j`$,
* on the part of $S$ passing $`P_i`$ and failing $`Q_j`$, the guard $G$ agrees with a nonnegative integer threshold $`T_{ij}(x)=[\sum_l w_l x_l\ge t]`$ with total weight at most $L$, for every pair $i,j$.

Weights and cutoff can depend on the pair. All maps can depend on the instance and share raw inputs with the branches. The threshold agreement need only hold in the stated region. No assumption on changing the composition of thresholds outside that region is needed. With $`r=2((n+1)L+n)`$, put $`u=2r^2+4r+2s+v+5`$. Then

```math
S_0(f)\le 2s+ab(1+M(u)). \qquad (13)
```

For each pair use the target

```math
f_{ij}=Q_j\lor(P_i\land f)
= Q_j\lor\left(P_i\land\left(A\lor(B\land\neg T_{ij})\right)\right).
```

The first expression proves total monotonicity on the original cube. The second follows from agreement where the switch matters. The recovery is

```math
f=A\lor\left(B\land\bigvee_i\bigwedge_j f_{ij}\right).
```

Off $S$ the branches suffice. A true point on $S$ has a whole accepting row. A false point there has a whole rejecting column. In addition to the $ab$ positive substitutes, use two frozen copies and $`(ab-1)+2`$ gates. To prove (13) it remains to implement each call with **all** its raw ports counted and with no exceptional inputs.

### Making one integer threshold into a full majority

This step specializes the [projection decoder](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/transfer.md#when-can-the-guard-itself-be-recovered). Constant thresholds require no NOT. For a nonconstant threshold let $`L'=\sum_l w_l`$, $`1\le t\le L'`$, $`R=(n+1)L'+n`$. Label $`2R\le r`$ raw ports by a projection $D$.

1. Give coordinate $l$ exactly $`(n+1)w_l+1`$ ports, including one even at zero weight.
2. Among the remaining $R$ ports set $`R-(n+1)t`$ to one, the rest to zero.

The majority $C$ on all ports agrees with the threshold on $`D(x)`$ since $`0\le |x|\le n`$. For arbitrary independent ports $y$, let $`l_i`$ test that all ports for variable $i$ and all constant-one ports are present. Let $`u_i`$ test whether any port for $i$ or any constant-zero port is present. Set

```math
z_i=l_i\lor(C(y)\land u_i).
```

This is positive, with $`l_i\le u_i`$ and $`z(D(x))=x`$. If $C$ is false then $z$ is zero when a required one is missing, and otherwise $`D(z)\le y`$. Either way $`T_{ij}(z)=0`$. If $C$ is true then $z$ is all ones when a forbidden one is present, and otherwise $`D(z)\ge y`$. Thus $`T_{ij}(z)=C(y)`$ everywhere.

Use $z$ for **every** original input and $`\neg C(y)`$ for the complemented test. The result is $`f_{ij}(z)`$ on every word, hence total increasing. Compute $C$ once for at most $`2r^2`$ gates. Sharing the constant groups and aggregating each variable group with AND and OR takes at most $`2r`$ gates before combining with constants. The two constant combinations and two final operations cost at most $`4n\le 2r`$ more. Charge the two frozen copies, the masks, a NOT and four binary gates. This fits $u$. A positive replacement receives $`D(x)`$ by wiring only. This proves (13).

### A test with no single threshold on the sensitive set

Take any majority-guard source $`(A_0,B_0,T)`$ having both kinds of sensitive points $`x^-,x^+`$ with $`T(x^-)=0,T(x^+)=1`$. With two selectors $`p,q`$ and two data blocks $`x,y`$, use

```math
\begin{aligned}
G &= (p\land T(x))\lor(q\land T(y)),\\[0pt]
A &= (p\land q)\lor(p\land A_0(x))\lor(q\land A_0(y)),\\[0pt]
B &= (p\land q)\lor(p\land B_0(x))\lor(q\land B_0(y)).
\end{aligned}
```

The output uses the same positive combination of the two original answers as the branches use of their copies. On $S$ exactly one selector is high. Use the two selectors as $P$ and the sole $Q$ equal to zero. No affine threshold agrees on all of $S$. The two high words $`(1,0,x^+,x^-)`$ and $`(0,1,x^-,x^+)`$ have the same coordinate sum as the two low words obtained by exchanging the data blocks in both. This contradicts strict rejection of both low words. Fixing $`(p,q)=(1,0)`$ recovers the original problem. Consequently the covered family includes the [earlier near-square majority price](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md) under its sparse matching premise. Both kinds of sensitive points must exist on its expensive examples, since otherwise a frozen branch alone suffices. Duplication costs only a constant factor here.

**First missing condition.** For an arbitrary shared guard there is no proof of polynomial bounds on $`a,b,v,L`$ in (13). The common-access obstruction prevents finding such covers by a common polynomial template using only the two branch evaluations and fixed projected thresholds. The example does not establish this obstruction by itself.
