# What the field repetitions alone can force

**PREFIX · sharpness control for [the new lower bound](density.md).** There is a comparison language whose positive catalogue has logarithm $`O(SL)`$, retains the paired-choice experiment on all nonconstant seeds and has an exact deterministic machine with

```math
O(DJq)=O(N S^{3/8}\sqrt L)
\quad\text{steps before the payload, and}\quad O(RSL)
\quad\text{steps left}.
\qquad (7)
```

The machine checks **every** field entry, with all repeats in their actual positions, and verifies the zeros. Both times are charged from blank on the displayed words. The first applies to one prefix shared by the whole column set. The second applies to each displayed suffix separately, including rejections. The space in use on those inputs is $`O(RSL)`$ cells. The comparison drops the minimum gate requirement on a short part of the core. It accepts many genuine MCSP NOs. Thus the field calculation and an order bound on the log catalogue alone cannot force a larger order than (7). We give the precise extra check sufficient to use (7) inside an exact MCSP decider.

## A language with the same displayed decisions

Use [the definitions and construction](density.md#model-and-exact-rows) and the largest allowed $`k=\lfloor L/16\rfloor`$. For this control fix rational $`0\lt\epsilon\lt1/2`$, for example $`1/4`$, low coefficients first, the first monic irreducible at each field width, and consecutive groups of four $X$ bits for the item pairs. Put $`P_0=2^a=\Theta(B)`$ and $`W_0=R P_0`$, the length for one $Z$ including both values of $y$. For large lengths $`q^2`$ divides $`P_0`$ and $`P_0/q^2=O_\epsilon(1)`$. These choices are fixed before the machine. Disable the comparison language at a sufficiently large finite initial set of dimensions.

In the saturation path use lexicographic order of incidence vectors, zero before one, on the points in increasing address order. Use the bits of the point from high to low in literal substitutions. The core has exactly the prescribed behavior of [late.md](../tape2-source/late.md) in every other region. The following enlarged class of adjustment regions contains every chosen predecessor.

* Take $Z$ starting with 10 and $`y=0`$. The last 32 such $Z$ values together cover the last $`32P_0`$ points of the point order, where points use the free $Z$ bits and $p$. On those rows allow arbitrary values of a table on the row, $`r_2`$ and $p$ when $`r_1=0`$. Insist on one when $`r_1=1`$. The other adjustments below are on the remaining rows of the same region.
* Elsewhere in this region allow $`r_1`$ alone, or
  $`r_1\lor(r_2\land F)`$ where $F$ tests that an initial segment of the free $Z$ bits consists of ones. One length is used throughout, between zero and $`d-7`$ inclusive. Use the usual outer mask $`X_A`$ and ignore $`D_1,D_2`$ for both rules.

Indeed all subsets confined to those final points occur first. Even for fixed $`U,u,\beta`$ they give $`2^{32P_0}`$ distinct endpoints, more than the whole YES catalogue whose logarithm is $`(2+o(1))B`$ **as an upper bound**, since $`P_0\ge m\gt B/2-1`$. Hence the first crossing in this enumeration already uses only those points. Each has its first $`d-7`$ free $Z$ bits one. Until all of them have been tested, the new term built from $`r_2`$ is just a conjunction with an initial segment of them. Once they are tested, even an unfinished negation or OR on a lower literal is masked by them. Completed point terms vanish on the earlier rows. Every intermediate still gives one at $`r_1=1`$. This accounts for predecessors even midway through a substitution.

Define the comparison YES set by this enlarged class with a **nonconstant** field seed, the prescribed form of all other regions, and the matching condition $`v=u,\ T\subseteq A`$. Allow either experiment bit. The field and enlargement are tested on the input, with no promise about what the word contains. The positive catalogue has log size at most

```math
q^2+m+64P_0+O(n)=O(B)
```

by writing the seed, payload, free table, segment length, masks and experiment. This is the only catalogue bound needed in [the record argument](density.md#one-representative-per-name-allowing-partial-copies), so the lower bound also applies to a decider for this language. Omitting the two constant seeds removes mass $`2^{1-q^2}`$ from the original law. For a fixed dimension the mandatory marker determines $A$, earlier copies determine $u$, and the last block determines $T$ and $`\beta`$. Thus on all the retained rows this language gives precisely the parent matrix, even allowing arbitrary subsets of the items. A one-bit flip at the end of an accepting entry violates equality of the final-block copies.

## Verifying the field in a known interval

Consider a proposed dimension and stored seed and selected set. The leading half of the word is the region $Z$ starting with zero. At $`y=1`$ or on an inactive $X$ the required symbol is zero. For every active copy of the $p$ field partition it into aligned batches of $`q^2`$ letters. The low two groups of $`\log q`$ bits of $p$ are $`s,x`$, with $x$ lowest. At a fixed $Z$ and fixed higher bits of $p$ the labels are

```math
P_w(x)=s\oplus c_x .
```

The $q$ offsets are compiled locally, one per slot $x$, from the higher coefficients by Horner evaluation. In particular each batch sees the **whole** seed. When $`Z=0`$ and those higher bits vanish, $`c_x=0`$.

Keep the seed laid out by $x$, one record of $`O(q)`$ cells for its $q$ bits in coefficient order, scratch and flags. Each record can prepare its list of answers for $s$ in $`O(q^2)`$ steps by the XOR case of [LAYOUT's local rearrangement](../tape2-layout/batch.md#local-rearrangement) at `c89de60c286406b50d4c2b3a4cd2728862156210`. For each set bit of $`c_x`$ swap halves of successive blocks at that depth on a spare track. If the high bit has depth zero, shuttling individual bits at depth $i$ costs $`O(2^i(q/2^i)^2)`$. The sum is $`O(q^2)`$. Delimiting blocks and carrying short counters add $`q\,\mathrm{poly}(n)=o(q^2)`$ per record. Retain the unpermuted list. A batch takes $q$ forward sweeps and returns across $`O(q^2)`$ sites, comparing one letter at a marked site in each record and advancing its mark. There is no wide counter carried along each comparison sweep. The end record signals a completed list. Offset compilation can shift the field parameters, current address prefix and slot index along the array in a separate pass for $`O(q^2\,\mathrm{poly}(n))`$ per batch. The dimension and field widths are $`O(n)`$, and field arithmetic here takes polynomial time in $n$.

Thus $`O(q^3)`$ per active batch covers every move and pause. For zeros keep just the small address registers at one end of the array and count while checking the input. Updating $X$ and the mask test need only polynomial time in $n$ per slot block. Even paying this per zero bit costs $`N\,\mathrm{poly}(n)=o(DJq)`$. No transpose of an entire predicted $p$ field into sequential order is assumed. Across the leading half there are $`DJ/(2q^2)`$ active batches. An interval can start or end inside a batch. Prepare the complete lists, skip the unused comparisons and pay for two extra batches. A failure freezes the record and mark to recover its address by a scan. Each trial can convert the initial seed to its column order by shuttles in $`O(q^4\,\mathrm{poly}(n))`$ steps, separately from repeated batch scans.

## Obtaining the dimension without advice

The first nonzero position $i$ is zero-based. The following are necessary conditions on any positive word at its actual dimension. In the first $Z$ block the first active $X$ is exactly the mask of selected variables. The first four $X$ bits there form 0011 or 1100. Its first $p$ batch at $`D_1=D_2=r_1=r_2=0`$ sees all seed bits, including a one. Consequently

```math
3W_0/32\le i\lt W_0/2 .
\qquad (8)
```

The candidate dimensions satisfying (8) and the enabled range number $`O_\mu(1)`$. Indeed $`W_0=\Theta_\epsilon(n2^{5\mu n/4})`$, so the ratio of largest to smallest admissible $`W_0`$ is bounded and the difference of dimensions is bounded. Enumerate them by computing the integer parameters up to the first excessive width, using eventual monotonicity. All widths $`W_0`$ are powers of two, so the ratio between candidates is at most four. The corresponding $`P_0`$ for a **larger** dimension is at most four times that for a smaller dimension since $R$ is nondecreasing.

Count to the first one, then keep the first $`16i`$ symbols literally. This includes a whole initial $Z$ block of any candidate. The finite initial cutoff ensures this sample ends before the first half ends for each candidate. Failure of these necessary conditions, a missing one or premature end cannot give a positive. Infer a proposed $A$ from the $X$ value at $i$. Check its form, and extract the proposed seed from the first $`q^2`$ positions of that active copy. Test the sample against each model. A single scan with counters and direct lookups, even allowing a return across the sample for each symbol, costs $`O(W_0^2\,\mathrm{poly}(n))`$ on the target lengths. The first irreducible can be found in $`q^{3/2}\mathrm{poly}(n)`$ steps by testing all monic candidates against all possible smaller factors of degree at most half, using polynomial-width registers.

Test dimensions in increasing order. Compare the field on the unread portion up to that dimension's midpoint. Upon a failure keep the matching interval by its endpoints, seed and model, keep the offending bit literally, and drop this candidate. At a successful midpoint record literally the next one $Z$ block of length $`W_0`$.
A valid candidate has a required run of $`2P_0`$ ones in this block. Use $`y=0`$, all $X$ bits one, **one fixed** pair of $D$ bits and $`r_1=1`$, then let $`r_2,p`$ vary. The four choices of the $D$ bits give separate runs. Check the specified run. If it fails, drop the candidate and retain the block literally. If it passes, every larger candidate is impossible. Indeed this entire block is still in the field half of the larger dimension. There every aligned batch, even an inactive one, contains a zero since the candidate seed is nonconstant. With primes denoting the larger parameters we have $`(q')^2\lt P'_0/8 \le P_0/2`$ eventually from the strict upper bound on $`\epsilon`$ and (8). The required run contains a full such batch. Commit to the surviving dimension and check the remaining structure, including the recorded block itself. Continue to require the marker at exactly its proposed end.

There is an important issue on a change of dimension. A failure may have consumed almost half of a very long word, and a new candidate must agree on **all** of the consumed symbols. Here are the details of replay.

* All logged intervals are in the field half of the next candidate, since the next proposed input length is at least double and any probe ended strictly before the previous proposed end. Check literal blocks, including the initial sample and mismatches, by direct lookups. Retain the logs until a model has passed every earlier test. A failure during replay never advances the input.
* For a field interval tested against an earlier model, compare both models as functions of the absolute address on that interval. Split the interval into $`O(n)`$ binary prefix intervals and use leading zero extension for differing address widths. Each model has a cover by $`O(q^2+n)`$ sets given by binary affine equations, each carrying a constant output bit. Inactivity is a union of single failures of fixed bit requirements on $y$ and $X$. For the active case fix $x$ and a proposed field label $z$, impose all activation tests and $`P_w(x)=z`$, and use bit $`U_{x,z}`$. With $x$ fixed this is a linear test on coefficient bits, even if the other model uses different variables and a different basis. Include the leading zero and interval constraints. A discrepancy exists exactly when two pieces with opposite outputs intersect in one of the prefix intervals. Test by binary elimination on $`O(n)`$ variables.
* Even fetching the data from across the entire $`O(RB)`$ cells for each pair costs $`O((RB)^3\,\mathrm{poly}(n))=o(N)`$ in total on the target words. The equation systems use polynomial space in $n$ next to the registers. There are boundedly many trials, whose dimensions differ from the true one by $`O_\mu(1)`$. Their batch budgets are each at most a constant times the true budget. Keep logs to one side of the active array so no fetch from a log is needed during the batch comparisons.

A candidate reaching the midpoint is therefore consistent with the entire field part. On a retained word its true dimension cannot have been prematurely excluded. The method does not require equality of models to be rare. They could agree up to the very last bit of an earlier trial.

## The rest of the single execution

Check the long adjustment interval in increasing order, starting with the buffered probe. At each row infer the flag $F$ from the first active entry with $`r_1=0,r_2=1`$. Earlier entries are forced, as are all others once this flag is known. Check that the flags are all zero or switch from zero to one at the first address of a permitted initial-ones interval and stay one. This includes all one by permitting the empty initial segment. Only a switch address, a row flag and polynomially many local counter cells are needed. Check the marker and the remaining zero regions by their address predicates. These long scans cost $`O(N\,\mathrm{poly}(n))`$. Buffer and test the final 32 adjustment rows and the part of the final $Z$ preceding the cut, comparing all repeats of the arbitrary table and padded payload and checking all forced positions. A whole payload is available earlier with all $X$ bits one and both $D$ and both $r$ bits zero. Even direct shuttles in these few short regions cost $`O((RB)^2\,\mathrm{poly}(n))`$. All preparation can pause at the final prefix letter after reading it and before advancing.

Lay out $u$ for a linear comparison, followed by a small register for $X$ and a marked strip of $`16P_0`$ cells for one complete value of $X$ in the query. Mark the last $p$ position of each of the sixteen copies. After checking $`v=u`$, sweep and return on this strip for each $X$, with only $`\mathrm{poly}(n)`$ additional steps at the register per sweep. Before the first live block, check zeros. A live block begins with one, and its first marked position supplies $`\beta`$. Verify all sixteen copies. The index of the first live block is exactly the bit mask of requested variables, so check that it is a union of whole bundles contained in $A$. Verify every later block using this mask and the remembered bit. Require a live block and the permanent marker at the specified end. This costs $`O(R P_0)=O(RB)`$, including draining a rejected displayed suffix. It also works for the empty query. A malformed length or word cannot pass the full test.

All costs in (7) bound steps and hence moves and symbol changes separately. The algorithm uses at most $`O(RB)`$ distinct work sites on these words, including its buffers. No end test or rewinding of the input has been used to learn a parameter. On other words the machine may reject as soon as necessary conditions fail, draining to the marker.

## The additional cost for true MCSP

Fix the masks with $`T=A`$, the seed, payload and experiment, and use $`r_1`$ alone on the long adjustment interval. Vary just the $`64P_0`$ unconstrained entries. Every entry occurs at an active address. Of these distinct comparison positives at least

```math
2^{64P_0}-2^{(2+o(1))B}
```

are **NO** for MCSP by the full catalogue bound. In fact for any resulting core $G$ the minimum cost of the table with $`T=A`$ is exactly $`C(G)+2k`$. The conjunction upper bound and essential-variable restrictions in [SOURCE](../tape2-source/late.md#gate-proof) apply to this enlargement since the marker and the earlier zero at $`y=1`$ survive. Hence this case needs $`C(G)\le c+1`$. A uniform sufficient condition for every accepted query is $`C(G)\le c`$ by the same gate construction. All these claims allow either convention on constants.

One can turn the algorithm into an exact MCSP decider at the following extra price. Before advancing past the last prefix letter, test $`C(G)\le c`$ for **both** choices of $`\beta`$, with all other data taken from the verified prefix. Charge the cost of these tests, including preparation and return, to the prefix. Accept directly only on a complete structural match whose experiment passed. On every other outcome fall back to exact enumeration on the actual input. These tests are finite, for example by enumerating circuit lists and all assignments in $`2^{O(B)}\mathrm{poly}(N)`$ steps, including one-head overhead. The prescribed matching YES always passes its own test. Therefore this gives the same $`O(RB)`$ remaining time on the retained matching YES words. There is no such remaining-time guarantee for fallback.

For clarity, the fallback can recover the entire word. Keep the initial zero count and sample, successful interval models and endpoints until superseded by a verified model, and all failed probes and offending letters literally. Long deterministic scans are specified by their verified endpoints, flag switch if seen and current row flag. The short buffered regions can stay literal. On the suffix retain the matched payload length and the number of completed $X$ blocks with their mask and experiment when inferred. Write the current block literally on a separate track of the comparison strip as it is read. Preserve that track until the block passes. A failed payload comparison is specified by the matched length and first wrong symbol. Markers at unexpected positions are recorded as ends. At any early failure collect all unread symbols and reconstruct from these records before deciding. Before a failure, counters for the payload can use a single moving mark and counters for whole blocks are updated between sweeps. This does not increase the stated fast times.

The extra gate test has **no proved bound at the prefix scale**. The structural comparison saturates that scale while keeping all the displayed labels and the logarithmic catalogue order. A larger bound on this law must use more, for example the exact cost of the core or properties of the off-matrix language beyond that order estimate.
