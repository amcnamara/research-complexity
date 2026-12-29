# Comparing the full maps on two fillings

[Moment bound](faces.md) · [Map registers](retrieve.md) · [Exchange](../bit-redundant-seeds/exchange.md#two-controls-two-promised-tables) · [Formal arithmetic](Compare.lean) · [Numerical check](check_compare.py)

## Claim

On the actual redundant prints, with fixed target locality $K'$, we obtain the necessary cost
```math
p+q\log\log\log N+e=\Omega_{K'}(N).\qquad (1)
```
The [previous bound](../bit-redundant-seeds/sample.md) at `a495f69c2e934b50818f2b03f7206b1288ef1476` charged $q$ a factor $\log\log N$. Our argument compares events selected using the **entire** target map. It bypasses the need to predict a name on the nominal control from a bounded number of labels.

Use the [printed model](../bit-redundant-seeds/exchange.md#printed-model-and-witness), including [the redundant addresses](../bit-three-to-one/bits.md) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163` and [the circuit projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6` as premises. Write $2^k=4n$, $w=k/16$ for sufficiently large multiples $k$ of 32. Each of eight fields per row is specified by a $k$-bit address in a prescribed fibre of a full rank binary matrix with nonzero row combinations of weight at least $w$. Every varying printed bit copies one such bit. The length $`N=\Theta(nk)`$ counts the actual prints, at input locality two. The argument also applies before the projection to the indicated circuits.

* A common seed independent of the print fixes the transformation. Charge worst-case printed observations, including names and tables. Allow $p$ for shared setup, $q$ further bits for **one whole proposal** and $e$ further bits for the decoded colour. The original test for a nonzero name checks both incident directions by four proposals and decodes, with post-setup cost at most $b=4q+e$. Computation on the observations is free. Use finite deterministic trees for the seed, completing them by defaults at the caps on histories without promised continuation.
* Every seed gives a valid distinguished source and a pair of proposals of coordinate locality at most $K'$ on promised prints. The finite target width is given by setup. Each exact-three print has probability at least $2/3$ of exactly one genuine nonzero endpoint with the correct report there. Multiplicity on failure is arbitrary. There is no input-dependent advice.
* Write $\ell=2^{K'+1}-1$. Assume $`p+2q(\ell+1)\lt nk/4`$, since otherwise (1) holds. On every filling of every single-sink control the [spare extension](../bit-redundant-seeds/local.md#what-locality-supplies) gives a promised extension agreeing with setup and the evaluations of the pair at **any** list of at most $\ell+1$ labels. This gives validity of setup and of the source equations, which take at most three proposals to check (at most two labels to check the source and its successor). It gives locality too. A coordinate with more than $K'$ essential pins would have $K'+1$ one-pin witness edges, using at most $2(K'+1)\le\ell+1$ labels. A common promised extension is impossible for such a list. Thus both controls and promises have genuine nonzero endpoints, by the finite path argument.

Choose the first such name in a fixed order given the setup and full pair of proposals. We make this choice on every filling. Its definition uses neither the ordered deletion nor the decoder. No search cost or efficient implementation of the choice is asserted.

## One comparison after setup

Compare any two of our tables agreeing outside a monitored set $W$ of at most six rows. Fill all fields independently and uniformly from their respective fibres. Fix the outside identically. Require setup to use at most
```math
d=\lfloor w/16\rfloor
```
distinct address bits in $W$. A setup leaf passing this requirement fixes the same partial assignment with the same probability on both sides. In fact any fewer than $w$ specified bits per field have the fair product marginals under either prescription, by deleting the corresponding columns and using the weight condition. Conditional on this leaf, the two laws $\mu,\nu$ on the $m\le48k$ remaining sites of $W$ still have the fair product marginals through order $4d$, since $5d\lt w$. Write $U$ for the independent fair law on those sites.

At this leaf we allow a binary event described as follows. Given the entire pair at the actual filling, choose an arbitrary deterministic tree of depth at most $d$ on the remaining bits and take its result. The choice can use all fixed data, including the exterior and leaf, with the same rule on both sides. A typical example checks whether the original test at the first name uses at most $d$ fresh bits there and reports red. Simulate up to the cap, with rejection before the next new read. Information previously known or read can be reused. Thus the capped event fits even if the full original test would cost more. Give all unneeded cases bounded defaults.

Take natural logarithms and put
```math
r=\lceil 20(K'+2)\ln(2+\ln k)\rceil,\qquad
s=\lfloor c d/r\rfloor,\qquad h=\ell r s,\qquad
\theta=1/(8\ell).
```
Take $c\gt0$ sufficiently small in terms of $K'$ alone. In particular $h\le d$ and $d+\max(4,2(K'+1))\ell s\lt w$. Eventually $1\le r\le d$ and $s\ge1$.

