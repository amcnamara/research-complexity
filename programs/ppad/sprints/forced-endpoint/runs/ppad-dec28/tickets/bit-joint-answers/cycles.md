# Joint functions and literal coordinates have different thresholds

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** Take $r\ge1$ blocks of $n\ge2$ bits, with $m=nr+2$ bits per vertex. One synthetic family at the **same locality two for every** $n,r$ has the following sharp thresholds. Each call may use a new endpoint. Its returned word must occur at one endpoint unless specified otherwise.

| Free observation | One reply rule works across the entire family exactly when | First access sufficient to return one endpoint without side bits or checks |
|---|---|---|
| An arbitrary function into $q$ symbols | $q\lt n$ | $n$ symbols |
| $k$ arbitrary Boolean functions witnessed jointly | $`2^k\lt n`$ | $`\lceil\log_2 n\rceil`$ bits |
| Up to $k$ actual coordinates witnessed jointly | $k\lt n$ | $n$ bits |
| A function on at most $h$ coordinates with up to $q$ symbols | $`h\lt n`$ or $`q\lt n`$ | Both $n$ coordinates of support and $n$ symbols suffice |
| An arbitrary symbol allowed on any nonconstant image | $`n\ge3`$ or $q=1$ | For $`n\ge3`$ no alphabet suffices |

For the last row, coordinatewise free mixed bits also give no benefit for $`n\ge3`$. For $n=2$ a Boolean question can distinguish the two possible constraints in a block. Below a threshold a common rule hides even the index of a single block, and no endpoint works everywhere. At the threshold $r$ calls suffice. Exactly $r$ are necessary for an alphabet of $n$ symbols or for blocks of $n$ literal bits under the stated zero-side-access conditions. The binary encoding bound only asserts sufficiency in $r$ calls when rounding gives more than $n$ symbols.

## The family

Let $`D=\{0,\ldots,n-1\}`$. A block $`x\in\{0,1\}^n`$ carries $n$ cyclic comparisons. For $`i\lt n-1`$, comparison $i$ asks for $`x_i=x_{i+1}`$. The last asks for $`x_{n-1}\ne x_0`$. These comparisons cannot all hold. For each $i$ the word $`w_i`$ given by $`(w_i)_j=[j\gt i]`$ fails exactly comparison $i$. This also works at length two, with two conflicting comparisons on the same pair.

An instance is indexed by $`z\in D^r`$. In each block $j$ impose only comparison $`z_j`$. Let $`T_z`$ be the payloads satisfying all $r$ chosen comparisons. Define $`g_z`$ by replacing the left bit of each chosen comparison by its required value from the right bit and copying everything else. Then $`g_z(x)=x`$ precisely on $`T_z`$, and $`a=g_z(0)`$ is fixed because the two positions in each comparison are distinct.

