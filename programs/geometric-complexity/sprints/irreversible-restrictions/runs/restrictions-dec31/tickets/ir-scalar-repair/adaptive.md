# When restoring individual comparisons is allowed

**Author obstruction on one supplied parent.** Use the [all-price model and fixed-output repair operation](slice.md#precise-operation). Write $n=m-k$, $`p=\lfloor n/2\rfloor`$, and reserve a singleton of $y$ for $L$, the positive part of its raw price. Use the other $d=n-p-1$ bits of $y$ as the group in [(38)–(39)](slice.md#local-lower-bound). Choose the spanning list $`0,e_1,\ldots,e_p`$ once. The single projection is the ordinary coordinate projection for every member, including all retained pair prices.

There is a graph of cost $`G(m)+K`$ with $`K=O(m^2)`$. Every selected sublist and even the following adaptive changes obey a dichotomy.

1. For each probe one may omit **any** of its strict substitutions, retaining the ordinary hinges there, provided the resulting individual computation still gives the full child scalar at all prices. This includes omissions justified only after other omissions. No agreement of the internal readings with the original derivative is required.
2. Use (36) with the remaining owners. After the sublist has been chosen, one may additionally restore the ordinary hinge at **any set of whole gates**, paying for each as a surviving comparison. Run on the resulting inputs. Let $Q$ count the remaining single-hit deletions.

Either $`Q=O(m\log m)`$ or **any final scalar repair** costs at least $`G(d)=\Omega(m^2\log m)`$ additional maxima. This exceeds even the largest possible $`Q=O(m^2)`$. In particular every $`Q=\Omega(m^2/\log m)`$ falls into the second case. If all ordinary owners are used and $s$ of the unit weights are selected, exactly $`2s(n-s)`$ single hits come from a designated set of edge comparisons. No sublist or restoration is chosen as a function of the child price.

## A common change of prices

We first map every probe to zero before a single minimum graph. All formulas here are applied to **actual parent prices**. They preserve the maximum at every real price, independently of the list. None of these operations reads prices within the $d$-bit group. We use $`H(v)=\max(v,0)`$ and write minima by negation.

### Remove a dominated register bit at the probes

For a bit with unary price $a$ and incident pair prices $`b_i`$ put $`b_i^+=H(b_i)`$, $`b_i^-=b_i^+-b_i`$ and

```math
 D=H(a+\sum_i b_i^+),\qquad c_i^\pm=\min(b_i^\pm,D),\qquad
 a'=D-\sum_i c_i^+,\qquad b_i'=c_i^+-c_i^- .
```

Replace only these coefficients. For any fixed remaining word the best bit contribution is the positive part of $`a+\sum b_i^+`$ minus the adverse terms **inside** the positive part. The adverse term is $`b_i^+`$ for a zero neighbor and $`b_i^-`$ for a one. Clipping the initial sum at zero and then each adverse term at $D$ preserves this value. Indeed if any term exceeds $D$ the two answers are zero, and otherwise the clipping of terms is immaterial. This costs $3m-2$ maxima. It is the one-bit identity of [the opening cone proof](../ir-eliminate/cone.md) at `e1919659d1befee4672c0a21efc15b8715b75c21`, with cap $D$.

Apply this first to each register bit $`z_l`$ for $`l\ge1`$ in order. Reserve $`z=z_0`$ for later. At each square price move the high register singleton prices slightly more negative. Each such bit then has strictly negative best field, since $`-4^l+2^{l+1}\le0`$ for $`l\ge1`$, there is at most one unit weight, and all register-register interactions are negative. Removing incident high-bit prices leaves this property at the remaining steps. These changes preserve the original face. Thus every high register row vanishes after the changes on a relative neighborhood of the perturbed price.

### Move prices on edges touching the first group

Let $E$ be the set of retained pairs with at least one endpoint among the $p$ bits of $x$. Then $`|E|=pn-p(p+1)/2`$. Write $`a,b_i`$ for the current singleton and incident prices of $z$. The index $i$ in these fields includes **all** neighbors, even the other register bits. For each candidate center $j$ among the $x$ bits set

```math
 M_j^0=-a-\sum_{i\ne j}H(b_i),\qquad
 M_j^1=a+b_j-\sum_{i\ne j}H(-b_i),\qquad
 M_j=\min(M_j^0,M_j^1).
```

The sums omit $z$ as well. For $`x_j=0`$ the field for turning on $z$ is at most $`-M_j^0`$. For $`x_j=1`$ it is at least $`M_j^1`$. Compute two positive parts per edge, with shared intervening operations,

```math
\begin{aligned}
 f_e&=H(-w_e-L),\qquad P=\sum_{e\in E} f_e,\qquad P_j=\sum_{e\not\ni j}f_e,\\[0pt]
 D_0&=\min\left(P,\min_j\max(P_j,2P-M_j)\right),\qquad D_1=H(D_0),\\[0pt]
 r_e&=H(f_e-D_1-L),\qquad X=\sum_{e\in E}(f_e+r_e).              \qquad (42)
\end{aligned}
```

The extra hinge at $`D_0`$ is counted. It will keep the threshold nonnegative even on changed inputs. Add to the score the following quadratic, by free coefficient changes. In this display $`u_i`$ denotes a retained **bit**.

```math
              \sum_{e=\{i,h\}\in E}r_e(z-u_i)(z-u_h).              \qquad (43)
```

For bits the product is zero or one. Suppose some amount moves. Then $`D_0=D_1\lt P`$ and a minimizing $j$ has $`P_j\le D_0`$ and $`M_j\ge2P-D_0\gt P`$. Every moving edge is incident to $j$, since otherwise $`f_e\le P_j`$. Setting $`z=x_j`$ wins conditionally by more than $P$ on every fixed remaining word. The added term vanishes at that setting, and its total is at most $P$ at the other setting. Hence this shift preserves the maximum for all prices.

### Finish the change of prices

Recompute $`M_j^0,M_j^1`$ on the shifted prices, using fresh positive parts of the current $`b_i`$. Set

```math
 U_j=\min(H(M_j^0),2H(M_j^1)),\qquad
 V_j=\min(H(M_j^1),2H(M_j^0)).
```

At most one center has both margins positive, since distinct bits can be assigned opposite values and $z$ cannot be forced strictly to both. Increase $a$ by $`\sum_j U_j`$, decrease $`b_j`$ by $`U_j+V_j`$ and increase the singleton at $`x_j`$ by $`V_j`$ for each $j$. When $`x_j=0`$, only the losing score changes by $`U_j\le M_j^0`$ at an active center. When $`x_j=1`$, only the losing score changes by $`V_j\le M_j^1`$. The conditional maximum is preserved. Finally apply the bit cap to $z$.

In addition, use the shared scalar $X$ from (42) to set

```math
                   F=L-H(L-X),\qquad A=|F-L/2|,\qquad U=L-A .        \qquad (44)
```

Call the first hinge of (44) the monitor. Since $`X\ge0`$ in the actual graph, $`0\le F\le L`$. Use (39) on the $`D_d`$ group coordinates. Route **every** input of the minimum graph through the resulting price table. The six comparisons per coordinate preserve every one of those prices. The preceding conditional maxima therefore prove global correctness. This also explains the exposure to complete redesign discussed below.

## What is strict

For unit weight $`e_j`$, after the high-bit caps the probe has $a$ near $-1$ and $`b_j`$ near $2$. Choose every other retained $`b_i`$ small and strictly positive. Constancy at $`z=x_j`$ forces the retained singleton at $j$ to equal $`-a-b_j`$ and the pair prices $`w_{ij}=-b_i`$ for $`i\ne j`$. All other retained prices are zero. This follows by substitution into the score and linear independence of the retained singles and pairs on the cube. These conditions are feasible arbitrarily close to the square price. In particular one may add small multiples of $`(z-x_j)u_i`$ with positive coefficients. The original winners still tie and all other words strictly lose for small enough perturbations. For weight zero all retained prices vanish, $a$ is near $-1$, and the other $`b_i`$ can be small.

At a unit probe $L=0$, only edges incident to $j$ have positive $`f_e`$. The total $P$ is small and $`M_j`$ is near one, so $`D_0=D_1=0`$. On the edge $`\{i,j\}`$ both $`f_e`$ and $`r_e`$ equal $`b_i`$. Every other edge has both gaps zero. Shift (43) removes all retained pair prices and all $`b_i`$ except $`b_j`$. It increases $a$ and decreases $`b_j`$ by the same total. The two recomputed margins at $j$ remain near one. The transfer thus uses $`U_j=-a`$, $`V_j=a+b_j`$ with these updated values. This clears the remaining prices including the singleton at $j$. At weight zero $`P=D_0=D_1=0`$ and no transfer occurs. The last cap clears the $z$ row. The open conditions used throughout allow generic probes avoiding the finitely many excluded hyperplanes of the relevant normal spans.

Thus at **every** probe all the old maxima tie at zero. The six comparisons per group coordinate tie too. For either edge gate the positive owners are exactly the unit probes at its endpoints in $x$. There are no negative owners. The monitor is strictly negative at every unit probe and tied at weight zero. In particular the monitor and the edge gates have genuine slot effects. At a unit probe, in the child direction with selector price one and all others zero, each incident $`f_e`$ passes derivative $-1$, whereas the corresponding hinge on that input would give zero. The derivative of $`D_1`$ is nonnegative since it is tied. Each incident $`r_e`$ therefore passes at most $-2$ instead of zero. The nonincident edges pass zero. Hence the monitor strictly chooses zero even though its derivative gap is positive. The next argument allows even omissions that might be justified by scalar cancellations.

The exact excess and number of possible remaining exceptional labels are

```math
\begin{aligned}
 R&=k(3m-2)+2(m-1)+7p+4,\\[0pt]
 K&=2|E|+6D_d+R .                                                \qquad (45)
\end{aligned}
```

Here $R$ counts all caps, two sets of positive neighbor parts, $3p$ comparisons for the first margins and threshold, $4p$ for recomputed positive margins and their two minima, plus $`L,D_1`$, the monitor and the absolute value. The full signed prescription therefore has

```math
                    2s(n-s)\le Q\le2s(n-s)+R
```

for $s$ selected unit weights, since the single-hit edges cross from the selected centers to all other retained bits. Each individual probe has at most $`2(n-1)+R=O(m\log m)`$ strict gates.

## Why every large adaptive deletion still needs the scalar

Work on the open box of [the local test](slice.md#local-lower-bound) with selector price one. All readings outside (39) before the minimum graph are independent of the varied prices. For any choices allowed above, $`D_1`$ is nonnegative since it is always tied at all centers. The first edge gap is $-1$ and the second gap is at most $-1$, inductively. Each ordinary hinge therefore gives zero. Each positive-owner application of (36) with multiplicity $`t\ge1`$ gives $t$ times the negative input. It follows that $`X\le-1`$ if even one single-hit edge gate remains linear.

On an **individual** probe, if any edge substitution is retained, the monitor must retain its strict zero choice too. Indeed, with an ordinary monitor one gets $`F=X\le-1`$, hence $`A\ge3/2`$. All group signals then have fixed branches by (39), with the passed prices constant. The entire answer is constant on the open box, contradicting the variation of $`1+h_d(v)`$. This necessity holds even after other allowed omissions in that probe.

Now suppose $`Q\gt2(n-1)+R`$. More than $`2(n-1)`$ single-hit edge gates remain, so at least two different unit probes must be contributing them. By the individual argument the monitor has multiplicity $`t\ge2`$ before whole-gate restorations. If the signed rule is applied there then

```math
                      F=1-(1-t)H(1-X)\ge3 .
```

If restored to its ordinary hinge then $`F=X\le-1`$. In both cases $`A\ge3/2`$. Thus **all** readings before the old graph are affine on the open box, and its entire input is constant there. Even if its internal sign regions have changed, every reading in it is constant on the box. All old and new raw bypasses are still granted. Equation (38) proves

```math
     Q\gt 2(n-1)+R\quad\Longrightarrow\quad
     r\ge G(d)=\Omega(m^2\log m)\quad\text{and}\quad Q\le2|E|+R.       \qquad (46)
```

Here $r$ prices only the new work for the final scalar. In particular no choice of a basis of linear requests, no joint sharing of their ancestors and no change of auxiliary activation patterns avoids the lower bound.

**Budget and escape.** This graph has $`K=o(G(m))`$ by the reviewed baseline. Nevertheless $`K-Q\ge6D_d`$, so the retained-count budget (37) is already negative before paying for any repair. The stronger choices in this example come at a cost greater than the deletion being tested. On the original parent (39) is just the identity. One may discard **all** these preliminary operations and take the original minimum graph at the original prices. Its derivative at a single probe gives a legal whole child, costing at most $`G(m)`$, already below $`G(m)+K-Q`$. Thus (46) cannot possibly give the same obstruction to full redesign at that budget. Nor does it cover arbitrary internal additive corrections that change the supplied readings before the final repair.

**An explicit internal correction.** In fact allowing the internal readings to change makes the additional price zero in this second construction. On the common raw child input every register coordinate vanishes. At each edge gate of (42), add the negative of its proposed reading before passing it forward. This uses only the gap and, where needed, its already charged hinge. Equivalently bypass the entire gate with zero. Then all edge amounts vanish. All register fields, threshold terms, transfer and cap readings are zero by forward substitution, even at modified comparisons, since $`\phi_i(0)=0`$. Thus the retained coordinates pass through unchanged so far. With $X=0$ the monitor gap is $L$. Its mixed reading is a fixed linear multiple of $L$ because $`L\ge0`$. Cancel it linearly, giving $F=L$. Now (39) sends each original price unchanged. The old minimum graph is tied at **all** the probes, hence still uses ordinary hinges. It returns $`h_n`$ on every child price. No new maximum has been used. This escape changes the functions supplied for free in (38).

[Prices.lean](Prices.lean) proves clipping of the adverse terms, the threshold inequalities, a conditional shift and transfer calculation, and the numerical contradiction for monitor omission. [adaptive_check.py](adaptive_check.py) checks the specified wiring and costs on small examples. The full graph reasoning and asymptotics are hand arguments.
