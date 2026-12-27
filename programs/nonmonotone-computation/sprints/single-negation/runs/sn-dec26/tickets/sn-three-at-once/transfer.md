# A stronger success condition that does imply deletion

The [ordered pair law](ordered.md) makes the proposed tests unconditional. Here is a separate sufficient condition at a larger gain. At all sufficiently large lengths, suppose every supplied source has a common law with polynomial mean cost and success on every pivot and raw triple at least

```math
\frac12+\frac{12+\kappa}{\sqrt N}
\qquad (4)
```

for a fixed $`\kappa\gt0`$. Then every increasing one-NOT answer has a polynomial positive circuit. There is no restriction on the support. The converse is immediate by broadcasting the exact positive answer on every position. This comparison leaves an interval between the scales in (1) and (4).

## One larger source

Start with $n$ data bits and the source $`f(x)=H(x,\neg G(x))`$, cofactors $A,D$, joint binary price $B$ and continuation price $h$. Add $`m=2\ell+3`$ tag bits $v$ indexed by a set $R$, with $`\ell\ge2`$. Add **two** raw marker bits $`p_a,q_a`$ for each unordered pair $a$ in $R$. Thus

```math
N=n+m+2\binom m2=n+m^2 .
```

As in [the counted-input lift](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md#source), use positive controls. This time individual pairs have their own raw markers. They are also subject to the uniform hypothesis, though the proof needs only triples of tag positions.

```math
\begin{aligned}
K&=\bigvee_{a=\{i,j\}}(v_i\land v_j\land p_a),&
L&=\bigwedge_{a=\{i,j\}}(v_i\lor v_j\lor q_a),\\[0pt]
G'&=K\lor(G(x)\land L),&
H'(z)&=A(x)\lor K\lor(D(x)\land L\land z),\\[0pt]
H'(\neg G')&=A(x)\lor K\lor(f(x)\land L).
\end{aligned}
\qquad (5)
```

The last line follows by cases on $K,L$ and $`A\le D`$. It is increasing on the entire cube. Retain the guard cone, and duplicate the gates outside it at most twice for the cofactors. The binary price is at most $`2B+6\binom m2+6`$, including the controls and final combinations, with one additional NOT.

Write $`P_e`$ for the three pairs in a triple $e$, $`I_X`$ for all pairs meeting $X$ and use complements in the appropriate ground sets. With $`|X|=|C|=\ell`$, $`e\cap X=d\cap C=\varnothing`$, project by leaving $x$ unchanged and setting the following constants.

| Projection | $v$ | $p$ | $q$ |
|---|---|---|---|
| $`\lambda(X,e)`$ | $X$ | $`P_e`$ | $`\overline{I_X}`$ |
| $`\mu(C,d)`$ | $`\bar C`$ | $`I_C`$ | $`\overline{P_d}`$ |

Both projections have $`K=0,L=1`$ because no present pair has its first marker on and every absent pair has its second marker on. They take every seed pivot to a pivot with the same guard. At $`\lambda`$, the triple $e$ is absent and **any two insertions** in it force $`G'=1`$. At $`\mu`$, the triple $d$ is present and **any two deletions** in it force $`G'=0`$.

One cannot compare these projections for an identical triple. Instead let $X,C$ be disjoint, $`i\notin X\cup C`$, and take

```math
e=\{i\}\cup a,\quad a\in\binom C2,\qquad
d=\{i\}\cup b,\quad b\in\binom X2.
```

Then $`\lambda(X,e)\le\mu(C,d)`$. Indeed $`X\subseteq\bar C`$, $`P_e\subseteq I_C`$ and $`P_d\subseteq I_X`$. This order holds with no loss on any data coordinate.

## Two majorities and the overlap count

Fix $x$ and one positive vector on (5). Draw an ordered partition $`X,C,E`$ of $R$ uniformly with part sizes $`\ell,\ell,3`$. On the two projections $`\lambda(X,E),\mu(C,E)`$ let $U$ be the majority of the three signals in $E$ at the first projection and $W$ the majority of the **zeros** at the second. We claim

```math
\Pr[U=W=1]\le\frac{12}{\ell+2}.
\qquad (6)
```

If both majorities hold they have a common endpoint $i$. For this endpoint define two graphs.

* With $X,i$ fixed, on $`R\setminus(X\cup\{i\})`$ mark a pair $a$ if signal $i$ is one at $`\lambda(X,\{i\}\cup a)`$.
* With $C,i$ fixed, on $`R\setminus(C\cup\{i\})`$ mark a pair $b$ if signal $i$ is zero at $`\mu(C,\{i\}\cup b)`$.

By the cross order just proved, a marked first pair inside $C$ and a marked second pair inside $X$ cannot coexist. For a common endpoint the edge $`E\setminus\{i\}`$ is marked in both graphs. Thus in at least one graph it is marked and its complement contains no marked edge.

To count the first alternative, pick $i$ uniformly in $E$ after sampling the partition. Conditional on $X,i$, the remaining two members of $E$ are a uniform pair on $`\ell+2`$ vertices in the first graph, which is already fixed. The acceptable marked pairs intersect every marked pair. They form a pairwise intersecting family, so there are at most $`\ell+1`$ of them. If they have a common vertex this is a star bound. Otherwise two meeting edges and an edge avoiding their common vertex force a triangle and no fourth edge can meet all three. Hence the probability is at most $`2/(\ell+2)`$. The same bound holds for the second alternative by conditioning on $C,i$. Taking the union and allowing any of the three endpoints gives (6). The argument requires no independence between the two majorities.

## Predicting on the seed

Draw the vector independently of the partition. Output $U$ with probability one half and $`1-W`$ otherwise. Both outputs use a **positive majority of signals** on one fixed projection. If the vector law succeeds with probability at least $p$ per required test, then $`\mathbb E U\ge p`$ at a low seed pivot by the forced insertions. At a high seed pivot $`\mathbb E W\ge p`$ by the forced deletions. On either kind of pivot $`\mathbb E U+\mathbb E W\le1+12/(\ell+2)`$ by (6). Thus this predictor is right at each individual seed pivot with probability at least

```math
p-\frac{6}{\ell+2}=p-\frac{12}{m+1}.
\qquad (7)
```

Use any odd $m$ tending to infinity polynomially in $`n+B+1`$ with $`n=o(m^2)`$, for example the smallest odd integer at least $`n+B+7`$. Then $`\sqrt N/(m+1)\to1`$. With (4) the advantage over one half is at least $`\gamma=\kappa/(2\sqrt N)`$ eventually. This exact length choice matters because the $`m(m-1)`$ marker inputs count.

If the mean vector price on (5) is $u$, the predictor costs at most $`u+4`$ in mean, with projection wires and constants free. A majority of three uses $`(a\land b)\lor((a\lor b)\land c)`$. Take $`J=\lceil(n+1)/\gamma^2\rceil`$ independent predictors. As in [the original amplification](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#exact-extraction-at-vanishing-excess), [Hoeffding's inequality, Theorem 1](https://doi.org/10.1080/01621459.1963.10500830) gives probability at most $`2^n e^{-2J\gamma^2}\lt1/2`$ of any seed pivot having at least half the predictors wrong. Markov gives probability at most one half of price above $`2J(u+4)`$. Fix a list avoiding both failures. Compute strict majority by positive prefix thresholds, updating each rank by OR with the AND of the new bit and the preceding rank. All ranks at all steps cost at most $`J(J+1)`$ binary gates. Broadcast this single decision to all uses in $H$. Off the pivotal set either bit works, so

```math
S_0(f)\le h+2J(u+4)+J(J+1).
\qquad (8)
```

This is polynomial in the original length and binary size. Finite exceptional lengths have bounded positive DNF cost. No implication at the smaller gain in the assignment follows from (7).
