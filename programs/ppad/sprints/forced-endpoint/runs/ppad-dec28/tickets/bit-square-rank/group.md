# A single compression on a ternary group

Use [the notation and block tests](compression.md). Extend $B$ bilinearly to the ternary space $`E=\mathbb F_3^k`$. This extension is only a matrix comparison. The extra words are never assumed to be legal prints. Write $`m_E=3^k`$.

## One group action, with both directions of the comparison

Use the group $`G=E\times A`$ with product

```math
(x,a)(d,t)=(x+d,a+t+B(x,d)).
```

Bilinearity gives associativity by expanding both sides on a third element. The identity is $`(0,0)`$ and the inverse of $`(x,a)`$ is $`(-x,-a+B(x,x))`$. On the full lift, the reached pairs are exactly $`(g,g(d,0))`$. The disallowed nonidentity differences for the **opposite** test are therefore

```math
S=\{(d,0):d\in E,\ d\ne0\}.
```

For any $`S\subseteq G\setminus\{1\}`$ define $`c(S)`$ to be the infimum of $`\dim W/\dim V`$ over finite-dimensional spaces over $F$, $`\dim V>0`$, a linear representation $`T:G\to\mathrm{GL}(W)`$ and linear maps $`J:V\to W`$, $`C:W\to V`$ satisfying

```math
CJ=I_V,\qquad CT(d)J=0\quad (d\in S).
\qquad (4)
```

There is no adjoint or positivity assumption. On the full lift $`\widehat\beta(E)=c(S)`$. For the support minimum the same statement holds with $`S`$ replaced by $`G\setminus(S\cup\{1\})`$. For a subset $`X\subseteq E`$, in either case,

```math
\frac{|X|}{m_E}\widehat\tau(E)
\le \widehat\tau(X)\le \widehat\tau(E).
\qquad (5)
```

Here the arguments refer to $`B(x,y-x)`$ and we can change pure terms on $X$ by [lift reindexing](compression.md#exactly-which-label-choices-matter).

**Proof.** From (4), give label $g$ the row map $`CT(g^{-1})`$ and column map $`T(g)J`$. Their composition at labels $`g,h`$ uses $`T(g^{-1}h)`$, meeting every constraint. Conversely let $`Y=X\times A`$ or any nonempty subset of $G$. Factor a feasible block matrix as $`C_g J_h`$ with intermediate space $W$ of dimension equal to its rank, and block space $V$. Use functions $`G\to W`$ with right translations $`(T(d)f)(g)=f(gd)`$. Take $`Y\to V`$ as new block space. Encode $v$ as the function with value $`J_gv(g)`$ on $Y$ and zero off $Y$. Decode $f$ by the values $`C_g f(g)`$ for $`g\in Y`$. After a forbidden shift the decoded coordinate $g$ vanishes whether or not $`gd\in Y`$. The identity shift returns $v$. The factor in the normalized dimension is exactly $`|G|/|Y|`$. Taking infima proves the claims, including equality with (4) when $`Y=G`$.

[Translate.lean](Translate.lean) checks this construction for arbitrary groups, arbitrary linear maps and any injectively indexed subset. It proves the action law, the two decoder identities for the direct sum, and the reverse construction. All three axiom reports are contained in `propext`, `Classical.choice` and `Quot.sound`. The dimension counts and specialization to the displayed group are hand arguments. Use Lean 4.19.0 with sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-square-rank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Translate.lean")
```

## Consequences for the best choice of labels

1. For **any** admissible nonempty $X$, (2) and (5) give

```math
\frac{|X|}{h(X,Q)}
 \le \frac{q\,m_E}{\widehat\alpha(E)} .
\qquad (6)
```

Thus a near-full fractional support rank on the ternary lift, within a factor $`2^{o(r)}`$ of $`m_E`$, would exclude even one exponential saving on a Boolean subset for that mixed map. The stronger sufficient test $`c(S)\le 2^{o(r)}`$ would also give the desired small opposite ranks there. One would need these tests uniformly over the permitted cuts and linkages of a single sequence of banks and trees for a negative answer.

2. If instead a product has $`K=2^{k-o(r)}`$ reached diagonals, then

```math
\beta(X,Q)\ge\frac{K}{q\,m_E}c(S).
\qquad (7)
```

Thus disproving subexponential opposite cost by this transfer requires beating $`(3/2)^k 2^{o(r)}`$. Even $`B=0`$ realizes the full loss $`m_E/K`$ between the two lifted costs. In that case each shift layer must be the identity for the opposite test. Copying the same identity on all layer pairs attains the lower bound. This gives $`\widehat\beta(E)=m_E`$, $`\widehat\beta(X)=K`$. This example is a control on the transfer, outside the simultaneous image hypothesis.

3. One can also keep **scalar** rank in (6), replacing $`\widehat\alpha(E)`$ by the full lifted scalar minimum at extra cost $`1+\ln|G|`$ up to rounding. Cover $G$ by left translates of $`Y=X\times A`$. At each step the average number of uncovered points captured is $`|Y|/|G|`$ times the uncovered count. Thus $`\lceil(1+\ln|G|)|G|/|Y|\rceil`$ translates suffice by exponential decay. Assign each point to its first translate and take the direct sum of restrictions of the translated scalar witness. The forbidden differences are preserved by left translation. This proof does not replace the scalar minimum by an invariant scalar filling.

## A family of failed opposite constructions

Suppose the column spaces of an opposite block factorization can all be made coordinate subspaces in **one** basis of the rank space. The decoders may be arbitrary. This includes (4) with $`J(V)`$ a coordinate subspace and every $`T(g)`$ monomial, restricting to any section. The following test works directly on the actual products, without a cost for extending the words.

For a basis vector collect all labels whose column spaces contain it. There can be no reached directed off-diagonal pair within this list. The decoder of the first label is injective on its own space by the identity block, and kills the entire second space by the zero block. The same vector cannot satisfy both conditions. On any such list the ternary matrix $`[Q=0]`$ is therefore the identity. But on all words it has ternary rank at most

```math
L=\sum_{i=0}^{\min(k,4s)}\binom ki ,
```

by expanding $`\prod_j(1-Q_j^2)`$, multilinearizing and grouping row monomials. A rank space of dimension $D$ and block size $b$ must consequently satisfy $`Kb\le DL`$, by counting basis vectors with multiplicity. Even with arbitrary block size, $`D/b\ge 2^{k-o(r)}`$ on the large maximum-mask product with $`k=\Theta(r)`$. The argument still works if each column space contains at least $`b\,2^{-o(r)}`$ basis vectors. Mere injectivity or arbitrary overlapping subspaces give no such coverage. The loss on passing to unrestricted block spaces is material here.
