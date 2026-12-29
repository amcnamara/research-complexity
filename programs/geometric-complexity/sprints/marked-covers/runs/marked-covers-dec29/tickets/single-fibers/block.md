# A two-strand insertion with a binary choice

Let $C$ be the fifteen double transpositions on five sheets. Work on downward strands with geometric meridians based in front. The positive generator $R_i$ moves the right strand over the left. On adjacent labels it acts by $R(u,v)=(v,v^{-1}uv)$. Multiply paths in travel order and compose permutations rightmost first. Each underpass appends the over-label to the power of the crossing sign to the transport on the **physical** under-strand. Thus a path multiplier $p$ takes label $u$ to $p^{-1}up$. We use uncorrected multipliers and account for writhe separately.

On three adjacent strands use the braid in downward order

```math
                   G=R_2^{-4} R_1^6 R_2^5 R_1^{-6}.
```

Match output three to input three by a return with identity transport. More precisely, impose equality of the two labels, and when following a path continue from that output to that input. The permutation interchanges positions two and three. Consequently the remaining paths go from input one to output one, and from input two to output three, then input three to output two.

**Lemma.** For incoming $(x,y,z)\in C^3$ and fixed $(x,y)$, exactly the following $z$ close.

* There is always the choice $z=y$.
* If $xy$ has order five there is one more choice $z=Z(x,y)$. It is the unique element of $C$ distinct from $y$ that commutes with $y$ and whose product with $x$ has order five.

In every closing case the outputs are $(x,y,z)$, the multipliers of the two continued paths are $(1,y)$ and the contribution to the writhe is $1$. In particular the second choice changes neither the outgoing labels nor the multipliers.

## Why the last strand closes

For involutions $u,v$ put $r=uv$. For any signed integer $j$,

```math
                 R^j(u,v)=(u r^j,u r^{j+1}).
```

Indeed $u$ inverts $r$ by conjugation. The displayed pairs consist of involutions with product $r$ and one step advances $j$ by one. Write $o(g)$ for order. In $A_5$ the possibilities are $1,2,3,5$. Apply the formula first to $R_2^{-4}$. The new right pair is

```math
(q,c)=\begin{cases}
(y,z)&o(yz)\in\{1,2\},\\[0pt]
(yzy,y)&o(yz)=3,\\[0pt]
(z,zyz)&o(yz)=5.
\end{cases}
```

After $R_1^6$ the second label $b$ equals $q$ except when $o(xq)=5$, when $b=qxq$. After $R_2^5$ the third label equals $c$ for $`o(bc)\in\{1,5\}`$, and $b$ otherwise. The final $R_1^{-6}$ leaves that third label alone.

If $o(yz)=3$, then $c=y\ne z$, so closure would need $b=z$. But $qz=(yz)^2$ has order three. If $b=q$ it cannot be $z$, and if $b\ne q$ then $qb=xq$ has order five. If $o(yz)=5$, then again $c\ne z$ and $b=z$ would be necessary. In that case $bc=yz$ has order five, so the actual third output is $c$, a contradiction. This excludes both noncommuting cases.

We now have $q=y$ and $c=z$. Closure is equivalent to $`o(bz)\in\{1,5\}`$, since $b=z$ would already give order one. This also says that the five middle crossings fix the ordered pair of labels. For $b=y$ only $z=y$ works. For $o(xy)=5$ we have $b=yxy$ and $o(bz)=o(xz)$ by conjugating with $y$. The choice $z=y$ works. To see uniqueness of the other choice, view a double transposition as a matching of two edges. The centralizer of $y$ in $A_5$ is the Klein four on its four moved letters. The two other matchings there partition the four edges omitted by $y$. The matching $x$ must move the fixed letter of $y$ and have exactly one edge on the remaining four, absent from $y$. Indeed two distinct matchings on the same four commute, and sharing an edge with different fixed letters yields product of order three. For different fixed letters and no shared edge their union is a path on five vertices, whose alternating matchings multiply to a five-cycle. Exactly one of the two other matchings avoids the edge of $x$. This proves the claim about $Z$.

## Why the framing is unchanged after correction

First $y,z$ commute in every closing case, so $R_2^{-4}$ has trivial path multipliers. Each physical strand goes under twice against the same other involution. Next the middle $R_2^5$ returns its labels $b,z$ in position. Thus $R_1^{-6}$ undoes the label update of $R_1^6$, proving all three output assertions.

Put $r=bz$, so $r^5=1$. In the five positive crossings the strand entering at $b$ goes under at steps one, three and five. The strand entering at $z$ goes under at two and four. Their respective multipliers are

```math
        U=(br)(br^3)(br^5)=br^3,\qquad
        V=(br^2)(br^4)=r^2,\qquad UV=b.
```

This product is in the order prescribed by the return. If the second path has multiplier $p$ through $R_1^6$, then $b=p^{-1}yp$. Transport through the final inverse block is $p^{-1}$, since the middle block restores the labels in position. Hence the continued path has multiplier $pUVp^{-1}=y$. The first path just has mutually inverse contributions. All three strands point down at these crossings, giving writhe $-4+6+5-6=1$. The single extra $y$ on the second path is exactly the factor canceled by one positive unit of framing when the two paths are part of one knot.

## Formal check of the finite local statement

[Return.lean](Return.lean) computes on actual five-entry permutation rows. It lists the fifteen double transpositions and carries a strand's input position, label and ordered multiplier through all $21$ crossings. Negative crossings exchange the roles of over and under. Over-labels are involutions throughout. Filtering by just the last label, the returned table also tests both through outputs, the permutation of origins, and both multipliers in physical order.

Simultaneous conjugation is transitive on ordered pairs in $C$ with each given product order. The equal pair is immediate. For order two the union is a four-cycle, for order three a shared edge and a two-edge path, and for order five a four-edge path. In each case a color-preserving graph isomorphism gives a simultaneous relabeling. This proves the sufficiency of these four rows, with $x=(12)(34)$.

| $o(xy)$ | $y$ | Closing $z$ |
|---|---|---|
| $1$ | $(12)(34)$ | $y$ |
| $2$ | $(13)(24)$ | $y$ |
| $3$ | $(12)(35)$ | $y$ |
| $5$ | $(13)(25)$ | $y$ and $(15)(23)$ |

On the last row $Zy=yZ=(12)(35)$. From the repository root run the following command with the ticket directory in `d`.

```sh
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/Return.lean"
```

Pinned Lean 4.19.0 reports no axioms for `equal`, `commuting`, `orderThree`, `orderFive` or `difference`. The number of input pair orbits, the interpretation of the five entries as permutations, the diagram conventions, the repeated construction and the passage to knots and covers are hand arguments. The Lean proof uses kernel reduction on the listed inputs.
