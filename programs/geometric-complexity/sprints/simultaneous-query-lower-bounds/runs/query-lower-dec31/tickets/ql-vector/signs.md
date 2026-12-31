# Losing linear dimensions while retaining almost every reading

**VECTOR · author result on [slack](../../../../../../OBLIGATIONS.md).** On the uniform sign cube a quotient can remove $`uk`$ independent linear functions while saving at most $`(1+o(1))k`$ in mean activity. This persists after choosing the kernel last and minimizing over all generating lists of the projected function space. In the original space there is also a sharp joint bound for **every subspace** and a rigidity statement for equality. The [grid argument](grid.md) uses a different construction.

## Which minimum is being compared?

For a real space $V$ of functions $`\{-1,1\}^u\to\mathbb R^u`$, let $`C(V)`$ minimize $`s=\sum_i\Pr[f_i(x)\ne 0]`$ over finite lists spanning $V$. A basis always suffices. Write $`\mathcal H`$ for the linear functions $`x\mapsto W^\top x`$ and $`\Delta(F)=\dim(\mathrm{span}(F)\cap\mathcal H)`$ for the rank difference in the [brief](../../../../TRANSFER.md). All readings and coefficient functions are fixed before seeing data. At each word one set of distinct indices must recover the entire answer by linear combinations, without error.

For unbounded $u$ there is a space $`V\supseteq\mathcal H`$ of dimension $`L\le u^3`$ with the following properties. Here $`d\sim\log_2 u`$, $`M=u^2/d`$, $`N=2^{d-1}`$. For **every** output quotient $`\pi`$ with kernel $K$ of dimension $`k\lt u`$,

```math
 \begin{aligned}
 C(V)&=M,\qquad \dim(\pi\mathcal H)=u(u-k),\\[0pt]
 C(V)-C(\pi V)&=c+\frac{uk-dc}{N}\le (1+32/d)k ,
 \end{aligned} \qquad (1)
```

where $`0\le c\le k`$ counts the block directions in $K$. Thus projecting any generating list of activity $s$ saves at most $`s-M+(1+32/d)k`$, including any subsequent replacement by generators of the projected space. The first term is necessary. A basis of separate monomials can include all $`u^2`$ standard singleton columns, losing at least $u$ units of activity on killing one coordinate.

The bound holds at every intermediate point of any nested sequence of quotient kernels, relative to the start. It allows no charge proportional to $`uk/\log u`$ or $`k\sqrt u`$ against the drop from the minimum before the final quotient to zero. That final step can discard almost all the activity.

**Joint bound.** For every finite list $`F=(f_i)`$ inside $V$, even if its span is smaller, put $`p_i=\Pr[f_i(x)\ne 0]`$. Then

```math
                 \Delta(F)\le\sum_i\min(1,d p_i)\le d s. \qquad (2)
```

Equality $`\Delta=u^2=d s`$ forces precisely the block dictionary below, up to nonzero scaling, permutation and unused indices. After deleting unused labels, its optimum on **each word** after quotient is $`M-c`$, allowing all linear redecodings and lists for that store. These claims are invariant under invertible output mixing. The difference between changing a basis and changing what must be spanned matters here.

## The blocks and one active column

Take a sufficiently large prime $q$. Let $d$ be the largest even integer at least four with $`8\cdot 2^{d-1}\le qd^2`$, and put $`u=qd`$. Then $`d\sim\log_2 q\sim\log_2 u`$ by taking logarithms and using failure at $`d+2`$. In particular $`64\le d\le q`$ and

```math
                         ud/32\lt N\le ud/8.
```

There are $d$ layers of $q$ coordinates, indexed by $`(i,y)`$ with $`0\le i\lt d`$ and $`y\in\mathbb F_q`$. Use any $u$ distinct pairs $`(a,b)`$ in $`\mathbb F_q^2`$ and all $q$ translates $t$ of each graph

```math
                  E=\{(i,ai^2+bi+t):0\le i\lt d\}.
```

The field serves only to index the blocks. Each coordinate belongs to exactly $u$ blocks and distinct blocks meet in at most two places by the polynomial root bound. There are $`M=qu`$ blocks. Give each its own real vector $`e_E=(1,z_E,\ldots,z_E^{u-1})^\top`$ with all $`z_E`$ distinct. Any at most $u$ are independent by Vandermonde. In particular the directions at each coordinate are a basis.

Allow all functions

```math
              f(x)=\sum_E e_E g_E(x_E),\qquad g_E(-w)=-g_E(w). \qquad (3)
```

