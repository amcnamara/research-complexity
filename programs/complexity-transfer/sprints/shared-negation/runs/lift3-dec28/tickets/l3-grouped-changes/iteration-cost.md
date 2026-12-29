# Paying for the iteration and using it at the ports

Use [the fixed-depth construction](iteration.md) and [its simultaneous certificate](iteration-loss.md). The operations below can all be evaluated at a fixed count and rank slot. We pay for variable indices, literal and coded flags and the full bank before fixing.

## Recursive gate account

With $w$ traveling observations per leaf the desired bounds, including $`O(n)`$ common names, are
```math
 \begin{aligned}
   \text{scale }i\text{ change} &\quad Q\,O_v\big(n R_i^2(1+w/s)\big),\\[0pt]
   \text{height }i\text{ gather} &\quad Q\,O_v\big(n s R_i^2(1+w)\big).
 \end{aligned}                                                         \qquad (25)
```
The second bound is deliberately loose for raw delivery at height zero. Polynomial factors in $u$ per call level fit $Q$ since the nesting depth is bounded in terms of $v$. The label cost $`2^q`$ is incurred **once per elementary table operation**, and costs at higher levels add. In particular there is no charge $Q$ times a lower cost already containing $Q$.

### Tables for a frame

At each call in one hierarchy suppose the ambient names currently available include the ordinary units and at most $`O_v(n)`$ names in total. With a frame $J$ for equations $D$ we supply

