# A cubic positive decision on four consecutive weights

**PRODUCT · circuit · candidate.** On the [requested middle interval](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2` there is a useful compression of a larger positive computation. A single copy at each residue can serve all the plausible weight guesses at a given subset. The remaining cost grows with the number of **different subsets**. This tests one mechanism for a growing width.

## Model

Use the [fixed ordered split comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`, with the same labelled four-regular host, matching, requests, split trees and first-core singleton charge fixed before all circuits. Accept the upward closure $U$ of coherent binary edge assignments and reject the downward closure $V$ of common two-entry covering tables satisfying the charge. Other answers are free. Count binary AND, OR and unary NOT once per physical gate including raw complements and all shared producers. Inputs, fan-out, wires, constants and depth are free. Retain induced packing, full-alphabet Index lifting and connected rational degree as the lower premises.

Write $`P=16v`$, $`\ell=\log_2P`$, $`L=\log_2\ell`$, $`16\le g\le\ell`$, $`M=16P`$, $`m=M+2g`$, $`n=2M`$. The marked binary matrix $`[B\mid t]`$ is fixed, with $m$ rows, $n$ ordinary columns and full row rank. Every nonzero row combination and every nonzero dependence has weight above $`M/32`$. For every subset $J$ of the augmented columns require

```math
 \mathop{\mathrm{rank}}\nolimits(J)\ge\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil .
```

The only input is the raw mask $T$ of ordinary columns. The required bit is

```math
 f(T)=[t\in\mathop{\mathrm{span}}\nolimits(B_T)],\qquad
 M\le|T|\lt M+g,\quad g\le |T|-\mathop{\mathrm{rank}}\nolimits(B_T)\le7g .\qquad (1)
```

There are no signed inputs, ranks, bases, validity flags, or weights as advice. All tests on this domain are positive binary circuits. Use $f$ on the whole cube for intermediate arguments. In particular substituting a mask off the promise into a decision valid **only** on (1) would not be licensed.

## A diagnostic at one step

Suppose successful masks have fixed weight $a$ and failures weight $`a+1`$. Choose any position $i$. Ignore its input. Return zero below weight $a$ of the remaining mask and one above it. At equality evaluate span on those remaining permissions. A threshold at $a$ on the other remaining bits supplies each opposite rail at equality. Use signed binary elimination by maintaining both polarities of each internal gate. This uses $`O(M^3)`$ positive gates, including both guards and all count tests.

On either law the answer is exactly $`1-T_i`$. On a success missing $i$ the mask has not changed. On a failure containing $i$ deletion preserves failure, even if its new nullity is too low. The other two cases use the guards. Averaging over $i$ gives advantage $`1/n`$ for **every** pair of such laws, enough for $`1/(M g^{1/3})`$. Clipping to just the two original layers without omitting a position can give zero. This test does not depend on independence, characteristic supports, or a small sampler for the laws.

## A signed quotient with a fixed circuit

Here and below signed data means a pair of actual wires for each bit. Every Boolean gate on such data uses boundedly many positive gates by computing the two polarities. For example XOR and its complement each take two ANDs and one OR given both input rails.

Let $`\omega=\log_2 7`$. For a binary matrix $A$ of $r$ rows and $s$ columns, $`r\ge s`$, a fixed signed circuit of size $`O(rs^{\omega-1})`$ produces $`U,V`$ of shapes $`r\times s,s\times r`$ such that the columns of $U$ belong to the span of $A$ and

```math
                      (I+UV)A=0 . \qquad (2)
```

In particular $`I+UV`$ has kernel exactly that span, and $V$ is injective on the span. Pad dimensions with zeros and use the seven-product matrix identity recursively. A product with a single long dimension $r$ and two dimensions at most $s$ costs $`O(rs^{\omega-1})`$ by blocking, including when the summation dimension is long.

For one column $x$, use $`U=x`$, and for $V$ a unit row picking the first nonzero entry, or zero if there is none. Prefix ORs cost $`O(r)`$. Otherwise split in halves. Compute $`U_1,V_1`$ on the first half and $`U_2,V_2`$ on the second half transformed by $`I+U_1V_1`$, applying the factors in the economical order. Take

```math
 U=[U_1\ U_2],\qquad
 V=\begin{bmatrix}V_1\\[0pt]V_2+(V_2U_1)V_1\end{bmatrix}.
```

The product $`I+UV=(I+U_2V_2)(I+U_1V_1)`$ kills both halves. Columns used on the second half lie in the original span as well. The merge costs $`O(rs^{\omega-1})`$, summable over the binary recursion since $`\omega\gt2`$. This proves (2) without data-dependent circuit dimensions.

To forget a set of permissions with signed enable bits, apply (2) to the corresponding columns, replacing disabled columns by zeros. Apply $`I+UV`$ to all remaining columns and the mark. Apply (2) again to this resulting list **including the mark**, and use the new $V$ on it to reduce the row count to at most the length of that list. This preserves all remaining questions, even if the mark lies outside the remaining span. The mark is never made available as a permission. With initial dimensions $`O(s)`$, padding either axis as needed and dropping rows of $V$ associated only with padded zero columns, the cost is $`O(s^\omega)`$. At a split with $a$ remaining columns the second use can simply pad only the row count and split unequal halves using $`a+1`$ columns, so no column padding in its final output is necessary.

## One copy per residue

Use [the shared bin recurrence](../l3-window/proof.md#combining-smaller-tests) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319` with [its independent check](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`. We work on permissions and write $k$ for the surplus. First require acceptance of successes at weight $a$ and rejection of failures at all weights from $a$ through $`a+k`$. Work on inputs of total at most $`a+k`$. The root combines positive bits only.

At a node $S$ of active positions, put $`r(S)=|S\cap T|`$. For every $`0\le u\le|S|`$ compute

```math
 A_S(u)=[r(\bar S)+u\ge a],\qquad
 L_S(u)=A_S(u)\land[r(S)\ge u] .
```

If $`L_S(u)=1`$, then $`r(S)-k\le u\le r(S)`$. Thus there is at most **one** live $u$ per residue modulo $`k+1`$. Call a live $u$ matched when $`r(\bar S)+u=a`$. For each residue we will produce just one signed matrix on $S$ with mark. At a matched live index of that residue it represents the quotient by the span of all enabled exterior columns, in the sense of preserving every remaining membership question. Nothing is required of this matrix otherwise.

At the root use the fixed matrix and $`A_S(u)=[u\ge a]`$. For a smaller node $H$ choose just one incoming edge from $`S=H\sqcup Q`$. Generate its $A$ table by

```math
 A_H(u)=\bigvee_{j=0}^{|Q|}\left(A_S(u+j)\land[r(Q)\ge j]\right).
```

For a particular child residue take the candidate guards for all $u$ of that residue and all $j$,

```math
       L_H(u)\land A_S(u+j)\land [r(Q)\ge j] .\qquad (3)
```

At a matched live child, only its index can occur, and the unique passing $j$ is $`r(Q)`$. The parent at $`u+j`$ is itself matched and live. Group the guards by parent residue **before** routing either rail of each parent entry. Mask both rails by the corresponding grouped guard and OR over residues. Likewise group the guards by $j$ to give both signs of the bits on $Q$ by testing each omitted count there at $j$. There is no requirement of accurate signs from an unmatched child. Apply (2) to forget $Q$ once on these selected data.

At node size $s$ the choices in (3) cost $`O(s^2)`$ per child over all pairs. All unary thresholds including those for every omission can be computed in $`O(s^2\log^2(2s))`$ by a binary comparator sorting network per omission, replacing each comparator by AND and OR. For clarity, one can merge two sorted lists of length $b$ by reversing the second, comparing opposite halves and recursively merging the two resulting bitonic halves. On binary bitonic data the ones occupy a cyclic interval. The larger half contains all ones when there are at least $b$, and the smaller half is zero when there are at most $b$. Each remaining half is again bitonic. This gives the usual $`O(s\log^2(2s))`$ sorting cost after padding. Alternatively use prefix and suffix tables and the fixed selected threshold with slack as in [the earlier calculation](../l3-priced-components/counts.md#a-positive-computation-for-one-cut) at `d5b555c6b78d1969b50d0dceea9f88cc36011658`. The live-residue selection and the matrices therefore cost $`O_k(s^\omega)`$ per split for fixed $k$, including all children.

### Reusing the answer

At a node need a bit $`T_S(u)`$ only under the matched live condition. Require one for successes with $`r(S)=u`$ and zero for failures with $`u\le r(S)\le u+k`$. If $`|S|\le k`$, enumerate the subsets of $S$, testing that their columns in the selected matrix sum to the mark and all their raw permissions are present. The equality test uses only the signed matrix. The enumeration costs $`2^k`$ times a polynomial in $k$.

Otherwise split into $`k+1`$ nonempty bins. Let

```math
 \begin{aligned}
 p_Q(u)&=\max\left(\{0\}\cup
 \{j+1:0\le j\le\min(u,|Q|),\ r(Q)\ge j,\ T_{S\setminus Q}(u-j)=1\}\right),\\[0pt]
 T_S(u)&=\left[\sum_Q p_Q(u)\ge u+k+1\right].
 \end{aligned}
```

Out-of-range indices are zero. At a required success $`j=r(Q)`$ calls a matched live child for each bin, giving the full sum. At a required failure a bin with $`r(Q)\gt u`$ contributes at most $`u+1\le r(Q)`$. For the other bins $`j=r(Q)`$ gives a matched live child with the same surplus, so fails. The sum is then at most $`r(S)\le u+k`$. Earlier or alternate choices giving arbitrary answers cannot interfere. Use unary maxima by suffix ORs and sort the concatenated unary lists. The cost for all $u$ is $`O_k(s^2\log^2(2s))`$. All child answers are reused regardless of which edge passed the matrix down.

Start from $k$ balanced bins and split a largest bin in halves at each stage. Keep every union of $k$ current bins. Each union containing the splitting bin now has $`k+1`$ parts and supplies the children omitting one. Every new union has such a parent by either restoring the split bin or merging the halves and adding one previously outside bin. Unchanged unions persist. At $b$ bins there are $`\binom{b-1}{k-1}`$ splits at size $`O(k n/b)`$, since the largest bin is at most twice the smallest plus one. For an exact interval of $`k+1`$ weights, use a root for each possible lower anchor $a$ in that interval, AND it with the total threshold at $a$, and OR the answers. At a success take its own anchor. At a failure all eligible anchors must reject. Optional exterior guards clip above and below. For fixed $`k\ge1`$ the size bound is

```math
 O_k\left(\binom nk+
 \sum_{b=k}^{n-1}\binom{b-1}{k-1}(n/b)^\omega\right)
       =O_k(n^{\max(k,\omega)}) .\qquad (4)
```

For $`k=0`$ use a signed fixed layer and (2) at cost $`O(n^\omega)`$. Thus widths through three have subcubic price and width four has cubic price. The same constant covers all inputs and matrices with $`O(n)`$ rows. In particular the decision need not be told the enabled nullity.

## What this compression retains at growing widths

For clarity, without hiding the dependence on $k$, the matrix routing enumerates at most $`k+1`$ residues per end, at most $`k+1`$ children per split, and $`k+1`$ root copies. The split cost is bounded by a polynomial in $k$ times $`(kn/b)^\omega`$. Terminal cost at most $`2^k`$ times a polynomial in $k$ per union and per anchor suffices. With $`k=g-1\to\infty`$, the unpruned computation instantiates $`\binom nk\ge(n/k)^k`$ terminals, exceeding every fixed polynomial. This is a limitation of the instantiation, without a gate lower bound for arbitrary equivalent circuits.

There is a growing parameter at **fixed cubic price** which will be useful for testing distribution-dependent omissions. Let $I$ be a fixed set of $q$ original positions. A positive circuit can return $`f(T)`$ on a window of $w$ consecutive weights of $`T\setminus I`$, for **all** settings of the omitted bits. Use one copy of (4) for each $`A\subseteq I`$ with those columns enabled and the rest of $I$ disabled. Precontract their span first since $A$ is fixed. AND the output with all bits of $A$ and OR the results over $A$. The actual subset supplies the true answer and smaller subsets cannot create a false acceptance, by monotonicity. Clip with two exterior count guards. For $`w=3`$ and $`q\le\ell/10`$ this is $`O(2^q(n^\omega+q))=o(M^3)`$ as $`\omega+1/10\lt3`$. For $`w=4`$ it is $`O(M^3)`$ at bounded $q$. Shared positive input count tables are included even if recomputed in every copy. These bits can use true column interactions on the omitted set while the other permissions undergo signed elimination. Merely approximating the mask by deleting positions would need an additional witness argument.
