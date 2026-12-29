# Fixed reservations on a graph partitioned into triangles

This step takes the [nine-party lemma](wedge.md) to arbitrary degree. It gives fractional routing with a **uniform** saving and with all choices confined to bounded neighbourhoods. The radius may depend on degree. The saving does not.

Take a loop-free $D$-regular multigraph $G$ with a partition of its edges into triangles. At each vertex $i$ there is one moving site $`C_i`$ and two anchors $`A_i^\pm`$. Start with demand $1/2$ between the anchors of each site, and $1/D$ between moving sites on each edge. Thus total demand is one per vertex. A single placement of $`C_i`$ must work for **all** its incidences.

Let $j,k$ be independent uniform neighbours of $i$, sampling individual edge occurrences with replacement. Write $`E_i`$ for this expectation or its one-neighbour version. Split demand among the ordered walks $j,i,k$ by taking one copy of the nine-party demand, scaled by $`1/D^2`$, for each walk at each center. Indeed each moving edge receives four contributions of $1/(4D)$ in total from the two ends and both neighbour slots. Each anchor pair gets $1/6$ from each of the three roles, by regularity. Use distinct formal parties before any identifications. Repeated roles can later be placed together.

Here and below two classes of replicas of the whole construction have equal weights. We pay their **average** per copy. In each class allow any supply vectors $`c_{ijk}`$ satisfying the first property of the lemma, prior to scaling by $`1/D^2`$. The two classes need not use the same vectors. We will apply this also to arithmetic means of the vectors over many replicas in a class.

## Center calculation

Use a pseudometric $P$ on the anchors at $i$ and its neighbours. Use the notation of the lemma with indices $0,1,2$ replaced by $i,j,k$. When $j=k$ price the two slots using the same pair of anchors, with independent switches in $R$. Define

```math
\begin{aligned}
 Y_i&=E_i x_j,&
 M_i&=E_i\min(x_i,x_j),&
 V_i&=E_i|x_j-x_k|,\\[0pt]
 h_i&=E_i b_{ij},&
 B_i&=E_i S=(x_i+2Y_i)/6+\tfrac12 E_i Q_{ij},&
 U_i&=E_i Q_{jk}.
\end{aligned}
```

Fix $`\eta=1/256`$, $`\gamma=1/16`$ and use the lemma for sufficiently small rational $`\delta\gt0`$. Allow a bias parameter $`-2\le t_i\le2`$. The following are linear functions of $P$ for fixed choices.

```math
\begin{aligned}
 F_i(P,t_i)&= E_i (c_{ijk}\cdot R(P))+\tfrac\delta2 t_i h_i,\\[0pt]
 W_i(P)&=(1+\eta\delta)B_i+\delta\big(U_i-(x_i+Y_i)/2\big).
\end{aligned}
```

For each price,

```math
           \min_{t_i} F_i(P,t_i)
           \le W_i(P)-\gamma\delta(M_i+V_i).
           \qquad (4)
```

In fact $`E_i z=x_i/2-h_i^2/(2x_i)`$ by independence. Since $`0\le z\le x_i`$,

```math
 E_i\min(z,x_j)
 \ge E_i\big[(z/x_i)\min(x_i,x_j)\big]
 \ge \tfrac12 M_i-\tfrac12 |h_i|.
```

For the second inequality condition on $j$ and use $`|b_{ij}|\le x_i`$. At $`x_i=0`$ take both bounds by continuity. Substituting into (1) gives (4) since minimizing the bias contributes $`-\delta |h_i|`$ and $`h_i^2/x_i\le |h_i|`$.

## Using a single choice at every price

The two classes turn (4) into routings. Write $j'$ for the other neighbour paired with occurrence $j$ by the triangle at $i$. Then

```math
        V_i\ge\tfrac12 E_i |x_j-x_{j'}|.
```

Indeed insert an independent $`x_k`$ between these two values and use that the pairing is a bijection.

* In the first class, choose $`t_i`$ and one $`a_{ij}\in[0,1]`$ per oriented incidence, so simultaneously at **all** prices
```math
 F_i(P,t_i)\le W_i(P)-\gamma\delta E_i\big(a_{ij} x_i+(1-a_{ij})x_j\big).
 \qquad (5)
```
  This follows by minimax. For each price we can choose the lesser end on each incidence and use (4). Move the charge to the left. The expression is affine in the joint choices and linear in prices, and we can normalize prices by the sum of all unordered distances.