* the values $`JR`$ for every current name $R$,
* coefficients on current names of $`O_v(R_i)`$ lifts in $`\ker D`$ spanning the $J$ image of that kernel, as in [the section argument](section.md#a-section-charged-once), together with their $J$ values.

These data are constants at a fixed rank. We specify the price of selecting them below. On entry to a scale $i$ change synthesize the lifts as additional named tables at its source, once per leaf. Use the old tables and $`O_v(nR_i)`$ additions per leaf. To require exactness at every good map also on lists that are not onto, use [the same auxiliary correction as for a name conversion](scan.md#convert-the-names-before-and-after-a-large-exchange) before passing the tables further. The guesses, label operations and votes cost at most $Q$ per field per addition. There are $`O_v(R_{i-1})`$ leaves and $`O_v(s+w)`$ fields, fitting the first line of (25). Keep those lifts among the names inside that change until exit. At any time the additional names along one branch total $`O_v(R_v)=O_v(n)`$. Local lifts do not travel outside their call. Returned messages have just the names of their caller.

If an inner call has frame $`J'=LJ`$ with $`O_v(R_{i-1})`$ rows and equations $`D'`$ consisting of $D$ and additional combinations of $J$, its lifts can be specified **on the parent lifts**. In fact for any element of $`\ker D'`$ replace it by the representative with the same $J$ values in the parent lifts. This still vanishes on $`D'`$ and preserves $`J'`$. Take a basis of the image and these representatives. Thus the coefficient table on parent lifts and $L$ each have size $`O_v(R_i R_{i-1})`$ at one rank. Select each by a one-hot OR over ranks. Form $`J'R`$ for all current names by applying the selected matrix to the available $`JR`$, using both value flags. Include $`J'`$ on the new lifts by direct selection. The total is
```math
                              O_v(n R_i R_{i-1}) .                     \qquad (26)
```
A combination matrix and a list of lift coefficients in this argument are fixed using only the equation geometry, independently of $W$ and the input. They can be arbitrary on instances where the ambient ranks needed for their definition fail. This avoids separately looking up a dense linear form on the original names at every inner pivot.

Supply (26) **once** at a node for a gather for its common frame and once across all corresponding children at a link for its shared $`D',J'`$. At a node the same frame feeds all outgoing changes. Inside the gather a suffix gather will need the child's frame, including at children where data are unreliable. Along this descent the parent lifts may not yet have been added to the child's original tables. Materialize them there once before using the shorter description, with the same exact name conversion. For a height $i$ gather across $`O_v(R_i)`$ leaves this costs $`Q O_v(n R_i^2(s+p w))`$ even on the gathered fields with up to $`p w`$ positions each at the suffix entrance. These temporary names require no arrivals from other parents. At each leaf the designated new observations are defined on the entire fiber and the arriving observation of a reliable origin is valid across **all** current names of the receiving leaf. Hence affine addition and auxiliary correction can extend them to these extra names. Drop such temporary output names when finished.

At a fresh standalone gather the coordinates are chosen so that the top frame consists of literal coordinates in a band of width $`O_v(R_i)`$ and the core consists of the earlier units. The initial lifts are units. One-hot selection of their identities and of all frame values costs $`O_v(nR_i^2)`$ by the band and outside-zero construction in (2). At a recursive suffix gather (26) costs $`O_v(nR_{i+1}R_i)=O_v(nsR_i^2)`$, fitting its own price. For selecting data shared by a bundle, use the protected index vote of (2) taken successively over its digits from last to first, separately per index. The structured bounds in (21)–(24) ensure a strict majority at every preserved prefix. An asserted bit of the vote has a reliable source. A true index is supplied in full. An absent shared index silences dependent calculations. Gate participating rows by actual agreement. A standalone gather can keep an old active index on a false slot with missing results. At an unreliable subtree correctness need never be used to select a coefficient shared above it. Every coefficient shared by all children in a link can use the **one** protected selection from that link's current bundle. These votes and gates cost at most $`O_v(n p^{i+1})`$ per height $i$ gather and $`O_v(n p^{i-1})`$ per scale $i$ link up to polynomial factors in $`u+g`$, within the corresponding bounds. Constants on auxiliary columns at each short operation can be selected directly there at the price in (2).

### Recurrences

At scale one, given frame data, the short operation costs $`Q O_v(n s(s+w))`$ by (2) per change, excluding only the shared data just accounted for. A height $i$ gather uses $`p(K+2H)`$ scale $i$ changes with at most $`p w`$ observations, plus $p$ suffix gathers with at most $`p w`$ observations. Dropping the common factors $`Q n`$ and allowing polynomial factors in $u$ gives
```math
   p R_i^2(1+p w/s) + p s R_{i-1}^2(1+p w)
                         = O_v(s R_i^2(1+w)).
```
Decoding each requested array on the successive axes takes $`O_v(p^i\log_2(2s))`$ per row per array by the check decoder, over $`p^i`$ receiving leaves. Voting, attaching and indexing also fit this bound in (25).

A scale $`i\ge2`$ change begins with one height $`i-1`$ gather with $`O_v(s)`$ observations and computes $`O_v(s)`$ dense linear forms on $`O_v(R_i)`$ literals per leaf. This fits $`Q O_v(nR_i^2)`$ since $`s R_{i-1}=R_i`$. At each of $`O_v(s)`$ links take one height $`i-1`$ gather with $`O_v(1)`$ observations, use (26), prepare $`O_v(s)`$ positions per leaf from $`O_v(R_{i-1})`$ literal values, and make $p$ scale $`i-1`$ changes with $`w+O_v(s)`$ observations. The link cost without the common factors is bounded by
```math
                O_v\big(s R_{i-1}^2+R_i R_{i-1}
                           +p R_{i-1}^2(1+w/s)\big).
```
This proves (25). In both dense encoding steps the coefficient selection across $n$ ranks costs at most the stated bound even if performed separately per leaf, since the selected coefficients then serve every name. Local suffix gathers may transport large numbers of fields. The factors $`1+w`$ and $`1+w/s`$ pay for them.

## Nested endpoints

Let $N$ be the least multiple of $`16R_v`$ at least $`n+160R_v`$. Take the common image $`Z_v=CY`$ with the two prefix guarantees of [the endpoint proof](endpoints.md#common-data-and-centers) on $`W,W^+`$, at slack $`4R_v`$. Failure on a fixed mask at any time is at most $`4(n+1)2^{-4R_v}`$. A height $`i\ge1`$ node has image $`Z_i`$, core its first $`l_i`$ coordinates and frame
```math
                      (r-32R_i,r+32R_i]\quad\text{in }Z_i .
```
Clip negative indices, padding by zero. For $`i\ge2`$ each child independently mixes the coordinates by the two shifted block stages of length $`16R_i`$, obtaining $`Z_{i-1}`$. Given the guarantees at slack $`4R_i`$, obtain slack $`4R_{i-1}`$ with failure $`2^{-\Omega_v(R_{i-1})}`$ simultaneously over both spaces at all prefixes. One direct specialization of [the conditional slack lemma](../l3-nested-ranks/rank.md#statement) at `1d16daa1c272a2206b0ca87d7c148bafaab7a17c` uses its $`R=4R_i`$, its $`r=4R_{i-1}`$ and each space paired with itself. The first and second stages together displace each index by at most $`24R_i`$, also in reverse. Indeed each offset interval of the shifted stage meets two halves of adjacent original blocks, with at most one full original block plus a half between extreme indices. Inverting interchanges their roles.

Thus after eliminating parent core units each child core extension lies in the parent frame. The child core contains the parent core by inverse displacement and $`24R_i+32R_{i-1}\lt32R_i`$ eventually. Every child frame row itself is a combination of parent frame rows. The slack and invertibility give all the geometric conditions since $`\rho-g+1\le r\le\rho+d`$, $`g\le s`$ and $`d=o(s)`$. At height one use the [fine systems](endpoints.md#fine-versions) with $`16s`$ blocks and the same bounds. Use auxiliary columns in common coordinates, transformed by the fixed mixings as necessary. Their joint law is unchanged by invertible transformations.

## Physical scan

Use the [same slots and ordinary steps](scan.md#small-renewal-and-ordinary-steps), now in the coordinates of $`Z_1`$. Rank tests and labels use only its short frame and auxiliary bits. Every stored bit below is a known linear function of $Y$ at an address and indices. At ordinary steps the incoming column, the mark and auxiliary constants use the same selected translations as before. The budget is $`Q O_v(ns)`$ per leaf per permission. There are $v$ aligned physical block lengths $`R_i`$. Let $`c_i`$ be the remaining length, initially zero, renewed to $`R_i`$ when a block starts, spending one on every permission, skips included. At simultaneous starts renew larger lengths first. For each leaf keep

1. a literal frame in $`Z_1`$ extended through $`r+32s+c_1`$,
2. its symbol in the $v$-axis code on every aligned group of $`R_v`$ coordinates of $`Z_v`$,
3. for each $`i\ge2`$, its symbol inside its chosen child, on the $`i-1`$ axes below that child, for all aligned groups of $`R_{i-1}`$ coordinates meeting the following two intervals, with rounding outward,
```math
\begin{array}{ll}
       (r-32R_i,r+32R_i+c_i] &\text{in }Z_i,\\[0pt]
       (r-64R_{i-1},r+64R_{i-1}+c_i] &\text{in }Z_{i-1}.
\end{array}                                                            \qquad (27)
```
Use global alignment beginning at coordinate one for every frame coding in the scan, including the common fields used by the changes. Partial groups can include positions outside the frame. In a change they are linear observations carried in full as received, while the actual frame positions alone are used in subsequent linear maps. For internal temporary nodes one may use ordinary zero padding. In particular a change between original children only needs the parent's rounded frame to cross. The destination child's own rounded fields must also be supplied. They are contained in the literal parent frame since $`24R_i+33R_{i-1}\lt32R_i`$ eventually. Equivalently enlarge the original child frame to the rounded interval from the outset, taking the whole groups as its rows, with zero padding off the array. The height one frame stays literal. The support inequalities and all costs hold with this latter convention, which we adopt.

As in (13), a rank increment is either zero or one. The intervals and their sets of rounded groups are nested through both choices. The number of fields at each height is $`O_v(s)`$, including the top bank because $`N/R_v=O_v(s)`$. Each shift of the first stored group is zero or one. Thus the price of the raw steps, count guards, slots and membership tests follows as in [the physical calculation](cost.md#charge-the-physical-operations). No basis or weight advice is used.

At a height $i$ renewal do a standalone height $i$ gather on each corresponding bundle. Use units of $`Z_i`$, converting names both ways with [the auxiliary correction](scan.md#convert-the-names-before-and-after-a-large-exchange). The product of coordinate changes and its inverse displace by $`O_v(R_i)`$ by summing the bounds. Thus conversion costs $`Q O_v(n R_i s)`$ per leaf. Only the required common fields through height $i$ and the requested observations have to participate. Unused higher records stay at the original rows. The pre-renewal data supply the common fields through every height. Gather the constant number of whole $`R_i`$ groups of $`Z_i`$ meeting
```math
                             (r-64R_i,r+64R_i].
```
These symbols come from Item 2 at the top and otherwise from the second line of (27) one height above. The gathered literals suffice for Item 1 when $`i=1`$. When $`i\ge2`$ they give the new first line of (27) at $`c_i=R_i`$ including rounding, and the second line by $`24R_i+65R_{i-1}+R_i\lt64R_i`$ eventually. Compute just the needed $`O_v(s)`$ new positions per leaf by dense forms on this band, **before** converting back. Even rank selection separately at each leaf fits the conversion bound. Retain the previous tables and attach the answers on the same rows. Every requested code symbol at a protected leaf refers to the correct individual pair by (23)–(24). Initialization uses the empty enabled span with all $`c_i=0`$. Final partial blocks can use the same full lengths and discard unused positions.

## Total and comparison

The total per trial over ordinary steps and all renewals, using (25) with $`w=O_v(1)`$, is at most
```math
   Q\,O_v\left(n^2 p^v s +
         \sum_{i=1}^v \frac n{R_i}p^{v-i} n s R_i^2\right)
                      =Q\,O_v(n^2 s R_v).
```
The sequence estimate (22) gives trial failure at most $`2^{-\Omega_v(R_v/u^{2v})}`$, including the common choice. Vote on final decisions from the innermost digit out by strict majority, valid by (23), then over the least odd number of independent trials at least $`16 n u^{2v+1}/R_v`$. The fixing proof of (15) applies verbatim with $`R_v,u^{2v+1}`$ in place of $`S,u^5`$. Votes cost less than the table operations even by quadratic thresholds. There are $`O_v(nu^{2v+1})`$ leaves over all trials. This gives $`Q O_v(n^3s)`$ as claimed for $`g\le s`$.

For $`s\lt g\le n`$ apply [the one-level uniform estimate (35)](../l3-joint-operands/uniform.md) at `51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a`. Since $`n\le g^{v+1}`$ in this range the extra power of $n$ fits $`2^{O_v(\log_2(1+g))}`$. This completes (20). In particular the same proof as [the full-decision interpolation (36)](../l3-joint-operands/uniform.md#full-decision), taking $`n=2P`$ and $`w=1+\lfloor P/2^k\rfloor`$, now gives for every $`k\ge0`$
```math
        \log_2(2C_k(P)+1)\le
        (3+1/(v+1))\ell+w+O_v(\sqrt\ell+\log_2(1+w)).                 \qquad (28)
```
Indeed $`1+\lfloor P/w\rfloor\le2^k`$ and zero padding preserves the answer. Here $`C_k`$ is the minimum full physical size at most $k$ NOTs. Equation (28) includes zero NOTs.

For [the two transfers at exactly (1)](cost.md#exact-central-promise-and-fixed-closures), put $`\beta=3+1/(v+1)`$. Replace $`10/3`$ by $`\beta`$ and $`16/3`$ by $`\beta+2`$. In particular (18) at actual supplier size becomes at most $`P^{\beta+2}2^{g+O_v(\sqrt\ell)}/g^2+O(P^3)`$. For **every fixed** degree $`a\gt3`$ directly or $`a\gt5`$ using (1) alone, choose $v$ fixed large enough that $`\beta`$ or $`\beta+2`$ is strictly below $a$. Then choose $`0\lt c\le1`$ strictly smaller than the difference. Both choices precede the asymptotic limit. Taking $`g=\lfloor c\ell\rfloor`$ gives $`\ell-L+O_a(1)`$ NOTs, and the midpoint and slower divergences follow as in [the separate two-level comparison](cost.md#growth-and-lower-comparison). This holds at all sufficiently large orders, with both full closures and every physical gate counted. The three lower premises give the matching lower order for $`3\lt a\le8`$. There is no claim at degree three, no use of depth growing with order and no change to the lower premises.
