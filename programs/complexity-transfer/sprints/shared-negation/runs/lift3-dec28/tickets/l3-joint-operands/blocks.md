# Renew the group once per block of inputs

Here is a positive span circuit on an entire interval, at **arbitrary enabled nullity**. It uses the joint sums in [the scalar reply lemma](reply.md) for a complete group. This allows one renewal for many future steps. The [existing shared construction](../l3-shared-amplification/price.md) at `b2eabb6e61424f6eee2ce8777f3eda50d526f4cb` renews one coordinate at each step. We keep its linear bases and use the freedom to store a slightly longer interval of the **same vector** between communications.

## Claim

For every fixed binary matrix $A$ of $n$ ordinary columns and $`O(n)`$ rows, fixed mark $v$, and interval of integer weights $`[a,a+g)`$ with $`0\le a\le n`$ and $`16\le g\le\log_2 n`$, a nonuniform binary AND/OR circuit on the permissions $X$ alone gives both signs of $`[v\in\mathrm{span}(A_X)]`$ throughout the interval. For $`u=\lceil\log_2(n+2)\rceil`$ its physical size is at most
```math
                       n^{7/2}\,2^{2g+O(u/\log_2 u)} .                  \qquad (17)
```
The answer off that interval is immaterial. No negative rails of the permissions, count, rank, witnesses, flags or auxiliary input data are supplied. This is a candidate argument, including its use of the shared construction. We give the parameters and invariants explicitly to specify the dependencies.

## Fixed data and good events

Use the [sequence, mixings and positive decoder](../l3-shared-amplification/codes.md) at the above pin. Choose the following parameters.
```math
\begin{aligned}
 b&=\lceil\sqrt u\rceil,\qquad h=\lfloor\log_b\sqrt n\rfloor,
 &s&=b^h,\quad p=(16b)^h,\\[0pt]
 \Lambda&=8s,\qquad N=4s\left\lceil(n+\Lambda+1)/(4s)\right\rceil,
 &f&=2\lceil\sqrt{48u}\rceil,\\[0pt]
 d&=f+6,\qquad q=g+d+f+6,
 &t&=16u+1 .
\end{aligned}
```
Here $s$ is the group length, $t$ the number of lists and also of label maps in a version. In particular $`\sqrt n/b\lt s\le\sqrt n`$, $`p=s\,2^{O(u/\log_2 u)}`$, $`N=O(n)`$. Group the $N$ base coordinates consecutively in groups of size $s$. The list of names contains zero and every unit in these coordinates. Use $p$ versions in each outer trial.

Fix a mask **only for analysis**. Let $`x_i`$ be the count through $i$, $`W_i`$ the actual span there and $`\rho_i`$ its dimension. We restate the event estimates to check the new scale.

