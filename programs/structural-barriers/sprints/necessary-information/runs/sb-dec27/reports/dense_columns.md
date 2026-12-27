# Where the movement cost falls among valid inputs

**Supervisor deduction for hour two · candidate · `barrier`.** The [fixed-fraction comparison](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md) leaves open whether its movement lower bound can affect a positive fraction of all positive inputs. Its independent entries occupy a vanishing fraction of the columns. Change the other columns and count only the layout information visible to one family of tests. This gives a constant fraction for each verdict on structurally valid inputs. The proof below uses the parent's hand arguments for the profile and the tape model. It has no independent verdict.

## Claim

Use the [signed decision and observations](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) with $`m=2^a`$, $`w/a\to\infty`$, $`w\le a^2`$, $`c=a+1+w`$ and $`k=\lfloor a/8\rfloor`$. The base columns are the digits, zero and $w$ data columns. Fields $I,J$ are one-hot signed row and column selectors. Their reversed copies follow the $m$-bit payload. Structural validity requires these checks and the correct length $`n=5m+4c`$. Otherwise reject. On valid words accept exactly when payload parity equals the selected entry XOR the two signs. Keep the hidden pivot maps, labelled counts, raw recovery tests and all named patterns through order $k$ in the cited definition.

One profile has $`2^{8ma-o(ma)}`$ distinct decisions. Every member needs and admits $`\Theta(m)`$ gates with binary AND, OR, unary NOT, charged constants and free wiring. One member admits $`O(m)`$ work moves. Another admits $`O(ma)`$ moves and has the following property.

