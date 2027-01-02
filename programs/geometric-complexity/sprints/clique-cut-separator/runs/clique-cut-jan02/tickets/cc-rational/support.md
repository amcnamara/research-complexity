# Choosing supports from observed pairs and certifying each component separately

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author construction and limitation. An input circuit can choose **supports** alone. A single linear lift may choose all component pairs and all their masses, even fractionally. The components themselves need not be genuine. Here is a sufficient test with different strictly positive rational multipliers and an obstruction to supplying the supports by permutation-equivariant lists.

## A local certificate from small cuts

Fix $`b\ge2`$ integral and write $`t=2b`$. Work first with one normalized component on a proposed set $U$ of labels. Require

* nonnegative pairs $`z_{ij}\le1`$, total $`\binom r2`$, with $`h_i=\sum_{j\ne i}z_{ij}/(r-1)`$,
* $`1/b\le h_i\le1`$ in $U$, zero elsewhere,
* $`F(S)=1-h(S)+z(E(S))\ge0`$ for all sets of at most $t$ labels.

Then on the word cube, $F$ has a rational certificate $`DF=P`$ with $D$ and $P$ sums of squares, $`D\ge1`$ and base degrees at most $`2t+2`$. Their ordinary monomial lists have size $`k^{O(t)}`$. The multiplier only depends on $U$ and $t$. We give a direct construction because multiplying an average by the expected pure denominator need not work.

Nonnegativity forces zero pairs outside $U$. For $`S\subseteq U`$ of size $`s\gt t`$ abbreviate $`H=h(S)`$ and $`Z=z(E(S))`$. Average the tests on its $t$-subsets. Then

```math
 s(s-1)-t(s-1)H+t(t-1)Z\ge0,\qquad t H\ge2s .
```

Subtracting the left expression from $`t(t-1)F(S)`$ gives $`(s-t)(tH-s-t+1)\ge1`$. Hence

```math
 F(S)\ge1/t^2,\qquad 2Z-H=2F(S)+H-2\ge0 . \qquad (1)
```

In particular all signs are already certified. To obtain actual rational squares write $`x_S=\prod_{i\in S}x_i`$, $`J=\sum_{i\in U}x_i`$. For $`|A|\le t`$ within $U$ put

```math
 L_A=x_A\sum_{\substack{B\subseteq U\setminus A\\[0pt]|B|\le t-|A|}}(-1)^{|B|}x_B ,
 \qquad V=\sum_{|A|\le t} F(A)L_A^2 .
```

On inputs of weight at most $t$ in $U$, this is the point indicator basis. Thus $`F-V`$ has no monomials of degree at most $t$ by subset inversion. In the multilinear reduction of $V$ every coefficient has magnitude at most $`M=(1+t^2)4^{2t}`$. For a monomial $x_S$ only $`A\subseteq S`$ can contribute. There are at most $`3^{|S|-|A|}`$ ways to distribute the other labels into two factors with union $`S\setminus A`$, and $`F(A)\le1+t^2`$.

Take

```math
 D=1+Mt^2\sum_{j=t+1}^{2t}\binom Jj .
```

The coefficient of $x_S$ in $`F\binom Jj`$ is respectively $`F(S),\,2Z-H,\,Z`$ when $`s=j,j+1,j+2`$, and zero otherwise. This follows by counting how many of the singleton or pair labels are new to a monomial of size $j$. On degrees $`t+1`$ through $`2t`$ the first coefficient pays at least $M$ after scaling, and all other terms are nonnegative by (1). Above $`2t`$ there is no term from $V$. Consequently $`DF=V+\sum_S c_S x_S`$ with $`c_S\ge0`$, and every ordinary monomial is its own square. The same observation pays $D$. All identities are exact on the Boolean cube. Coefficients are rational combinations of the inputs with bit overhead $`O(t\log k)`$ for common-denominator data. The nonnegative weights can be left outside squares.

## An explicit joint lift

Use all [registered encodings](../../../../MODEL.md). For any Boolean circuit of size $B$ supplying $p$ membership vectors for proposed sets $U$, give each slot its own unnormalized component mass $m$, singletons $h$ and pairs $z$. Scale all the preceding constraints homogeneously, including the upper bounds. In particular $`m-h(S)+z(E(S))\ge0`$ is linear. Put $`C=\binom{k}2 2^{w}`$ for field width $w$. Require $`0\le m\le C`$, $`0\le h_i\le m`$ and with the slot's computed bit $u_i$ impose

```math
 h_i\le C u_i,\qquad b h_i\ge m-C(1-u_i).
```

Finally the sum of the pair arrays equals the decoded array, with subtraction of the two original fields. Use the input cube and AND inequalities, NOT equations and wire bounds to impose the circuit on those bits. Total inequalities are at most

```math
 O\left(N+B+p\left(k^2+\sum_{j=0}^{\min(t,k)}\binom kj\right)\right). \qquad (2)
```

Coefficients including $C$ have $`O(w+\log(k+b))`$ bits. A generator loops through the subsets and the pairs in each, writing the constraints in time polynomial in this count, $k$, $w$ and the circuit generation cost. There are no products of unknown continuous variables. On binary inputs every support bit is forced. Positive components can be normalized and use the preceding certificate, zero components vanish. Adding their signed readings gives the exact unnormalized loss of the array. No single simultaneous multiplier is required. The lift includes every cancellation encoding of zero, excludes negative entries and every strict violation, and accepts only within the allowed region. It can accept points in the free gap. The support list determines which genuine points it keeps.

