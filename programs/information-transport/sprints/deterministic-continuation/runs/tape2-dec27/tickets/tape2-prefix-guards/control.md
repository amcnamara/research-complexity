# What can be checked at the new motion scale

Fix the [source and point order](guards.md#parameters-and-exact-core), with rational $`0\lt\epsilon\lt1/2`$ for this comparison. A blank-start machine can verify all repeated fields and all displayed labels in an auxiliary language with log positive catalogue size $`O(SL)`$. On the prescribed histories for **every** seed it spends

```math
O(Nq)=O(N\sqrt{SL})\ \text{steps through the first cut},
\qquad O(RSL)\ \text{further steps on each displayed ending}.
\qquad (7)
```

It uses $`O(RSL)`$ work sites there, with all moves, initial writes, rewrites and pauses included in the time. There is no header or initial parameter. This shows the order in [the lower bound](guards.md#earlier-work-moves) is sharp for the repetitions together with these labels and the order bound on the log catalogue. The exact MCSP test still has an additional cost, identified below.

## Which words are positive

Use $`B=SL`$, $`P_0=2^a`$ and $`V=RP_0`$, the length at a fixed $`(z,Z)`$ including both $y$ blocks. Turn off the auxiliary language at a sufficiently large finite initial set of dimensions. Require power-of-two length and the entire guarded form (1) with a matching suffix $`v=u,T\subseteq A`$, allowing both experiments. Keep every rule for $G$ except replace the minimum-cost adjustment by these structural conditions, as in [the earlier control](../tape2-prefix-density/control.md#a-language-with-the-same-displayed-decisions) at `79972a714f7be3dd35087fe12e14b4300e4bdde8`.

* In the leading-10 adjustment region at $`y=0`$, reserve the last 32 values of $Z$. On these allow an arbitrary table indexed by the row, $`r_2,p`$ when $`r_1=0`$, and require one when $`r_1=1`$.
* On the earlier rows of that region allow $`r_1`$ alone or $`r_1\lor (r_2\land F)`$, where $F$ tests that an initial segment of the free $Z$ bits is all ones. One length between zero and $`d-7`$ is used throughout. Both copies of the core must agree before the mask and the terminal query rule are applied.

The first $`2^{32P_0}`$ subsets in the specified order are confined to the reserved rows. This many distinct endpoints exceed the full YES catalogue since $`P_0\ge m`$ and $`Z_0=(2+o(1))B`$. Every point they can add begins with $`d-7`$ free $Z$ bits equal to one. While these literals are being appended, the unfinished term has the allowed initial-segment form on earlier rows. Thereafter every substitution of the live $`r_2`$ wire, including the intermediate negations, stays under that segment test. Completed terms vanish on earlier rows. The disjunction with $`r_1`$ persists on all rows. Thus this class includes **every prescribed predecessor**. It does not require finding the crossing.

The first half supplies $`U,u,\beta`$ and the adjustment, and the second-half marker determines $A$. The last block determines $T$. Hence the auxiliary language has exactly the intended answers on the displayed matrix and rejects every single final flip of a displayed YES. Its positive catalogue has log size at most $`q^2+m+64P_0+O(n)=O(B)`$. This is sufficient for the record argument on the chosen rows. Unlike the earlier comparison, no constant seed needs to be excluded.

## Comparing one proposed dimension

Take the parameters for a proposed dimension. The first quarter is precisely the unmasked leading-zero field region, with $`y=1`$ identically zero. Its first $`q^2`$ positions give the seed directly in order $`(s,x)`$, where $x$ is the low $`\log q`$ bits and $s$ the next $`\log q`$ bits of the address. We have $`q^2\mid P_0`$. At a fixed higher address within a live $p$ block the labels in an aligned batch are

```math
(x,s\oplus c_x),\qquad 0\le s,x\lt q,
```

for offsets computed by field evaluation from the higher coefficients. Thus every such batch reads the whole seed once, in some order. A zero offset holds for every $x$ in the first batch.

Use [the XOR rearrangement and sweep schedule](../tape2-prefix-density/control.md#verifying-the-field-in-a-known-interval). Lay out $q$ records of length $`O(q)`$, one per $x$, with original seed columns, scratch and marks. Computing all offsets with moving polynomial-width registers costs $`O(q^2\,\mathrm{poly}(n))`$ steps. To arrange each list in $s$ order, swap halves of each block for every set bit of its offset. At depth $i$ the shuttles within blocks cost $`O(2^i(q/2^i)^2)`$ steps per record, summing to $`O(q^2)`$ over depths, including $`O(q\,\mathrm{poly}(n))`$ marking overhead. Use $q$ sweeps and returns across the array, comparing one marked site per record and advancing that mark. Thus $`O(q^3)`$ steps suffice for a batch, including delays. This is the XOR case of [LAYOUT](../tape2-layout/batch.md#local-rearrangement) at `c89de60c286406b50d4c2b3a4cd2728862156210`. The array stays beside the register. Logs are kept off its scan path. A partial batch costs at most one full batch. A mismatch can freeze the marks and be located by a final scan. Zero runs and all address predicates outside the field require at most $`\mathrm{poly}(n)`$ per bit.

In the first adjustment row $`Z=10\cdots0`$ examine the very first $`4P_0`$ positions, with $`z=y=0`$, all $X$ and both $D$ bits zero. The first $`P_0`$ letters must be zero because $`r_1=r_2=0`$. The last $`2P_0`$ must be one because $`r_1=1`$. Verify this **before advancing beyond the first half**. The two tests do not use any promise on the seed.

Check the long adjustment interval by row. The first active $`r_1=0,r_2=1`$ position determines the row flag. Enforce it at every required position. The flags are all zero or turn on at the start of one allowed segment and stay on. This needs a switch address and small counters. Check the marker and all zero regions directly. Buffer the last 32 adjustment rows and the final $Z$ block to check repetitions, learning the short table, $u$ and $`\beta`$ in the first half.

In the second half with nonzero seed, buffer its first $Z$ block. In each $X$ test one known seed position with value one. The first live $X$ is the mask $A$. Check its paired form and the entire block. For a zero seed, verify the entire second field region as zeros and infer $A$ at the first adjustment row using $`r_1=1`$ instead. In both cases compare the remaining second-half data to the same core with this mask, up to the first cut. Processing a constant number of buffered rows, including direct lookups, takes $`O(V^2\,\mathrm{poly}(n))`$ steps. The long scans cost $`O(Nq)`$ including the unmasked field. Computing the integer parameters is polynomial in $n$ for fixed rational exponents. The chosen irreducible can be found by testing all monic candidates against all monic factors up to half the degree in $`O(q^{3/2}\mathrm{poly}(n))`$ steps.

Before the last prefix advance, prepare a strip for comparing $u$, then a short $X$ register and a marked template of $`16P_0`$ cells for one value of $X$. Check $v$ linearly and sweep and return once per $X$ in the final query. Verify zeros up to the first live value, infer the requested mask from that value, check whole bundles and containment in $A$, then enforce that mask and $`E_\beta`$ on every copy. Require a live block and the endmarker at the specified end. As in [the previous scan](../tape2-prefix-density/control.md#the-rest-of-the-single-execution), $`\mathrm{poly}(n)`$ extra steps per $X$ are absorbed in the length per sweep. For lossless recovery the machine can copy the entire $m$-bit payload as compared and copy each current block to a spare track before reusing the strip. Matched blocks are then determined by their count, inferred mask if any and experiment. At a mismatch keep the last partial block. Even if the trial has to be abandoned, copying in this manner costs $`O(V)`$ through the displayed end.

## Recovering the dimension from blank

Trials are made in increasing dimension $j$ starting at the finite cutoff. Index the parameters for a trial by $j$, with $`N_j=2^j`$. There are two hazards. A failed trial may consume a long interval that another trial has to check. A rejected suffix of the actual length must finish cheaply without paying for another trial.

**Stopping a failed suffix.** For each trial reserve a separate strip of $`b_j`$ marked sites before its first cut. After a structural suffix failure, retain the already read part as above and copy up to $`b_j`$ more input bits on that strip, checking for the marker, including at the end of the strip. If the marker is seen, no larger dimension can work since the total length is at most $`N_j+b_j\lt 2N_j`$. Reject the auxiliary word. A missing marker at the proposed end of a fully matching trial is also a failure. If the input continues past the buffer, record this extra literal interval too. The current trial is then ruled out. On displayed words of the actual dimension the buffer always suffices and the head travels $`O(V_j)`$ including access to the strip. A successful check at exactly the proposed end accepts immediately.

**Why all earlier logs lie in a new field interval.** Trial $j$ consumes at most through position count $`N_j+b_j`$, and must have checked the two short runs before consuming more than $`N_j/2`$. The two runs rule out both $`j+1`$ and $`j+2`$. Indeed for either proposed larger dimension $`j'`$ the absolute address $`N_j/4`$ is a multiple of $`V_{j'}`$, which is a power of two and $`o(N_j)`$. The runs are in the unmasked leading-zero field at $`y=0`$ of that dimension. The $`4P_{0,j}`$ positions fit easily in this half row since $`V_{j'}\ge V_j`$. Moreover for large $j$,

```math
P_{0,j'}\le 4P_{0,j},\qquad q_{j'}^2\lt P_{0,j'}/8\le P_{0,j}/2 .
```

For the first inequality use $`m_{j+1}/m_j\lt2`$ eventually, then round up to powers of two. The strict bound uses $`\epsilon\lt1/2`$. Thus the zero run and the one run would each cover a whole aligned batch of the same seed. This is impossible, including for either constant seed.

Consequently skip the next two dimensions after the two runs pass. For any later trial $`j'`$ actually considered, a previous trial $j$ that did **not** pass the test consumed at most $`N_j/2\le N_{j'}/4`$ cumulatively. One that did pass consumed at most $`N_j+b_j\lt 2N_j\le N_{j'}/4`$. The buffer rule is why the second exclusion is useful. This proves the claim inductively, so a new trial always begins with all consumption in its first quarter.

**Lossless logs.** Keep the earlier records to the side of the current array. Read up to cumulative count $`q_j^2`$ if necessary, buffering any new bits literally. In particular the trials cannot continue forever on a finite input, since this count tends to infinity. Recover the proposed seed from those first symbols using direct lookups in the logs for any old part. Check all previously read data against this field model before scanning more. A failed replay need not advance any further. Premature end while reading what a trial still needs excludes that trial and every larger one.

When scanning, a verified portion can be stored by its endpoints and model, a first disagreement by its exact position and literal value. Retain buffered regions literally on any failure there. The long adjustment scan is determined through its current endpoint by the switch if seen and any current inferred flag. Before the first flag observation in a row only forced entries have been compared. An unmasked zero field or a masked one with zero seed needs only its endpoints and value. In the second half there is no comparison needing an unknown mask before its short inference block. This provides lossless records also for a trial failing midway through a long region. For a failed suffix store the successful full blocks as one interval if still all zero, or by the live mask, experiment and block count. Include the literal portion of the payload, unfinished block and recovery buffer. A trial can use $`O(V_j)`$ space in total. No absolute input counter must move with the head during the long sweeps.

**Checking the logs.** Use [the affine intersection test](../tape2-prefix-density/control.md#obtaining-the-dimension-without-advice) on earlier model intervals. For completeness, split each into binary prefix intervals, using a common address width with higher zeros. For an active field batch, fixing $x$ and a proposed second label makes the equation on the remaining address bits binary linear. Each such affine piece has a fixed output given by the recorded seed. Activation requires fixed values of single bits. Inactive entries are covered by single violations of these tests. This gives $`O(q_j^2+\mathrm{poly}(j))`$ pieces for the whole field part of a trial. Outside the field, the row regions and switch ranges are unions of binary prefix intervals. Split also on the two scratch bits, the prescribed mask tests and the constant number of branch predicates. This gives polynomially many pieces there, apart from short buffered intervals which can use singletons. Verified live queries can equivalently be enumerated over their short interval. Keep each piece implicit, generating one at a time. Two models disagree exactly when pieces of opposite value have a common point on the interval. Test consistency by binary elimination, including when the field widths and address layouts differ.

On a target word of dimension $n$ there are at most $n$ trials. Summing the widths over $`j\le n`$ costs $`O(V)`$ since $`V_j=\Theta_{\mu,\epsilon}(j2^{5\mu j/4})`$. The polynomial-size local workspaces also fit. Charging a traversal of that entire space per pair of pieces and polynomial overhead for arithmetic and trial indices gives $`O(V^3\mathrm{poly}(n))=o(N)`$, since $`15\mu/4\lt1`$. This includes short-buffer comparisons and seed extraction. The total batch and other scan costs are $`O(\sum_{j\le n}N_j q_j)=O(Nq)`$. An earlier trial consuming part of the true input always stops by the true quarter cut. Thus all retrials are charged to the earlier budget. This proves (7) on displayed inputs and gives one exact auxiliary verdict on every word.

## Where genuine MCSP differs

Fix a seed, payload, experiment, $A$, $`T=A`$ and the long adjustment rule $`r_1`$. Vary the $`64P_0`$ unrestricted entries of the short table. At least $`2^{64P_0}-2^{Z_0}`$ of these distinct comparison positives are MCSP NOs. They are all visible in the unmasked half. More precisely, for **any** such core $G$, [the diagonal upper and lower bounds](guards.md#label-lower-bounds) give

```math
C(\text{matched table with }T=A)=C(G)+2k+2 .
```

Even this single request requires $`C(G)\le c+1`$. The uniform sufficient test for all structurally accepted requests is $`C(G)\le c`$ by (2). Here $`\beta`$ is already known from the unmasked half. Only **one** core needs testing for a dimension.

To embed this in a genuine uniform decider, before each proposed first cut reached on a structurally valid prefix, charge a test of that sufficient condition, including all setup, workspace and return. If it fails, keep testing structure and length so that an incorrect dimension cannot force an immediate expensive fallback on the actual word. Accept directly only on a complete positive match at its true end with the successful gate test. Otherwise use the logs and any unread data for full exact fallback. On the prescribed histories the true dimension reaches its own cut and its chosen core passes. An earlier small dimension could reach its own cut before the true quarter. Its gate test must be charged too.

Exhaustive testing gives a finite $`2^{O(B)}\mathrm{poly}(N)`$ allowance for all these trials together. It preserves the $`O(RB)`$ remaining time on the prescribed matching YES words. It gives no such guarantee for MCSP rejections. To obtain (7) for true MCSP this route needs a sound certificate test cheap in aggregate on the actual prefixes, including any erroneous dimensions tested before the true one. No such cost is inferred from the comparison.