* Fix any deterministic finite control with $Q$ states and alphabet size $`g\ge2`$, a pausable one-way input and a single prepared work head as in [the parent](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#prepared-work-head-movement). For all sufficiently large lengths allow **any** permutation of the slots and any initial state, work tape and head position common to that length. Require exactness and halting including wrong lengths. Neither an absolute coordinate nor a clock is visible.
* Fix both signs, every payload bit except the first and either verdict. Range uniformly over all $mc$ base addresses, filling in the first payload bit to give that verdict. On at least a $`5/8-o(1)`$ fraction the head leaves radius $`R=\lfloor 8ma/(32\log_2 g)\rfloor`$ of its start. The same decision works for all these choices.

In particular even the uniform mean on positive words is $`\Omega_g(ma)`$. Rejection here concerns the valid words giving the opposite parity. Most arbitrary binary strings are malformed, and the claim gives no comparable mean under that distribution. The fixed control can vary over any fixed finite collection before minimizing at each length.

## Replace padding by copies

Use the [parent grouping](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#matching-the-order-of-the-count). Write $`t=\lceil\log_2 a\rceil`$, $`G=2^t`$, $`H=G^2`$, $`\ell=a-3t`$ and $`h=2^\ell`$. The first $t$ digits give a region $u$ from zero through $`G-1`$. The next $`2t`$ digits select one of $H$ blocks there. The remaining digits select a row of the block. Let $`D=8a`$ and $`T=mD`$.

In each block independently choose one of the parent's $`2^{hD-o(hD)}`$ local arrays. They agree on all patterns through order $k$ in the low digits and $D$ source columns. Locally those columns are nonconstant and distinct up to complements from each other and from the low digits. The count uses $`\sum_{i=0}^k\binom{\ell+D}{i}\le(72e)^{a/8}=o(h)`$ all-ones counts and inclusion-exclusion. Let $`A_{x,j}`$ be entry $j$ in the source row for $x$, indexed from zero.

For $`0\le sD+j\lt w`$, $`0\le j\lt D`$, define data column $`sD+j`$ by
```math
B^{\rm data}_{x,sD+j}=A_{x,j}\oplus M_s(u),\qquad
M_0(u)=0,\qquad M_s(u)=[u=s-1]\quad(s\ge1).
```

The last copy may be short. There are at most $G$ copies for large $a$. Distinct masks agree somewhere and disagree somewhere. Copies of the same source therefore remain distinct up to complement. All other distinctions follow inside a block. With the high digits fixed, any pattern through order $k$ reduces to constants and a pattern on at most $k$ local columns, or is inconsistent. This also handles repeated sources with opposite required bits. Summing over blocks preserves the named counts. The other observations agree by the signed decision argument. The unmasked first copy distinguishes all choices of the local arrays.

Conversely $`t+2\le k`$ eventually. In each region the counts on its digits, the source and a copy force zero occurrences of each forbidden pair. Every table in this profile obeys the copy rule. There are at most $`2^T`$ possibilities. This forcing step is needed to bound **all** gate costs in the profile.

## Implementation costs

Pool all one-hot column selectors for the same $j$ and separately for the same $s$ in $`O(w)`$ gates. Compute the mask bit by pairing each positive copy selector with one region indicator. As in the [gate argument](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#gate-costs-and-the-limit-of-counting), a row OR tree supplies all digit and region indicators. Eight banks of $a$ pooled selectors give every subset OR in $`O(8\cdot2^a)`$ gates. Each row uses eight of those wires. Combine the active row, mask, digit, zero and sign cases with the payload parity and validity checks. Essential payload inputs require at least $`m-1`$ gates.

For the cheap table repeat one local array. Within a region every block now uses the **same expanded** local array, though it may differ between regions. Prepare it once per region in the [linear reader](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#implementing-the-easy-decision). Its rank-halving scans only revisit the selected region, of length $`O(Hh)`$, at most $\ell$ times. The total is $`O(m+\ell Hh)=O(m)`$. The parent's stationary-stretch lower bound still applies because the marker and wrong lengths must be checked.

For arbitrary source arrays store just the low digits, zero and $D$ entries beside each row. In each block header store its high digits, masks, boundaries for copies and scratch for the whole signed column field. Space and the cost of a constant number of long sweeps are $`O(ma+GHc)=O(ma)`$. In the original order save the signed row field and mark its unique row. Read and save the signed column field at that block's header. For a selected data column retain its mask there. To find the offset, mark the preceding positions within its copy. For each mark erased advance a dot by one entry in the chosen row, starting at the first source. Low digits use the same procedure. This takes $`O(a)`$ round trips inside a block, at cost $`O(a(ha+c))=O(m)`$. The header gives the high bits directly. These loops use delimited tracks and fixed flags. Accumulate parity during a row sweep. Check both reverse copies against the saved fields, both signs, one-hot validity and the final marker, rejecting invalid or wrong-length input. No column copy needs to be materialized beside every row.

## Count what the tested words reveal about the layout

Fix a **full** copy, both signs, the nonpivot payload and a verdict. For each of its $T$ addresses consider both pivot values. Count the lists of test words halting with that verdict inside radius $R$ without leaving it. On an exact machine a list contains at most one word per pair. Each listed word fixes one distinct bit of the unmasked source array, even for a negative verdict.

A permutation induces just one ordered family of these test words on the input tape. To describe the family, record the two positions of each potentially active row bit and each potentially active column bit including their mirrors, and the pivot position. Give the background values at other positions. The signs are fixed. Thus at most $`2^n n^{2m+2D+1}`$ descriptions suffice. Their logarithm is $`(2+o(1))ma=(1/4+o(1))T`$. This saves the cost of naming each constant position in a full permutation. The layout may still depend on the hidden table.

The work symbols inside the radius and starting state contribute $`(2R+1)\log_2 g+\log_2 Q\le T/16+o(T)`$ bits for $`Q,g\le a`$. Until exit, halt or a repeated configuration, simulation needs only these symbols, the relative head position, control and ordered input. Include all such controls, all copies, signs, both verdicts and all $`2^{m-1}`$ payload backgrounds. This adds $`O(a^2\log a+m+\log w)=o(T)`$ bits. A list of at least $`3T/8`$ words with no double selection fits at most $`2^{5T/8}`$ arrays even in the unrestricted source cube. The union of all bad choices thus has size at most

```math
2^{(1/4+1/16+5/8+o(1))T}=2^{(15/16+o(1))T}.
```

Choose one surviving array at each large length. For every fixed control the size cutoff eventually includes it. On each full copy more than $`5T/8`$ of the required runs leave the radius. The full copies occupy $`D\lfloor w/D\rfloor/c=1-o(1)`$ of all columns. This proves the stated fraction. The cheap and expensive members are existential, and the distributional conclusion still requires decisions exact on every input.

## Replay and limits

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/dense_columns.py` from the root. The [control](dense_columns.py) compares 72,864 block moments through order four, verifies distinctness up to complement for 256 choices and detects nine different counts at order five. It checks 32,768 list constraints with both verdicts and 3,200 permuted words. These scaled examples test the identities. The asymptotic count and finite-control implementations remain hand arguments. The parent [verification](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/comparison.md#verification-and-replay) formalizes a profile ceiling. It does not formalize this construction, the movement claim or the gate comparison. No priority or unrestricted lower bound is inferred.