* In the second class, for each paired occurrence $j,j'$ at $i$ take $`s_{ij}=1-2a_{jj'}`$, using that **oriented** edge occurrence of its triangle from the first class. Choose a fresh $`t_i`$ so simultaneously at all prices
```math
 F_i(P,t_i)\le W_i(P)-\tfrac12\gamma\delta E_i\big(s_{ij}(x_j-x_{j'})\big).
 \qquad (6)
```
  This follows by the same minimax argument from (4) and the pairing inequality for any prescribed signs in $[-1,1]$. In (6) use the second class's vectors.

The left sides are prices of nonnegative linearized loads. Indeed $`E_i (c_{ijk}\cdot R)`$ is nonnegative on each physical pair. On each ordered incidence its baseline contribution to each of the four anchor-to-anchor pairs of the incident edge is $1/(8D)$ from the two neighbour roles. The perturbation there from the bias is at most $`\delta/(2D)`$ in magnitude. The corresponding demand terms of $c$ are within $`H\delta`$ of $1/4$. The right sides have nonnegative coefficients too, since the small corrections to individual anchor-pair capacities have the positive terms $`(x_i+2Y_i)/6`$ available. Take $`\delta`$ small independently of $D$ throughout.

Thus (5) and (6) give fractional routings within the respective right sides on the anchors of that center and its neighbours alone. Here is the duality in detail. The set of loads obtained by splitting prescribed nonnegative demands among simple paths in the complete graph is compact convex. Adding the nonnegative orthant gives a closed convex set. A capacity vector outside it is separated by nonnegative tolls. Under these tolls the minimum cost is the demand priced at shortest-path distances, which are a pseudometric. Capacity cost cannot increase on replacing tolls by those distances. Thus the displayed price inequalities exclude a separating toll. For rational inputs one may take rational choices and routings, since the inequalities for all normalized prices need only be tested at finitely many rational extreme points. All computations of choices here can be made by finite local tables when the supplied vectors come from fixed finite alphabets.

## Total capacity and the correction for simultaneous moves

Sum over centers and average the two right sides. For each oriented edge, the two charges in (5) and (6) combine by

```math
      a x+(1-a)y+\tfrac12(1-2a)(x-y)=(x+y)/2.
```

Every oriented edge occurs once in this correspondence. By regularity the resulting capacity price is

```math
 (1+\eta\delta)\sum_i B_i+
       \delta\sum_i\big(U_i-(1+\gamma/2)x_i\big).
 \qquad (7)
```

The combination is **coefficient by coefficient**, independent of all terms and choices. Use these capacities even when two sites will be co-located. In the four contributions of $`Q_{jj}`$ keep the two same-anchor pairs as formal loops of price zero. Summing the coefficients including those loops gives
$`1-(\gamma/2-\eta)\delta`$ per vertex. Each anchor gets this same incident width, counting a loop twice. Indeed every position occurs with equal weight in all three roles, the two signs equally often, and there are two anchors per vertex.

It remains to justify the linearization. In each class choose switches independently at the vertices, with probability $`(1+\delta t_i)/2`$ of $+$ at $i$. The expectation serves to prescribe fractions. It supplies no random input to the resulting tensor. On a moving edge the four baseline pair probabilities for signs $`a,b\in\{-1,1\}`$ are

```math
          \tfrac14(1+a\delta t_i)(1+b\delta t_j).
```

Summed over all centers, the first-order terms are exactly the bias terms in the $`F_i`$. For each edge of weight $1/D$ its $i$ end contributes $`\delta t_i b_{ij}/(2D)`$ and likewise at $j$. This uses one bias per **whole vertex** and the total baseline over all walks. The quadratic remainder has absolute value at most $`\delta^2`$ per pair probability. Changing probabilities on the difference $c-u$ contributes at most a constant times $`H\delta^2`$ per pair per walk before scaling. This uses the linear dependence on each of at most two switch probabilities. When $j=k$, making their switches identical merely removes off-diagonal traffic on the pair $`C_j,C_k`$ in the two formal neighbour slots. This pair has nonnegative supply and zero baseline. The other pair marginals are unchanged.

Consequently actual expected loads on each distinct physical pair are bounded by the sum of the linearized loads plus direct extra reservations of $`J\delta^2`$ on **each of the fifteen anchor pairs per walk** before scaling, for a fixed integer $J$ depending only on $H$. For instance $`J=1000(1+\lceil H\rceil)`$ suffices by summing over the 36 possible supply pairs. The attribution of first-order terms to centers may change, so use the union of the routings in each class. A smaller actual load may use any subflow of a flow between the same two physical sites. Distributing a load among the routes for its physical pair involves only centers containing that pair. Local traffic can always be absorbed. The extra reservation is regular with total $`15J\delta^2`$ per vertex including loops.

Fix $`\delta`$ so small that $`15J\delta^2\lt(\gamma/2-\eta)\delta/4`$, in addition to the previous requirements. This leaves a strictly positive constant saving independent of degree, including room for rounding and passing selectors. All dependencies thus far are local. A choice in the second class needs only the first-class choices at neighbours. The common capacities (7) are fixed even before any supply term is known.

This proves the fractional part. The rows of the eventual single network must also implement the selectors, realize the placement fractions for all walks at once, and absorb the remaining overhead. None of these is charged by treating a variable topology as fixed.

## Arithmetic check

[Charge.lean](Charge.lean) checks the average lower bound for $`\min(z,x_j)`$ on an arbitrary nonempty list of incident prices after clearing denominators, and the oriented-edge cancellation with the denominator of $a$ cleared. In `average` use $`x=x_i`$, $`y=x_j`$ and $t$ equal to the absolute value of the sum of the $`b_{ij}`$. For $`x\gt0`$ divide the displayed Lean inequality by $`2x^2D^2`$. Rational prices suffice, or use continuity. The geometric inequality, minimax, routing duality, incidence accounting and error estimates remain hand arguments.