Use the [two-phase graph](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/observations.md#a-two-local-realization) with this new map. Write $`s=(0,0,0)`$, $`A_x=(1,0,x)`$ and $`B_x=(1,1,x)`$. Print

```math
\begin{aligned} S(c,t,x)&=(1,c,\ \text{if }c\text{ then }x\text{ else }a),\\[0pt]
P(c,t,x)&=(c\land t,0,\ \text{if }t\text{ then }g_z(x)\text{ else }0).\end{aligned}
```

Only mutual proposals count. $P(s)=s$ and the sole mutual edge out of blue is $`s\to A_a`$ because every $A$ has predecessor proposal $s$. No successor is blue. Every red vertex proposes a successor of type $B$, and $`P(B_x)=A_{g_z(x)}`$. The remaining mutual edges are exactly $`A_x\to B_x`$ for $`x\in T_z`$. Thus $`A_a`$ is internal and the other endpoints are

```math
E_z=\{B_x:x\in T_z\}\cup\{A_x:x\in T_z,\ x\ne a\}.
```

There are $`2^{(n-1)r+1}-1`$ of them, all red. Every output reads at most a tag and one data bit, or two tags. Fixed-width records take $`N=\Theta(m\log(m+1))`$ bits for both maps including wiring. Fix the offsets and the order of arguments publicly. Each printed bit depends on at most one index digit. In particular the last data bit of block $j$ in the successor table at $c=0$ tells whether $`z_j=n-1`$. This layout is uniform and polynomial to print.

## Why the thresholds are sharp

A subfamily intersects if and only if in **every** block the indices in the subfamily omit at least one comparison. If a block uses them all, no payload works. If each block omits $`d_j`$, use the label of type $B$ with words $`w_{d_j}`$. Thus any $n-1$ sets intersect, and $n$ can already have empty intersection by varying the first block. The [common-rule theorem](rule.md) gives the first two rows and its free-mixed variant gives the last.

For partial observations suppose at least one coordinate $`d_j`$ in each block is unseen. Use the same words $`w_{d_j}`$ and the two tags of $B$ to prescribe the observed positions. These positions extend to a $B$ answer on every input. In block $j$ the only possible failed constraint is $`z_j=d_j`$, and then changing the unseen bit at $`d_j`$ repairs it. This works for every chosen support, even when observations at different times overlap. The extensions need not agree on unobserved positions. This proves the remaining common-rule assertions.

Conversely, ask for the index of the first failed comparison in one block, or read all its bits and take that index. Every answer must supply a failure $`d_j\ne z_j`$. The possible symbols are exactly $`D\setminus\{z_j\}`$, by the single-failure words. Replacing the block with $`w_{d_j}`$ therefore works. One question per block gives a valid $B$ label even when the witnesses came from unrelated components. The $n$-valued function is computable by a Boolean circuit of polynomial size. Asking its individual Boolean output bits independently loses the guarantee that the assembled index actually names a failure.

## Exact list and membership costs

Use finite deterministic trees as in [the observation model](rule.md#exact-finite-decoding-cost). Queries, local computation and tree size are uncharged except for the specified budgets. A list must contain an answer on every valid transcript. Put $`L=v+\ell`$ for at most $v$ single-vertex membership checks and a final list of length at most $`\ell\ge1`$. Write $`C_n(u)`$ for the minimum number of words in $`D^u`$ such that every index word differs from one of them in **every** coordinate, with $`C_n(0)=1`$. This is the [skirting number](evidence.md#covering-comparison).

For a candidate payload choose any one failure in each block, obtaining a word $d$. Every index hit by that candidate avoids $d$ everywhere. Conversely a $B$ label built from the words $`w_{d_j}`$ hits exactly that box. The minimum number of labels hitting the family is therefore $`C_n(r)`$. The same projection argument works on any subset of blocks with all other index digits fixed. Volume gives $`C_n(u)\ge(n/(n-1))^u`$.

**Below the thresholds**, even unlimited observations leave the following exact conditions.

| Extra access | Necessary and sufficient |
|---|---|
| $b$ arbitrary functions of the hidden index, one bit each | $`2^bL\ge C_n(r)`$ |
| $b$ individual probes to the fixed-width description above | $`L\ge C_n(\max(0,r-b))`$ |

The first line follows from the common rule and the general finite cost theorem. For the second, follow the common rule and reject membership checks, answering the probes according to a fixed reference index. Fix the index digits of the at most $b$ touched blocks to those reference values. All remaining omissions are free. The tested vertices and final list must cover them by projection. Indeed if an index would accept a test, that candidate already hits it. Otherwise it reaches the final list. Projection also shows $`C_n(u)`$ is nondecreasing in $u$. For the matching upper bound one probe in a block gives the last bit of $a$ there. The remaining bits of that block of $a$ are zero, so one learns an allowed word. Complete the untouched blocks using the centres of a minimum cover, test up to $v$ candidates, and keep the remaining list on rejection.

**Budgeted literal observations.** Allow at most $p$ calls of up to $k$ coordinates each and $b$ printed probes. Let $`d=\lfloor k/n\rfloor`$. The exact condition at all $k$ is

```math
L\ge C_n\bigl(\max(0,r-b-pd)\bigr).
```

For the lower bound again use one reference index. For each query fix its at most $d$ fully observed blocks to their reference digits and reply there using the corresponding blocks of $a$. On every partially seen block choose the least missing position and use the common projection above. Give the $B$ tags when requested. Repeated literal questions receive the same reply. These prescriptions extend **per query** for every index with all touched digits fixed, where touched means probed or fully observed at least once. Project the list and rejected candidates onto the untouched blocks as before. Conversely each call can read $d$ whole blocks, or all remaining ones if fewer. Apply the failure test there and combine with the earlier probe and cover upper bound. With $b=v=0$, $`\ell=1`$ and $k=n$, this forces exactly $r$ calls.

## Arbitrary functions at the first informative alphabet

Allow $p$ adaptive $n$-symbol questions with unrestricted support. Write $`\rho=n/(n-1)`$. For individual printed probes we obtain the following bounds for lists.

```math
L\ge \rho^{\max(0,r-b-p)}\quad\text{is necessary},\qquad
L\ge C_n(\max(0,r-b-p))\quad\text{is sufficient}.
```

Start with all $`n^r`$ indices and track a surviving subset. Ignore negative membership answers for this counting step and keep their candidates. Each new observation has a reply retaining at least $`1/\rho`$ of the current subset, by [the missing-symbol lemma](rule.md#quantifiers). A repeated question keeps the earlier reply and loses nothing. For a probe to a new block, retain the largest class with one fixed index digit there, costing at most a factor $n$. Answer the probe accordingly. Later probes to that block lose nothing. All choices are legal for every surviving index up to its first successful check. For $j\le b$ distinct fixed blocks at least $`n^{r-j}\rho^{-p}`$ indices remain. One candidate hits at most $`(n-1)^{r-j}`$ of them. This gives the lower bound. With $b$ unrestricted side bits replace the probe step by a majority choice, giving $`2^bL\ge\rho^{r-p}`$. Handling one block per observation and applying the cover tradeoff on the rest proves the upper bound for probes. The same argument gives sufficiency of $`2^bL\ge C_n(\max(0,r-p))`$ for unrestricted bits.

In particular with $L=1$ and individual probes the condition is **exactly** $`p+b\ge r`$. A single $n$-symbol question about the whole label cannot save more blocks in this regime than reading one local failure. For larger lists the [slice argument](slices.md) gives the exact upper formula as a lower bound too whenever each question sees at most $n$ complete blocks, including unrestricted functions for $`r\le n`$. The volume estimate alone leaves a gap in general.

## Boundary for the sprint

The [printed realization](printed.md) makes the cost and the joint promise explicit. The restricted model reveals only the reply and charges side access separately. A public reader can inspect the entire input, including the rows revealing $a$, and $`B_a=S(S(s))`$ always works on this family. The common first bit is constant. These lower bounds neither exclude polynomial time nor give a search reduction to the forced bit with free mixed answers.