The scalar spaces have basis $`b_z(w)=\mathbf1_{w=z}-\mathbf1_{w=-z}`$ for the $N$ words $z$ starting with a positive sign. Use each $`e_E b_z`$ once. Exactly one index per block is active. Equivalently the scalar bases are the odd Walsh monomials within each block. Singletons at any vertex have all $u$ independent directions, and every odd monomial of size at least three occurs on a unique block. This proves uniqueness in (3), full recovery and $`L=MN\le u^3/8`$.

**First adverse test.** Take the sum of one such signed indicator column from each of the $u$ blocks at a fixed coordinate. It has activity at most $`u/N\lt32/d`$. Each of those lines appears alone in the vector coefficient of a triple in its block, with nonzero magnitude factor $`1/N`$. The values therefore span the whole output. This one sparse column can replace one summand in the basis and is nonzero as a function in **every** nonzero quotient, even after any invertible output mixing. For a chain ending in a nonzero quotient, one word witnessing survival there works throughout. No single vector value can survive all kernels chosen to contain that value.

## Computing both generating costs

Every function in (3) has degree at most $`d-1`$ because $d$ is even. Every nonzero vector polynomial on signs of degree at most $r$ has support probability at least $`2^{-r}`$. Take a nonzero scalar component. A nonzero constant suffices for the base case. Otherwise take the difference in a variable on which it depends. This has degree at most $`r-1`$, and on every nonzero fiber of the difference at least one original value is nonzero.

Consequently every nonzero column costs at least $`1/N`$, also after projection. A basis extracted from the projected signed indicators attains that price per dimension. The singleton contribution to dimension is $`u(u-k)`$. All other odd monomials contribute $`(M-c)(N-d)`$. This proves (1), since $`c\le k`$ by independence. In particular even arbitrary invertible changes of label coordinates paired with inverse changes of decoder columns preserve the minimum over the resulting span.

## Why a rare column cannot hide active blocks

For one $f$ of (3) set $`p=\Pr[f\ne0]`$, $`m_E=\Pr[g_E\ne0]`$, $`U=\sum_E m_E`$. If $`p\le 1/d`$ then

```math
             U\le6p,\qquad \#\{E:g_E\ne0\}\le NU\lt u. \qquad (4)
```

For any events on the individual blocks, one per block, two distinct events have joint probability at most four times the product. Condition on at most two shared signs and use conditional independence, bounding one conditional probability by four times its mean. If the event count has mean $w$ and union mass $h$, its second moment is at most $`w+4w^2`$. Cauchy–Schwarz gives $`w\le h(1+4w)`$, also valid for zero mean.

At coordinate $v$ use the events that flipping $v$ changes $`g_E`$. Only incident blocks participate. Their directions are independent, so the union event is precisely a change in $f$. Its probability is at most $`2p`$. Thus the sum $`w_v`$ of these event probabilities satisfies

```math
                 w_v\le 2p(1+4w_v),\qquad w_v\le3p
                  \quad (p\le1/64).
```

Flip all coordinates successively. Every intermediate word is uniform. Each initially nonzero $`g_E`$ must change somewhere by oddness. Hence $`U\le\sum_v w_v\le3up`$. Let $h$ now be the probability that some $`g_E`$ is nonzero. If $f$ vanishes there, more than $u$ terms participate by independence. Thus $`h\le p+U/u\le4p`$. Apply the second moment bound again to get $`U\le4p(1+4U)\le 4p+U/4`$. This implies $`U\le6p`$. Each nonzero odd function costs at least $`1/N`$, and $`6Np\le 3u/4`$. This proves (4). In particular, for a rare column its vector of separate block coefficients is nonzero exactly where the original column is nonzero.

## One simultaneous dimension charge

Lift (3) linearly to the vector of its $M$ separate coefficients $`g_E(x_E)`$. For a linear answer $`W^\top x`$, expand the transposed row at $v$ in its incident basis, with coefficients $`y_{v,E}`$. The lift is

```math
                \left(\sum_{v\in E} x_v y_{v,E}\right)_E . \qquad (5)
```

All $`Md=u^2`$ incidence data vary independently by invertibility of the vertex bases.

For each $x$ take $d$ words obtained by flipping each layer in turn from the original $x$. Each is marginally uniform. The restrictions to every block are an invertible sign matrix, the all-ones matrix minus twice the identity, times a diagonal sign matrix. Its constant and complementary eigenvalues before the diagonal factor are $`d-2`$ and $`-2`$. Thus the single linear map taking all $d$ lifted evaluations is injective on $`\mathcal H`$ by (5).