1. Take $N$ uniform independent binary forms $C$ on the column ambient space. Simultaneously at every $i$ ask that the first $`\max(0,\rho_i-s)`$ forms be onto on $`W_i`$ and the first $`\rho_i+s`$ forms be injective on $`W_i+\mathrm{span}(v,A_{i+1})`$, omitting the next column at the end. Nonzero functional and nonzero vector counts give total failure at most $`5(n+1)2^{-s}`$. This estimate fits the new $s$ unchanged.
2. Conditional on this event use independent versions. Each $`P_j`$ and its inverse have bandwidth strictly below $`\Lambda`$, since both stages and their inverses have bandwidth at most $`4s-1`$. Independently mix by uniform invertible matrices on consecutive blocks of size $`4s`$, then on blocks between $`0,2s,6s,\ldots,N-2s,N`$. With failure at most $`32(n+1)(N+1)2^{-48u}`$ per version, all the first $r$ rows of $`P_j C`$ on every $`W_i`$ have rank at least $`\min(r,\rho_i)-f`$ for $`0\le r\le n`$.
3. In each version take $t$ independent uniform $N$ by $d$ auxiliary matrices $`E_{jk}`$ and $t$ independent uniform $q$-bit labels $`H_{jl}`$ on the $`2\Lambda`$ boundary and $d$ auxiliary coordinates, as in [the sending fibers (15)](reply.md#apply-it-to-one-receiving-row). For each prefix at its true rank at least one list must be onto the first $`\rho_i`$ transformed coordinates. For every prefix, $r$ with $`\rho_i\le r+g-1`$, and list, a strict majority of labels must be injective on the homogeneous fiber in (15).

For Step 2, write $`a_0=f/2`$. Between two endpoint ranks $`l,U`$ the best rank at offset $x$ is $`\min(l+x,U)`$. The [one-block estimate](../l3-shared-amplification/codes.md#rank-loss-in-one-block) loses at most $`a_0`$ except with probability $`16\cdot2^{-a_0^2}`$, by mixing the image of the kernel of the earlier projection. At a first-block midpoint $`j_0`$ the endpoint ranks satisfy $`l+2s\ge\min(j_0,\rho_i)`$ and $`U\ge\min(j_0,\rho_i)`$ by Step 1. Thus the second-stage endpoints are within $`a_0`$ of ideal rank after the first mixing. Both outside endpoints are exact. Apply the same calculation between the new endpoints and take a union bound. This proves Step 2 for the revised block length.

For Step 3, the onto test fails for all lists at a true rank with probability at most $`2^{-6t}`$ given the rank estimate, since $`d-f=6`$. For any of the required triples, homogeneous dimension is at most $`\rho_i+d-\min(r,\rho_i)+f\le q-7`$. On this kernel, observing $`(Z_{J_r},z)`$ is injective, where $`Z=CY`$ and $`J_r=(r-\Lambda,r+\Lambda]`$ with zero padding. Vanishing forces $`z=0`$, and inverse bandwidth gives zeros also through $`\max(0,r-\Lambda)`$. Now $`r+\Lambda\ge\rho_i+s`$ eventually, and Step 1 applies. A uniform label misses injectivity with probability below $`2^{-6}`$, so a majority fails with probability at most $`2^{-2t}`$. Taking the union over prefixes, ranks and lists, the conditional probability that a version fails any of its requirements is at most $`n^{-10}`$ for large $n$. These events are imposed on mathematical spaces. They are independent across versions conditional on the chosen good $C$, even though the circuits will exchange replies.

Assume for now a successful common $C$ and fewer than $s$ faulty versions. The [product decoder](../l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) encodes $`s=b^h`$ bits into $p$ bits by applying a binary linear code of length $`16b`$ and distance at least $`2b`$ along each of the $h$ axes. A random matrix suffices by the union bound there. Each version stores its own encoded bit of each group. On a line accept a message into the flag union if at least $`15b+1`$ positions have its matching flag. With fewer than $b$ faults, even if other positions are silent, a wrong message has at least $`b+1`$ missing matches. If every nonfaulty position is exact the true message passes. Decode axes backwards. Fewer than $`b^h`$ faulty symbols leave fewer than $`b^{h-1}`$ bad lines at the first step, for each fixed decoded position. Induct. The total positive cost of all outputs of one decoder is at most $`hp\,2^{O(b)}`$. Its hypothesis concerns encodings of a single vector. That is the purpose of (14)–(16).

## Stored information

Keep the [count and rank indices and two guarantees](../l3-shared-amplification/scan.md#induction-and-local-operations). At prefix $i$, count index $w$, rank index $r$ and an active state of a good version, require
```math
       0\le x_i-w\le g-1,\qquad
       \rho_i\le r+x_i-w,\qquad r\le \rho_i+d .                       \qquad (18)
```
Use count guards $`[x_i\ge w]`$ and $`[|X|-x_i\ge a-w]`$ from positive prefix and suffix thresholds. In each list, map and name the table of the fiber (15) has a presence bit for each label and two possible-value flags for each data bit at that label. A complete row requires presence and at least one value at every bit. Store the auxiliary bits, every encoded group bit of this version, and the **literal** coordinates of $Z$ in
```math
            I(r,j)=(r-\Lambda,r+\Lambda+j] .                          \qquad (19)
```
Here $j$ in $`I(r,j)`$ is an overhang length, unrelated to the version index. Use zero padding at coordinate positions outside $`[1,N]`$. Only the original $`J_r=I(r,0)`$ and the auxiliary bits define the old labels. The overhang carries extra values of the same actual image.

At every active state require each flag bounded above by the corresponding true flag on the actual $`W_i`$. At the true pair $`(x_i,\rho_i)`$ require activation and equality for all lists and maps, including colliding maps. Inactive tables are zero. The empty prefix initializes the true indices $`(0,0)`$ by enumerating auxiliary values with $`Y=0`$.

## Renewal

Divide the $n$ **physical input positions** into blocks of $s$ consecutive positions, truncating the last block. At each start first use the old tables with $`j=0`$, before including anything. Ask for all $s$ literal bits immediately after $`r+\Lambda`$ in one renewal. This window meets at most two encoded groups of any receiving version. Use [the scalar procedure](reply.md#apply-it-to-one-receiving-row) on each group. Beyond $N$ supply known zero, with flags gated by the active index. A good sender is used only if its old count and rank match. All queries depend only on pre-renewal tables. In particular an extension cannot certify itself.

At every good receiving map, on each complete receiving row the decoded flags for all requested positions are subrecords of the specified $Y$. At the true state they are exact, since every good sender is active and exact there. Discard any extended row that is incomplete. For each receiving list and name, redistribute these complete rows from each receiving map to **all** receiving maps by their labels on the core $`J_r`$ and auxiliary bits. OR contributions at one source map, vote strictly over source maps for every destination flag including presence. Do this separately for each list. Only now may another operation read the extended tables.

At an active state the votes cannot introduce false bits. Every voted bit has a good source, whose complete old data identify the unique pair at that source label and whose new data match this same pair. At the true state every true pair contributes its entire data at every good source map, so every required destination flag survives. This proves both guarantees for the larger interval $`I(r,s)`$ even on a destination with collisions. Activation can remain unchanged if a false state loses all complete rows. Its old indices still satisfy (18), and it has no authority to output a false table bit.

## Spend one position of overhang on every step

With $`j\ge1`$ remaining, after one input use $`j-1`$ regardless of the permission, rank change or branch. The containment behind the construction is
```math
             I(r+\epsilon,j-1)\subseteq I(r,j)
                       \qquad(\epsilon=0,1).                         \qquad (20)
```
In an increment the left endpoint moves one to the right while the right endpoint stays fixed. Otherwise the right endpoint shrinks. Padding is by physical coordinate, so the rule also works at the extreme ranks. All branches joining a state use the same destination interval.

Use the [ordinary three branches](../l3-shared-amplification/scan.md#update-at-a-single-permission), with (20) replacing the need to fetch a new coordinate at every increment.

* A skip copies the retained data, even if the permission is one. An inclusion at unchanged rank requires permission and a positive membership test on the next column. This certifies that the true span did not change. It also just copies. The next column and the final mark $V$ are tested by adding unit tables for $`CV`$, then requiring a complete row with zero auxiliary value and literal agreement with $`CV`$ on $`J_r`$. Take the OR over rows, strict majority over maps per list, then OR over lists. On a good map early agreement follows from the equation by inverse bandwidth. With the literal check and Step 1 on the enlarged space it implies $`Y=V`$. At the true indices an onto list gives completeness.
* An inclusion with rank increment requires permission. At old list $k$ in version $`j_0`$, destination list $`k'`$ and proposed new coefficient $`\lambda`$ and auxiliary value $c$, form the common correction $`\lambda CA_{i+1}+E_{j_0k'}c`$ by the old zero and unit tables. Add this sum separately to each stored name $R$. Use a single old map for each such addition chain, accepting only complete input rows, adding labels and data linearly and taking all pairs. Require the resulting old auxiliary value zero. Change the represented image from $Y$ to $`Y'=Y+\lambda A_{i+1}`$. The encoded bits change by known linear values. All literal coordinates of $`CY'`$ for the new interval are given by (20) and the corresponding constants. Require the next row of $`P_{j_0}(CY'+E_{j_0k'}c+R)`$ zero. That row is supported on $`J_{r+1}`$. Route to all destination maps using the new labels and gate all flags by complete presence and the tests. OR the contributions at each old map for the given list pair, vote per flag over old maps, then OR over old lists.

For a good old map the sum table uses the unchanged kernel, so at each partial label all complete contributors represent one genuine pair. Thus every flag passed by that map comes from a true new pair satisfying the first $r$ equations by the sum and the next equation by direct test. At exact incoming tables the sums from an onto list attain every required pair by subtraction. In the true increment every new image has the form $`Y+\lambda A_{i+1}`$ for an old image $Y$. The old pair $`(Y,0)`$ belongs to the required sum fiber. It is delivered in full at each good map at an onto list. The same argument proves the membership test's sum guarantee. Thus the two flag guarantees survive all branches.

OR the branches at the same indices. Require an incoming branch and a single destination list with a present label for every name at even one fixed destination map, as well as the count guards. At a good version each presence comes from a real preimage, and the projected units span the first destination rows by invertibility. Hence the rank index is at most the actual rank plus $d$. The lower rank inequality in (18) survives a skip by the extra count slack, unchanged-rank inclusion by certified membership, and increments by their increase of one. The true path takes skip on disabled positions, and the appropriate inclusion on enabled ones. The true tables and an onto list make the activation pass. At the end of each full block $`j=0`$ again, so another renewal is legitimate. Discard any unused overhang for the final mark test. OR its answers over active states.

All arguments were simultaneous on all good versions. The bad ones can answer arbitrarily. A strict majority of versions gives the correct answer, since $`p\gt 2s`$ eventually. The number of independent outer trials and the full physical price are needed to obtain (17).
