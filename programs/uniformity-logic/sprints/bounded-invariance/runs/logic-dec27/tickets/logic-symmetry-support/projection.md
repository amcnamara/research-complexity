# From two orders to one binary relation

**Transfer lemma.** Let $`\varphi`$ be any ordinary two-variable sentence with equality, two strict orders, their two genuine directed immediate successors, and a fixed list of unary predicates. Let $`A_\varphi(m)`$ count the choices of the second order and the unary tables on $`[m]`$ with the first order natural that satisfy $`\varphi`$. Write $h$ for the number of input unary predicates. There is an effective ordinary two-variable sentence $`\theta(E,T)`$ whose only access to the spanning successor $T$ is through the test for its **first point**. For $`n\ge1`$ write $`S_\theta(n)`$ for the number of labelled tables $`E\subseteq[n]^2`$ giving different answers for some two choices of $T$. Then

```math
\begin{aligned}
 M(n)&=(2^n-2)2^{n(n-1)},\\[0pt]
 M(n)-S_\theta(n)
 &=\begin{cases}
 n!\, A_\varphi(m) & n=2m,\quad m\ge\max(1,h),\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
\end{aligned}
```

For the pure two-order language the factor two in domain size works at **every** positive source size. No optimality of that factor is assumed. There is no naming of input labels in the sentence.

## Switching the answer and exposing one point

Use $`L(x)=E(x,x)`$ and $`R(x)=\neg L(x)`$. Call a table mixed when both classes occur. There are $`M(n)`$ such tables, since all off-diagonal bits are free. Let

```math
 F(x)=\neg\exists y\,T(y,x).
```

On any genuine successor this names exactly one point. Require mixedness and $`\exists x\,(F(x)\land L(x))`$, then output true **if any check below fails**. In particular every start in $R$ gives false, whatever the checks say. Every chosen start in $L$ is realizable. Consequently the support consists exactly of mixed tables failing a check at some start in $L$. A detecting start followed by any point of $R$ already witnesses a change by swapping ranks one and two. The other ranks never enter the test.

All checks are ordinary formulas with just two reusable names. We describe the tables passing at **all** starts in $L$, since exactly these are subtracted from $`M(n)`$. Quantifying over the starts is part of this counting argument. It is not a quantifier in $`\theta`$.

## Four regions of the table

| Source of the edge | Target | Meaning |
|---|---|---|
| $L$ | $L$ | First strict order off the diagonal |
| $R$ | $R$ | Second strict order off the diagonal |
| $L$ | $R$ | Perfect matching |
| $R$ | $L$ | Bits in specified columns, zero elsewhere |

Inside either sort $i$ define $`x\lt_i y`$ by sort membership, $`x\ne y`$ and $`E(x,y)`$. Define $`B(z)=R(z)\land\exists w\,(F(w)\land E(w,z))`$. Letters $`z,w`$ denote the two available names in either orientation. The following checks always have a truth value, even on an erroneous table.

1. Check that every point of $L$ has an edge to $R$ and every point of $R$ receives an edge from $L$. Check $`\forall x\forall y\,((B(x)\land B(y))\to x=y)`$ and $`\forall x\forall y\,((L(x)\land B(y)\land E(x,y))\to F(x))`$. Over all starts the first uniqueness test forbids two mates for the current start. The second forbids another preimage of its mate. Thus precisely a bijection survives. Write $`b(a)`$ for the mate of $a$.
2. On each sort require exactly one direction on distinct points. Put $`P_1=F`$ and $`P_2=B`$, with sorts $`L,R`$ respectively. Use $`D_i(z)=\exists w\,(P_i(w)\land w\lt_i z)`$. Check
   $`\forall x\forall y\,((D_i(x)\land x\lt_i y)\to D_i(y))`$.
   As the start $a$ ranges over $L$, the singleton $`P_i`$ visits **every** point on the corresponding side. This tests all transitivity instances, including on the unlooped side. With the preceding conditions, these are exactly two strict linear orders.

Even if several checks fail, the output bit is single. To prove detection it suffices that passing every check at every eligible start implies the required structure. The matching check justifies using $`P_2`$ as a singleton in the later implications.

The decoded domain is $L$. Its second order is pulled back along $b$. We will test the source formula at the point $a$ picked by $F$, with both $a$ and $`b(a)`$ accessible by unary formulas.

## Columns and the finite exception

For either sort the formulas $`C^i_0(z)`$ for membership and

```math
 C^i_{j+1}(z)=\exists w\,(w\lt_i z\land C^i_j(w))
```

