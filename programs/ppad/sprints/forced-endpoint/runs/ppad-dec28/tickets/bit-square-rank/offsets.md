# Near-full rank when nonzero blocks at a fixed difference have short binary certificates

There are square banks at the requested $`s=\lceil n/(\log_2 n)^{1/3}\rceil`$ satisfying the simultaneous polar image bound (13) of [the earlier construction](../bit-common-weight/stack.md#image-dimension-of-the-polar-map), for which the following holds for **every tree**, every disjoint linkage with $`k\ge r/4`$ active paths, all pins and all prescribed responses. All the labels here are Boolean. Use [the two opposite block constraints and physical model](compression.md#resources-and-products).

* The full reached diagonal set $`X_0`$ has size $`(1+o(1))2^k3^{-s}=2^{k-o(r)}`$. In particular one may use all the paths at the balanced edge on the zero history.
* For either constraint, even at arbitrary block size $b$, **every** filling satisfying the certificate condition below has actual rank divided by $b$ at least $`|X|2^{-o(r)}`$ on its chosen nonempty subset $`X\subseteq X_0`$. This gives $`2^{k-o(r)}`$ on the full set. Equality blocks on the diagonal alone always give a filling of normalized rank $`|X|`$.
* An unrestricted filling with smaller rank must have genuinely complicated dependence on the base word at some fixed XOR difference. This includes **any candidate opposite witness of subexponential cost** on the full product. Conversely on these banks an exponential support saving on a large product would require an equally uncertified nonzero block. The certificate condition is an extra hypothesis. The theorem does not decide either unrestricted minimum.

### The certificate condition

For fixed $`z\in\{0,1\}^k`$, consider pairs $`(x,x\oplus z)`$. Extend the proposed block matrix by zeros from $X$ to $`X_0`$. If some block on these pairs is nonzero, require **one** nonempty fiber $D$ of at most $a$ binary polynomial tests of degree at most $d$ on $x$, such that

```math
x\in D,\quad x,x\oplus z\in X_0
\quad\Longrightarrow\quad
\text{the block at }(x,x\oplus z)\text{ is nonzero}.
\qquad (11)
```

It suffices to require this for the central differences specified below. We may require the fiber to contain a witnessing pair. The proof works even without that requirement. The tests, their coefficients and their prescribed values can depend without charge on $z$, the pins, the entire bank, the matrix and the transcript. No nonzero value is prescribed. The addresses internal to a block may also change arbitrarily. Take integers $`d\ge1`$, $`a\ge0`$ with

```math
4^d(s+ad)=o(r).
\qquad (12)
```

For example $d$ can be any fixed constant and $`a=o(r)`$. For $`0<\epsilon<1/6`$ one can take $`d\le(1/6-\epsilon)\log_2\log_2 r`$ and $`ad=O(s)`$.

This covers block support depending only on the difference on the full set. It allows adaptive tests with arbitrary subsequent processing at that difference. Even if **each entry separately** is obtained in that way, freeze one accepting path for one nonzero bit of one entry, using binary coordinates in the four-element field. It also allows a choice of $X$ by such tests among $`X_0`$. Include the two accepting paths for membership, substituting $`x\oplus z`$ in the second list, and charge the total in (12). Thus the estimate applies to the **best** choices subject to this condition. With no selection cost, arbitrary further restrictions can lose (11).

## Physical construction for simultaneous ranks

Each trit is a linear combination of the squares of a **single** shared ternary encoder of length $`O(n)`$ and distance fraction greater than $`3/5`$. We need a little more than distance. Here is a way to arrange it at a fixed linear cost.

Take $`H=\lceil 1024 n/r\rceil=O(1)`$. Start with the earlier [linear-wire code](../bit-linear-bank/rectangles.md#shared-encoder) at `6117baad0c91dedea147bdefa071f52f1bb01af0`, with matrix $C$ of length $M$. Enlarge it by linear forms so that for every nonzero symmetric $`n\times n`$ matrix $T$ of rank at most $`2H`$, at least one new row $g$ has $`gTg^\top\ne0`$.

To see this, $`CTC^\top`$ has over $`(3/5)^2M^2`$ nonzero entries for any nonzero $T$. Some nonzero column of $T$ gives over $`3M/5`$ nonzero rows of $`CT`$, each encoded to weight over $`3M/5`$. Sample $`100Hn`$ independent uniform ordered pairs of rows $`u,v`$ of $C$ and include both $`u+v`$ and $`u-v`$ per sample. A hit on $`uTv^\top\ne0`$ works by subtraction, since four is one in the ternary field. There are at most $`3^{4Hn}`$ matrices to cover by listing factorizations. The union bound $`3^{4Hn}(16/25)^{100Hn}<1`$ proves existence.

To keep the strict distance at constant cost, use a starting code with constant slack. In the [same encoder proof](../bit-linear-bank/rectangles.md#shared-encoder) require relative distance $`61/100`$, keep output success probability at least $`13/20`$, replace $`3c/10`$ in the intermediate fraction by the same lower bound as before, and take the constant expansion $c$ sufficiently large that $`3\exp(-2c(4/100)^2)<1`$. The induction still works at each length. Repeat the starting symbols a constant number of times before appending the new ones, so the original part has more than $`60/61`$ of the final length. The final code has $`M'=O(n)`$ outputs. Each sampled pair uses four input wires to two linear gates. Duplicates can use separate copies. The shared preprocessing still takes $`O(n)`$ wires, followed by $`M'`$ squares and $`2M'`$ incoming product wires. The $s$ final mixtures use $`M's`$ coefficients, free in the model. All random choices are fixed nonuniformly.

Denote the new code by $`C'`$. Draw independent uniform coefficient vectors $`w_j`$ and write $`B_j=2(C')^\top\mathrm{diag}(w_j)C'`$ for the polar matrices. On disjoint index groups, **any** $H$ independent row directions give independent uniform mixed rows on any list of independent column directions. Indeed any nonzero scalar linear combination of these entries is the pairing of $`B_j`$ with a nonzero rectangular tensor of rank at most $H$, symmetrized across the two groups. The symmetric matrix is nonzero since the groups are disjoint, and has rank at most $`2H`$. By construction some square coefficient affects the pairing. Thus there is no nontrivial linear dependence among the output coordinates of this linear map on the weights. Surjectivity gives uniformity. We may exchange rows and columns or use fewer directions. The [stack estimate](../bit-common-weight/stack.md#count-deficiencies-while-exposing-matrices) still holds with probability tending to one using just the distance and independence of the weights. We impose a second high-probability event next.

## Three sets of answers at a fixed difference

Center at the prescribed response and use $Q$ on the entire Boolean product. Put

```math
Z_z(x)=\big(Q(x,x),Q(x\oplus z,x\oplus z),Q(x,x\oplus z)\big).
\qquad (13)
```

Let $`v=\min(|z|,k-|z|)`$. Simultaneously for every indicated linkage, difference with $`v\ge 8H`$, and nonzero combination $`(\alpha,\beta,\gamma)\in(\mathbb F_3^s)^3`$, we can ensure that the corresponding ternary quadratic in $x$ has a mixed minor of order at least $`v/8`$. We can also ensure order at least $`k/8`$ for every nonzero combination of $`Q(x,x)`$ alone.

Here is the proof. Write $`L_i,R_i`$ for the distinct parameter basis vectors of the two data sites on path $i$. Put $`p_i=L_i+R_i`$. Call a position flipped if $`z_i=1`$. In ternary variables an XOR flip sends $`x_i`$ to $`1-x_i`$. The directions for the three components on a flipped position are $`p_i,-p_i,L_i-R_i`$. They all equal $`p_i`$ on an unflipped position. Only these directions matter for mixed coefficients.

Between a flipped $i$ and an unflipped $j$, the coefficient is

```math
\sum_{\ell=1}^s
 \big((\alpha-\beta+\gamma)_\ell L_i+
      (\alpha-\beta-\gamma)_\ell R_i\big)^\top B_\ell p_j .
\qquad (14)
```

If $`\alpha\ne\beta`$ or $`\gamma\ne0`$, choose one index $`\ell`$ for which the row directions in (14) are nonzero. They are independent across $i$ by disjointness. Conditional on all other weights we have the uniformity just proved, in either orientation. If $`\alpha=\beta`$ and $`\gamma=0`$, use two disjoint parts of the larger class of positions instead. The coefficient there is the pairing on $`p_i,p_j`$ with weights $`2\alpha\ne0`$. For the single diagonal list split all positions in two. The same uniformity applies.

Orient these rectangles with shorter side $u$ and longer side $w$. In the exceptional case and the single-list case split as evenly as possible. Always $`w\ge k/4\ge r/16`$, and $`u\ge v/2-1`$ in the three-list case. If rank is below $`u/2`$, the left kernel contains at least $`3^{H(u/2-1)}`$ ordered independent $H$-frames, since $`u/2\ge H`$. The expected number is at most $`3^{Hu-Hw}`$, by the uniform rows for each fixed frame. Hence failure has probability at most

```math
3^{-H(w-u/2-1)}\le 3^{-Hr/40}
```

eventually. The lower bound $`u/2`$ implies the claimed minor orders. An active linkage is determined up to ordering by its set of selected edges, since its paths are vertex-disjoint. There are at most $`2^n`$ choices, at most $`2^r`$ differences per linkage and at most $`3^{3s}`$ combinations, with an extra $`3^s`$ for the single-list test. Reversing the overall orientation can cost another factor two. Simultaneous reordering of positions is immaterial, since the claim is existence of a minor. No choice of pins or transcript changes the mixed coefficients. The total failure probability tends to zero by the choice of $H$. This gives the event jointly with the earlier polar image estimate.

## Consequence for actual block rank

By [the fiber estimate (10)](bias.md#hitting-a-prescribed-list-of-answers) with the single diagonal list and no binary tests,

```math
|X_0|=2^k\big(3^{-s}+O(e^{-\Omega(k)})\big).
```

Take $`u_0=\lceil 1024\cdot4^d(3s+ad+H+1)\rceil=o(r)`$. Whenever $`u_0\le|z|\le k-u_0`$, every nonempty fiber allowed in (11) attains **every** value of (13). Indeed the minor order is at least $`u_0/8`$, exceeding the threshold in (10).

In particular, choosing zero in the first two components gives both diagonal labels in $`X_0`$. In the last component we may choose either zero or a nonzero reply. The former forces a zero block in the opposite test because $`z\ne0`$. The latter forces one in the support test. Extension by zero can only add zeros. Thus neither pattern can admit (11) at such a difference. Every central block of a matrix satisfying the condition is zero.

Greedily choose a subset of $X$ by retaining a word and deleting all remaining words at distance below $`u_0`$ either from it or from its complement. At most

```math
2\sum_{i=0}^{u_0}\binom ki=2^{o(r)}
```

words are deleted per choice. On the resulting principal set all off-diagonal blocks vanish and every diagonal block is $`I_b`$. This proves the normalized rank estimate without any bound on $b$. It also shows that *any* filling of substantially smaller rank must have some central difference with nonempty block support and **no** such certificate. One may first change bases within the block spaces, since nonvanishing alone matters.

This argument addresses actual completed scalars when they have (11), including arbitrary functions of the XOR difference. It allows a tensor representation to use a different tree after every transcript. It cannot force an arbitrary cheap scalar to have (11). A low-rank matrix on a full Boolean square can have arbitrary variation at one difference, for example by taking all columns equal to the same arbitrary vector. That example illustrates the missing conversion in a rank argument and need not satisfy either zero pattern. No uniform binary implementation on all histories is inferred.
