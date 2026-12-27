# The mixed terms in a single final bit

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof with a checked spectral inequality

Draw all $`2n`$ bits independently and uniformly. The input symbols in order are $`(x_i,z_i)`$ for $`0\le i\lt n`$. There are **no claims**. The only required output is the bit

```math
F(x,z)=z^{\mathsf T}Ax,\qquad
A_{it}={\bf1}\{i-t=2^j\text{ for some integer }j\ge0\}
\qquad (1)
```

over the binary field. The kernel comes from [Clifford, Jalsenius and Sach, Theory of Computing 15(2), §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15). Their online output schedule is absent here. The matrix $A$ has rank $`n-1`$ for $`n\ge1`$ by its lag-one subdiagonal. Thus $`\Pr[F=1]=(1-2^{1-n})/2`$ by conditioning on $x$.

## Any split of the positions

Let $S$ be a set of pair positions with complement $T$. Write $`u=(z_S,x_S)`$ and $`v=(x_T,z_T)`$, grouping the variables only for this calculation. Then

```math
F=f(u)+g(v)+u^{\mathsf T}Mv,\qquad
M=\begin{pmatrix} A[S,T]&0\\[0pt]0&A[T,S]^{\mathsf T}\end{pmatrix}.
```

Hence $`r=\mathrm{rank}\,M`$ equals $`r(S)=\mathrm{rank}(DA+AD)`$, where $D$ is the diagonal mask of $S$. The two directions have **separate** row and column spaces. A mixed second difference at $`(u,v),(u',v),(u,v'),(u',v')`$ cancels both internal functions, leaving $`(u+u')^{\mathsf T}M(v+v')`$. This also works with any additional affine terms.

For a rectangle $`R=U\times V`$ let $`\mu(R)`$ be its uniform mass. We have

```math
\left|\mathbb E\,{\bf1}_R(-1)^F\right|^2
   \le 2^{-r}\mu(R).
\qquad (2)
```

In particular a rectangle on which the answer is constant has mass at most $`2^{-r}`$. This bound also applies to any subset all of whose two-sided mixtures have the same answer, by taking the product of its projections. One cannot just count the number of crossing lag edges as the rank.

**Proof.** Let $`H_{uv}=(-1)^{u^{\mathsf T}Mv}`$, with $m$ rows and $l$ columns. For $`G=HH^{\mathsf T}`$, the entry $`G_{uu'}`$ equals $l$ when $`M^{\mathsf T}(u+u')=0`$ and vanishes otherwise by flipping a distinguishing coordinate of $v$. Each row sum of $G$ is $`lm/2^r`$. Use the signed indicators $`a={\bf1}_U(-1)^f`$ and $`b={\bf1}_V(-1)^g`$. By Cauchy–Schwarz,

```math
(a^{\mathsf T}Hb)^2\le \lVert b\rVert_2^2 a^{\mathsf T}Ga
\le \lVert b\rVert_2^2\lVert a\rVert_2^2\,lm/2^r .
```

