# Short dependencies on both sides of one exposed face

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author theorem for the [original product test](../../../../TRANSFER.md#6-coordinated-recovery). The estimates are unconditional implications of **escape from the support tests**. They require no numerical upper bound for the joint table. The [regular-matroid application](regular.md) is separate.

## 1. Two necessary conditions

Use $`r=m=\lfloor n/12\rfloor`$, $`D=n(n+1)/2`$. Fix $`\delta\gt0`$. Suppose one physical addition admits **no** independent tuple on $m$ bits with $`(3/2)^{m/t}\ge n^{2+\delta}`$. Allow any polynomial-length nonnegative representation of its deficit table on **all** mixtures and actual vertices, $`T_\lambda(z)=d_\lambda^\top j(z)`$, of length $a$. Every winner, tie and loser is included. For a given mixture any nonnegative $d$ reproducing all these entries is a representative.

Let $M$ be the span of the changes of columns $j$. Let $P$ map them to the changes of pure losses as functions of a mask of size $r$. This map is linear and well defined by evaluation on pure rows. Take $`H=\ker P`$. These are the [invisible changes](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/directions.md). Any representative obeys

```math
 d^\top x=\mathbb E_\lambda(Px)(A)\qquad(x\in M) .                         \qquad (1)
```

Differences of losses are affine in the law, and quadratic in the pure mask bits. One can enlarge $M$ if (1) still holds with a fixed linear $P$ taking values in those quadratics, restricting to the admissible representatives in (1). In particular use **any** lift, $a$ its inequality count. Take $j$ to be slacks of fixed preimages, $M$ the direction space of feasible slacks and $P$ induced by the negative readings. Slack-preserving directions have zero image by boundedness. Supporting multipliers exist by linear programming duality, also for unbounded fibers with bounded image. They satisfy (1).

Write $A_M$ for an equation matrix with kernel $M$ and $W_H$ for a matrix with row space $H$, both on the $a$ coordinates. For any matrix $U$ let $`G_l(U)`$ be the maximum nullity of a column restriction in which every at most $l$ columns are independent. Fix $`0\lt\alpha\lt1/2`$, $`0\lt\sigma\lt1`$ and let $`l=\lfloor n^\alpha\rfloor`$, $`s=\lfloor n^\sigma\rfloor`$.

**There exists a mixture such that for every representative there, with positive support $I$, we have**

```math
 G_l((W_H)_I)=\Omega(n^2),\qquad G_s((A_M)_{\bar I})=\Omega(n^2) .       \qquad (2)
```

The second assertion here is for the **lift** choice of $M$ and its supporting multipliers, with the preimage interpretation above. The first holds for any of the indicated representations. In both estimates we obtain independent directions on a single restriction with their projections still distinguishable. The restrictions are disjoint. All constants can depend on the fixed exponents and polynomial budget. The proof below also works with a fixed power $`n^\kappa`$ for the number of recovered bits, for sufficiently small $`\kappa\gt0`$ depending on $`\alpha,\sigma`$.

## 2. The tied word argument

Write $F$ for the full list of winners at a given law and $`M_F`$ for the span of their chosen column changes. All positive coordinates of every representative vanish on all winning columns, hence annihilate $`M_F`$.

Use a word cube with $u$ independent bits, $`u\le r`$, repeated literals allowed when both signs are present, singleton free bits allowed, at least one complementary pair, two fixed ones and at least $`r+2`$ fixed zeros. Use mode $01$. Call the size-$`r`$ masks hitting every such word once or twice tight. For any law on these masks let $V$ be the space of mask quadratics on the layer vanishing on all those tight masks. Then

```math
 \dim V-\dim(V\cap PM_F)\le E,\qquad E=O_\delta(\log^{64}n).           \qquad (3)
```

Here is the transfer from [the earlier rank review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-ranks/review.md#rank-on-tied-words) at `b9e6279df46ee0fcac48f796425f4897ef0a03d4`. We use the new [exact theorem](selection.md) in place of the numerical rank premise.

* Every member of $V$ is symmetric in the fixed zeros. Swapping two of them gives, when exactly one was present, an affine difference on the remaining $r-1$ entries. It vanishes for a pin plus zeros, including when one zero is replaced by any other nonpin. Hence all coefficients except the pin's are equal. It also vanishes on a complementary pair with zeros without the pin. Thus the swap difference is zero. We use $`u\ge1`$, as in all probes here.
* Average over the fixed zeros. With $h$ other selected positions the single and pair probabilities on $f$ zeros are $`(r-h)/f`$ and $`\binom{r-h}2/\binom f2`$. This gives a quadratic in the nonzero positions, $`c-\sum l_i x_i+\sum_{i\lt j}B_{ij} x_i x_j`$ with $`B_{ii}=l_i`$. Pins alone and with another label give $`l_p=c`$ and $`B_{pj}=l_j`$. An opposite pair $i,k$ alone, with a pin and with any third label gives $`l_i+l_k=c`$, $`B_{ik}=0`$, $`B_{ij}+B_{kj}=l_j`$ including the endpoints. Repeated literals have identical rows by the common opposite. A singleton free bit is already its own positive representative. Thus evaluations on all subsets of the $u$ designated positive literals, padded by zeros, determine the entire function. In particular $`\dim V\le1+u+\binom u2`$.
* Choose a generic positive average of all tight masks close enough to the given law to keep its strict losers out. Avoid every proper pairwise tie section. Its winning list $`F'\subseteq F`$ has all differences vanishing on all tight masks. Dilute by the padded subsets at one small common positive weight, preserving exclusion of all vertices outside $F'$ on the hull. This is a surviving subset table. The differences on the moving list are exactly the padded differences times that weight. By [selection](selection.md) their rank is at least $`1+u+\binom u2-E`$, since otherwise an exact single-vertex test and repetition on blocks achieve the forbidden score. These differences come from $`V\cap PM_F`$ up to sign. This proves (3).

Fix a linear map $L$ from the space of layer quadratics to $M$ with $`PL`$ the identity on $PM$ (extend a section linearly). For any $`v\in H^\perp`$ supported on $I$, let
```math
 \phi_v(f)=v^\top L(f).
```
If $`f\in PM_F`$, then $`L(f)`$ differs from a member of $`M_F`$ by a vector in $H$. Hence $`\phi_v(f)=0`$. In particular the image of the entire space of these functionals on **any** family of quadratics in $V$ has rank at most $E$. This remains valid for every subset of the vectors $v$, with the same law.

## 3. Encode masks, test by words

Choose $`\alpha\lt\tau\lt1/2`$. Use the sums of [the spreading construction](spread.md#1-many-singleton-intersections-at-constant-total-size), taking $b,d,t$ there so that

```math
 \beta=\log_b(d/2),\qquad
 \tau\beta\gt\alpha,\qquad
 1-\tau+\tau\beta\gt\tau+\alpha .
```

This is possible by taking $`\beta`$ close to one. In this section $t$ denotes a digit count only. Take $u$ a power of $b$ of order $`n^\tau`$. Make $`g=\Theta(n/u)`$ separate groups, each with the same layout of the sum construction on $u$ initial bits, including all levels. The total number of positions per group is at most $2u$. Use two physical labels per position, one for each literal, and one label per input pattern in each block occurrence. Also include one reference label per group. This costs at most $`C_b u`$ labels per group.

Use $`h=\Theta(n)`$ distinct item labels in a separate bank. Reserve a complementary spare pair for word probes outside all defining masks. Fix a background label $w$, two word pins and a reserve of $`\Theta(n)`$ fresh labels. Choose constants small enough that the groups, items, spare pair, reserve, pins and $w$ occupy at most $`r/2`$ labels in all. The rest supply padding. No growth of $b$ with $n$ is needed.

Choose an independent fair orientation of each complementary pair of position labels in each group. A defining mask takes

* one group and any assignment of its $u$ initial bits, with the subsequent bits set by the sums,
* the corresponding one label of each complementary pair in this group, the occurring pattern label in every block there and that group's reference label,
* one arbitrary item, the common background $w$, and padding to size $r$.

For each position $i$ in group $j$ let $`D_{ji}`$ be membership of its physical first label minus membership of its second, **before** naming an orientation. Write $`X_k`$ for item membership. Define a fixed vector in the item space for each $v$ by

```math
 Z_{ji}(v)_k=\phi_v(D_{ji} X_k),\qquad 1\le k\le h .
```

The arrays $Z(v)$ are fixed before the orientations since $L$ was fixed first. A mask in group $j$ reads $`D_{ji}=\omega_{ji}(2y_i-1)`$, with $`\omega_{ji}=\pm1`$ the orientation and $`y_i`$ the encoded bit. Other groups read zero.

**Large rank on initial positions.** At a generic strictly positive mixture of the defining masks, the space of arrays $Z(v)$ on initial positions for $`v\in H^\perp`$ supported on $I$ has rank at least $`guh-E`$. To see this, first take one auxiliary word cube with both physical labels of every initial pair and all items as individually free bits. Include the two pins and the complementary spare pair. Every mixed product of an initial label with an item lies in the vanishing space of this cube, by taking the mixed difference in those two bits of the word loss $`g_0(j)=(j-1)(j-2)/2`$. Its second difference is one. This cube has tight masks, for instance a pin with padding.

Applying (3) at that auxiliary law gives codimension at most $E$ in the full image $PM$ for the span of the mixed products. On the span of $`D_{ji} X_k`$ at initial positions we consequently lose rank at most $E$ replacing the identity by $PL$. On defining masks, the original evaluations have rank $guh$, since the signed Boolean vectors span on the initial positions and each group and item can be selected separately. For generic weights and any support $I$ occurring there, the evaluations against all masks in the list lie in the image of $`H^\perp`$ supported on $I$ after applying $L$. Indeed exclude the proper linear spans of weight vectors admitting each support, finitely many. For remaining supports the admissible weights span the full space, and use (1) on the corresponding representatives. This proves the rank bound.

**Small simultaneous errors.** For each block occurrence $a'$ in the common layout write the coefficients of its equation (1) in [spread.md](spread.md) as $`c_{a'i}`$, inputs positive and outputs negative. For $v$ as above put
```math
 R_{a'}(v)_j=\sum_i c_{a'i}\omega_{ji}Z_{ji}(v)\in\mathbb R^h .
```
The entire list over $j$ has image dimension $`O_b(E)`$ for each occurrence, even though there are $g$ groups.

Indeed in each group a bit $i$ of this occurrence, input or output, obeys the two following partition identities on the encoded assignments. The pair of its two labels sums to the reference. Also its negative label plus all pattern indicators where its value is one sum to the reference. Both sides are zero on other groups. For either identity, simultaneously in each group let a separate logical bit choose the left side or the reference in a word. Keep all items individually free, the two pins on, and a complementary spare pair as above. Set everything else to zero, including $w$ and padding. Every defining mask hits once plus possibly its item. Mixed differences between a group choice and any item produce precisely the differences of the two sides times $`X_k`$ on the **whole** layer. By (3) the array of all these values under $`\phi_v`$ has rank at most $E$.

Subtracting identities expresses the positive label by the appropriate pattern sum. Thus the oriented difference of labels agrees, modulo those errors, with twice this sum minus the reference. Combine with $`c_{a'i}`$. Pattern terms cancel by the binary sum and reference terms cancel since $`\sum_i c_{a'i}=0`$. At most a constant depending on $b$ times $E$ dimensions remain. Each of the word probes can refine its own winning list, since only the subspaces in (3) for the original $F$ were used.

## 4. One orientation defeats all short dependencies

List one nonzero representative for every minimal dependency of at most $l$ columns of $W_H$. The list $`\mathcal C`$ has size at most $`(1+a)^l`$. All vectors on it belong to $`H^\perp`$. Neither the list nor their arrays depends on the orientations. For a support $I$, take the sublist $`\mathcal C_I`$ supported on $I$.

The map $`v\mapsto (R_{a'}(v))_{a'}`$ on their span has rank at most $`C u E`$, with $C$ depending on $b$, by Section 3 and the geometric series of level lengths. Record a sublist $`\mathcal B\subseteq\mathcal C_I`$ of size at most $`C u E`$ generating the whole image. The entries of the record are just **indices**, even when the coordinates are arbitrary reals. For each group set
```math
 U_j=\mathrm{span}\{Z_{ji}(v): v\in\mathcal B,\ i\text{ any position in the group}\}
 \ \subseteq\mathbb R^h .
```
Then $`\dim U_j\le 2C u^2E=o(n)`$. For every $`v\in\mathcal C_I`$ the vectors $`\omega_{ji}Z_{ji}(v)`$ in the quotient $`\mathbb R^h/U_j`$ satisfy **all** the sum equations exactly. This follows by taking linear combinations of the recorded image vectors. There is no charge per group for choosing the record.

Fix a potential record in advance, without even requiring that it can occur. In a given group the quotient is now fixed. Call that group exceptional if **some** $`v\in\mathcal C`$ has a nonzero initial vector modulo $U_j$ but all its signed equations hold in the quotient. For any fixed candidate with such a vector, choose a scalar functional on the quotient detecting it before drawing orientations. The [spreading and disjoint-equation bound](spread.md#3-the-probability-bound-and-actual-prices) gives probability $`\exp(-\Omega_b(u^\beta))`$. It applies directly to the fixed scalar coordinates with independent signs. Even after the union over $`\mathcal C`$ the same order holds since $`l\log(1+a)=o(u^\beta)`$.

For the fixed record the exceptional events in the different groups are independent. The chance at least $`g/4`$ groups are exceptional is at most
```math
 2^g\exp(-\Omega_b(g u^\beta)).
```
All records together cost at most $`\exp(O_b(u E l\log(2+a)))`$ choices by padding. This has logarithm $`o(g u^\beta)`$ by $`\tau+\alpha\lt1-\tau+\tau\beta`$. Hence there are orientations good for **every** record. Choose them before the mixture and representative. This order allows the winner list, support, real linear combinations and record to vary in response.

At these orientations take the generic mixture of Section 3. On each nonexceptional group for the actual record, every short dependency supported on $I$ has its initial vectors in $U_j$. The rank of their initial arrays is at most
```math
 guh/4+2C g u^3 E\le guh/3
```
for large $n$. Here and below short dependencies may include nonminimal ones, since subtracting a supported minimal relation eliminates a coordinate and decomposes any dependence within its support. The full rank on $`H^\perp`$ supported on $I$ is at least $`guh-E`$. Quotient the initial array space by the images of all the short dependencies. Rank $`\Omega(n^2)`$ remains.

While there is a nonzero dependency with zero image in this quotient, remove a coordinate on which it is nonzero. Subtracting multiples preserves the quotient image on the remaining dependency space. At termination the image is injective, all short dependencies are absent and the nullity is at least $`\Omega(n^2)`$. This proves the first half of (2).

## 5. The other side at this same mixture

Use the lift interpretation. At the generic law just chosen let $F$ denote its exposed face. For any supporting multiplier with support $I$, **every preimage** of every point of $F$ has all $I$ slacks zero, by nonnegativity and zero deficit. To keep this restriction, dilute the law by a small common positive fraction of every mask in the following list. Use one moving law per subset of the fresh reserve, padded uniformly outside the reserve and $w$ to size $r$. The words select $w$ and an arbitrary subset of the reserve. The old law hits each word once. All new entries have the subset losses with the same scale. Take the padding from a fixed disjoint pool of $r$ zeros, so affine price readings are quadratic in the moving subset. The fraction can be taken small enough to keep old losers out throughout the hull.

Apply [the short-dependency argument](girth.md#2-charging-a-single-physical-lift) on this fresh linear-size cube to $A_M$ and length $s$. Its equation space is just the affine hull of feasible slacks. At the new tight base all winning preimages are still over $F$. The deletion therefore starts inside $`\bar I`$, for **every** supporting multiplier at the previous mixture. Unless the second rank in (2) holds we obtain the forbidden test. This argument uses the entire preimage for the lift and does not require a factorization's chosen columns to fill such a preimage.

All uses of (3) and the final deletion admit $`E=(64(1+b'+\binom{b'}2))^{32}`$ if there is no exact one-vertex extraction of $b'$ bits on the retained tables by [selection](selection.md). In particular choose $`b'=\lfloor n^\kappa\rfloor`$ with
```math
 0\lt64\kappa\lt\min(1-2\tau,\ 1-\tau+\tau\beta-\tau-\alpha).
```
The same small-error estimates hold. Failure of (2) therefore forces a tuple of price $`\exp(\Omega(n^\kappa))`$ by [block repetition](rounds.md#3-length-and-physical-price). This strengthens the conclusion for classes violating a rank requirement, without resolving the cost for arbitrary dense matrices.

The new step beyond [the hidden branchwidth test](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/directions.md) is the simultaneous control of all short dependencies on the active side, without a tree or a numerical hypothesis. [The prefix argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/prefixes.md) counts choices of masks to force large ranks in $H$. It permits high rank generated by many small overlapping dependencies. Here the fixed record captures only the errors of the word probes. The disjoint supports in (2) use one physical cost throughout.
