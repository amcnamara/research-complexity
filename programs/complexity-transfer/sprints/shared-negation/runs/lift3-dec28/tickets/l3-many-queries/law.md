# A positive scalar certificate and the first failure of batching

**PRODUCT · circuit · candidate.** One can certify the value of a coded bit from flags on the true unit names and zero fiber, even with arbitrary partial data in the upper guarantee. This uses **all** the relevant linear laws as checks. It does not give a matrix of selected laws with complementary signs for all the rows at once.

## A certificate on the augmented fiber

At a good individual long map of [the exchange](refresh.md#hypothesis-on-rank-and-information) let $`D(Y,z)=T_j(C_0Y+Ez)`$, $`H(Y,z)`$ be its $q$-bit linear label and $`c(Y,z)`$ the scalar coded bit. Work on the space $`W\times\mathbb F_2^d`$. At $R$ the fiber consists of the pairs with $`D(Y,z)=T_jR`$. On the kernel of $D$, $H$ is injective. Therefore some linear functional $u$ on the label satisfies

```math
                 c=uH\quad\text{on }\ker D .
```

Indeed take the linear law on $`H(\ker D)`$ and extend a basis. For every such $u$ there is a single linear function $`a_u`$ on the image of $D$ with

```math
                      c=uH+a_u D .                                    \qquad (12)
```

Conversely $u$ fails precisely when a **one** of $`c+uH`$ occurs at the zero name. This characterization as a positive witness of failure is useful. Absence of a witness in a partial table never certifies success of a law.

For a query $Q$ and supplied label $`h_0`$ known to describe a particular pair in the requested fiber, form the two possible flags of $`c+uH`$ at each needed unit name by OR over complete rows with the designated value. Let $`B_u`$ be the one flag at the zero name. For each desired answer $`b_0`$ take the AND over all $`2^q`$ choices of $u$ of the following expression.

* Either $`B_u`$ holds,
* or a parity of actual reported values of $`c+uH`$ at the selected units equals $`b_0+u h_0`$.

Use ordinary parity on sets of signs. For adding a term, OR over the two contributing pairs for each output value. Select between the unchanged array and the addition by the two coefficient flags. If no terms are selected the empty sum is the constant zero. A **selected** term with neither flag kills that parity computation. Repeated terms and repeated unit names are allowed. Only a zero coefficient supplied as such skips the term.

For (12) a reliable sender cannot assert $`B_u`$ and can supply only the genuine value of $`a_u`$ on each unit it answers. One such law already rules out any wrong value, even when the slot has understated rank. If the slot is true and the list onto, each such law supplies the right parity and every other choice has the positive witness. Thus the two implications hold with arbitrarily incomplete tables for soundness and full tables at an onto list for completeness. Apply the usual per-flag majority over long maps, then OR over lists. A missing sender can be silent. A faulty one is confined to its own reply to a given receiver. A requested pair, for example from [the original boundary correction (5)](../l3-common-laws/blocks.md#refresh-only-between-blocks), matters to the proof. An arbitrary external mark need not have a pair in the fiber.

A version that also checks the existence of an unspecified pair can require the selected units and zero all to have presence, then test both kinds of forms $`uH`$ and $`c+uH`$ with the corresponding targets $`u h_0`$ and $`b_0+u h_0`$. The selected units admit a sum pair. If the requested projection lies outside the true affine image of the sum fiber, some separating form is constant on that fiber and kills the homogeneous space. Its zero-name one flag is impossible and its parity cannot match. Full tables at an onto list give the converse. Existence alone in a non-onto list does not guarantee a decomposition through the selected units.

All initial flags for all functionals per name can be formed by [the binary sign transform](../l3-dual-images/fast.md#a-sum-operation-with-smaller-intermediate-tables) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f`, in $`O((q+1)2^q)`$ gates after selecting a complete record's label and scalar flags. The recursion splits off the last label bit, ORs the two child values with the sign shifted on the one child, and evaluates both last coefficients. Precompute the parity arrays for dense list columns once. A moving boundary query of $`O(S)`$ terms then costs $`O((S+q)2^q)`$ up to polynomial factors in $`u_{\rm size}=\lceil\log_2(n+2)\rceil`$ per sender, including the computation of $`u h_0`$. A chain of projected affine sums gives a related price. This direct test explains which values an exact rectangular multiplication would have to preserve. Charging the last parity calculation once for **each sender at each receiving row** would still cost order $`S^2`$ before the width factors.

## A genuine conflict at the same rank index

Here is why the shorter inverse test of (9) cannot be used as a universal preprocessing of unindexed signed coefficients. Use the [same parameters and global requirements](reachable.md#scales-and-the-promise), now with $`K_{\rm top}=r-1`$ top units and identity row maps in every version. Set $`l=8S+1`$, so $`e_{r+l}`$ is the first coordinate of the payload group at rank $r$. After the top units offer two columns with respective bottoms

```math
             A_0=e_r,\qquad A_1=e_r+e_{r+1}+e_{r+l} .
```

The two lower masks take one each. The upper mask takes both. Use the same disabled zero-bottom padding for all three to reach a physical block entrance. The true lower indices are $`(r,r)`$. On the upper mask the actual count and rank are both $`r+1`$ there.

Use the same continuation for all three. First enable in order

```math
        e_{r+j}+e_{r+j+1}\quad(1\le j\lt l),\qquad e_{r+l},
```

then the successive ordinary units through $`r+B_0-1`$, then the last pivot choice of [the realization](reachable.md#columns-and-order) for either sign. Finish with $`g+\Delta`$ enabled zero-bottom columns for $`0\le\Delta\le g-2`$ and independent disabled fillers. All structured columns outside the initial units have independent fair tops. The lower weight is $`M+\Delta`$ and the upper weight one more. All final ranks are $`M-g`$, since the difference of the two pivot alternatives is the sum of the first $`l-1`$ shifts. Both nullities lie in the required interval. The choice controlling the last pivot still gives either sign. The estimates for global short supports, full row rank and all subsets in [the same proof](reachable.md#reachability-and-global-conditions) apply, with $`m-K_{\rm top}=O(S)`$ and $`F=M-O(S+g)`$.

It is essential to check the entire shift. At a lower mask the rank of the leading projection is full at every true prefix rank, with successive pivots $`r+1,\ldots,r+l`$. At the upper mask the extra difference has leading pivot $`r+1`$. Adding the first $j$ shifts, $`j\lt l-1`$, gives the leading $`j+1`$ independent rows of this tail. To see this, the difference propagates to $`e_{r+j+1}+e_{r+l}`$ after adding all $j$ shifts. At $`j=l-1`$ the new column is dependent. The single $`e_{r+l}`$ then gives full rank through its own row. The unselected pivot alternative on either lower prefix is already separated by the $`r+1`$ row when needed. Every next column is therefore covered by the common enlarged injectivity condition, with the random mark handled by the same two-fixed-bit argument as before. Simply placing a plain $`e_{r+1}`$ after the cut would allow an invisible jump to $`e_{r+l}`$ and would fail this experiment.

Set all auxiliary columns zero. The short map $K$ in (9) may just read $z$. This is a valid choice giving bijectivity on the two lower states and full coverage at their union. Use long maps with the required simultaneous separations, which exist as before. In the slot of the lower indices the name $`e_r`$, auxiliary zero and short key zero then have

* on the first lower mask, boundary from $`A_0`$ and first payload bit zero,
* on the second, boundary from $`A_1`$ and first payload bit one.

The genuine vectors have their top parts cleared. The coordinate $`r+1`$ distinguishes them at the boundary. In the upper span the difference is nonzero in the kernel of the projection of rank $r$. Its label difference at a good long map is nonzero. At the short key it is zero.

Every positive flag present on a lower input persists on the upper mask. This applies to the **physical slot** and reads, including activation, coverage and completeness. The count guard passes since the total displacement fits the width, and the one-hot index retains its meaning by the slot bound. In particular it is impossible for a positive device on these masks to return a single pair of flags that is complementary on every passing short-key unit, exact on the lower masks, and available at that same key on their union. The presence guard cannot eliminate the union. At the conflicting unit taking the two marginals independently would attach the payload one of the second vector to the boundary of the first, violating the upper condition at its good long label. With a systematic payload read this is immediate. With coded reads use any position evaluating nontrivially on that unit payload. Both codewords pass the monotone decoder on the union of the separate position flags.

Thus the first failed premise of the fast proof is **injectivity in (9) after positive coverage** when the actual rank exceeds the index. It already fails by one. Different verified short inverses or a treatment that keeps correlations until the final conditional read would require a new argument. This test refutes the unindexed complementary-coefficient interface. It gives no contradiction to the full long-label construction or to (12). The two-long-label example also illustrates why in (12) an invalid functional cannot be used as if it were an actual complementary coefficient and mixed into another sender's product.

## One bad lane

Even if all good coefficient rows are exact, using a positive two-rail implementation of the usual seven products directly across faulty rows can fail. For a two by two product in characteristic two, write the left entries as $`a,b,c,d`$ by rows, the right as $`e,f,h,i`$. The first output in the standard recursion adds

```math
           (a+d)(e+i),\qquad d(h+e),\qquad (a+b)i,\qquad (b+d)(h+i).
```

It equals $`ae+bh`$. Take $`a=b=0`$, $`e=1`$, $`f=h=i=0`$. A conflicting $d$ gives both flags at the first two terms and hence admits the wrong first output. An absent $d$ instead kills a strict parity there. The first output has a reliable left row throughout. A direct row calculation would be unaffected. The issue is reuse of a value through different additions, with cancellation in the signed identity and no consistent assignment guaranteed by a separate-sign OR. The [outage theorem](products.md#one-outage-and-one-rank-calculation) quantifies the corresponding loss for a class of arbitrary rewirings.
