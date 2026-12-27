# One fixing on every prescribed capped face

MERGE · Candidate. This proves [the supervisor's hour-four image target (1)](https://github.com/amcnamara/research-complexity/blob/3a22180445320adedd6b05accc9ab90a814bfb4f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-072444-hour-04.md#an-exterior-test-on-every-prescribed-face) for adaptive exterior queries. The fixed-probe proof there supplies the background distribution and the initial erasure test. The [adaptive swap lemma](swaps.md) replaces the part of that test that can fail on adaptively chosen locations. A random order gives a further saving in image loss.

## Exact model

Let $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log n)`$ and $`L=N/B`$. Table blocks are indexed by prefixes $p$ of length $`h=n-m`$. Write $Y$ for the tables of paid De Morgan complexity at most $s$ on $n$ inputs. Both ordinary levels charge one per binary AND, binary OR, unary NOT and constant, with free inputs, reindexing, output designation and fan-out. Logs are binary except in exponentials with base $e$. Put
```math
t=\lfloor n^2/32\rfloor,\qquad
q=\left\lfloor\frac{n\log n}{512\log\log n}\right\rfloor .
```
The upper bounds on loss below also hold for any integer read budget from one through $`\lfloor n\log n/512\rfloor`$. Sharpness up to $`o(L)`$ in the rare case is stated for the assigned $q$.

The same fixed vector $C$ of $`d=o(N)`$ physical signals on an ordinary DAG contains every covered message. At block $p$ the message is $`M_p(x,z_p(y))`$ for local pattern $x$, exterior $y$ and one exterior bit. Equal messages at each fixed exterior imply equal exact decisions, as in [the pointwise condition](swaps.md#assumptions-and-conclusion). There is no requirement of agreement of the **answers** at different exteriors. Neither the selector nor the decomposition has to appear as a physical subcircuit. Append the $`u=o(N)`$ raw positions of uncovered whole blocks to get $`C^*`$. On a face touching only covered rows this adds no image size.

A decision tree may adaptively read up to $q$ distinct raw exterior positions. More generally, it may announce a forced value or defer at that point, with deferral probability at most $`\delta_p`$ on a uniform exterior. A forced value must be correct on **every** extension of the path. Deferred cases permit completely unrestricted computation. A depth tail bound suffices by truncation. For the everywhere short case $`\delta_p=0`$.

Choose **any** set $I$ of free positions, $`a_p=|I\cap p|\le t`$ in every block, where $p$ also denotes its block. For exterior fixing $v$ of the positions outside $I$, define
```math
\mathcal D(I,v)=|I|-\log|\mathrm{im}(C^*)_{I,v}| .
```
All selected positions remain variable, including probes and their suffix copies.

**Everywhere short.** With $P$ the number of covered blocks meeting $I$, one fixing satisfies
```math
\mathcal D(I,v)\le \frac{q}{q+1}P + L\exp(-\Omega(n)). \qquad (5)
```
The error can be dropped if all touched covered prefixes have at least $`h/4`$ of each symbol. In particular (5) implies the required loss $`L+o(L)`$. [The parity example](limits.md#sharpness-even-for-fixed-probes) attains $`L-\lceil L/(q+1)\rceil`$ when every block participates.

**Rare exceptions.** For a common uniform deferral bound $`\delta=o(1)`$, one fixing satisfies
```math
\mathcal D(I,v)\le L\max\{1,t\delta\}+o(L). \qquad (6)
```
This includes $`\delta=n^{-3}`$ and permits the entire all-zero path to defer. [Cyclic triggers](limits.md#rare-unrestricted-continuations) attain the second term within $`o(L)`$ on a fully capped face for **all** fixings. Thus the worst possible loss over the class with this uniform bound is determined up to $`o(L)`$, including the transition at $`t\delta=1`$.

## The common law

Independently for each block choose a uniform polynomial of degree below $q$ over $`\mathbb F_{2^m}`$. Evaluate it at the suffix in a fixed binary basis and take its first binary coordinate. This is the [supervisor's interpolation construction](https://github.com/amcnamara/research-complexity/blob/3a22180445320adedd6b05accc9ab90a814bfb4f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-072444-hour-04.md#a-common-distribution-and-an-isolated-row) with only $q$ required points per block. Interpolation makes the values at any $q$ distinct field elements independent uniform elements. Consequently any $q$ table labels are independent fair bits. Schoolbook multiplication, reduction by a fixed binary polynomial and binary addition cost $`O(m^2)`$ gates per Horner step. This counts charged Boolean operations, including XOR at at most four gates, and uses two shared constants. No uniform algorithm to choose a basis is needed.

Overwrite **all** positions of $I$ by independent fair bits, independently of these polynomials. Write $X$ for the resulting word, $`V=X_{\bar I}`$ for its background. Its $q$-wise independence survives. For each exterior tree the path probabilities up to $q$ fresh answers are therefore exactly the same as on a uniform exterior. No independence across different trees is needed. In particular the deferral bound applies even when the full exterior law is very far from uniform.

Every actual local pattern is cheap. Compute the polynomial bit and XOR with the indicator of the at most $t$ suffix edits. Split the suffix into at most six chunks of at most $`\lfloor\log n\rfloor`$ bits. As in [the charged key estimate](swaps.md#3-simultaneous-swaps-and-a-charged-witness), sharing all chunk indicators costs $`O(n)`$ and the disjunction of the tests costs at most $`6t`$ further gates. The local cost is $`6t+O(n+qm^2)\le s/3`$ eventually. The random background is used to choose a fixing, with no randomness required of the physical circuit.

## Charging the hidden bits

Write $`W=C^*(X)`$. Since $`X_I`$ is uniform independent of $V$ and $W$ is deterministic,
```math
\mathbb E_V\mathcal D(I,V)\le |I|-H(W\mid V)
 = H(X_I\mid W,V). \qquad (7)
