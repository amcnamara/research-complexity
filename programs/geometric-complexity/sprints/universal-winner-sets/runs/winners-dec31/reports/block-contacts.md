# Sharp variation on actual edges can coexist with the wrong winning face

**Supervisor adverse test · faces.** Consider only the measurement prices of [contact variation](contact-variation.md). Even keeping both lifts, every required edge on each of these contacts and every translation in the body, polynomial cost is consistent with affine dimension of order $`d/\log d`$ on the disjoint probes. This matches the counting obstruction in order. The missing condition is the reverse inclusion on whole faces. A triangle on three free labels detects the failure. This example concerns the projected test alone and gives no admissible pair for (1).

## Restricted requirements

Let $`d\ge4`$, $`b_X=(1,c_d(X))`$ with singles and unordered pair products, $`K=\mathrm{conv}(0,b_X:X\subseteq[d])`$, and $`N=\{v:v\cdot b_X\le0\ \forall X\}`$. Use all nonempty $`A\subseteq[d]`$, $`z_A=(-1,w_A)`$ with single prices one on $A$, pair prices $-2$ inside $A$, and zero elsewhere. Put $`g_i=(d+1)e_i-\sum_j e_j`$ in the singles, and let $`Z=\{2\sum_i u_i g_i:0\le u_i\le1\}`$ at height zero. Write $`Z(u)`$ for the displayed point. Its unique winner at $`z_A`$ is $`Z(A)`$, identifying sets with bit vectors. At $`r=|A|`$ half the support loss is

```math
 L_A(u)=(d+1-r)\sum_i A_i(1-u_i)+r\sum_j(1-A_j)u_j.
```

We exhibit a polynomial-width relaxation $`H\supseteq K+Z`$ matching supports at all $`z_A`$. For **every** singleton hit $`|C\cap X|=1`$ the full segment from $`Z(C)`$ to $`Z(C)+b_X`$ is an exposed edge of $H$ inside $`H^{z_C}`$. With one fixed certificate per probe and one lifted pair per hit, the normalized weighted differences on disjoint probes take at most $`\lceil d/\lfloor\log_2 d\rfloor\rceil`$ values.

## The lift and the shared coordinates

Take height $`0\le h\le1`$, singles $`0\le x_i\le h`$, pairs $`\max(0,x_i+x_j-h)\le y_{ij}\le\min(x_i,x_j)`$ and $`0\le u_i\le1`$. Display $`(h,x,y)+Z(u)`$. Add one nonnegative variable for each product slot below. Impose, for every $A$, the equation

```math
 h-\sum_i A_i x_i +2\sum_{i\lt j} A_iA_j y_{ij}+L_A(u)
      = \sum_l \lambda_l(A) s_l .                                    \qquad (C)
```

Here $`\lambda_l(A)`$ is the row factor and $`s_l`$ is the variable for the column factor. Equations are free. Even a basis of the equation system suffices. Require also $`s_l\le 2d+2`$, which leaves all witnesses below. Thus the projection is a polytope. The full support slack uses (C) plus the remaining $`L_A(u)`$ on the original interval bounds, giving a single fixed nonnegative dual certificate per price. In particular any winning preimage at $`z_A`$ has $`u=A`$.