test for at least $`j+1`$ predecessors, on an order. Thus $`C^i_{j-1}\land\neg C^i_j`$ names the point of rank $`j\ge1`$ without constants. All column tests use the first sort. Column $j$ stores at source point $u$ the bit $`E(b(u),\text{point of rank }j)`$. On the $R$ side this is unary by quantifying the column endpoint. Require every reverse cross edge outside the allocated columns to be absent.

Normalize the source with negation, conjunction and existential quantifiers. In addition to the first $h$ input columns allocate one column per quantified subformula occurrence, including closed ones. Call the resulting number $q$. This number depends only on the source. If $`m\ge q`$ use the checks in the next section.

For $`m\lt h`$ fail unconditionally. For $`h\le m\lt q`$ allocate only the $h$ input columns. Use a finite disjunction computed from the source. For each satisfying second order and input vector on the canonical first order at that size, check the rank of the mate of each first-order rank and the input bits there. The matched ranks $`j,k`$ are expressible by $`\exists x\exists y`$ testing the two rank formulas and $`E(x,y)`$. At a fixed second rank all column bits can be checked by unary tests there. Size comparisons use the $`C^1_j`$ tests. There are only finitely many such cases independent of the queried size. This removes any need to fit the temporary truth bits at a small size. It is also possible to omit this disjunction if the reduction uses only $`m\ge q`$ and smaller sizes are declared defective.

## Testing a quantified occurrence with two names

For a quantified occurrence $`\alpha=\exists v\,\psi`$ there is at most one remaining free source name $u$. Its column at $a$ is to equal the value with $`u=a`$. Replicate a closed value at every point. Use the following equation at the current start, with the left side read at the unique $B$ point.

```math
 \mathrm{bit}_\alpha(a)\quad\longleftrightarrow\quad
 \exists x\exists y\,(L(x)\land R(y)\land E(x,y)\land \widehat\psi(x,y)).
```

On the right the **two target names together** represent the single source value $`v=x`$ by its two copies $`x,y=b(x)`$. They need not have the same names as the source occurrences. The other value $`u=a`$ is available by $`P_1,P_2`$.

* Retain Boolean operations. Replace each maximal proper quantified subexpression by its column bit at the argument of its free name. For a closed subexpression read the bit at the pin. An input unary test uses its input column in the same way. Thus a read either tests $y$ or quantifies a point satisfying $B$ and the unary column test.
* Equality between the names is $`F(x)`$. Same-name equality is true. Same-name comparisons and immediate-successor atoms are false. For differing names use $`D_i(z)`$ for $`u\lt_i v`$, with $`z=x`$ for the first order and $`z=y`$ for the second. For $`v\lt_i u`$ use $`H_i(z)=\exists w\,(P_i(w)\land z\lt_i w)`$.
* For the immediate successor from $u$ to $v$ use
  $`D_i(z)\land\neg\exists w\,(D_i(w)\land w\lt_i z)`$.
  For the reverse use
  $`H_i(z)\land\neg\exists w\,(H_i(w)\land z\lt_i w)`$.
  These formulas handle endpoints and equal assigned values because the orders are strict.

Each displayed unary macro may rebind the other target name **inside that macro only**. A nested unary macro can shadow the outside argument inside its own scope. For instance the copy of $`D_i(w)`$ can bind $z$ locally while $`w\lt_i z`$ still sees the outer $z$. No third name, counting quantifier, parameter or binary composition with two free endpoints is used. A quantified body ignoring one or both source names is handled by the same equation since the domain is nonempty.

Check the outer Boolean sentence with its closed quantified subexpressions read from their columns at the pin. Induction on nesting, simultaneously at all starts, forces every column entry to its intended value. In the induction step each pair in the displayed existential corresponds to exactly one candidate value, including the current point itself. All proper quantified entries used in its body are already correct at **every** argument. A closed bit is thereby forced constant without any initial promise of constancy. Conversely the actual truth tables satisfy all equations, and the outer check passes precisely on source models. This proves existence and uniqueness of the auxiliary bits, even for occurrences under negation or in unused Boolean branches.

## Counting labels

A surviving mixed table has $`n=2m`$ and gives one source model when read in the first order on $L$. Conversely fix such a model. Pick $m$ labels for $L$, list them in first order, then list the remaining labels as the mates of that list. This determines every bit, including the second order, all loops and every unused column. The inverse recovers both lists. The number of choices is $`\binom{2m}{m}(m!)^2=n!`$. An automorphism preserves loops, fixes the first order pointwise and follows its matching to fix the remaining labels. No factor for permuting witnesses, interpreting equal values, ordering the traversal tail or exchanging the two sides enters. This proves the formula.

At $`n=1`$ the mixed universe is empty. At every $`n\ge2`$ there is a mixed table with no cross edges. It fails the existence check from any looped start. In particular the resulting support is nonzero regardless of the source model count.