```
Thus the bounds also hold in expectation over the background. Use the chain rule on the right in a uniformly random order of blocks, independent of $X$. For each order a row's conditioning information includes $W$, $V$ and all earlier rows. Appended rows and positions outside $I$ cost nothing in this chain.

A prefix with fewer than $`h/4`$ of either symbol costs at most $`a_p`$ bits. The fraction of such prefixes is $`\exp(-\Omega(n))`$ by the binomial tail, so the sum is at most $`L\exp(-\Omega(n))`$, absorbing the factor $t$.

For a remaining covered block, call a selector value good if its message distinguishes each local row of complexity at most $`s/3`$ from every different row at that value. This includes the case in which an unused value happens to distinguish them. The [swap lemma (2)–(3)](swaps.md) implies
```math
\Pr[z_p(X_{\rm out})\text{ is not good}]\le
\rho_p=\delta_p+\exp(-n^{3/4}).
```
For $`\rho_p\lt1/2`$ there is at least one good value. We use two different entropy estimates.

**Both values good.** Given $W$ and $V$, there are at most two options for the row, one per selector bit. On a sample that takes a short path, let $J$ be the set of other blocks probed along that path. It has size at most $q$. With probability $`1/(|J|+1)`$ in the independent order, the block is later than all of $J$. In this event, every alternative still possible in this conditioning cell has the same selector. It agrees on the first query, hence on the next adaptively chosen query, and so on until the same forced answer. With the same message its row is then determined.

In particular this argument charges **zero entropy to the entire conditioning cell** whenever it has one such sample. It does not supply the adaptive path to the decoder for free. Every other cell has entropy at most one. Averaging the order thus bounds this block's contribution by
```math
1-\frac{1-\delta_p}{q+1}. \qquad (8)
```
Compare [Tamo and Barg, Lemma 2.1, equation (8)](https://arxiv.org/pdf/1402.0916#page=2) for fixed recovery sets. Here the order is independent of the sampled word, and the earlier queries are replayed on the entire cell, even though different samples can use different sets.

**Only one value good.** Indicate whether the bad value was used. The conditional entropy of this indicator is at most its unconditional entropy. On the good branch the message determines the row, and on the bad branch there are at most $`2^{a_p}`$ possible assignments. With $`h_2`$ binary entropy, the contribution is at most
```math
h_2(\rho_p)+a_p\rho_p . \qquad (9)
```
This uses monotonicity of binary entropy below one half. Even if $`\rho_p\ge1/2`$, the trivial bound $`a_p`$ remains.

Use the maximum of (8) and (9) for each typical block touched. At zero deferral (9) is eventually smaller than $`q/(q+1)`$, giving (5). For uniform $`\delta=o(1)`$ it is at most $`t\delta+o(1)`$, giving (6). One can also use the coarser bound $`1+a_p\rho_p`$ at every typical covered block without a uniform tail. In particular $`\sum_p a_p\delta_p=o(L)`$ suffices for the target. No probe positions were fixed before choosing $I$.

## Price and limits

The [capped cut inequality (5)](https://github.com/amcnamara/research-complexity/blob/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic/cost.md#a-general-capped-face-inequality), [independently checked](https://github.com/amcnamara/research-complexity/blob/ea153363ac3a2d9434405ecfdfe2cf52a7269195/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-cap/review.md), has a single topology-dependent cut working for **every** fixing. Its origins are [Zhang v1, especially Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12). The capped proof adds the per-block limit. Let $S$ count the gates in the union of the ancestors of the $d$ observed signals, once per physical gate. The appended $u$ raw outputs cost no gates. If every capped $I$ has some fixing of loss strictly below the positive integer $K$, that inequality gives
```math
S\gt 3N-4(d+u)-1-\frac{nN}{\ell-1}
 -\frac{3BR(K-1)}{t-R+1},\qquad
R=9\ell\le t,\quad \ell\ge2 . \qquad (10)
```
It would otherwise extract a capped $I$ with loss at least $K$ at **every** fixing. No gate in a second cut or second message is added to this bill.

Take $`K=2L+1`$, $`\ell=1+\lceil\sqrt{nt}\rceil`$ for (5) or $`t\delta\le1+o(1)`$ in (6). This gives $`S\ge3N-4(d+u)-O(N/\sqrt n)`$. More generally write $`a=1+t\delta`$ and take $`K=\lceil2La\rceil+1`$, $`\ell=1+\lceil\sqrt{nt/a}\rceil`$. For $`\delta=o(1/n)`$, we have $`a=o(n)`$, $`R=o(t)`$ and total asymptotic error $`O(N\sqrt{na/t})=o(N)`$. The same conclusion holds for an average tail $`o(1/n)`$ by the coarser bound. Thus even some tail regimes that defeat the sharper image target still pay $`(3-o(1))N`$ under the physical hypotheses.

The [hour-one zero certificate](limits.md#the-short-zero-path-control) already prices everywhere short trees. The contribution here concerns **every prescribed face** and permits expensive zero paths. [The oracle comparison and counterexamples](limits.md) delimit the application. No unrestricted decision-size conclusion is made.

## Verification

[Trace.lean](Trace.lean) proves replay along the actual queried block list, row determination on an entire earlier-row cell, the two-row alternative when both values are good, and sufficiency when a long branch silences impossible exteriors. With Lean 4.19.0, `replay`, `early`, `two` and `fallback` all use `propext` alone. Interpolation, entropy, random order, probabilities and the external cut application are hand arguments.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-erasure/Trace.lean)
```