The slots use the [previous pivot identity (13)](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) as also used by [SLACK](../tickets/uw-slack/panels.md#4-the-one-hit-term-and-all-optimizer-changes). On a top word $X$ and a binary corner $u$, take a unit vector $p$ at one common bit of $X,u$ if possible and zero otherwise. Write $`p_0=1-\sum p_i`$. Put $`x=X`$, $`y_{ij}=X_iX_j`$. The right side uses the following products, each left coefficient in $A$ multiplying the indicated column entry.

```math
 \begin{aligned}
 &1\cdot p_0+\sum_j(1-A_j)p_j+\sum_i A_i(1-u_i-p_0 x_i)\\[0pt]
 &+\sum_{i\lt j} A_iA_j y_{ij}(2-p_i-p_j)
 +\sum_{i\ne j} A_i(1-A_j)(u_j-p_j x_i)\\[0pt]
 &+\sum_i (d-r)A_i(1-u_i).
 \end{aligned}                                                       \qquad (D)
```

All entries are nonnegative. At $`t=A\cdot X`$ and $`e=A\cdot p`$, the first two terms sum to $`1-e`$, the third gives the missed count minus $`p_0t`$, the pairs give $`(t-1)(t-e)`$, and the oriented terms give $r$ times the false count minus $`t(1-p_0-e)`$. This proves (C). At the bottom $`h=0`$ set the first two terms and pair slots to zero, use $`1-u_i`$ in the third, $`u_j`$ in the oriented terms and leave the last unchanged. This gives $`L_A(u)`$ exactly. All word and apex translations are therefore present by convexity. The apex at $`u=A`$ gives equality of supports.

**Change just the second term.** Divide labels into blocks of size at most $`q=\lfloor\log_2 d\rfloor`$, using $`m=\lceil d/q\rceil`$ blocks. Replace that term by one slot for each block $B$ and subset $`S\subseteq B`$, with row coefficient $`[A\cap B=S]`$ and top entry $`\sum_{j\in B\setminus S}p_j`$. Use zero at the bottom. This is the same sum with at most $`m2^q`$ slots. Total physical cost is $`O(d^2)`$ including both sets of interval bounds and both signs of the slot bounds. The negative body costs $2d$ additional inequalities.

## Which edges and payments survive

At a hit $`(C,X)`$ both stated endpoints win. Inside this face $`u=C`$ is fixed. Expose the zero set of the nonnegative affine functional

```math
                 \sum_{i\in X}(h-x_i)+\sum_{i\notin X}x_i.
```

It is affine in displayed coordinates on that face. Its zeros force $`x=hX`$ and then $`y_{ij}=hX_iX_j`$. This gives exactly the segment, hence an edge. Its lower vertex wins inside $N$ by slightly decreasing the height price at $`z_C`$. Its upper endpoint belongs to $`K+Z`$ and loses strictly to its lower endpoint everywhere inside $N$. Thus this is a genuine outward crossing in the sense of [the boundary test](../tickets/uw-cones-boundary/boundary.md). No assertion is made about additional crossings.

For a disjoint probe $`(A,X)`$, take the two given corner witnesses at $`u=C`$. The pivot is the unique element of $`C\cap X`$. The first slot vanishes. The missed slots agree across the endpoints. Every charged pair has $`y_{ij}=0`$, and in every charged oriented term $`x_i=0`$. The final and interval terms agree. Only the block containing the pivot contributes, by one unit at its row pattern. The resulting vectors are coordinate units with affine dimension exactly the number of blocks meeting $X$ minus one for nonempty $X$. All these blocks occur by taking singleton $C$. After deletions this dimension cannot increase. For each pivot there are $`2^{d-|X|}`$ choices, so when $`|X|\le d/2`$ and fewer than $`2^{\lfloor d/8\rfloor}`$ prices are deleted each such block still occurs.

The lower proof of [(A)](contact-variation.md) only needs the contact zeros and disjoint unit sum. It applies to this relaxation too. Thus its order for polynomial budgets is attained on precisely these restricted requirements. The exhibited choice uses a shared dual per price and shared lifts per hit, even before the disjoint probe is known.

## A missing face on four labels

Take $`C=\{1\}`$, $`h=1`$, $`u=p=C`$, $`p_0=0`$, $`x_1=1`$, and $`x_2=x_3=x_4=1/2`$. Set $`y_{1i}=x_i`$ for $`i\ne1`$, $`y_{23}=y_{24}=1/2`$, $`y_{34}=0`$. Unspecified singles and pairs vanish. These numbers obey all box bounds. Use (D) with these actual pairs in place of products. Nonnegativity remains true. For every $A$ let $`t=\sum_{i\in A\setminus C}x_i`$, $`e=A_1`$, and let $P$ sum the pairs internal to $`A\setminus C`$. The pair term is $`et+2P`$ and the oriented debit is $`(1-e)t`$. Thus $`1-e+et+2P-(1-e)t=1-e-t+2(et+P)`$ and every equation holds. At $`z_C`$ the point wins.

After subtracting the uniquely winning $`Z(C)`$, the point violates

```math
                 y_{23}+y_{24}-y_{34}-x_2\le0
```

by $`1/2`$. On words the left side is $`-x_3x_4`$ when $`x_2=0`$ and $`-(1-x_3)(1-x_4)`$ otherwise. Hence the reverse face inclusion fails. The complete cone condition also fails. Denote the triangle functional by $F$ on the displayed coordinates. Tilt $`z_C`$ by $`\epsilon(F-h/4)`$ for sufficiently small positive $`\epsilon`$. This lies strictly inside $N$ since every base word has height one. By the finite vertex gap all winners remain in the old face where $`u=C`$. On this face subtracting $`Z(C)`$ changes the tilt by a constant. In the remaining coordinates the box bounds imply

```math
 y_{23}+y_{24}-x_2-y_{34}\le\min(x_3,x_4)-\max(0,x_3+x_4-h)\le h/2 .
```

Indeed the middle expression is at most both $`\min(x_3,x_4)`$ and $`h-\max(x_3,x_4)`$. Our point attains the tilted bound $`h/4`$ at height one. Hence every winning vertex has height one and is marked. Its closed cone contains the positive height functional, outside $N$. The absent reverse inclusion and failure of a complete cone are thus witnessed on the same three free labels.

**Decision.** Keep the unrestricted question open. An improvement to the contact bound that distinguishes genuine pairs must use further structure, for instance exclusion of all such fractional face points at the same physical cost. Counting additional contact columns or using both sets of measurements in (C) is insufficient.

**Attribution and checks.** Compared at `406b8bf2878f91e4dabd81ea953d02fdd3c0aba8`. The original nonnegative identity, moving interval losses and their use in a table of translations are prior. The test here groups pivot entries and keeps actual exposed crossings in a bounded relaxation. The exact [replay](block_contacts.py) checks 294,128 word rows, 846 probes, 20,456 contacts and 600 half-grid rows. The [five Lean lemmas](BlockContacts.lean) check the two identities, triangle inequality, gap and removal of a zero reserve. The geometry, order of choices and width count are hand arguments. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/block_contacts.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/BlockContacts.lean"
)
```