For fixed $b$ and polynomial lists this is polynomial. For polylogarithmic $b$ and quasipolynomial lists the price remains quasipolynomial. In either case generating the list is part of the budget. The construction does not need to compute a hidden mixture or solve a semidefinite program. It is valid for all fractional witnesses on a binary corner because **each summand** is sound.

## A concrete rule without a supplied layout

Include the whole support and the support of positive singleton readings. On nonnegative inputs also use the raw pairs and the pairs after subtracting the minimum off-diagonal entry from every off-diagonal entry. For each version and each label $i$ include $i$ together with its positive neighbors. Optionally include all thresholds at different entries of a row, keeping ties together. A branch on signed fields can issue empty proposals on negative inputs. This gives $`O(k^2)`$ sets via $`O(k^3)`$ comparisons and additions on $`w+O(\log k)`$ bits. Include $`O(k^3(w+\log k)^2)`$ gates as a generous bound with a direct generator. Use just these supports in (2).

* With $`b=4`$ the single-component test admits both parity laws, the genuine block tie and the free $`5/2`$ example of [the controls](../../../../MODEL.md#opening-controls). The small-cut constraints and (1) exclude all strictly negative perturbations, no matter how near a tie. No conditional triple is read.
* More generally suppose a law is a mixture of components each with positive singletons at least $`1/b`$ in its own normalization. Suppose each component has a label present in all its masks and absent in every other component. The raw row of that label gives exactly the required support. The components can be arbitrary laws meeting these hypotheses, including ones with many possible triples. If some pair is absent from the whole law, an additional uniform component of arbitrary mass is also covered for $`b\ge3`$. The minimum subtraction exposes the old rows and the whole-support slot admits the uniform part. The actual eligible support condition is weaker because homogeneous pieces need not correspond to a specified law.
* In [the switch examples](switches.md) at `2f931d45aab29c02f72d7598f93a32e5307755d6`, use the distribution conditional on each data block. Every positive conditional singleton is one or one half. Any label of the block is a marker, and distinct blocks have zero co-occurrence before the uniform addition. Thus the rule covers **all relabelings** without knowing the graph, the blocks, edge labels, orientation, weights of the vertices or triples. It also covers the [marked profile construction](menus.md#hide-a-pure-trace-on-the-marked-words) at `9413301a6e653de9abb7ffb0d2cd34de5e999423`. There each special mask has a private data label and the main core has the last filler. The pure block example in [the first obstruction](blocks.md#realization-and-sparse-bases) is immediate too.

The switch example illustrates why requiring the same allocation in every hidden law is stronger. The lift may choose different component pair arrays for different witnesses, and every feasible choice works. It can also retain the same supports with no information about the choice.

## A limitation of even the best equivariant list

Suppose a rule supplies any list invariant as a set under every permutation preserving the input. There is no restriction on how the list is obtained. Assume the support test above, even allowing arbitrary real component choices. For $`2\le b`$ polylogarithmic in $r$, some genuine input requires

```math
 \exp\left(\Omega\big((r/b)\log(b+1)\big)\right)
```

sets. The obstruction applies to the output of the rule, including arbitrary joint choices of supports, if the *list of allowed supports* must have this symmetry. It does not apply when the rule breaks ties by label order or certifies these points by another branch.

Indeed take $`s=\lfloor r/(32b)\rfloor`$. In a set $R$ of $r$ labels choose exactly $s$ uniformly, adjoining $`r-s`$ fixed fillers. Use the integer sum over the $`\binom rs`$ choices. We may multiply it by $`2^{8r}`$ and add the sum over every mask for full support. All entries fit the fields. Use identical encodings for equal entries. In either case the input is invariant under permutations of $R$. After normalization its singleton sum on $R$ is at least $s$ and its internal pair sum at most $`s^2`$ eventually, since the uniform contamination has weight at most $`2^{-5r}`$.

Normalize all component masses to sum to one. In a component of mass $m$ let $d$ count its support labels in $R$, with singleton and pair sums $H,Z$ there. Then $`d m/b\le H\le d m`$. If $`d\ge r-s/2`$, average the $t$-subset conditions again to get

```math
 t(t-1)Z\ge(d-1)(tH-dm)\ge (d-1)tH/2 .
```

Thus $`Z\ge r H/(8b)`$ for large $r$. Total singleton mass on these large supports is at most $`8b s^2/r\le s/4`$. Supports with $`d\le s/2`$ supply at most $`s/2`$ in total. Some intermediate support is necessary. Its orbit has at least $`\binom r{\lfloor s/2\rfloor}`$ members, proving the claim by the elementary product formula. Neither nonnegative weights nor the number of ways of using one support can replace other orbit members.

The concrete row rule keeps every tie, so it fails this test. Even adding all proposals invariant outside a designated short tuple faces the same obstruction if the output list as a whole is equivariant. This **invalidates completeness** of the row rule and of polynomial or quasipolynomial equivariant lists under these component conditions.

## Verification

Run `python3 -B support.py` with [checks.py](checks.py) and [switches.py](switches.py) present. It checks all coefficient signs and identities at 1,344 words of binary-choice examples, recovers all four conditional supports after relabeling and uniform addition, and checks the small-subset minima of the tie, free and forbidden controls. [Support.lean](Support.lean) checks the strict gap and cross coefficient, the pair cost on large supports, and domination of a high coefficient. Use the [Lean command](blocks.md#verification-boundary) with `Support.lean`. All three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The interpolation, count, orbit argument and lift remain hand derivations. Priority and independent verification are open.
