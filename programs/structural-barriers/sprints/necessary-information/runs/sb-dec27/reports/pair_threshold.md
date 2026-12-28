# The sharp distance ratio for discarding pairs

**Supervisor calculation for the [chain question](../../../../../OBLIGATIONS.md) · sb-dec27 · 28 December UTC.** The [pair lemma](https://github.com/amcnamara/research-complexity/blob/fb3515faffa6c64ac7e734b8dda8b24058e2b0b3/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second/pairs.md) pays one bit to update many pairs on one shared sample. Here is a sharp condition on the two distances for that **intermediate task**, allowing any protocol. A separate application below concerns the second message of the chain.

## What must be preserved

Both parties have a finite table of $n$ rows, with a known active set in each column. Active entries are sign functions on one finite probability space. Distance is the probability of disagreement. Only the supplier knows the true set $S$. The true active entries have diameter at most $`\delta`$ in every column. Fix $`0\lt\rho\le1`$ and an integer $`1\le t\le n`$. The recipient of one fixed-length message, with independent public randomness, must obtain a retained set and designate fewer than $`2t`$ retained active exceptions in each column. All other retained active entries in that column must have pairwise distances strictly below $`\rho`$. Allow declared failure with probability at most $`\beta`$. For each fixed true row, the probability of its removal before stopping or failure is at most $`\alpha`$. These are separate requirements.

* For fixed $`0\lt\alpha,\beta\le1/32`$ and $`2\delta\lt\rho`$, $`O(n/t)`$ bits suffice, with the constant allowed to depend on the parameters.
* For $`2\delta\ge\rho`$, even one column can require $`\Omega(n)`$ bits at $`t=n/32`$. This rules out a uniform $`O(n/t)`$ bound in this regime.

### Below the boundary

Use the published choice of pairs. In each column form a public greedy maximal matching of retained active pairs at distance at least $`\rho`$. If all have size below $t$, their endpoints serve as exceptions. Otherwise take the first $t$ edges in the first qualifying column. Draw a fresh common sample after this choice. Send the sampled sign of the first true active row there, including previously removed rows in this search. With no such row send the positive sign. All orders are fixed in advance.

Put

```math
s=\frac{1-2\delta/\rho}{4},\qquad
A=1-s,\qquad B=1+s+2s^2,\qquad
G=AB=1+s^2(1-2s)\gt1.
```

Each row starts at weight $`\alpha`$. In a disagreeing pair multiply the weight agreeing with the bit by $A$ and the other by $B$. Leave all other weights unchanged. Remove and freeze any row reaching weight one. The recipient can make the same updates.

Fix a true row and condition on the past. If paired, conditional also on its pair disagreeing, the chance of receiving $B$ is at most $`\delta/\rho`$. Indeed that event requires disagreeing with a particular true row fixed before sampling. Thus the expected multiplier given disagreement is at most

```math
A+(\delta/\rho)(B-A)=1-3s^2-4s^3\le1.
```

With padding and freezing the final expected weight is at most $`\alpha`$. Removal contributes at least one. This is a pointwise guarantee, with no union bound over true rows.

Every disagreement multiplies the product of all weights by $G$. No weight ever exceeds $B$. Consequently the total number of disagreeing pairs in all rounds is at most

```math
U=\frac{n\ln(B/\alpha)}{\ln G}.
```

To bound the number of rounds let $X$ count disagreements in a live round. Conditional on any history its expectation is at least $`\rho t`$ by linearity. Since $`0\le X/t\le1`$, the chord bound gives

```math
\mathbb E[e^{-X/t}\mid\text{past}]\le1-(1-e^{-1})\rho\le e^{-\rho/2}.
```

Use a cap of $`L=\lceil(2/\rho)(U/t+\ln(1/\beta))\rceil`$ bits. Test stopping again at the cap. The expectation of $`e^{-\sum X/t}`$ times the indicator that all $L$ rounds were live is at most $`e^{-L\rho/2}`$ by conditioning successively, dropping already stopped paths. On failure this variable is at least $`e^{-U/t}`$. Hence failure has probability at most $`\beta`$. All pairs can share the same draw. For finite fair tapes, first halve both allowances and approximate the finite distribution over public strategies within the smaller remaining slack in total variation.

### At the boundary

Take $m$ a power of two at least 16, $`n=2m`$ and $`t=m/16`$. With probability $`1-\rho`$ all rows output the positive sign. On the remaining mass choose a uniform binary vector $u$ of length $`\log_2 m`$. For each binary index $j$ of that length use two rows, with signs $`(-1)^{j\cdot u}`$ and its negative on this part. Opposite rows of one index have distance $`\rho`$. Every cross-index pair has distance $`\rho/2`$ since a nonzero binary linear form is balanced. Any selection of one row per index is a legal true set, encoding $m$ arbitrary bits.

Guess each bit from the unique survivor of its pair when possible, otherwise use zero. On success, each double survivor pair needs at least one exception. At most $`2t`$ bits can be lost this way. All other mistakes need a missing true row. For a uniform independent word the expected error fraction, allowing arbitrary guesses on failure, is at most $`\alpha+\beta+2t/m\le3/16`$.

Given the message and public tape, the vector of guess errors determines the word. Its conditional entropy in bits is at most the sum of the marginal error entropies, at most $`m H_2(3/16)`$ by concavity, where $`H_2`$ is binary entropy. The tape alone carries no information. Thus at least $`m(1-H_2(3/16))`$ message bits are necessary. The example charges the requirement to return survivors. It supplies no lower bound for an unrestricted reader that need only answer a question.

## Consequence for the chain with a noisy second cut

**Conditional on the pinned conversion steps.** I used the raw-sign argument developed by NECESSITY for `sb-noisy-second` (same-run proof draft, SHA-256 `8255e12af565ef22ba8d1153eb3597f5f792bdd6a6a671ae789737e843021a01`) and changed the treatment of constant outputs and the pair threshold. The numerical conclusion below is a supervisor deduction. It awaits independent review. For a finite Boolean task with nonempty domain exactly $`P(x,z)\land Q(y,z)`$ let $w$ be the minimum fractional weight covering each pair of $P$ to weight one or more by complete rectangles in $P$. Suppose $`D_1(a(x),y,z)`$ uses two bits with pointwise error at most $`1/3`$, and $`D_2(b(x,y),z)`$ uses one bit with pointwise error at most $`e=1/24`$. Then $`D(B(A(x),y),z)`$ can have pointwise error at most $`1/3`$ with both fixed binary maxima $`O(\sqrt{w\log_2(w+2)})`$. All maps also see public randomness independent of the fixed input. Include control and padding, with descriptions and local work free.

### Giving the constant trials back to the decoder

Use signs. Questions with only one possible answer need no messages. At each remaining $z$, a second tape $r$ makes the decoder constant with probability at most $`2e`$, since two opposite legal answers there cannot both be correct on such a tape. Define $`c_z(r)`$ to be $`D_{2,r}(+1,z)`$ on nonconstant tapes, and a fresh fair public sign on constant tapes. Include this extra coin in the common sample space. On a nonconstant tape the actual decoder multiplies by $`c_z`$. For any fixed legal triple,

```math
d(F(x,y,z)c_z,b(x,y))\le e+\tfrac12(2e)=2e.
```

On the left $F$ denotes the correct answer. The first term pays for errors on nonconstant trials. On constant trials the artificial sign disagrees with the real message half the time. Crucially the final reader applies the **actual** $`D_{2,r}`$, including its constant behavior. It does not have to invert the artificial sign.

### What is needed from the first cut

Fix $n$ public rectangles and a law on covered legal triples at varying-answer questions. An empty restriction is trivial. A row is true when the supplier is in its left side. At observer $`y'`$ it is active if its right side contains a varying-answer question allowed by $`Q(y',\cdot)`$. Fix one such representative $`z_i(y')`$ for each active entry. Completeness ensures its legality for every true row.

Use the [return argument](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md) and [stopped sign test](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#when-to-use-a-predicted-sign) on the four raw decoder signs at each representative, before any signed translation. Their vector has norm two and its score at the true first-label indicator has the sign of its own answer with margin at least $`1/3`$.

* For each true active pair in each column, the return gives a single supplier endpoint with both rows true. Each final score is within $`0.0004`$ of its own endpoint score and therefore has absolute value at least $`13/40`$. The endpoint may change with the pair. The two raw signs need not agree. Repeating a row in the pair handles singletons.
* The test chooses a single index for a possible sign change. Its four-label estimate and the probability at least $`1/36`$ of proceeding use no agreement between rows. On accurate retained trials that proceed, a first change at the actual observer would trigger the test since $`13/40-10^{-3}\gt8/25`$. Later changes contradict the consecutive score difference below $`2(3/10)`$ and the two margins. Hence each true active sign there is its own actual answer.
* Use the [37-name synchronization](https://github.com/amcnamara/research-complexity/blob/615dc3f65c31f136b546d0de2c35478eb8c6768d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md#synchronizing-a-table-by-naming-rows). Normalized margins are at least $`13/80`$. One observer vector within $`1/200`$ of the supplier forecast recovers every named true row across all columns. Thus the two parties reproduce the same table $M$ including false rows. Failure masses from retention, distance and estimates are at most $`10^{-9},2\cdot10^{-6},10^{-5}`$ respectively.

Set $`W_i(y')=M_i(y')c_{z_i(y')}`$. The common endpoint for each pair gives distance at most $`4e`$ via the one second message there. At the actual observer each true active function on good proceeding trials is within $`2e`$ of the true second message.

### From survivors to a report

Apply the pair procedure with $`\delta=4e=1/6`$, $`\rho=17/48`$, $`\alpha=10^{-6}`$ and $`\beta=10^{-5}`$. Here $`2\delta\lt\rho`$. For each required triple choose one true covering row $k$ before these samples. Only its individual survival is required.

For each pair of remaining active rows that intersect at an allowed varying-answer question, choose one such question $u$. Estimate the raw answer there using the majority of fresh first labels decoded at $u$. One shared block of $`O(\log(n+1))`$ bits makes all legal comparisons correct except on mass $`10^{-5}`$ by the constant bias and a union bound over at most $`n^2`$ tests. Simultaneously discard each row failing any incident test of distance at most $`4e`$ from the estimated answer times $`c_u`$. Every comparison incident to a true row is legal and passes for that row by the same second message.

Keep the original exceptions that survived. Sample a fresh second tape and dummy sign only after selection. Send each surviving exception's name and sampled value. Send also the sampled value of the first surviving nonexception as default, or an arbitrary bit if none. The reader uses the first listed hit on its question, else the default, then applies the real second decoder. Use flags and a fair guess on failures, empty survivor sets or abstention.

* A listed hit different from $k$ passed the same comparison as $k$. Its distance from $`W_k`$ is at most $`8e`$ even if the comparison answer were inaccurate. The hit $k$ itself has distance zero.
* With no hit, $k$ is a surviving nonexception, so the default exists and is at distance below $`\rho`$ from $`W_k`$.

The selected row is independent of the fresh sample. Its distance from the true second message is at most $`\max(8e,\rho)+2e`$. The decoder on that true message errs on mass at most $e$. Total error on a good proceeding trial is therefore at most $`23/48`$. The six exceptional masses above sum to less than $`10^{-4}`$, including loss of $k$. Without conditioning the law on proceeding, average success is at least

```math
\frac12+\frac{1/2-23/48}{36}-10^{-4}\gt\frac12+\frac1{2500}.
```

For each hypothetical reverse transcript the supplier simulates the forward branch including the flag, names and all pair bits in advance. The absolute constant reverse budget multiplies the first cost by a constant. The observer follows that branch locally. The lengths are $`O(\log(n+1)+n/t)`$ and $`O(1+t\log(n+1))`$. Take $`t=\lceil\sqrt{n/\log_2(n+1)}\rceil`$. As in the [pinned compilation](https://github.com/amcnamara/research-complexity/blob/615dc3f65c31f136b546d0de2c35478eb8c6768d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md#compiling-the-chain-and-optimizing-the-lengths), finite minimax over laws gives pointwise advantage, dyadic approximation preserves half, and constant repetition reduces error to $`1/8`$. For $`n=\lceil8w\rceil`$ independent public rectangles sampled with probabilities at least half the normalized optimal weights, missing a fixed pair costs at most $`\exp(-4)`$. The total is below $`1/3`$.

The [finite checks](pair_threshold.py) test the multiplier, the boundary word argument, constant trials and final arithmetic. They do not verify the asymptotics or the inherited auxiliary transcript. This gives a sufficient error allowance for the chain. The sharp ratio for the intermediate task alone does not locate the largest possible second error. Priority is open.
