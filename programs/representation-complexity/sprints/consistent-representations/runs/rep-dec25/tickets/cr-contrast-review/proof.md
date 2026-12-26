# Independent derivation of the fixed-contrast bound

I check [the exact bound (15)](https://github.com/amcnamara/research-complexity/blob/4e603a4985f1aa52eb56efe98ee18d2c50711bac/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast/pairing.md) on the full stated domain. The proof below keeps the parent's fractional factors and real pairing. It bounds all factors at once with a power-series norm, checks the finite average with real interpolation functions, and uses a different normalization for the square lists. These changes isolate the dependence on the hidden dimension. The accompanying review separately checks the corresponding steps of the pinned argument.

## Normalize even on zero slices

Write $`\delta=2^{-32}`$, $`m=n-1`$ and $`K=\lceil\log_2(n+1)\rceil`$. The internal vertices induce a tree $G$ of maximum degree three. Move each observed bit to its adjacent internal vertex. Thus each site has at most two bits. Divide each internal table by its own minimum to obtain $`1+\delta H_v`$ with $`0\le H_v\le1`$, including at the root. For a fixed input, give each leaf edge the law of its nonnegative row divided by the row sum, choosing any probability if the sum is zero. Give each internal edge the uniform law. Take the product law. Then

```math
 Z(y,x)=\mathbb E_x\prod_{v\in G}(1+y_v H_v),\qquad
 P(x)=L(x) Z(\delta\mathbf1,x).
```

Here $L$ is the product of the internal minima, dimensions of internal edges, and sums of leaf rows. This follows termwise for positive row sums. If any row sum vanishes the corresponding row is identically zero and both sides vanish. If a dimension of zero is allowed, the empty contraction sum is zero and a product of unary zero tables already works. Henceforth all dimensions are positive.

Marks are the exponents $`d_v`$ of the indeterminates $`y_v`$. Call the set of sites with positive marks the support, with components taken in its induced graph. The degree of a component is the sum of its marks. For any complex $p$ with $`\lvert p\rvert\le1`$ take the formal power $`Z^p`$ at constant term one and retain exactly the monomials whose components each have degree below $K$. Write $`A_p`$ for this polynomial. We also use an untruncated factor $Z$ of exponent one.

## Uniform bound without enumerating factor assignments

Fix a word and a support $S$. Set every mark variable outside $S$ to zero. For a series $f$ use the absolute coefficient sum

```math
 N(f)=\sum_d \lvert [y^d] f\rvert\,64^{-\lvert d\rvert},
 \qquad \lvert d\rvert=\sum_v d_v .
```

It is submultiplicative by convolution. All estimates can first be taken modulo terms above any total degree, so no convergence assumption on a formal series enters the argument.

In the original rooting, leaves send the constant one. Given child messages $`M_1,M_2`$ of mean one over their respective indices, compute a message conditional on the upward index $i$ and then take its mean,

```math
 B_v(i)=\mathbb E[(1+y_vH_v)M_1M_2\mid i],
 \qquad g_v=\mathbb E_i B_v(i),\qquad M_v(i)=B_v(i)/g_v .
```

Use a singleton upward index at the root. Independence gives $`\mathbb E[M_1 M_2\mid i]=1`$ as a series. If each child message has norm at most $`4/3`$ at every index, then

```math
 N(B_v(i)-1),\,N(g_v-1)\le (4/3)^2/64=1/36,
 \qquad N(M_v(i))\le (37/36)/(35/36)=37/35\lt4/3 .
```

The inverse uses the geometric series. This proves the hypothesis by induction with no depth or dimension loss. Pulling out the means gives $`Z=\prod_v g_v`$, and $`g_v=1`$ outside $S$. In the binomial expansion, $`\lvert\binom{p}{k}\rvert\le\lvert p\rvert`$ for $`k\ge1`$ since each subsequent factor has modulus at most one. Hence $`N(g_v^p)\le1+\lvert p\rvert/35`$. Powers distribute on series with unit constant by the formal logarithm, or coefficientwise by polynomial identity in $p$ from the nonnegative integers. Discarding monomials can only decrease $N$.

Let $B$ be any product of the allowed factors, with exponents $`p_f`$ of total absolute value at most 16. At each site use [oneVertex](Contrast.lean). The elementary inequality $`(1-\sum t_i)\prod(1+t_i)\le1`$ for nonnegative $`t_i`$ follows by adjoining one term at a time. With $`t_i=\lvert p_i\rvert/35`$ this gives

```math
 N(B)\le\left(\prod_f(1+\lvert p_f\rvert/35)\right)^{\lvert S\rvert}
 \le 2^{\lvert S\rvert},\qquad
 \lvert[y^d]B\rvert\le128^{\lvert d\rvert}
 \quad (S=\mathop{\mathrm{supp}}\nolimits d).
```

In particular this recovers the bound needed from [(17)](https://github.com/amcnamara/research-complexity/blob/4e603a4985f1aa52eb56efe98ee18d2c50711bac/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast/pairing.md) even for a growing number of factors. It also applies after conjugating any factor coefficientwise since $Z$ is real.

If $`\sum_f p_f=0`$, the nonconstant part of $B$ can use **only components of degree at least** $K$. To see this, restrict to $S$ as above. Distinct components depend on disjoint independent edges, even when they neighbor the same unmarked site. Each power factors over these components, and the cutoff on a submonomial acts separately in each. On a component of total degree below $K$ every allocation of those marks to factors is retained there. That coefficient equals the corresponding positive-degree coefficient of the full product, which is identically one as a series. Thus the coefficient vanishes. This argument also shows dependence only on the observed strings at the marked sites.

## A finite average common to all words

Each retained coefficient has degree at most $`\lvert d\rvert`$ in $p$ by the binomial series, and $`\lvert d\rvert\le m(K-1)`$. Use the parent's $`h=128K`$ and $`4h`$ numbers $`c_\ell`$ given by $`\pm2^{-k-1},\pm\mathrm i2^{-k-1}`$ for $`1\le k\le h`$. The sum is zero and the sum of moduli is below two. Put

```math
 F(z)=\prod_\ell A_{zc_\ell},\qquad D=4hnK,\qquad Q=2D+1.
```

Coefficientwise in the marks, $F$ has degree at most $D$ in $z$ and $`F(0)=1`$. For every $Q$-th root of unity $`\zeta_j`$ choose a subset sum $`s_j`$ of the constants within $`2^{-h}`$ of $`1/(2\zeta_j)`$. The two signed coordinate grids have step $`2^{-h-1}`$ up to $`1/2-2^{-h-1}`$, including zero. Rounding magnitudes down with saturation at this endpoint suffices. In particular $`s_j\ne0`$. For $`z_j=1/(2s_j)`$ we have $`\lvert z_j\rvert\le2`$ and $`\lvert z_j-\zeta_j\rvert\le\varepsilon=4\cdot2^{-h}`$. The selected exponents at $`z_j`$ sum to $`1/2`$ exactly.

Use the real matrix $`M_{ij}=l_i(z_j)`$ with

```math
 l_i(z)=\frac1Q\left(1+2\Re\sum_{k=1}^D \overline{\zeta_i}^{\,k} z^k\right).
```

The functions are cardinal on the ideal grid by the geometric sum. Furthermore $`\sum_i l_i(z)=1`$ and $`\sum_i\zeta_i^k l_i(z)=z^k`$ for $`1\le k\le D`$ by orthogonality of the frequencies from $`-D`$ through $D$. These identities also hold off the circle. The bound $`\lvert z_j^k-\zeta_j^k\rvert\le D\varepsilon(1+\varepsilon)^D\le2D\varepsilon`$ gives a maximum absolute row sum for $`M-I`$ at most $`2QD\varepsilon\lt1/4`$. Indeed $`n\lt 2^K`$, $`K\le2^K`$, $`D\le2^{9+3K}`$ and $`Q\le3D`$, which also imply $`D\varepsilon\lt1/2`$.

Consequently $M$ is invertible by strict diagonal dominance. Solve $`Mw=\mathbf1/Q`$ over the reals. Then $`\lVert w\rVert_\infty\le4/(3Q)`$ and $`\lVert w-\mathbf1/Q\rVert_\infty\le1/(3Q)`$. Thus all weights are positive and at most $`2/Q`$. The interpolation identities give unit mass and vanishing powers through $D$, so $`\sum_j w_j F(z_j)=1`$ exactly. No word, tensor or cut was used in choosing these constants.

## Real outputs and exact correction

Split the product at each node as $`U_j V_j`$ by the chosen subset and its complement. Write $`J=2Q`$ and form vectors $`a,b`$ with successive pairs $`\sqrt{w_j}(\Re U_j,\Im U_j)`$ and $`\sqrt{w_j}(\Re V_j,-\Im V_j)`$. Take real and imaginary parts coefficientwise. Their dot product is one by the average. Their constant vectors agree and are unit. Set

```math
 R=(Z+\lVert a\rVert^2)bb^\top-ba^\top-ab^\top,\qquad E_{ij}=J R_{ij}.
```

Each $`E_{ij}`$ has zero constant. Expand the real and imaginary parts as linear combinations of a product and its conjugate. Each group has absolute exponent sum below four and total exponent $`1/2`$ or $`-1/2`$, unchanged by conjugation. Every term of $R$ has total exponent zero, with at most four groups or two groups and one exact $Z$. The exterior scalar coefficients of a real or imaginary part have total absolute value at most one before weighting. The two outside weights contribute at most $`2/Q`$ jointly. The expansion of $`\lVert a\rVert^2`$ costs at most $`2\sum_j w_j=2`$. Thus the total absolute scalar cost for $`E_{ij}`$ is at most $`J(2/Q)(1+2+1+1)=20`$. After weighting each coefficient by $`\delta^{\lvert d\rvert}`$, the preceding norm bound gives

```math
 \lvert e_d\rvert\le20\cdot 2^{-25\lvert d\rvert}\le2^{-12\lvert d\rvert}
 \quad(d\ne0).
```

The component threshold still holds after taking this real combination. In particular neither small rank nor small pointwise error was assumed of a tail. From $`a^\top b=1`$ we get $`a^\top(I+R)a=Z`$. Expanding both signs for each ordered pair, including the diagonal, gives

```math
 4JZ=\sum_{i,j}\sum_{\sigma\in\{-1,1\}}
 (1+\sigma E_{ij})(a_i+\sigma a_j)^2 .
```

All remaining uses of these functions are at $`y=\delta\mathbf1`$. We must implement both signs by actual lists of squares on one tree.

## Ranks with the marks still attached

A site's alphabet consists of a zero symbol and the pairs of a positive mark with a string at that site. Bound cut ranks **before** summing the marks. For $`A_p`$, if at least one endpoint of a cut edge is unmarked, the corresponding block with fixed endpoint statuses separates into a product of two functions by component factorization. If both are marked, specify the entire crossing component, including positive marks and strings. Require its exterior neighbors to have mark zero. On this rectangle its coefficient is a constant times the separate remaining coefficients on the two sides. All other entries in this rank-one term are zero. The crossing component is unique.

For degree $j$ a connected marked set containing a prescribed site has at most $`10^{j-1}`$ descriptions up to overcount. On $s$ sites traverse its edges twice starting there, with at most three choices per step. There are $`\binom{j-1}{s-1}`$ allocations of positive marks. Sum $`9^{s-1}\binom{j-1}{s-1}`$ over $s$. Strings cost at most $`4^j`$. As $`j\lt K`$, this gives rank $`2^{O(K)}`$ independently of $r$. The untruncated $Z$ has marked rank at most $r$ by conditioning on the cut index, using one for a zero mark, $`H_v`$ for mark one and zero for higher marks. In particular the unrestricted rank cost is incurred at most once per product.

For products take the tensor product of separated representations on a cut and apply the following local linear map at each site. Sum over allocations of its mark, feeding the site's one specified string to every positive part and the zero symbol to every zero part. This implements ordinary convolution, including repetitions of a variable. It never increases the product rank. Addition costs at most the sum of ranks. Conjugation keeps the complex rank, and taking the real part costs at most a factor two over the reals by splitting each separated term. Thus each marked correction and each coordinate of $a$ has real edge rank at most

```math
 \rho=O(J)(1+r)\,2^{O(hK)},\qquad d_v\le16hK+1 .
```

Indeed the expansion for one correction has only $`O(J)`$ products, each with at most $`16h`$ truncated factors and at most one exact factor. Multiplication by the powers of $`\delta`$ is local. The use of $r$ here does not repeat at each subsequent contraction.

## A second certificate using the exact mass of each state

Use the same binary hierarchy for all quantities, with the [matching argument](https://github.com/amcnamara/research-complexity/blob/b1f6802aa2719e2b7f62adfcf693e49af95a8e5a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-branch/branch.md). On $`s\ge3`$ current vertices with $a$ of degree three there are $`a+2`$ leaves. Suppressing the $`s-2a-2`$ bivalent vertices leaves $`2a+1`$ chains at most, so at least $`s-4a-3`$ edges join bivalent vertices. Together with leaf edges this gives at least $`\max(a+2,s-3a-1)\ge s/4`$ eligible edges. A maximal matching has at least $`s/20`$ edges since a chosen edge meets at most five including itself. Each new cluster has at most two exterior edges. Merge the last two directly. Thus connected pieces have at most three exterior edges, including singletons, and the height is $`O(\log(m+1))`$. One vertex needs no merge.

Fix $`E=E_{ij}`$ with coefficients $`e_d`$ above and set $`t=1/16`$. On the local alphabets form a tensor $A$ with entries $`e_d/t^{\lvert d\rvert}`$, zero at the empty mark. The query tensor $b$ is the product of local vectors with entries one at zero and $`t^{d_v}`$ times the matching string indicator elsewhere. Then $`\langle A,b\rangle=E`$. Only globally eligible marks, those with all component degrees at least $K$, are needed. Include the empty mark among them. On this set the squared norm $W$ of the query is independent of the word, with exactly one matching string per mark pattern. Our rooted walk count and the upper bound by ordered lists of components give

```math
 \begin{aligned}
 W&\le\sum_{q\ge0}\left(m\sum_{j\ge K}10^{j-1}2^{-8j}\right)^q\lt 2,\\[0pt]
 \lVert A\rVert_F^2&\le\sum_{q\ge1}\left(m\sum_{j\ge K}10^{j-1}4^j2^{-16j}\right)^q\lt1/4.
 \end{aligned}
```

In both parentheses one can bound the inner expression by $`2m\,2^{-4K}`$ using $`10\lt16`$, $`40\lt64`$ and $`m\lt 2^K`$ with $`K\ge2`$. Thus the root row $`\sqrt W A`$ has norm at most one. The proof does not assert a small norm for the unrestricted query.

In a piece, a component is open if it touches the inside endpoint of an exterior edge. Discard configurations with a closed component below threshold. Record the partition of the touched exterior edges by open component and its degree capped at $K$ on each block. There are at most $`B=O((K+1)^3)`$ states. To merge, join the two marked endpoints if both are present and remove the intervening edge from the boundary. Check the threshold on each component that ceases to touch the boundary, including a marked endpoint opposite an unmarked one. Capped sums give the same decisions as true degrees. Thus child state pairs determine acceptance and the resulting state without reading the strings. At the root only the empty boundary state survives.

In this derivation each state $s$ has its **own** weight $`W_s=\sum t^{2\lvert d\rvert}`$ over the valid mark patterns in that state, omitting strings. Use only positive weights. The restricted query has squared norm exactly $`W_s`$ at every word. For a merge $`W_s=\sum_{u,v\to s} W_u W_v`$ with only accepted pairs in the sum. At the root this is $W$. This choice permits branching over fine degrees in the inherited lists because we only need the bound (15).

For any piece the column space of $A$ flattened with that piece as rows has dimension at most $`\rho^3`$. Indeed, projecting the complementary components onto their respective edge spaces fixes the tensor. The projections commute since these components are disjoint. For each state, mask this column space to its valid coordinates, then take an orthonormal basis of the image. Different states have disjoint supports. Below the root store the inner products of these rows with the query divided by $`\sqrt{W_s}`$. At the root use the single row $`\sqrt W A`$ instead. This returns precisely $E$. A zero space can be represented by an empty vector with zero energy.

Every parent row is a linear combination of products of child rows over the accepted state pairs. In fact projections onto each unmasked child space fix the unmasked tensor. Restrict the resulting product-space inclusion by the parent mask, which is exactly the disjoint union of the corresponding products of child masks. A discarded closed component cannot be repaired from outside. The product basis is orthonormal across and within the pairs. Therefore for one parent state form the stack, with child vectors $`x_u,y_v`$,

```math
 p_{uv}=\frac{W_u W_v}{W_s},\qquad
 z=\bigoplus_{u,v\to s}\sqrt{p_{uv}}\ x_u\otimes y_v,\qquad
 H=\lVert z\rVert^2=\sum_{u,v\to s}p_{uv} X_u Y_v ,
```

where $`X_u=\lVert x_u\rVert^2`$, $`Y_v=\lVert y_v\rVert^2`$. Changing basis gives the stored parent vector by a row-orthonormal map, possibly scaled by a number in $`[0,1]`$ at the root. The weights cancel both child denominators. If the root row vanishes take its output zero. The output energy $`Z_s`$ is at most $H$, and $`H-Z_s`$ has an explicit list of linear squares in the stack. For orthonormal rows $T$ use the coordinates of $`z-T^\top Tz`$ and, for row scaling $q$, also $`\sqrt{1-q^2}\,Tz`$. For zero output use $z$ itself. [ContrastCheck.loss](Contrast.lean) checks this calculation including optional column attenuation. It applies jointly, regardless of the number of rows per state.

## Lists and the complete edge count

A singleton has $`Z_s\le1`$ by projection, so the one table $`\sqrt{1-Z_s^2}`$ suffices there, even for a singleton root. For a merge expand the variance of $`X_uY_v`$ and use the [fourth-power identity](https://github.com/amcnamara/research-complexity/blob/0314ffca1c88029f2c2bc79f733201fbd62f1ee6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond/fourth.md) to get

```math
 \begin{aligned}
 1-Z_s^2={}&\sum_{u,v\to s} p_{uv}
    \big[(1-X_u^2)+X_u^2(1-Y_v^2)\big]\\[0pt]
 &+\sum_{u,v\to s} p_{uv}(X_u Y_v-H)^2
     +(H-Z_s)(H+Z_s).
 \end{aligned}
```

Inherit the left slots times a constant and the right slots times the **single scalar** $`X_u`$, including the square roots of the weights. Pad missing scopes by ones. Pair the loss slots locally with coordinates of the stack and the parent for the last term. Each new local amplitude has degree at most two in each child vector. Since $`Z_{\mathrm{root}}=E^2`$, finish the two signs with $`4(1\pm E)=2(1\pm E)^2+(1-E^2)^2+1-E^4`$.

Here are the two distinct sources of cost.

* **Number of slots.** Across states put $`R=1+B(1+\rho)^3`$ as a bound for the number of stored coordinates plus one. The total stack dimension at a merge is at most $`R^2`$ since every accepted pair goes to one state. There are $`O(R^4)`$ new slots including the variances. An inherited slot has at most $B$ choices of sibling state per level. Thus the number for either sign is $`O(m R^4 B^{O(\log(m+1))})`$. No coordinate of dimension $`\rho`$ is chosen along the path. Even the fine-state factor is $`2^{O(\log(n+1)\log(K+1))}`$.
* **Cost of one scalar.** At each piece carry one, all entries, all pairwise products of entries, and the selected slot at and above its creation. Each function expands in at most $`O(R^4)`$ disjoint products of the two child families. This includes a pair of bilinear forms by grouping the two left entries and two right entries separately. Inherited slots use only a sibling function for their multiplier. Hence $`O(mR^6)`$ edges and gates suffice for one amplitude. Singleton sites use at most two bits with a fixed split. Fold empty scopes into coefficients, and implement unary steps as smooth linear combinations. Removing these steps from the hierarchy gives one binary tree on the observed bits. The same unmasked column-space argument implements each $`a_i`$ there by contracting the marked alphabet with its local query. Its cost is polynomial in $`m,\rho,hK`$.

For every pair and sign multiply its list by $`(a_i\pm a_j)\sqrt{L/(4J)}`$. The factors of $`\sqrt L`$ are unary and one constant. For the overlapping functions, and then again for each self-product, use the [ordered pair cache](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md) on equal scopes. Multiply unary tables entrywise. For products match their two equal child scopes, for two sums distribute over both, and for a mixed pair distribute over the sum. Each call descends in at least one gate, and every resulting product has disjoint inputs with the fixed split. For fan-ins $`d_i,d_j`$ each ordered pair contributes at most $`(1+d_i)(1+d_j)`$ edges. Summing bounds one compilation by the product of the two gate-plus-edge counts. Products of unary tables on a bit are integrable by summing two values. No product gate with overlapping children is needed.

The last operations multiply sizes only a constant number of times. Charge all $`2J^2`$ choices of pair and sign, every slot, even separate compilations and one final link for every square. Since $J$ is polynomial in $n$, $`h=128K`$ and $`\rho\le(1+r)2^{O(K^2)}`$, the total is $`(1+r)^{O(1)}2^{O(\log^2(n+1))}`$ with absolute constants. The real coefficients can be chosen in advance irrespective of encoding cost. This proves the frozen size guarantee.
