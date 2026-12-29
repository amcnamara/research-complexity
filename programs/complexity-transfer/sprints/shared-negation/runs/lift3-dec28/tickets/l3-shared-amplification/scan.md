# A positive scan with a coordinate supplied by other versions

**WINDOW · circuit · candidate.** Consider one common sequence and its $p$ versions as in [the coding and projection lemmas](codes.md). This proof gives the circuit on that sequence and the guarantees it needs. In particular it explains how to send one **specified** vector from a version at one projection to versions using other projections. The scan takes one input position at a time.

## Data fixed in advance

Use the notation $`A,X,v,W_i,\rho_i,C,P_j,s,p,\Lambda,N,f,u`$ of the lemmas. Let the actual count at prefix $i$ be $`x_i=|X\cap[i]|`$. The only input wires are permissions, with promise $`a\le |X|\lt a+g`$, $`0\le a\le n`$. Truncation at $n$ is allowed. Set
```math
   d=f+6,\qquad q=g+d+f+6,\qquad t=16u+1,\qquad
   J_r=(r-\Lambda,r+\Lambda]\cap\mathbb Z .
```
Use zero padding on indices outside $`[1,N]`$, keeping $`2\Lambda`$ coordinates at every rank. For each version $j$ fix $t$ independent uniform $`N\times d`$ lists $`E_{jk}`$ of auxiliary columns in **base coordinates**, and $t$ independent uniform linear maps
```math
                   H_{jl}:\mathbb F_2^{2\Lambda+d}\longrightarrow\mathbb F_2^q .
```
All choices are independent across versions conditional on $C$. Write $`Z=CY`$. The type of a mathematical record is a pair $`(Y,z)`$ with $`Y\in W_i`$ and $`z\in\mathbb F_2^d`$. Its fiber for a base right side $R$ is
```math
 \mathcal F(i,r,j,k,R)=
 \{(Y,z):Y\in W_i,\ (P_j(Z+E_{jk}z+R))_{[r]}=0\}.
 \qquad (1)
```
All vector operations are binary. The stored names are zero and the $N$ base unit vectors. In a live state of rank index $r$, version $j$ records only

* the $`2\Lambda`$ consecutive coordinates $`Z_{J_r}`$ and the $d$ bits of $z$,
* for each group of $s$ coordinates of $Z$, encoded position $j$ of that group, a single bit.

Call this linear data $`D_{jr}(Y,z)`$. Its length is $`2\Lambda+d+N/s`$. The label for map $l$ is $`H_{jl}(Z_{J_r},z)`$. The exact table of (1) at that map gives a presence flag for each label, and two flags per data coordinate saying which values occur among records with that label. An empty row has no flags set. A complete row has presence and at least one value per coordinate. Only complete rows may be used in tests reading a vector. Missing flags are never interpreted as true zero values.

### Good versions on this input

