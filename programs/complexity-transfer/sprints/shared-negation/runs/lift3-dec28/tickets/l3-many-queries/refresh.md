# A rectangular product for different names at an exact rank

**PRODUCT · circuit · candidate, restricted.** Fix a global refresh of [the common producer](../l3-common-laws/blocks.md) at `0c3d11cfeba262dadb159f21d327160a1b84e977`. Take $`S=b^a=n^{\sigma+o(1)}`$, $`1/2\le\sigma\lt1`$, $`p=(16b)^a`$, $`u=\lceil\log_2(n+2)\rceil`$ and notation as in [the experiment](reachable.md#scales-and-the-promise). Write $`E_n=2^{O(u/\log_2 u)}`$, $`\omega=\log_2 7`$. On the rank regime specified below, a single positive global exchange costs at most

```math
             E_n\left(n S^\omega+S^4+n S^2 2^g\right) .              \qquad (6)
```

This includes **all** $`O(n)`$ names in **each** receiving version, reconstruction of label rows, coefficients, both requested groups of $S$ future values, and arbitrary sparse sender faults. In particular per name and version, even counting the label rows of that name together, the price is at most

```math
                  E_n\left(S^{\omega-1}+S^3/n+S2^g\right).
```

For $`g\le c\log_2 n`$ and $`0\lt c\lt\sigma`$ this saves a fixed power over $`S^2`$ per request. Near $`\sigma=1/2`$ the leading term is $`S^{\omega-1+o(1)}`$ when $`c\lt\sigma(\omega-2)`$. There is no assumption that different receivers use a common query vector, or even the same protecting equations. The saving comes from recovering **only a short list of complete responses** first. All large products then use corrected constants specific to one sending geometry. An untrusted payload bit is added separately after a product. The projection network in [the earlier joint construction](../l3-joint-operands/network.md) at `9fba0e4da46cda8f982f9163d06109684204dd83` transports a bundle through $`O(S)`$ changes per edge. Here there is one rectangular product per pair of certified inverses at an edge.

## Hypothesis on rank and information

Use the original indices and flags. Let $W$ be the actual enabled image space at the prefix, $`\rho=\dim W`$, $`Z=C_0Y`$ for the common row map, $r$ the rank index and $`J=(r-\Lambda,r+\Lambda]`$ the boundary with $`\Lambda=8S`$. Each version $j$ has a rank-$r$ equation matrix $`T_j`$ on the base rows. Its row space contains the first $`e=\max(0,r-\Lambda)`$ coordinates and is supported through $`r+\Lambda`$. Its fibers at an auxiliary list $E$ of $`d=O(\sqrt u)`$ columns and a name $R$ are

```math
            Y\in W,\qquad z\in\mathbb F_2^d,\qquad
               T_j(C_0Y+Ez+R)=0 .                                   \qquad (7)
```

A name is zero or a base unit. A good long label map on $`(Z_J,z)`$ separates every pair in a fiber and has $`q=g+O(\sqrt u)`$ output bits. Use the [original guards and votes](../l3-common-laws/blocks.md#the-invariant-at-a-position). In particular at reliable versions each active slot has subrecords of the truth at good long maps, a strict majority of maps are good per list, and true indices have the full tables. Every active rank is at most $`\rho+d`$. True means the actual rank **and** actual count. At a common slot require activation and equality of both actual indices when communicating. One-hot scheduling and the two groups selected by $r$ are as in [the earlier price](../l3-common-laws/laws.md#physical-price-of-the-producer).

The exchange must be exact at true indices. For the upper guarantee against incomplete data it assumes

```math
                                  \rho\le r .                          \qquad (8)
```

It receives **no** truth or rank-comparison bit. It works on the full set of true indices, including arbitrary dependent masks. It provides the subrecord guarantee on all slots satisfying (8), even away from true counts. The original invariant permits slots with $`r\lt\rho`$. The [failure analysis](law.md) explains why (8) cannot just be dropped. This is a local replacement under a stated hypothesis.

## Positive certification of a simultaneous linear inverse

For a version and list, take an extra fixed binary linear map $K$ to **exactly** $d$ bits on the boundary and auxiliary bits. Use $`128u+1`$ independent such maps. Consider the following linear operator on $`W\times\mathbb F_2^d`$.

```math
      (Y,z)\longmapsto
                (T_j(C_0Y+Ez), K((C_0Y)_J,z)).                       \qquad (9)
```

For each name read the records with extra key zero. At the zero name also read each of the $d$ extra **unit** keys. For each read and each long map require original complete rows. Evaluate the extra key on both rails and OR the matching contributions by each data value, then vote by strict majority across long maps. Require a present complete answer for every read, using boundary, auxiliary and the version's two selected encoded bits. One set of reads passing this test will be called a certified inverse. All versions, lists and maps are tried in parallel.

Here it is important to prove uniqueness **after** testing coverage. Before that proof a bitwise vote can refer to several pairs with the same extra key. Each claimed presence at a reliable version is genuine because some good long map voted. Thus the image of (9) includes every $`(T_j R,0)`$ and every $`(0,\epsilon_l)`$ for extra unit key $`\epsilon_l`$. These span the output. Its dimension is $`r+d`$ and the domain dimension is $`\rho+d`$. Under (8) the test can pass only when $`\rho=r`$, and (9) is then bijective. Every claimed value on these reads therefore refers to exactly the same pair as every other value on that read. Completeness gives complementary rails. This reasoning works if the old tables were arbitrary subrecords. Missing inputs can silence a whole inverse.

Write $`G_j(R,k)`$ for the inverse on $`(T_j R,k)`$, with the particular list and extra key map understood. It is linear in both arguments. At true indices some old list is onto in the first component. Its homogeneous kernel has dimension $d$. The boundary and auxiliary observation is injective there by the scan hypothesis. Each independent $K$ on this observation gives an invertible restriction with probability $`\prod_{i=1}^d(1-2^{-i})\ge1/4`$. Thus the chance none works at this prefix is at most $`(3/4)^{128u+1}`$. Union over all prefixes per version leaves the earlier high-probability version guarantee, independently conditional on the common sequence. No successful choice is supplied to a gate. All subsequent local transformations are repeated over the polynomially many choices in $u$, with gates on their success flags. In particular no OR mixes coordinates of different inverses in a matrix operand.

## Recover the coefficients before multiplying

At a certified inverse of $j$ a name $R$ with key zero has a stored boundary, auxiliary value and one scalar for each group. The other $`p-1`$ code positions are generally unknown. It suffices to recover full group values for the much smaller set

1. $`G_j(U,0)`$ for every boundary unit $U$, including zero for padded indices,
2. $`G_j(0,\epsilon_l)`$ for the $d$ extra keys,
3. $`G_j(E'_{:l},0)`$ for each auxiliary column of the version itself or of a direct destination neighbor, for all lists of those versions.

There are $`O(S)`$ choices per inverse up to factors $`E_n`$. The network below has subpower degree. Compute the boundary and auxiliary parts in item 3 by linear combinations of the actual readings. They cost $`O(n(S+d))`$ gates per dense column. Items 1 and 2 are already among the readings, with rank selection for the moving units.

For any pair $`(Y,z)=G_j(U,k)`$ on this short list let

```math
       B=U+E z,\qquad
       Q=B+\iota_J\big((C_0Y)_J+B_J\big).
```

The extension $`\iota_J`$ drops padded positions. The equation in (7) ensures agreement of $Q$ and $`C_0Y`$ through $`r+\Lambda`$. Thus at any certified inverse of a reliable sender $`h'`$ at these indices,

```math
         G_{h'}\big(Q,K_{h'}((C_0Y)_J,0)\big)=(Y,0).                 \qquad (10)
```

The sender can evaluate its **one** coded scalar of this pair directly. Use its scalar values on the name and extra key units, including both signs. Sum the indicated terms by strict parity. For a dense column in $U$ or $E$ form the scalar combination **once per sending inverse and distinct column** from the $`O(n)`$ units. It is shared over all corrections and destinations using that column. There are at most $p$ times polynomially many in $u$ distinct columns in the entire trial. Rank-dependent selection of the $`O(S)`$ remaining boundary units is made once per sender with the rank flags. Thus after these preparations each request costs $`O(S)`$ up to factors in $u$, including the two-rail evaluation of $`K_{h'}`$. Missing or unmatched senders emit no flags. OR over certified inverses of the same sender only for the same requested pair. By (10) all good contributions agree even if their auxiliary lists differ.

Allow at most $`E_*`$ arbitrary vertices, with $`E_*`$ as specified below. Apply the positive product decoder at each of the short requests of a reliable receiver, retaining the decoded **whole group**, in base coordinates. A reliable but silent sender contributes a subrecord. At true indices all reliable senders can answer. Hence the coefficients are subrecords of the truth, exact at true indices. Require both groups complete on the short list before doing a fast product. Re-encode the decoded groups by the given fixed linear code to get all $p$ positions on each short request, with their two flags. One may require the full input word present before encoding it. A wrong or absent arriving bit at an unrelated long name will never alter these clean coefficient matrices. This preparation covers $`O(S)`$ names per receiver, not all $`O(n)`$ long names.

## A different right side in every column

A vertex $j$ forwarding one of the $p$ coded positions $h$ has flags for that position at each of its own $`G_j(R,0)`$, for the $`O(n)`$ names $R$. For an unmarked path they can be silent but give only genuine values. At the first vertex these are its own original coded bits. The next vertex $i$ wants the same position at its **different** anchors $`(Y_i,z_i)=G_i(R,0)`$. For each column of the batch set

```math
 \begin{aligned}
     \delta_R &=(C_0Y_i)_J+(R+E_i z_i)_J,\\[0pt]
     k_R &=K_j((C_0Y_i)_J,0).
 \end{aligned}
```

Form a matrix with columns $`(z_i,\delta_R,k_R)`$, which may be unrelated as $R$ varies. The correction matrix at the sending vertex has $p$ rows and $`O(S)`$ columns, consisting of the recovered code positions on $`G_j(E_{i,:l},0)`$, $`G_j(U,0)`$ for boundary units, and $`G_j(0,\epsilon_l)`$. Multiply by that batch over the binary field. For each requested position $h$, add the **separate** incoming flag pair for position $h$ on $`G_j(R,0)`$ to the corresponding product entry. Indeed (10) with $i$ supplying the request and $j$ answering it, and linearity of $`G_j`$, give

```math
     (Y_i,0)= G_j(R,0)+G_j(E_i z_i,0)
                  +G_j(\iota_J\delta_R,0)+G_j(0,k_R).                \qquad (11)
```

The scalar observation ignores the auxiliary part. Thus the separate addition restores the required coded bit of $`Y_i`$. Every label and index used to select the matrix comes from the common data and the designated decoded short list. The incoming bundle may contain faulty or missing positions. None is an argument of the matrix product, none gates availability of a different position, and none enters the rank or key selection. This separation would fail if a short correction were assembled by trusting a previous unverified long answer.

For fixed destination inverse, take OR over sending inverses after the separate addition. Every reliable path that contributes concerns the same destination pair, and at true indices at least one inverse exists at each reliable vertex. Use an independent copy of this computation for each desired original group. Even when several inverses pass, there is no shared choice of one of them. Each inverse has its own array indexed by the payload positions and the original names.

Signed gates use both complementary flags. Parity uses equal pairs for zero and unequal pairs for one. A binary product uses both one flags for one and either zero for zero, with a joint presence guard if used on potentially incomplete data. Scalar selections are ORs of terms gated by their selection flags. Form the full matrix on valid dual values before the seven-product recursion. Gate every returned value by all needed completeness and activation predicates. A failed check gives silence. There is no operation assigning a default value to an absent coefficient. At a faulty vertex outputs are unrestricted. A path crossing it is treated as faulty for the entire group.

## Keep the exceptions stable

Take

```math
      E_*=\left\lfloor S^2/(128p(a+1))\right\rfloor,\qquad
      K_*=\text{least odd integer at least }16p/E_* .
```

Thus $`E_*=S^{1-o(1)}`$ and $`K_*=S^{o(1)}`$. Allow any initial set $`F_0`$ of at most $`\lfloor E_*/2\rfloor`$ bad versions over the whole calculation. The loss of an entire name or set of records at any one such version can be included by declaring it bad. A faulty directed transmission can be charged to one endpoint if the resulting total still fits this bound. Take the digit paths of [the earlier network](../l3-joint-operands/network.md#two-fixed-sets-of-directed-edges) through the $a$ positions of a length-$a$ word in alphabet $`16b`$. A path from $x$ to $y$ has the first $l$ digits of $y$ and the rest of $x$ at level $l$. There are $p$ pairs per vertex at any one level. For each destination and source bit the path is fixed. The identities being used at an edge are exactly (11) at its endpoints. The vertices at successive levels have the same certified inverses as at the beginning of the exchange.

Add **one last hop** after decoding at digit destinations. Each final destination uses a list of $`K_*`$ predecessors with the following property. For every $`D_0`$ of at most $`S/4`$ vertices, at most $`\lfloor E_*/2\rfloor`$ lists have at least half their entries in $`D_0`$. For uniform independent choices with replacement the failure per list is at most $`2^{K_*}(S/(4p))^{K_*/2}\le2^{-K_*}`$. Union over the bad set, the affected lists and their independent failures costs at most $`2^{2p-K_* E_*/2}\lt1`$. Fix such lists. They are used *after* the possibly faulty paths, without rebuilding every long table at the first level.

For $F$ of size at most $`E_*`$ mark a path meeting $F$ at any level. The number of marked pairs is at most $`(a+1)p|F|`$. Consequently the set $`D(F)`$ of destinations with at least $`S/2`$ marked paths has size at most $`2(a+1)p E_*/S\le S/64`$. It contains $F$. Let $`B(F)`$ be the set of final lists with at least half their entries in $`D(F)`$. Iterate $`F\mapsto F_0\cup B(F)`$, starting at $`F_0`$. The iteration is increasing by inclusion and stays within $`E_*`$. At its fixed point $`F_*`$ every final receiver outside $`F_*`$ has a strict majority of predecessors outside $`D(F_*)`$. This set is a function of the simultaneous exception set. The circuit does not know it.

On an unmarked path the incoming position satisfies the separate flag condition by induction using (11). At a digit destination outside $`D(F_*)`$, decode the resulting $p$ positions at each name and inverse. Fewer than $S$ are affected. Reliable positions yield only subrecords and are exact at the true indices. The decoder works with this guarantee. Bad digit destinations can send anything subsequently. On each last edge repeat (11) on the now decoded whole group using the recovered short list at the predecessor. Use the $S$ base positions directly as rows of the correction matrix and separate additions on this last hop. This avoids re-encoding the long names. Gate on completeness of the group used by that edge. Vote per output flag over the last list, for each fixed destination inverse. Thus all versions outside $`F_*`$ have correct subrecords and exact true answers at canonical anchors. The final vote repairs a destination even if it was a bad digit destination but lies outside $`F_*`$. No vertex needs a fresh local table from a vertex in $`F_*`$ for a path used as reliable. The same $`F_*`$ works on successive calls whenever the input invariant and (8) continue to hold, including the allowance for arbitrary local errors at $`F_*`$. There is no union loss of new damaged vertices at every call.

### Return to the original tables

At a reliable version use each certified inverse $G$ in turn. For a target list $`E'`$ and auxiliary value $c$, enumerate all $d$-bit extra keys $k$ and form

```math
                   G(R,0)+G(E'c,0)+G(0,k).
```

Retain the rows with old auxiliary zero. Then install $c$ and route by the original long label of the resulting boundary and $c$. Both decoded groups and the original boundary are obtained by the same sums. The last two terms are computed once per choice across all names from the short list. Require actual value flags before using the data. For a genuine record the choice $`k=K((C_0Y)_J,0)`$ realizes exactly that record. Conversely every retained pair satisfies (7) for the target list. Thus OR over certified inverses and choices gives only genuine bits and includes every true bit at true indices. At each good long label the new bits attach to one pair, so retain the original completeness condition as well. Align the $S$ requested coordinates by the original binary offset shift. This returns the extension needed in [the shrinking update](../l3-common-laws/blocks.md#work-inside-a-block), with every original list handled, regardless of whether that list was onto. The strict separation of reliable bits is needed only up to decoding. All reconstructed values are then from certified operations.

## Physical count and scope

Polynomial factors in $u$, the number of slots, $`2^{O(d)}`$, the product code overhead and the degree $`16ba+K_*`$ fit $`E_n`$. The following costs include both polarities.

* Extract indices, both group symbols and boundary data from every row in $`O(pn(S+n/S)2^q)`$ up to those factors. The moving group selector reads all $`O(n/S)`$ coded positions once per row. Rank flags select the two groups on both rails, including the successor. Testing each short key against all long labels to obtain each needed reading, voting and guarding every inverse fit the same price. One-hot ranks supply all unit boundaries using prefix and suffix ORs at $`O(nS)`$ per vertex. For each dense own or adjacent list column get the boundary by rank selection, then the inverse evaluation by the dense addition already charged at $`O(nS)`$ per column and vertex. No new $n$-fold multiplier is charged per original label.
* For the short repairs, all dense scalar tables together cost $`O(p^2 n)`$ up to the same factors. The moving boundary units cost $`O(pnS)`$ by selecting among scalar values for every offset. The $`O(S)`$ local requests at each vertex cost $`O(p^2 S^2)`$ in total by (10), plus decoding and encoding at $`O(p^2 S^2)`$ even by direct linear forms. This includes mismatched or entirely absent senders.
* There are $`p(16ba+K_*)`$ edge occurrences. Per edge form the $`O(S)`$ coefficients of each column on both flags using $`O(S)`$ gates up to polynomial factors in $u$, including computing $`K_j`$ with $d$ output bits and selecting the boundary of each $`E_i`$. Divide the $`O(n)`$ columns into batches of size $S$. Padding the matrix heights or splitting the $p$ rows into sections of size $S$ gives $`O(n S^{\omega-1})`$ per edge up to $`E_n`$. Each square product of side rounded to a power of two takes seven half-size products and $`O(S^2)`$ additions at this level. Addition is parity. All operands reaching a relied-upon multiplication have **complementary flags at every entry**. The $`O(np)`$ separate additions per edge fit the same bound. No path recomputes the matrix for each source position.
* The final table reconstruction uses $`O(pn S 2^{q+2d})`$ up to the stated factors. A two-group shift of length $S$ needs only $`O(S\log S)`$ gates per row. All threshold votes are positive and short, or use the specified positive decoder.

Together these give (6), using $`S^2\ge n/b^2`$ for the chosen range. These prices are per exchange of one outer trial. They do not include the rest of the ordinary scan.

## Additional loss of individual names

Here is a variant when some early names themselves can be wholly absent. For this variant use auxiliary columns supported on $J$, with random entries at the relative offsets, fixed over all ranks. On true paths the common forms map onto the first $e$ rows, by the slack and $`\Lambda\ge S`$. Boundary units span the remaining output modulo those rows. Thus random projected auxiliary columns span the missing quotient up to exactly the earlier tail $`2^{f_0-d}`$ per list for rank deficit at most $`f_0`$. Rank-dependent list constants are selected by relative offset. In the original update only the **new** list enters the dense correction and the old auxiliary value is required zero. Select the two flags for each absolute coordinate from the rank flags within its $`2\Lambda`$ possible nonzero offsets and the two outside ranges. This costs $`O(nS)`$ up to factors in $u$ per list. The linear label proof still uses the auxiliary-zero difference embedded in both fibers. This variant changes the choice of auxiliary maps.

Certify (9) using just boundary units and the zero name with the extra keys. On any active state $`e\le\max(0,\rho-S)`$ eventually since $`r\le\rho+d`$. Hence the image of (9) already surjects onto the early rows. The boundary units span the remaining projected coordinates with early rows zero, and the extra keys supply the rest. This proves the same bijectivity implication under (8). Now the short repairs use only those essential names, since all list columns are local. For long names require the key-zero readings separately by tile of $T$ names, $`1\le T\le S`$. Run (11) with independent completeness guards for each tile, multiplying blocks of side $T$. A missing name can silence its tile. No certified coefficient or other tile depends on its delivery. Losing any $`J_0`$ nonessential names globally can affect at most $`T J_0`$ names. This permits arbitrary errors there if one makes no assertion on those tiles. The needed short reads and core vertex hypotheses on the other data remain in force. The product term of (6) becomes $`n S^3/T^{3-\omega}`$ times $`E_n`$. For $`T=\lfloor S^\tau\rfloor`$, $`0\lt\tau\lt1`$, this still saves a fixed power, and $`J_0=o(n/T)`$ loses a vanishing fraction of names. The guarantee for unlost tiles alone cannot replace the all-name condition of the full scan. When only scattered vertex faults are required, the preceding all-name version covers even the loss of every name at the faulty vertices.
