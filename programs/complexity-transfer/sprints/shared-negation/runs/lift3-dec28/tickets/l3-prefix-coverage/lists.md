# A positive can require one larger common list

Use [the saturated family and notation](extreme.md) and keep the exact operations of [the supplier at the assigned revision](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md#changing-the-auxiliary-columns-in-a-single-step). For a list $j$ the old image is the set of right sides reached by the real prefix and that list of auxiliary columns. Call a collection of right sides **jointly covered** if one old image contains all of them. The source list may depend on the collection.

Put $`k=\min(9g+2,\lfloor\log_2(p+1)\rfloor)`$. At one live pair on one legal positive, **every collection of at most $`k-1`$ arbitrary right sides can be jointly covered**, while every trial still loses the positive. The rank and map requirements can hold throughout that positive and surjectivity can hold at every other pair there. All other promised masks can have ordinary good majorities in that same bank. At $`P=65536`$, $`g=16`$ this gives $`k=8`$. The failed arity grows for every diverging width, including when $`g=o(\log_2\ell)`$.

The near converse explains the use of a common list. Given a particular new solution in the exact update, one old list covering all terms of its prescribed sum is sufficient. This list can depend on the step, the destination list, the name and the vector. Indeed, remove the new coordinate and zero the old auxiliary vector. For each term after the first choose any preimage in that list. Add those preimages to the remaining real vector. The result is a preimage of the first term. This decomposition is literal even for repeated or zero terms. The example concerns the unaltered syntax of addition from names with **one old list per addition chain**. It leaves room for using different names, larger grouped terms or different representations.

## A controlled last pair of positions

Use the positive with first block distinguished, switch word zero and $`g-1`$ omitted spares, of size $M$. Call it $S$. Reorder the ordinary columns so that the last three positions are private directions of the distinguished block. Put $`S_0=S\setminus\{n-1,n\}`$ and $`w_0=M-2`$. The old prefix at $`n-2`$ has size $`w_0`$. Write $`U,V`$ for the first two basis vectors in dimension $k$. Prescribe a linear projection $Y$ on the bottom coordinates with
```math
 Y B_{S_0}=0,\qquad Yt=U,\qquad Y B_{n-1}=V,\qquad YB_n=U+V.
```
The notation includes the extension of $Y$ by zero on the units. In the distinguished block the three terms in the projection of the enabled closer sum to zero. Set $`Yf=U`$ and set $`Yf'`$ to the third basis vector. Use omitted spares and unused bottom directions to complete the rank, assigning a nonzero value to every omitted spare. There are $`g-1`$ omitted spares and $`8g`$ unused directions, sufficient even for $`k=9g+2`$. All alternatives among the switches and closers outside $`S_0`$ have nonzero projection.

For the $F$ permanently unused columns cycle through all nonzero projections and take each full column uniformly in its prescribed fiber, independently. Keep all nonunit tops independent uniform. Then
```math
                 YB_i\ne0 \quad\Longleftrightarrow\quad i\notin S_0.
```
The [distance and rank estimates](extreme.md#a-saturated-member) still apply. A functional outside the row span of $Y$ is uniform on each prescribed fiber of a free column. Any nonzero functional inside that row span already hits at least $`\lfloor F/(2^k-1)\rfloor 2^{k-1}\gt M/32`$ such columns. Use the first valid lift as before. The negative controls and the two lower paths still work on this same variant with the last private position enabled. The bottom calculation for $S$ is untouched by the lift. In particular omitting one of the honest blocks from the explanatory model cannot turn the right side into a column of the previous real span.

## Images at the critical prefix

In the compression $C$ prescribe the last $k$ rows of the first $`w_0`$ rows to be $Y$. In row $`w_0+1`$ use the first coordinate of $Y$. Thus this extra row vanishes on $`B_{S_0}`$ and $`B_{n-1}`$, and has value one on $t$ and $`B_n`$. Repetition of a row is allowed. The remaining rows use the original random law.

Use all $`2^k-1`$ linear hyperplanes $W$ of the projected space as images of lists, distributed as evenly as possible over the $p$ choices. Prescribe each list's columns in those $k$ rows and the extra row as follows.

* If $`V\in W`$, take a basis of $W$ padded by zeros and put zero throughout the extra row.
* If $`V\notin W`$, exactly one of $`U,U+V`$ is in $W$. Denote that one by $I$ and the outside one by $O$. Choose a basis of $W$ whose sum is $I$. This is possible by sending the sum of any basis to that nonzero vector by an automorphism. Pad with zeros. Give one padding column a one in the extra row, zero elsewhere in that row. The resulting image on the specified rows is $`W\times\mathbb F_2`$.

All other entries of the lists are independent uniform. Require at the critical prefix that each list combined with the reals spans **the entire preimage of its hyperplane** through row $`w_0`$. The simultaneous estimates below justify this. It makes joint coverage of any $`k-1`$ right sides automatic, by choosing a hyperplane containing their projections. There is no surjective list.

## Why every route loses

Fix an otherwise good trial on $S$. Since $`|S|=M`$, no other anchor can accept and both final positions force include with the exact counts. Upper bounds on the tables need only separation, so through the critical prefix each stored presence implies existence of a solution for that old list and name. For the penultimate inclusion, within a fixed source list every good old labeling sends only genuine solutions for the particular chosen coefficients. A minority of other labelings cannot set even one otherwise impossible destination bit.

Consider at the penultimate prefix the two names $`Ct`$ and $`CB_n`$ needed for the last inclusion.

1. A destination list with $`V\in W`$ cannot represent either. The extra row is zero on the real prefix and this list and is one on both names.
2. For a destination list missing $V$, take the name with projection $O$. Since the previous real prefix projects to zero, the new real coefficient must be one and the new auxiliary columns must sum in projection to $`O+V=I`$. This uses every one of the $`k-1`$ basis directions, even if a zero or a repeated name could also be used. The old terms include the name projecting to $O$ and every one of those basis names. Their projections span dimension $k$. **Every old list misses at least one term.** Complete presence fails for that entire addition chain. A choice of coefficients violating the displayed necessary equation could send a spurious bit only from a bad old map. The vote inside each old list removes it.

Consequently no penultimate list has both names. In the last step a new real coefficient of one would require both at a single old list. A zero coefficient cannot yield a genuine destination vector with zero auxiliary part, because the real projection would be in the span of $V$ while the target projects to $U$. In the latter case a surviving row claiming zero auxiliaries requires care. The result from the good penultimate maps is bounded by the table of actual solutions with last real coefficient zero. Bits outside that smaller table are killed by the vote. A good final map is injective on the full destination fiber, hence also on this smaller set. No complete row there can pass the zero test. This handles different surjectivities, arbitrary mixtures of colliding maps, zero signs, earlier skips of disabled positions and all later votes. The trial rejects a genuine positive. Repeating with the same prescribed images makes every trial reject.

There is a direct comparison for arbitrary right sides. If $p$ proper subspaces cover every tuple of $h$ right sides jointly in a space of dimension greater than $h$, then $`p\ge 2^{h+1}-1`$. Enlarge them to hyperplanes. Their nonzero normals meet every subspace of codimension $h$ in the dual. If the dual dimension exceeds $`h+1`$ and some nonzero vector is missing, quotient the dual by its line. All selected images remain nonzero and hit every required subspace by taking inverse images. Iterate. If no vector is missing there are already enough. At dimension $`h+1`$ every line is required. At ambient dimension at most $h$ a spanning tuple forces a surjective list. Thus the example attains the maximal arity of this potential shortcut whenever $`k=\lfloor\log_2(p+1)\rfloor`$. This particular count quantifies over arbitrary right sides, a stronger test than quantifying only over names.

## Completing the same bank

For any fixed promised mask and pair in the supplier range, remove at most $`k+1`$ prescribed rows. The remaining real rectangle on a basis of the enabled span has the ordinary law. Rank below $`w-b`$ costs at most $`4\cdot2^{-(r-k-1)^2}`$. Here $`k+1\le r/2`$ since $`u\ge22`$ and $`\log_2(16u+2)+1\le\sqrt{20u}/2`$ there, with the difference increasing.

At every pair except the critical one, at least $`p/8`$ lists fill all specified rows together with the real prefix.

* With only $`j\lt k`$ projection rows, at least half the hyperplanes project onto these coordinates. The exceptions have normals supported there.
* With all $k$ projection rows, a prefix of size at least $`w_0`$ contains an outsider to $`S_0`$ unless its enabled set is exactly $`S_0`$. That equality can occur here only at $`i=n-2`$, $`w=w_0`$ on $S$. Indeed position $`n-2`$ must be enabled and the two remaining positions are needed to reach $M$. Let $y$ be the nonzero projection of an outsider. At least a quarter of hyperplanes miss both $y$ and $V$ by the two prescribed values one of a normal, also when $`y=V`$. Their lists suffice even with the extra row. Balanced repetition gives at least $`p/8`$ eligible lists.

Condition on the real columns and adequate rank. In the quotient of the first $w$ rows by the reals, failure of an eligible list to span requires a nonzero functional. One vanishing on all free row directions is already excluded by the specified rows. For any other one the $d$ tests are independent fair bits. Thus the probability is at most $`2^{b-d}`$ per eligible list. These choices are independent across lists. The maps retain their original independent law conditional on columns. Including the rank estimate and the union over pairs, the failure probability for a fixed mask, omitting only the one surjectivity condition, is at most
```math
 \epsilon'=2^{2u}\left(4\cdot 2^{-(r-k-1)^2}+2^{-6p/8}+p2^{-2p}\right)\lt1/128.
```

At the critical pair the old rank before compression is $`w_0-7g`$ since both deleted positions break the same distinguished block with no dependence. The free rectangle gives rank at least $`w_0-7g-k-3`$ except with probability $`4\cdot2^{-9}`$. In the preimage of a hyperplane the remaining deficit is at most $`7g+k+2`$. Apply the same functional count within that preimage. The extra chance that **some** list fails to span its desired preimage is at most $`p\,2^{-(r-k+4)}\lt1/16`$. The latter inequality follows from $`k+1\le r/2`$ and $`p\le17u`$ for $`u\ge22`$.

Condition each trial on the requirements for $S$ and on these preimages. This has probability above one half. Each other fixed mask then has failure probability below $`2\epsilon'`$. Independent draws and the [same last union over masks](extreme.md#simultaneous-choices) give the asserted fixed bank. The pin's actual surjectivity premise blocks this construction. In particular simultaneous coverage of **all** the names for **one** required update would already block its critical omission.

[Finite tests](lists.py) use only prescribed hyperplanes, flags for subsets of terms, and numerical counts. Run `python3 -B lists.py`. The bank, adverse implication and scaling are hand proofs.