Assume the [good common sequence](codes.md#one-common-sequence-with-surplus-dimension). A version is good if the following hold.

1. All its projected ranks on $`W_i`$ through $r$ are at least $`\min(r,\rho_i)-f`$.
2. For every $i$ at $`r=\rho_i`$, some list $k$ makes the map $`(Y,z)\mapsto(P_j(CY+E_{jk}z))_{[r]}`$ onto.
3. For every $`i,r,k`$ with $`\rho_i\le r+g-1`$ a strict majority of the label maps are injective on the kernel in (1), that is, on the zero fiber. Call such individual maps good at those indices.

For the third property the deterministic observation $`(Z_{J_r},z)`$ is already injective on this kernel. If it vanishes, $`z=0`$ and the band bound on $`P_j^{-1}`$ forces $Z$ to vanish through $`\max(0,r-\Lambda)`$. Together these give zeros through $`r+\Lambda\ge\rho_i+s`$. Injectivity of the base forms there implies $`Y=0`$. By subtraction, a good label singles out **the whole pair** on any one fiber, even though its stored coordinates are short.

By the [rank estimate](codes.md#why-two-stages-suffice), property 1 fails with probability at most $`32(n+1)(N+1)2^{-48u}`$. Condition on a version's good projected ranks. At a true rank the quotient dimension left to fill is at most $f$. Each projected auxiliary list is uniform because $`P_j`$ is invertible. The probability of missing surjectivity is at most $`2^{f-d}`$ by union over nonzero quotient functionals. This costs $`2^{-6t}`$ for all lists at a given prefix. For every choice of lists under consideration, the kernel has dimension at most
```math
             \rho_i+d-\min(r,\rho_i)+f\le g-1+d+f=q-7.
```
Thus by union over nonzero kernel elements a label map fails with probability below $`2^{-6}`$. Failure of a majority costs at most $`2^t 2^{-3t}=2^{-2t}`$ per triple. Adding over the triples and earlier events bounds the failure probability of each version by $`n^{-10}`$ eventually. These properties refer only to fixed mathematical spaces. Neither the circuit's activation choices nor any replies from other versions enter the probability estimate.

In what follows assume **fewer than** $s$ versions fail. All other versions are good for the full scan of this one input. A faulty version can send arbitrary flags, including contradictory ones.

## Induction and local operations

At each prefix use the [image state principle](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#invariant-before-compression). For now use explicit indices $`0\le r\le w\le i`$ for rank and count. The implementation packs these indices later. The guard on $w$ requires at least $w$ enabled positions through $i$ and at least $`a-w`$ enabled later. Each good version has its **own** active states with
```math
 0\le x_i-w\le g-1,\qquad
 \rho_i\le r+x_i-w,\qquad r\le\rho_i+d.                     \qquad (2)
```
For a good version the invariant has two parts.

* In every active state the stored tables are bounded entrywise by the exact tables on the actual $`W_i`$. This is an upper bound on each flag, including presence, even for a bad individual map.
* The true state $`(w,r)=(x_i,\rho_i)`$ is active and its tables are exact for every list, map and name, including colliding labels.

Inactive states have all outputs zero. Initially only $`(0,0)`$ is active, with exact rows for $`(0,z)`$ for all $`2^d`$ choices of $z$. All statements about the data are about values of fixed linear forms. Thus for a good individual map a complete row below its exact table gives the actual unique values of those forms on one genuine pair.

**Additions.** Within one version, list and map, add tables for two requested names by pairing complete rows and adding the labels. Express each sum flag by OR over the two possible bit pairs with that sum, using AND on the corresponding flags. Gate every contribution by both complete presences. OR contributions at equal labels. A good map remains injective on the fiber of every partial sum because the kernel is unchanged. Thus a complete row produced this way describes actual data from one vector sum. At the true state and an onto list every member of a prescribed sum fiber can be formed. Choose a preimage of the second term and subtract it from the required member for the first. Iterating with a leading zero name works for any number of terms, including repetitions or no further terms. To use a bit to select a term, take the OR of zero-name data gated by its zero flag and term data gated by its one flag. This is exact for genuine single values with both rails provided in the sense of a pair of complementary flags.

For additions intended to supply **only** a boundary, auxiliary part and one encoded bit, one can discard the remaining data after gating each initial row by its original completeness. Subsequent additions need completeness only on the retained coordinates. The proof still holds, since labels identify whole pairs at good maps independent of how many coordinates are stored.

**Membership.** For the one next column $V$ or the final target, form the table for $`R=CV`$ by a chain of unit additions starting from zero. Ask for a complete row with $`z=0`$ and $`Z_{J_r}=(CV)_{J_r}`$. Use the OR over labels, strict majority over maps separately at each list, then OR over lists. A good map passing the test gives $`CY=CV`$ through $`r+\Lambda`$ by (1) and the inverse bandwidth. By (2) and injectivity of those base rows on the **enlarged** space containing $V$, we have $`Y=V`$. Consequently any success is genuine. At the true state membership suffices by the onto list and exactness. No other original coordinate test is needed.

## Ask for one new coordinate

At prefix $i$ a rank increase to $`r+1`$ needs the fresh coordinate $`Z_{r+\Lambda+1}`$ for old records. This is the only boundary coordinate not already present. Compute replies from the **current** tables, before any new-coordinate additions or transitions. Replies do not depend on other replies.

Fix a receiving version $j$, its active state $`(w,r)`$, list $k$, stored base name $R$ and one complete row of a good individual map in this good version. Its true pair is $`(Y,z)`$. The values of $`Z_{J_r},z`$ are exact. Define the following query vector in the base coordinates, writing $`\iota_{J_r}`$ for extension by zero from the boundary, dropping padded positions.
```math
       B=R+E_{jk}z,\qquad
       Q=B+\iota_{J_r}\big(Z_{J_r}+B_{J_r}\big).
                                                               \qquad (3)
```
The inverse bandwidth for (1) gives $`Z=B`$ on the early coordinates through $`\max(0,r-\Lambda)`$. Hence $`Q=Z`$ through $`r+\Lambda`$. In particular $`(P_{j'}Q)_{[r]}=(P_{j'}Z)_{[r]}`$ for **every** sending version $`j'`$. Equation (3) is a sum of one stored name, at most $d$ fixed auxiliary columns of the receiver and at most $`2\Lambda`$ boundary units with known value flags. There is no expansion of an arbitrary dense query separately for each receiver row.

The sender $`j'`$ uses only its active state at the same indices $`(w,r)`$, giving no flags if absent. For each of its lists and maps form the sum table at $Q$, using the short data from the group of position $`r+\Lambda+1`$. Start with $R$ including when it is the zero name. For auxiliary terms use tables synthesized once per sender and receiver list from the base units. Require a complete result, **zero sender auxiliary part**, and equality with the receiver on the entire boundary $`Z_{J_r}`$. Return the two possible flags for the sender's encoded bit of that group. As before take the OR over qualifying labels, then a strict majority over sender maps for each flag separately at each list, then OR over sender lists. Gate the query by the receiving row's complete presence.

For a good sender and a good sender map, any contributing pair $`(Y',0)`$ satisfies $`(P_{j'}(CY'+Q))_{[r]}=0`$. The early coordinates of $`CY'`$ therefore agree with $Q$ and hence with $Z$. The boundary check gives agreement through $`r+\Lambda`$. Since $`Y,Y'\in W_i`$ we obtain $`Y'=Y`$. The sender's voted reply is a subrecord of the correct encoded bit. At the true state each good sender has an onto list, and $`(Y,0)`$ belongs to its requested fiber. The sum construction at every good sender map finds it. Each such sender's reply is exact.

Apply the [positive decoder](codes.md#a-positive-decoder-with-missing-flags) across the $p$ senders, then read position $`r+\Lambda+1`$ in the group. All but fewer than $s$ replies obey the proved bounds for this single $Y$. The decoded flags are safe on every active receiving state and exact at the true state. Drop a row from this extended computation if the fresh coordinate is missing. This may lose data at a false guess. It cannot invent a coordinate at any good receiving map or lose one at a good map on the true path. There is no assertion about a query from a colliding receiving label. The rank-increasing computation votes on its resulting bits before they are reused. Copies and current membership tests continue to use the original unextended rows.

## Update at a single permission

From an active old state process $`A_{i+1}`$ by the following branches. Require the destination count guard in all branches. An inclusion requires the input permission.

1. Skip without changing either index and copy the original tables. This branch is allowed even at an enabled position.
2. Include at unchanged rank, increasing the count by one. Require the old membership test for $`A_{i+1}`$ and copy the original tables. A successful such test implies $`W_{i+1}=W_i`$.
3. Include with both indices increased by one. Use the following operation within each version. It needs no assertion that the column was independent.

Fix a destination list $k'$ and old list $k$. For each old map and each choice of a coefficient $\lambda$ and new auxiliary value $c$, form the correction table at
```math
                  \lambda C A_{i+1}+E_{jk'}c
```
once from the **extended** old zero and unit tables by successive addition. Add this correction separately to every extended old table for a stored name $R$. Suppress incomplete rows and require the old auxiliary part zero. From the resulting real image $Y$ form the data for $`Y'=Y+\lambda A_{i+1}`$ and new auxiliary value $c$. This adds fixed encoded bits and shifts the boundary by one with the new coordinate already supplied. Check
```math
                \big(P_j(CY'+E_{jk'}c+R)\big)_{r+1}=0 .
```
Only the new boundary is needed by bandwidth. Compute all new labels from the new boundary and auxiliary coordinates. Deposit the new data at each of these labels. Require a complete source for every outgoing flag, including presence. OR over the enumerated choices and contributing rows, then take a strict majority over old maps **per output bit**, then OR over old lists.

At a good old map the first $r$ equations hold by the correction sum. The fresh equation was just checked, so (1) holds at the new rank. All sent coordinates are genuine, hence all voted bits are bounded above by the new true tables, including at colliding destination maps. At the true pair with a real rank increment, every new solution has $`Y'=Y+\lambda A_{i+1}`$ for an old $`Y\in W_i`$. At an onto old list $`(Y,0)`$ belongs to the prescribed sum fiber. The exact extended rows at each good old map form it and deliver the required flags to **every** destination map. This gives equality on that branch.

OR all incoming branches at each destination, requiring some incoming branch. Before activating it, require **one** destination list with a present label for every name, using even a single fixed destination map. The projected base units span the first $r'$ coordinates of $`P_j`$ at destination rank $r'$ by invertibility. True presence for all those names therefore implies $`r'\le \rho_{i+1}+d`$. Suppress every outgoing flag on failure.

The remaining inequalities in (2) follow from the count guard and the previous step. A skip allows the real rank to increase by at most the incoming bit, which increases the count slack by that bit. An unchanged-rank inclusion certifies dependence, and an increment covers an increase of at most one. Every active destination is therefore safe. For the true path skip on a disabled bit, use unchanged rank on an enabled dependent column and increment on an enabled independent one. All these branches give the full required tables before activation. An onto destination list makes the guard pass. Any other contributions at these indices obey the upper bounds. This proves the induction simultaneously across all good versions. Crucially the only messages between them are read from the preceding, already bounded tables.

At the last prefix OR the membership tests for $v$ over active slots in each version. Every acceptance in a good version is genuine and its true path accepts every positive. Take the strict majority of the $p$ versions. Fewer than $s$ can be faulty and $`p\ge16s`$ for $`h\ge1`$. This proves the outer trial's decision on both signs under its hypotheses.

## Physical slots and order of the tests

Use [live count residues](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.md#live-counts) modulo $`g+1`$ and [rank residues](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#pack-the-rank-axis-without-circularity) modulo $`g+d+2`$, separately within each version. There are $`O(g(g+d+2))`$ slots per prefix. Carry exact one-hot indices of active count and rank on their own positive flags. Prefix and suffix threshold tables give all count guards. The following details matter when versions communicate.

* At the old prefix all active counts lie in $`[x_i-g+1,x_i]`$ and active ranks in $`[\rho_i-g+1,\rho_i+d]`$. A sender reads the same residue pair. Require equality of the two old one-hot indices by OR of coordinatewise matches, as well as sender activation. At true indices this passes for every good sender, and at any other indices it only suppresses unmatched replies. No value from a faulty sender controls the index of another version.
* Form the old membership tests and sender replies, decode, then extend rows for rank increments. Only now compute potential destination branches. For count increment $`e\in\{0,1\}`$ allowed by the input bit, the old count plus $e$ lies between $`x_{i+1}-g`$ and $`x_{i+1}`$. All candidate ranks lie in $`[\rho_{i+1}-g,\rho_{i+1}+d+1]`$. Both ranges have diameter strictly below their respective moduli. These bounds hold before the new activation test. Thus candidate index flags, shifted by the branch increments and gated by branch permission, can be ORed in each destination slot with one meaning. Source choices are the corresponding residue differences. There is no circular use of the new rank certification.
* Use the count guard on the candidate count. No count above $i+1$ or rank above the count can arise from a valid branch. Gate all activation and data as specified. One-hot row and group selection uses only ORs of index flags for each desired constant value and products with positive data. All parity, equality, Boolean products and routing on complete two-flag values have binary AND/OR implementations by their finite truth tables. Their use at a faulty version need not have any particular semantics.

Thus the circuit uses only positive gates even for adaptive requests at a rank determined by the input. There is no external choice of order, rank, basis, correct projection, oracle or code symbol.
