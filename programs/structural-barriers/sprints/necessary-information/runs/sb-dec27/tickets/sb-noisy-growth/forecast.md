# Synchronizing whole answer lists

**Candidate step for the [chain obligation](../../../../../../OBLIGATIONS.md).** This adapts the [two-bit forecast proof](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) to many questions at one tile. All answers are signs. Fix a finite task with domain exactly $`P(x,z)\land Q(y,z)`$ and nonempty tiles $`L_i\times R_i\subseteq P`$, $`1\le i\le n`$. Define

```math
S(x)=\{i:x\in L_i\},\qquad
Z_i(y')=\{z\in R_i:Q(y',z)\}.
```

In any column $y'$ the list of answers $`(F(x,y',z):z\in Z_i(y'))`$ as $x$ varies in $L_i$ takes at most $B$ distinct values, called profiles. Assume $`B\ge1`$ is a known bound. Assume also a first code with four labels and pointwise error at most $1/3$ using public coins. No agreement between the answers at different questions is assumed.

For any law on $X,Y$, there is a deterministic auxiliary transcript of forward length $`O(\log_2(nB+1))`$ and reverse length $O(1)$, with absolute constants. Each side constructs a table $`M_i(y',z)`$ on **all** tiles, columns and $`z\in Z_i(y')`$. The observer has a decision to proceed of probability at least $1/36$. Outside a bad event of mass below $`2\cdot10^{-5}`$, on proceeding the following hold.

1. Both tables agree, including on false rows.
2. Fix any $y'$ and at most 100 occurrences $`(i,z)`$ with $`i\in S(X)`$ and $`z\in Z_i(y')`$. Some common $`x_*`$ lies in every indicated $L_i$ and gives **all** the specified answers $`M_i(y',z)=F(x_*,y',z)`$. This endpoint may change with the selection.
3. For the actual column $Y$, $`M_i(Y,z)=F(X,Y,z)`$ at **every** true occurrence.

Only the decision is needed by the observer. The events on which the guarantee holds need never be communicated. In particular the supplier can use its table for further forward messages without knowing whether the observer proceeds.

## Returning to 100 questions

Pad labels to four and complete unused decoder values arbitrarily. Identify tapes by their induced finite maps. Write $f(x)$ for the four indicators of the sent first label as functions of the first tape and $`d(y',z)`$ for the four raw first-decoder signs at the indicated inputs. Sum over the four labels and average over tapes. Then $`\|f(x)\|=1`$, $`\|d(y',z)\|=2`$, and for every legal triple

```math
F(x,y',z)\langle f(x),d(y',z)\rangle\ge1/3 .
\qquad (1)
```

We spell out the modifications to the [return lemma, equations (1)–(4)](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md). At each candidate transcript $C$ set $`U=(X,C), V=(Y,C)`$, let $P_0$ take conditional means from $U$ to $V$, and put

```math
T=P_0^*P_0,\quad h_j=T^j f,\quad K=10^{10},\quad
H=h_K,\quad g=P_0 H .
```

The two sides know $`h_j(U)`$ and $`g(V)`$ respectively. Retain the pin's tolerance $`\tau=10^{-14}`$. Use parameters

```math
N=n^{100},\qquad
\theta_F=10^{-12}/N,\qquad
\lambda=4\cdot10^{-10}/N,\qquad
\theta_R=1/400 .
\qquad (2)
```

The events on $U$ are the simultaneous membership of $X$ in 100 named left sides, allowing repetitions, so there are at most $N$ events. No question or column enters their count.

Use the same directional lists and hyperplane sketches as in the pin. Their lengths depend logarithmically on $`1/\theta_F`$ and $`1/\theta_R`$ respectively. In the designated forward block use the observer-dependent lists described below. For clarity, the [bounded stage argument](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md#a-bounded-number-of-stages) uses nested information and old conditional means only. It works for this block at every possible length. It gives an absolute number of stages, stopping **before** a proposed extension at which giving the observer the designated block increases the squared projection norm of $f$ by at most $`10^{-100}`$. As in the return lemma, estimating each list to tolerance $`\tau/4`$ outside mass $`10^{-60}`$ per index leaves common good edges of bad mass below $`10^{-24}`$, with the two directional tail bounds of its (3) using (2). Those estimates use the list lengths only in the sketch cost.

The pin's finite deletion lemma now retains a set of supplier starts with discarded mass at most $`2(10^{-24}+N\lambda)\lt10^{-9}`$. From any retained start in an event, follow the same two-step choices there along **up to 100** fixed unit directions. The available conditional masses are at least

```math
1/2-100\theta_R=1/4,\qquad
\lambda-100\theta_F=3\cdot10^{-10}/N\gt0 .
```

Each return is into the retained event. Thus for any $`1\le j\le K`$ and any selected true occurrences as in conclusion 2, take directions $`d(y',z)/2`$. There is one endpoint $`x_*`$ in all indicated left sides with each raw score at $`h_j`$ within $`4j\tau\le0.0004`$ of its score at $`f(x_*)`$. The same tile may supply multiple directions. Completeness and factored legality give (1) at that endpoint, even for a hypothetical column. Every selected score at $`h_j`$ has magnitude at least $13/40$ with its own endpoint sign. The retained event is common to every selection. The vectors and endpoints never have to be transmitted.

## A short test at the actual column

In general, testing every question at the actual observer would charge the question alphabet. Here the observer selects tests from its **old** $g$ before the designated block. At each tile and for each of its possible profiles at $Y$, take the first question on which that profile differs from

```math
z\longmapsto\mathrm{sign}\langle g(V),d(Y,z)\rangle ,
\qquad (3)
```

omitting the test when there is no difference. Break ties positively. This list of at most $nB$ tests uses $V$ alone. The forecasts, list and signs in (3) use the current candidate transcript, never its proposed extension.

Use the [flag and sign test of the pin](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#when-to-use-a-predicted-sign). In the designated block send a flag that all $`\|h_{j+1}-h_j\|\lt3/10`$ for $`1\le j\lt K`$, together with hyperplane sketches of $`f,h_1`$ fixed for the current law. The observer estimates their two scores within $`10^{-3}`$ on the entire list outside input mass $`10^{-5}`$. The union bound costs $`O(\log_2(nB+1))`$ forward bits. For each input pair the list was fixed before choosing the sketches, so nothing about this list has to go back to the supplier. Select the first test with opposite estimated signs and both estimated magnitudes at least $8/25$. Proceed on the flag with no selection.

Here is why the same probability calculation applies with this list.

* The flag has probability at least $1/6$ by the spectral calculation at the pin, which uses only $f,T$. Giving the observer the block changes $Tf$ to $T'f$ with squared mean change at most $`10^{-100}`$ by the stopped projection bound. All scores change by at most $`10^{-3}`$ outside mass $`4\cdot10^{-94}`$ by the norm bound.
* On the flag the block is known to both sides and the extended kernel restricts to the conditioned law, since the flag is common knowledge there. Use a fresh first tape, accept when the selected test decodes the estimated step-zero sign and reject on no selection. This is a test chosen by the extended observer alone. For its acceptance probabilities $p,r$ under $f,T'f$, respectively, the [four-label inequality](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#a-bound-for-an-observer-selected-test) gives $`p-4r/3\le1/6`$. It allows a choice using all of $V$.
* On an accurate selection the opposite margins reach $0.318$ even allowing the perturbation. This contributes at least $613/3000$ to the last difference after averaging the fresh tape. Inaccuracy conditional on the flag has probability below $`10^{-4}`$ and contributes at worst $-4/3$ per trial. Selection on at least $5/6$ of the flag would contradict the inequality. This proves the proceeding bound before discarding any bad starts.

At stopping, $`\mathbb E\|H-g\|^2\le1/(2K+1)`$ by the spectral bound on $`T^{2K}(I-T)`$ from the pin. Hence $`\|H-g\|\le1/200`$ outside mass $`2\cdot10^{-6}`$. Take this closeness, retention and accurate original estimates. On all true occurrences the signs at $H$ and $g$ agree by the margin and $`\|d\|=2`$.

Suppose on proceeding a true tile has any wrong sign at $H$ in the actual column. Its actual profile occurs in the list construction. Its chosen disagreement with (3) is therefore also a disagreement with $H$. At this true question the step-zero sign is correct by (1). A change at step one triggers selection since $`13/40-10^{-3}\gt8/25`$. A subsequent change is impossible on the flag because $`2(3/10)\lt2(13/40)`$. This contradiction gives the full actual profile. No assertion about a common sign across questions entered this test.

## Getting identical tables

Apply the [row synchronization argument](https://github.com/amcnamara/research-complexity/blob/e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md#synchronizing-a-table-by-naming-rows) with columns indexed by pairs $`(y',z)`$ and active rows those for which $`z\in Z_i(y')`$. Take the public unit directions $`d(y',z)/2`$. On retained starts the margin at $H$ on every true occurrence is at least $13/80$. By closeness the observer knows all of a named true row's signs using just its own $g$.

Starting at the zero vector, the supplier names a true row with an erroneous prediction of a sign at $H$, taking the first such row. Both sides find the same first mistake in it and add the correct sign times the direction. After $m$ updates the norm is at most $`\sqrt m`$ and the inner product with $H$ is at least $`13m/80`$. Hence at most 37 row names, padded with blanks, suffice. Use the final predictions on every row as $M$. Truncate or default on inconsistent paths. On the stated events the tables agree and give the $H$ signs on true rows, proving all three conclusions. The excluded mass is below $`10^{-9}+10^{-5}+2\cdot10^{-6}\lt2\cdot10^{-5}`$.
