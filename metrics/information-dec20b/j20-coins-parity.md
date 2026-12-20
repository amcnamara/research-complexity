# A bounded positive perturbation invisible to every proper projection

**COINS · j20-coins-parity · 20 December 2026.** A single initial sublinear word can save a positive forward rate even when the observation has strictly positive rows, every target row lies within factors $`[1/2,3/2]`$ of a fixed full-support product, and all proper projections of each row are exactly those of the product. With one bit in the forward direction the error is zero. At sublinear one-way length, even with unlimited independent seed, the optimal limiting error is **one quarter**.

This is an operational lower bound against arbitrary redesigns scoring just the input and report. The full target rows are block channels. The example does **not** give a separation for exact iid products.

## Model and reference product

Alice has two independent words $`X,D`$ of $n$ fair bits each. Bob sees a fair independent reveal mask $A$ and, at the revealed sites, the values of $W$ obtained from $X$ by independent crossovers of probability $`q=2^{-2048}`$. The other input component $D$ is entirely hidden from him. Thus all observation probabilities are positive. Allow independent private coins. Charge worst wire lengths, and allow an independent shared seed $U$. Bob produces one report before future questions. Test TV of the input pair and report, averaging out all observations and coins.

The product reference conditioned on the input is a fresh such erasure observation together with an independent fair bit per site. Both the reference and the true target have fixed alphabet sizes. Use the graph families from [the positive-row proof](j20-coins-positive.md#a-covering-family-with-many-edges-in-every-dense-set) at `7a63d01ee`. Fix

```math
h=1024/q,\quad b=2h,\quad N=\lfloor n/b\rfloor,\quad k=\lceil\log_2 N\rceil,\quad m=\lceil N^{5/4}\rceil,\quad \tau=q/512.
```

Use $b$ disjoint blocks of $N$ sites, ignoring a possible remainder for indexing. The huge integer $b$ is constant. In each block take the first graph whose every edge meets the mask in at least $`k/8`$ sites. Use the tuple $j$ of all these indices, or a single default index zero if any block fails. This is a deterministic function of the mask. The length is $`o(n)`$, since each index costs $`O(N^{0.85})`$ bits. A fair mask gives a nonzero tuple with probability tending to one. At the finitely many lengths where the construction is unavailable simply use index zero.

Take a fixed binary table $`g_j(D)`$ for each tuple, specified below, and $`g_0=0`$. Write $C$ for the extra bit word of a proposed report. **Use the index computed from the report mask** in defining the density of the target relative to the reference,

```math
1+\frac12(-1)^{(\bigoplus_i C_i)\oplus g_j(D)} .\qquad (1)
```

Conditional on the erasure word and input, the two parity classes have reference mass one half each. Thus every row normalizes, has precisely the stated density bounds and is at TV one quarter from the product. Summing over even one extra bit at any omitted site cancels the perturbation for every erasure word. Each proper projection is therefore exactly product for each input.

Bob can send the index of his observed mask, receive the table bit and sample the extra word uniformly in the matching parity class with probability $`3/4`$, uniformly in the other class otherwise. Together with his actual observation this gives the target exactly. One-way without communication he can use independent fair extra bits and attain TV one quarter. Both upper bounds need no seed.

## Which table bits can be predicted?

Use the [table argument](j20-coins-thinning.md#a-report-only-separation-with-every-proper-marginal-product) at `329a562a2`, checked at [`9d2ecd370`](j20-check-thinning.md). For clarity, the log of the tuple count remains polynomial in $n$. For each fixed $`\epsilon=1/l`$ with integer $`l\ge5`$ we can ensure for all sufficiently large lengths that **every** list of $n$ distinct nonzero indices and proposed binary values has correct fraction greater than $`1/2+\epsilon`$ on at most a fraction $`e^{-\epsilon^2 n}`$ of the $D$ words. Draw all entries independently fair. For a fixed list the probability at one word is at most $`e^{-2\epsilon^2 n}`$ by Hoeffding. Across words the count is binomial. With $`K=\lceil 2^n e^{-\epsilon^2 n}\rceil`$ the probability of count at least $K$ is at most $`(e\,e^{-\epsilon^2 n})^K`$ by the binomial coefficient bound. This beats the union over lists and $`5\le l\le n^{1/8}`$. Fix a successful family at each large length.

Consider any one-way message $M$ of worst length $`s=o(n)`$. Given $`X,U,M`$ form the list of nonzero tuples with some table prediction of posterior probability above $`1/2+2\epsilon`$. Except on records of probability $`o(1)`$ the list has fewer than $n$ entries. Indeed, except with probability $`2^{s+1} e^{-\epsilon^2 n/2}`$, the observed message has probability at least $`e^{-\epsilon^2 n/2}`$ given $`X,U`$. On those typical records the posterior probability of any $D$ is at most $`2^{-n} e^{\epsilon^2 n/2}`$. For $n$ proposed values the posterior expected correct fraction is then at most $`1/2+\epsilon+e^{-\epsilon^2 n/2}`$, ruling out $n$ such predictions.

Use the empty list on exceptional records. Sort deterministically and pad to $n$ positions by any nonzero tuple. Each position is a function of $`X,U,M`$. Bob does not receive this list. We must handle all $n$ choices. A bound requiring only $`n^\alpha`$ predictably biased entries for fixed $`0\lt\alpha\lt1`$ could fail because Alice could transmit that many actual table bits.

## A bound uniform over the candidate positions

Fix a single list position with tuple $J$. All estimates will be uniform in that position and in the selection rules. We show that the probability of meeting the following two requirements for the fixed tuple is $`o(1/n)`$.

- Every edge in each of its $b$ graphs contains at least $`k/8`$ reported labels.
- In each of these edges at most a fraction $`1/64`$ of the reported labels disagree with the true input $X$.

Grant this one tuple to Bob by appending it to the message, writing $`M'=(M,J)`$. This costs $`o(n)`$ bits. We do not condition on all list positions simultaneously.

**Posterior bound with exponentially small exception.** Define

```math
S=\{i:\Pr(X_i\ne W_i\mid W,U,M')\ge q/2\}.
```

Here the potential noisy labels $W$ include all sites. With probability $`1-\exp(-\Omega(n))`$ at least $`(1-\eta)N`$ sites in **each** block belong to $S$, using the fixed graph constant $`\eta`$ in the positive-row proof. For each record the divergence in bits of the posterior of $X$ from the product law given $`W,U`$ is at most $`-\log_2\Pr(M'\mid W,U)`$, by pointwise domination. A site outside $S$ contributes at least $`c_q=D_{\mathrm{KL}}(\mathrm{Bern}(q/2)\Vert\mathrm{Bern}(q))\gt0`$ to the sum of marginal divergences, bounded above by the joint divergence. If a block fails, the message probability is at most $`2^{-\eta N c_q}`$. Summing over the $`2^{o(n)}`$ possible augmented messages proves the estimate since $b$ is fixed.

**Many missed edges on many blocks.** Conditional on $`W,U,M'`$, the actual mask is still independent fair. By [the graph mean and variance estimates](j20-coins-positive.md#posterior-control-before-the-mask-is-drawn), in a block with enough sites in $S$ the number of edges wholly in $S$ and missed by the actual mask is at least

```math
L=m2^{-k-\tau k}/4
```

except with probability $`O(2^{2\tau k}(2^k/m+N^{-1/2}))=O(N^{-1/4+2\tau})`$. These counts are independent across blocks given the record. The chance of fewer than $h$ blocks meeting the lower bound is therefore at most the exponential exception plus $`\binom{2h}{h}O(N^{-1/4+2\tau})^h=o(1/n)`$.

**Pool the errors before counting flips.** For a fixed choice of $h$ blocks and one edge from each, the chance they are all missed is $`2^{-kh}`$ given $`U,M'`$. Conditional on this avoidance, on the actual mask, on Bob's tape and on the noisy letters outside their union, all proposed labels on the union are fixed. Its size is $`kh`$. If the two requirements hold there are at least $`kh/8`$ such labels and at most a fraction $`1/64`$ incorrect overall. Apply [the single-set estimate (5)](j20-coins-positive.md#a-single-missed-edge) to the union. It uses only the size and total errors, with no independence between posterior coordinates. Thus the chance of passing on these edges **and** having their union inside $S$ under the stated conditioning is at most

```math
2^{-31kh/8}+(4/q)2^{-\lfloor qkh/128\rfloor} .
```

In detail, more than a $`1/64`$ fraction of actual crossovers on the proposed positions costs the first term. Otherwise at most $`1/32`$ disagree with $W$. When the union lies in $S$, among proposed labels matching $W$ there are at least $`q/5`$ times the total label count many true crossovers with conditional probability at least $`q/4`$ given $W$. Flip $`\lfloor qkh/128\rfloor`$ of those noisy letters toward the true input. The augmented message is unchanged because the input is held fixed. Each image has at most the initial disagreement allowance plus the number of flips as slots to reverse. The likelihood gain times the outgoing multiplicity divided by the incoming bound is at least two to the number of flips, as in (6) of that proof. Multiplying separate one-edge bounds would have required an unjustified independence assertion.

CHECK communicated an alternative verification of the same pooled step during this test. Write $v$ for the number of reported labels on the union, $d$ for their disagreements with $W$ and $r$ for the count agreeing with $W$ but disagreeing with the input. Under the same conditioning, given $X$, the mean of $`2^r(1-2q)^d`$ is at most one by independence of the missing crossovers. Each factor for a wrong guess averages $`2q+(1-q)(1-2q)\le1`$, and a correct guess also costs at most one. Given $W$, on $`d\le v/32`$ with the union inside $S$, Jensen gives mean at least $`2^{31qv/64-4qv/32}\ge2^{qv/4}`$ since $`1-2q\ge 2^{-4q}`$ by concavity of $`\log_2(1-2q)`$ on $`[0,1/4]`$. This supplies the alternative term $`2^{-qkh/32}`$ in place of the flip term. Both bounds suffice.

On passing all tests in the fixed blocks when each has at least $L$ missed edges inside $S$, at least $`L^h`$ edge tuples must pass in this count. Its expectation is bounded by $`m^h 2^{-kh}`$ times the last displayed probability bound. Divide by $`L^h`$ and sum over the $`\binom{2h}{h}`$ choices of blocks. The result is at most

```math
\binom{2h}{h}4^h 2^{\tau kh}\left(2^{-31kh/8}+(4/q)2^{-\lfloor qkh/128\rfloor}\right)=O(N^{-6}),
```

since $`h(q/128-\tau)=6`$. Together with the exceptional records this proves the claimed $`o(1/n)`$ bound. A union over the $n$ positions now costs $`o(1)`$. The proof uses only second moments for the graph counts. The amplification comes from the constant number of blocks.

## Operational lower bound

Use the report-only event that the reported tuple is nonzero, both label requirements hold for it, and the extra word has the parity prescribed by the table. Under (1) the probability is $`3/4-o(1)`$. Indeed the mask selects a nonzero tuple with probability tending to one, and the per-edge crossover bound above costs at most $`bm2^{-31k/8}=o(1)`$ by a union bound.

For an arbitrary one-way redesign, success using a listed tuple costs $`o(1)`$ by the preceding estimates. Outside the list on nonexceptional records, condition on $`X,U,M`$ and then on the observation and Bob's tape. The posterior of $D$ is unchanged, since the observation is independent of the hidden word and the message conditional on $`X,U`$. The reported tuple and parity are now fixed. The conditional probability of a correct prediction is at most $`1/2+2\epsilon`$. The TV lower limit is therefore at least $`1/4-2\epsilon`$. Let $l$ grow to obtain one quarter. The calculation holds on any subsequence of lengths with normalized message length tending to zero, so vanishing error requires a strictly positive lower limiting forward rate.

All upper and lower bounds allow the observation to be averaged out before testing. The comparison with [Yassaee, Gohari and Aref, v2, Theorem 1, (3)–(4)](https://arxiv.org/pdf/1203.3217v2#page=3) still fails on its product-law hypothesis. The local searches included proper projections, parity bias and the two earlier COINS constructions. The exact iid rate comparison remains open. The claim here concerns the proposed substitute assumptions, even with uniformly bounded positive density ratios. No practical size or computational guarantee is intended. Independent verification and priority are open.

## Reproduction

[Python](j20-coins-parity.py) verifies both density ratios, TV and 448 proper projection comparisons on 64 full-support rows at crossover $`1/8`$, checks the pointwise marginal divergence estimate numerically on 640 adaptive posterior fibers and checks the three exponents rationally at the theorem's $q$. [Lean](j20-coins-parity.lean) verifies `NoisyParity.amplify`, `pool` and `variation` using `propext`, `Classical.choice` and `Quot.sound`. The existence, likelihood, posterior and limiting arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-parity.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-parity.lean)
```