Run each pair evaluation from setup, with a new cache per label. Call it heavy if it reaches $s$ distinct **new** sites of $W$ in the two proposals together. Stop there with a heavy symbol. This is a depth at most $s$ tree. Let $\gamma(x)$ be the fraction of heavy labels. Its degree on the cube is at most $s$ by leaf expansion. Thus
```math
\bar\gamma=\mathbb E_U\gamma=\mathbb E_\mu\gamma=\mathbb E_\nu\gamma .
```
We will bound the absolute discrepancy of the event by
```math
C_{K'}\sqrt{\bar\gamma}+o(1).\qquad (2)
```
The little-oh is uniform over these comparisons.

### Defining a pair on good unprescribed words

Let $`G=\{x:\gamma(x)\le\theta\}`$. For any $x\in G$ and any label $z$, choose an all-light affine recipe as in [the locality identity](../bit-redundant-seeds/local.md#what-locality-supplies). The $\ell$ labels at the nonempty sums of $K'+1$ independent random directions added to $z$ are individually uniform. Some such choice avoids all heavy labels since $\ell\theta\lt1$. Define $F_x(z)$ by the XOR of these light replies.

For any at most $\max(4,2(K'+1))$ requested recipe values, the union of the paths together with setup constrains fewer than $w$ bits per field. They extend to an actual filling of either side, with the exterior unchanged. Every helper follows the same path, and the affine identity holds there since locality holds. Thus all requested values occur together on that filling. Including two recipes for one label proves consistency. Including a light evaluation directly alongside its recipe proves agreement with light values. On actual good fillings the result is the true pair everywhere. The source equations and locality hold throughout $G$ by the bounded witnesses above. Two different completed maps disagree at a fraction at least $1/\ell$ of labels, by applying the affine identity to an input of disagreement. No target properties are imposed at unprescribed words outside $G$.

### Passing a projection through the updates

Use [the register construction](retrieve.md) at `4430d0ecdb60085b87c59eed103f7397eb49c598` with this $r$. Its $`L=O_{K'}((1+\log k)^{K'})`$ updates $V_j(x)$ are permutation matrices at each word with entries of degree at most $h$. The independent tapes have probability of any update error on the ideal states of each fixed good word at most
```math
\epsilon=L(8^{-r}+\exp(-k)).
```
Let $\lambda$ be the cutoff from [the small-face estimate](faces.md) at `5875af0a5467a00b381cfdca19eb735e3930f1f5`. For each tape set
```math
\psi_j(x)=\lambda(\gamma(x))\,e_{\text{ideal state at time }j}
\quad(x\in G),\qquad
\psi_j(x)=0\quad(x\notin G).
```
The ideal state is determined by $F_x$ and at most $(K'+1)\ell rs$ actual bit observations for every time and fixed tape, even if an update fails. Thus, for product Walsh projection $P$ through degree $d$ at each fixed tape, the small-face estimate gives
```math
\|\psi_j-P\psi_j\|_U\le\delta=(C_0rs/d)^{r/2}\le 2^{-r}
```
by choosing $c$ sufficiently small. Norms now include averaging the **squared** Euclidean norm over the independent tape as well as the indicated law of the word, then taking the square root. Under any law $\omega$ including $U$,
```math
\|\psi_{j+1}-V_j\psi_j\|_\omega\le 2\sqrt\epsilon.
```
This uses the pointwise probability guarantee and zero amplitude on bad words.

For $\omega=\mu,\nu$, vector polynomials of degree at most $2d$ have exactly their product norm under $\omega$. The squared norm has degree at most $4d$. In particular $`\|P\psi_j\|_\omega\le1`$. Write $`E_j=\|\psi_j-P\psi_j\|_\omega`$. At time zero compare both terms with the constant empty-state unit vector. The squared loss of the unprojected state is at most $2\gamma/\theta$ pointwise by the plateau. The projected difference from the constant has the product norm, where projection is contractive. Hence $E_0\le2\sqrt{2\bar\gamma/\theta}$. At every subsequent step,
```math
\begin{aligned}
E_{j+1}
&\le 2\sqrt{\epsilon}+E_j+
\|V_jP\psi_j-P\psi_{j+1}\|_\omega\\[0pt]
&=2\sqrt{\epsilon}+E_j+
\|V_jP\psi_j-P\psi_{j+1}\|_U\\[0pt]
&\le E_j+4\sqrt{\epsilon}+2\delta .
\end{aligned}
```
Indeed the difference in the middle has degree at most $d+h\le2d$. On the product cube we insert both original states and use their two tail estimates. The permutations preserve norms pointwise, so the previous constrained error enters with coefficient one. We never infer a small constrained tail directly from a small product tail.

### Reading the final event

Let $A(x)$ be the diagonal zero-one matrix applying the terminal event for the map in each possible final register, with defaults on malformed contents. Each entry has degree at most $d$. At every good word the final ideal register contains $F_x$ on **every** tape. Therefore on either constrained law the expectation of $\langle\psi_L,A\psi_L\rangle$ differs from the actual event probability by at most $2\bar\gamma/\theta$. They agree pointwise for $\gamma\le\theta/2$, and both tests are bounded between zero and one everywhere else.

Replacing both vectors by $P\psi_L$ changes this expectation by at most $2E_L$, by Cauchy–Schwarz and the two norm bounds. The resulting scalar has degree at most $3d$ at each tape, so its expectation is identical under the laws. Consequently the discrepancy is at most
```math
4\bar\gamma/\theta+8\sqrt{2\bar\gamma/\theta}
+4L(4\sqrt\epsilon+2\delta).
```
The last term tends to zero by our choices of $r,s$, proving (2). In particular, long replies and large sets of possible final maps incur no extra factors here.

## Averaging over three comparisons

Use the [ordered exchange](../bit-redundant-seeds/exchange.md#two-controls-two-promised-tables) with a uniform ordered choice independent of the seed. To avoid confusing a row with the moment order, denote the deleted tail by $r_0$. For the derangement $f$ on the $n$ active reds and source $s_0$, write $t=f^{-1}(s_0)$ and $u=f(r_0)$. Require $r_0\ne t$ and $u\ne t$. The first control $X$ cuts the edge to $s_0$. The second $Y$ does so after swapping the two images of $t,r_0$. This exchanges the roles by an involution. The common red promise $J$ deletes $r_0\to u$ from $X$, or $t\to u$ from $Y$. The blue promise $B$ adds $t\to v_1$ and $v_2\to v_3$ to $X$ with three successive cyclic blue spares as in the exchange. Write
```math
D_X=\{r_0,u,v_1,v_2,v_3\},\qquad D_Y=\{t,u\},\qquad S=D_X\cup D_Y .
```
The changes on $X$ to $J$, $Y$ to $J$ and $J$ to $B$ lie in $D_X,D_Y,S$ respectively. Each control has at least $n-2$ choices in each role. On that same control, each row has at most **four** incidences in $D_X,D_Y$ summed over both roles. A red row appears at most twice per role by injectivity. A cyclic spare appears at most three times in the first role and never in the second.

### Events and original cost

For either side $i$ on its own control, require that setup uses at most $\lfloor d/2\rfloor$ distinct bits in $D_i$, and the original test and decoder for its selected name use at most $\lfloor d/2\rfloor$ additional distinct bits there. Count the latter from setup alone, with no data from map comparison. Fixing the control, filling and seed fixes this name and its two transcripts before choosing an incident order. Their combined count is at most $p+b$ across all rows. A failed requirement costs more than $d/2$ bits. By incidence, the sum of the two failure probabilities is at most
```math
\frac{8(p+b)}{d(n-2)} .
```
Transfer each of these light events to $J$ by (2) with $W=D_i$, assigning zero contribution to setup leaves outside the requirement. Each event uses only the first name of the actual map and the stated bounded terminal test.

On a **single** red filling with the common seed, suppose both events hold and the transformation succeeds. There is just one nonzero endpoint, hence both tests use the same name and the same original transcripts. The report is red. Thus the following event holds on $J$.

> Setup uses at most $d$ bits in $S$, and the original test at the first endpoint and the decoder together use at most $d$ additional bits in $S$ and report red.

Transfer this last event by (2) with $W=S$ to $B$, where it forces failure. Both promises were fixed independently of the seed, so the two failure probabilities sum to at most $2/3$. No condition has been placed on the number of accepting names on either failure. A union bound now gives
```math
\frac13\le \frac{8(p+b)}{d(n-2)}
+\text{sum of three averaged comparison errors} .\qquad (3)
```

### Clipping charges

For each comparison integrate $\bar\gamma$ over the common exterior and the common masses of setup leaves satisfying its setup requirement, then over orders and seeds. Use zero elsewhere. Equivalently this is the probability that setup passes the requirement and a fresh uniform label is heavy on the first law of the comparison. The clipping counts are for **one pair**, with no factor for the number of registers or updates.

* For $X$ to $J$ and $Y$ to $J$, drop the setup requirement on the controls. The combined expected mass is at most $8q/(s(n-2))$, by the four incidences and total pair cost at most $2q$ at the same uniform label.
* For $J$ to $B$, on $J$ a heavy pair evaluation uses at least $s/2$ fresh sites on $D_X$ or at least $s/2$ on $D_Y$. For each such event keep only the weaker requirement that setup uses at most $d$ sites in **that** $D_i$. Use the original evaluation continued without the union cutoff. The event of reaching $\lceil s/2\rceil$ there transfers exactly from $J$ to the corresponding control. Indeed fix the uniform label, seed and exterior outside $D_i$. Stop setup if it would exceed its cap there and stop the pair at the stated count. Fewer than $w$ bits in any changed field suffice since $d+s\lt w$. Replay has the same law on both sides. On the control drop the setup condition and count as before. This gives at most $16q/(s(n-2))$.

Cauchy–Schwarz for the square roots in (2) bounds the sum of the averaged errors by
```math
O_{K'}\left(\sqrt{\frac{q}{s(n-2)}}\right)+o(1).
```
By (3) either $p+b=\Omega_{K'}(nd)$ or $q=\Omega_{K'}(ns)$, in the sense that one of the two constant thresholds is met at each large size. Since $d=\Theta(k)$ and $s=\Theta_{K'}(k/\log\log k)$, this proves (1).

The estimate would still work with a fixed failure cap below $1/2$, changing the left side of (3). Full linear cost remains open in this argument. A transformation making arbitrary explicit observations of the whole input during setup has already paid (1). No inference on its subsequent time follows.

## Checks and limits

[Compare.lean](Compare.lean) checks the scalar error propagation, terminal comparison, merge of the two control events with the red and blue success bounds, degree budgets and weighted averaging. Its five trust-zero reports with warnings fatal use only `propext`, `Classical.choice` and `Quot.sound` at most. The register and small-face arguments have [their](retrieve.md#verification) [own](faces.md#verification) component checks. The vector projection proof, extension, graph and stopping arguments, choice of rates and application to the bit model are hand proofs.

[check_compare.py](check_compare.py) uses the two parity laws on nine bits with projection through degree two, integer scaling and five-dimensional permutation updates. It checks 54 triangle bounds over 27 steps, including 26 steps with a nonzero transported difference and 19 where the unprojected residual norms differ between laws. All 18 final adaptive tree tests give equal projected quadratic masses. This checks identities on a finite example.
```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_compare.py
```