For each starting $x$, at least $`\Delta(F)`$ columns must have a nonzero image under this map. A column with $`dp_i\le1`$ does so with probability at most $`dp_i`$ by (4) and the union bound. The other columns contribute at most one apiece. Averaging gives (2) with each vector counted once.

## Equality and redecoding

Suppose $`\Delta=u^2=d s`$. Every column has $`dp_i\le1`$ by (2). Fix any linear representation of all linear answers in the list, writing $`D_i`$ for the corresponding scalar functionals of the data. Lifting it at a single word now recovers all $M$ independent forms in (5) from the same active readings by (4). At least $M$ columns must be active at every word. Since the mean is $M$, there are exactly $M$ each time. The active readings are therefore a basis for the span of (5).

For a used $`D_i`$, each nonzero block component in incidence coordinates must be proportional to that block's sign pattern whenever $i$ is active. If two blocks occur, the probability is at most $`4/N^2\lt1/N`$ by the overlap bound. This contradicts the degree estimate. Hence there is a single block and a single antipodal pair, and the column must be active on that entire event. There is one reading per block there by independence. Its vector coefficient is forced to be the corresponding signed indicator times $`e_E`$ with the inverse scaling. This proves rigidity, including for lists not initially required to generate $V$.

On this dictionary a quotient needs at least one reading per surviving block at every word by varying that block's data alone. The original list with killed blocks omitted attains $`M-c`$. This is a different minimum from $`C(\pi V)`$.

**Escape after projection.** Let $`a=u-k`$. Choose a projection retaining the first $a$ Vandermonde coordinates, so any $a$ block directions remain independent. Keep just $a$ pairs of quadratic and linear coefficients with all their translates. Each vertex sees exactly $a$ of the retained blocks. Expanding the projected rows in those new bases gives new measurements and full projected linear recovery at cost $`aq=au/d`$, with every decoder column still in $`\pi V`$. This only needs a subspace of the projected span. Allowing both new measurements and a smaller target span thus restores a saving of $`uk/d`$. More generally, arbitrary mixing of all labels followed by unrestricted redecoding can replace one injective measurement map by any other of the same length on these data, by extending bases of the two images. No assertion here excludes that freedom.

## Verification and comparison

* [Mass.lean](Mass.lean) proves the two-moment implication and the two bounds in (4) given the indicated overlap, flip, path, cancellation and atom inequalities. [Coupling.lean](Coupling.lean) proves the dimension and capped counting argument for injective joint maps with the rare-column support implication and permutation marginals. The combinatorial construction, those hypotheses, quotient formula, equality and redesign arguments are by hand. All five printed Lean 4.19.0 declarations use only `propext`, `Classical.choice` and `Quot.sound`.
* [signs.py](signs.py) checks the local Walsh and layer matrices at $`d=4,6,8`$. At $`q=5,d=4`$ the exact ranks are $`800,400`$. With $`k=7,c=3`$ they become $`648,388`$, giving the predicted saving $19$ in generating cost. This toy checks six kernels, the spanning column, every local signed lookup and the escape on the indicated quotients. It lies outside the large-size hypotheses of (4). Separate checks use two overlapping blocks and large integer parameter counts.
* The [published sign example](../../../../TRANSFER.md) aligns the blocks of different outputs. In it killing $k$ coordinates deletes $k$ active columns per block. In (3) the incident bases vary with the coordinate and blocks share at most two signs. The [full-grid test](grid.md) treats different alphabets and all local redecodings without assuming oddness. Applying (2) directly to arbitrary grid decoders would require membership in (3) after the sign reduction. The checked grid construction does not provide this premise.
* Standard ingredients are the [Vandermonde observation, Alexeev–Cahill–Mixon v2, Lemma 2](https://arxiv.org/pdf/1110.3548v2#page=5), the [Kautz–Singleton overlap count in Inan–Kairouz–Ozgur v2, pp. 6–7](https://arxiv.org/pdf/1711.05403v2#page=6) and the [Boolean case of Alon–Füredi, stated by Bishnoi et al. v2, Theorem 1.1](https://arxiv.org/pdf/1508.06020v2#page=3). All three facts needed here are derived above. The quotient cost comparison and rigidity concern a shared real reading list. Priority for the combination is open.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector
python3 -B "$D/signs.py"
node graph/github_math.cjs "$D/signs.md"
(cd lean || exit 1
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Mass Coupling; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$f.lean" || exit 1
 done)
```