The second inequality uses nonnegative entries and $`2a_i a_j\le a_i^2+a_j^2`$. Divide by $`(lm)^2`$. This is the binary character calculation behind [Beame, Saks, Sun and Vee, JACM 50(2), Lemma 6.1](https://homes.cs.washington.edu/`beame/papers/randomts.pdf#page=26), with arbitrary local signs and rectangular dimensions allowed.

In particular if a disjoint union of $B$ such rectangles, possibly on **different cuts**, all have rank at least $r$ and each carries a constant prediction, its unnormalized signed advantage is at most $`\sqrt{B2^{-r}\mu(\text{union})}`$ by another Cauchy–Schwarz. For exact answers, covering by $B$ monochromatic rectangles gives mass at most $`B2^{-r}`$ even without disjointness.

## Two ways to get rank

Use $`p=\lfloor\log_2 n\rfloor`$ and $`k=2^{p-1}`$ for $`n\ge2`$. Let $`t=\lceil n/64\rceil`$.

* A split giving at least $t$ of the first $k$ pairs to each side has $`r\ge r_*=n/(256\sqrt p)`$.
* The temporal cut $`[0,k)`$ has rank exactly $k$.

For the second claim the only crossing block with possible nonzeros has $k$ columns and its first $k$ rows form a unit upper triangular matrix. For the first claim take the leading $`m=2^p`$ square of $`DA+AD`$, with side fraction $u$ and rank $a$. The [dyadic induction](../tape-online-claims/cuts.md#rank-at-every-dyadic-scale) at `68205afc64fa6a75b56c0a4ce0c1a516bd089234` gives

```math
2(u(1-u))^2\le p(a/m)^2 .
\qquad (3)
```

Indeed the two diagonal half ranks add as a lower bound by block triangularity. A second lower bound is the size of the symmetric difference of the two local side sets, from the unit triangular block across halves. For child fractions $`u_0,u_1`$, put $`d=(u_0-u_1)^2/4`$, $`s=u(1-u)-d`$. The bounds give $`s\le\sqrt{(p-1)/2}\,a/m`$ by induction and $`d\le(a/m)^2`$. Now $`2(s+d)^2\le 2s^2+d`$ as $`s+d\le1/4`$. The singleton base is immediate. Here $`u(1-u)\ge 1/128`$ and $`m\gt n/2`$, proving the stated estimate. This uses the induction of [Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9) with rank in place of matching size.

## Two colors on many parts

Suppose one record permits the product of local choices on a partition into sets of size at most $h$. For any two-coloring of the parts it is a rectangle, so (2) applies with the **best** coloring for that record. For $`P=\lceil\log_2 n\rceil`$ there is always a coloring with

```math
r\ge\frac14\left(n-\frac{n\log_2 h+2^P-1}{P}\right).
\qquad (4)
```

To prove this let $`d_j`$ count lag $`2^j`$ edges separated between different parts. Within a part $Q$ group indices by their lowest $j$ bits and split each group at the next bit. A lag edge within this part joins the two children. In a group with counts $a,b$, there are at most $`2\min(a,b)`$ such edges because each vertex has at most two incident edges at this lag. This is bounded by $`(a+b)\log_2(a+b)-a\log_2 a-b\log_2 b`$ by binary entropy concavity, with the zero terms understood by continuity. Summation down the tree telescopes to $`|Q|\log_2|Q|`$. Subtract the internal edges from the $`nP-2^P+1`$ possible ones. Thus some $`d_j`$ is at least the parenthesis in (4).

Color the parts independently and fairly. Some coloring separates at least $`d_j/2`$ edges of this one lag $`l=2^j`$. Keep at least half those rows by fixing bit $j$ of their row indices to one common value. Take the corresponding columns $`i-l`$ in increasing row order. All diagonal entries survive in $`DA+AD`$. A surviving entry below the diagonal in row $i$ and column $`s-l`$ for $`i\gt s`$ would require $`i-s=2^a-2^j`$ with $`a\gt j`$. The difference would flip bit $j$, a contradiction. This proves (4) and explains why summing all the earlier [incoming projection ranks](../tape-online-slack/projections.md) at `1c21db7d6d158f886e19ad40c4e1d5db250d6f41` without extracting a common split is unnecessary.

For $`h\le n^\alpha`$ with fixed $`\alpha\lt1`$ this gives linear rank. At $`h=\Theta(n)`$ the balanced estimate may be stronger. The two-color test alone has no guarantee that a computation actually admits the required product on small parts.

## Adverse requests

Fixing all requests, in particular to one at every position, makes (1) linear in $x$. Every split now gives the sum of two local bits, so its sign factors and the mixed second difference vanishes. A single requested index fixed in advance has the same problem. If the unique request is at an unknown position, conditioning on which position it is gives at most $`4n`$ monochromatic products for a fixed split on the promised domain, indexed by that position and two local bits. One such product has mass at least $`1/(4n)`$ under any supported law. The all-zero mask is constant. These are obstructions to this specific discrepancy test. No reading schedule or recognition procedure is assumed.

## Checks

Run `python3 -B rank.py` here. [The finite checks](rank.py) cover 8,188 cuts through length twelve, 26,441 partitions through length nine, 358,660 colorings up to reversal and 104,976 signed rectangle comparisons. The latter range covers all binary two-by-two matrices and all signed indicators on each four-element side.

[Spectral.lean](Spectral.lean) proves `TapeMask.signed_rectangle` for an arbitrary real matrix with entrywise nonnegative row Gram matrix and a given row sum cap. From the checkout root with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` use

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-mask/Spectral.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

The axiom report lists `propext`, `Classical.choice` and `Quot.sound`. Identifying the character matrix and its row sums, the coloring and the application to actual paths are hand arguments. Independent review remains open.
