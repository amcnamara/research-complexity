# The cost of allowing a fraction of wrong rows

**Candidate theorem.** Keep the [public-coin model and families of sb-batch-error](https://github.com/amcnamara/research-complexity/blob/4aa73d30032665ec000f1333b3e6d69c0807d9c0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md). For any integer cap $`s(h)\to\infty`$, on all sufficiently large $h$, the family contains every singleton and $h$ distinct batches. Each batch has size $D$, every row is in $D$ batches, $`D\to\infty`$, $`D\le s(h)`$ and no pair occurs twice. The independently optimized exact deterministic report cost of all co-occurring pairs and singletons is $`h/2+o(h)`$.

The supplier sees a word $`x\in[h]^h`$ and an independent public tape and sends $h$ private bits. The observer sees those bits, the tape, a request $S$ and a binary table $`V\in\{0,1\}^h`$. The reader sees the tape, $S$, all entries $`(x_u)_{u\in S}`$ and a fixed-length report of $q$ bits. It can be asked for any $`V_{x_u}`$ after the report. On each input fixed before the tape, the probability of at most $`\lfloor |S|/16\rfloor`$ incorrect rows must be at least $2/3$. Count rows even if entries repeat. Descriptions and computation are free.

Write $`\delta=1/16`$, $`p=2/3`$, $`a=1/p=3/2`$ and $`r(z)=1-H_2(z)`$ for binary entropy $`H_2`$ in bits. All logarithms are base two except $`\ln`$. Define

```math
C=\inf\left\{
\sum_c P_c r(z_c):
K(Q\Vert P)\le a,\quad
\sum_c Q_c z_c\le\delta,\quad
0\le z_c\le 1/2
\right\}.
\qquad (1)
```

Here $P,Q$ range over laws on any common finite alphabet of labels $c$ and $`K(Q\Vert P)=\sum_c Q_c\log_2(Q_c/P_c)`$. Zero numerator terms vanish and a positive mass over zero costs infinity. The **optimal** report satisfies

```math
q_*=(C+o(1))h,\qquad 0.19789002\lt C\lt0.19789004.
\qquad (2)
```

See the [numerical certificate](bounds.md) for the enclosure. The rate formula is independent of the numerical calculation. It holds even if only permutation inputs are required.

The converse uses regularity alone with $`D\to\infty`$ for arbitrary words. For permutations it also uses $`D=o(h)`$, automatic here since $`D(D-1)\le h-1`$ by counting pairs. The upper bound uses the small-block partition property below. This property holds directly for the pinned family and follows for **any** family with the stated exact pair cost by the [partition characterization](https://github.com/amcnamara/research-complexity/blob/4aa73d30032665ec000f1333b3e6d69c0807d9c0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md). The exact pair condition matters to that extension.

## Why there are two label laws

$P$ describes the treatment of a uniformly random table position. $Q$ describes the treatment of an actually used position in a group of rows. The private message can favor more accurate labels on positions in use. In an active group a row costs $`K(Q\Vert P)`$ private bits in the construction. Activating a little more than a $p$ fraction of groups allows this cost to approach $1/p$. For comparison, setting $P=Q$ gives $`r(\delta)`$ by convexity. Even just taking $Q$ concentrated on $`z=\delta`$ and $P$ giving that label mass $`2^{-a}`$ with the rest at $1/2$ gives $`C\le2^{-a}r(\delta)`$.

Two elementary observations about (1) will be useful. First, put a common extra mass $`\theta`$ at a fresh label with $z=0$ and scale both old laws by $`1-\theta`$. The divergence and distortion are multiplied by $`1-\theta`$, and the objective increases by at most $`\theta`$. Thus strict feasibility suffices for achievability. Also, for any fixed $`\xi\in(0,C)`$, choosing $`0\lt\theta\lt\xi/2`$ and $`\gamma=a\theta/(1-\theta)`$ gives

```math
\mathbb E_P r(z)\le C-\xi/2,\quad
\mathbb E_Q z\le\delta
\quad\Longrightarrow\quad K(Q\Vert P)\gt a+\gamma .
\qquad (3)
```

Otherwise the mixture would beat (1). We may decrease $`\gamma`$ to be at most one. Second, five labels suffice for (1). Remove zero $P$ masses and put $`w_c=Q_c/P_c`$. Preserve the $P$-average of the four coordinates $`(w_c,w_c z_c,w_c\log_2 w_c,r(z_c))`$. For more than five points an affine dependence permits varying the weights while preserving this average and their sum until a weight vanishes. Iterate and recover $Q$ by multiplying the surviving weights by $w$.

## Converse on a single batch

Fix the tape, one potential private message and one nonsingleton slot. The report partitions the tables into at most $`2^q`$ classes. The reader can use the entire ordered tuple $`y\in[h]^D`$ of addressed entries. Give it the private message as well for this bound. Extend its behavior arbitrarily on inconsistent tuples.

Suppose $`q/h\le C-\xi`$. Call $y$ good if the reader makes at most $`\delta D`$ errors with probability at least $`\epsilon`$ over a uniform table, for fixed $`0\lt\epsilon\lt p`$. Let $U$ be the law of $D$ independent uniform entries. Uniformly in the fixed code, message, slot and tape, for all sufficiently large $h$,

```math
U\{y\text{ good}\}\le 2^{-D(a+\gamma/2)} .
\qquad (4)
```

**Sample several tables per report.** Discard report classes smaller than $`2^{h-q-\xi h/4}`$. Their total mass is at most $`2^{-\xi h/4}`$. Sample a class with its original mass, recording failure on discarded classes. In a retained class draw $k$ independent uniform tables. A good $y$ succeeds on all $k$ tables with probability at least $`(\epsilon/2)^k`$ for large $h$. Indeed average the $k$th power of the conditional success probability, set to zero on discarded classes, and use convexity. Here $k$ will be a sufficiently large constant depending on $`\xi`$.

For index $i$ let $`z_i`$ be the minority fraction among its $k$ table bits. Let $P$ be the law of $`z_i`$ on a uniform index. The chance in **each** retained class of $`\mathbb E_P r(z)\gt C-\xi/2`$ is at most

```math
\frac{(k+1)^h 2^{kh(1-C+\xi/2)}}{2^{k(h-q-\xi h/4)}}
\le 2^{h(\log_2(k+1)-k\xi/4)}\le 2^{-4h}.
\qquad (5)
```

For the numerator specify the number of ones in every column, then use $`\binom{k}{j}\le2^{kH_2(j/k)}`$ independently in each. This counts all arrays with that entropy bound, even outside the class. Choose $k$ to ensure the last inequality.

**Count the tuples that could succeed.** On the remaining draws a common report forces one answer at each row for a fixed $y$. Across the $k$ tables any such answer is wrong at least $`kz_{y_u}`$ times. Thus simultaneous success on the $k$ tests implies $`\sum_{u=1}^D z_{y_u}\le D\delta`$. This retains the one-sided error threshold. Testing only two successful tables would allow their answers to disagree on $`2\delta D`$ rows.

Under $U$ the sampled labels are independent with law $P$. Their empirical law $Q$ has at most $`(D+1)^{k+1}`$ possibilities. Each type has probability at most $`2^{-D K(Q\Vert P)}`$, by comparing its probability under $P$ with its probability under $Q$, which is at most one. Apply (3) and average in the opposite order to obtain

```math
(\epsilon/2)^k U\{y\text{ good}\}
\le 2^{-4h}+(D+1)^{k+1}2^{-D(a+\gamma)}.
```

Since $`D\le h`$ and $`D\to\infty`$, this proves (4). This step uses independent table draws only to count good tuples. The test of an actual code uses one input table independent of the tape.

## Charge the private message once

Let $X$ be either an independent uniform word or a uniform permutation. Fix the tape, set $A=A(X)$ equal to the supplier message and use entropy in bits. For the $h$ nonsingletons $`S_j`$, write

```math
B=\sum_{j=1}^h \bigl(D\log_2 h-H(X_{S_j}\mid A)\bigr).
```

We claim that $`B\le hD(1+o(1))`$, uniformly over supplier maps. For an independent uniform word, the chain rule along any fixed row order gives

```math
\sum_j H(X_{S_j}\mid A)\ge D H(X\mid A).
\qquad (6)
```

Indeed each row appears $D$ times, and conditioning on only the earlier rows in one slot gives at least the entropy conditioned on all earlier rows. Now $`H(X\mid A)\ge h\log_2 h-h`$, which proves the claim without the little-oh term.

For either law, let $`g_j`$ be the probability over $X$ of a good tuple for its actual message at slot $j$. Conditional on a message, record one bit for goodness and bound the two conditional entropies by log support sizes. Equation (4) then gives

```math
D\log_2 h-H(X_{S_j}\mid A)
\ge g_jD(a+\gamma/2)-1 .
```

With independent uniform slot and table, the average success is at most

```math
\epsilon+\frac1h\sum_j g_j
\le\epsilon+\frac{1+o(1)+1/D}{a+\gamma/2}.
\qquad (7)
```

Choose $`\epsilon`$ small enough that the limit of the right side is below $`1/a=p`$. All constants are tape independent, so averaging over the independent tape contradicts the pointwise requirement. This proves the lower bound already using independent words.

**Control without private information.** With a constant private message, even independent uniform words require at least $`(r(\delta)-o(1))h`$ report bits. Indeed if the rate is below $`r(\delta)`$ by a fixed gap, repeat (5) with $`r(\delta)`$ in place of $C$. On typical draws $`r(\mathbb E_P z)\le\mathbb E_P r(z)\le r(\delta)-\xi/2`$, so the mean minority fraction exceeds $`\delta`$ by a constant. Under $U$ the chance of average at most $`\delta`$ tends to zero by Chebyshev. The same $k$-draw test forces the good fraction to vanish for every fixed $`\epsilon`$. Every slot now has law $U$ without any conditioning. Thus the private channel makes a strict difference even before testing adversarial multiplicities.

## The same charge on permutations

For a uniform permutation, the crude use of (6) and $`\ln(h!)\ge h\ln h-h`$ gives $`B/(hD)\le 1+\log_2 e`$. We recover the lost $`\log_2 e`$ by exposing the rows in an independent random order. This paragraph is needed only for the stronger permutation test.

Give each row an independent uniform priority $`T_u\in[0,1]`$ and expose in increasing order. At an incidence $`u\in S_j`$ let $b$ denote the conditional distribution of $`X_u`$ given the order, $A$ and the earlier entries in $`S_j`$. Write $L$ for the set of letters still available after **all** earlier entries. Its mass $`b(L)`$ is positive almost surely. The full conditional law of $`X_u`$ is supported there. Comparing that law with $b$ restricted to $L$ and normalized, nonnegativity of relative entropy gives

```math
H(X_u\mid A,\text{order, all earlier entries})
\le \mathbb E[-\log_2 b(X_u)]+\mathbb E\log_2 b(L).
\qquad (8)
```

Average over a uniform incidence, independent of everything. The first term on the right averages to $`\log_2 h-B/(hD)`$ by the local chain rule. Equivalently $`\mathbb E[\log_2 h-H(b)]=B/(hD)`$.

Let $`Z=b(\{X_w:w\in S_j\})`$. For **any** set of at most $D$ letters of $b$-mass $Z$, splitting the entropy into the set and its complement gives

```math
Z\log_2(h/D)\le 1+\log_2 h-H(b).
```

Thus $`\mathbb E Z=o(1)`$ by the crude bound and $`D=o(h)`$. This estimate permits the set itself to depend on the word. Conditional on the whole word and priorities **inside** the slot, $b$ is fixed since the outside order is independent and the supplier ignores all priorities. Each letter outside the slot occurs once at a row whose priority is still uniform. Consequently $`\mathbb E[b(L)\mid X,(T_w)_{w\in S_j}]\le 1-T_u+Z`$ for the given incidence. Jensen's inequality and $`\ln(1+x)\le x`$ for $`x\ge0`$ give, for every $`\tau\gt0`$,

```math
\mathbb E\log_2 b(L)
\le\int_0^1\log_2(1-t+\tau)\,dt+\frac{\mathbb E Z}{\tau\ln2}
\le-\log_2 e+o(1),
\qquad (9)
```

where the last bound uses $`\tau=(\log_2(h/D))^{-1/2}`$ and the integral tends to $`-\log_2 e`$. The left side of (8) averages to $`H(X\mid A)/h`$ by regularity and the full chain rule. Therefore

```math
\log_2 h-\log_2 e-1
\le \frac{H(X\mid A)}h
\le \log_2 h-\frac{B}{hD}-\log_2 e+o(1).
```

This proves the claimed charge and hence (7) also on permutations.

## Sampling with a fixed message

We use the following elementary fact twice. For a public proposal law $M$ and a target law $N$ known to the sender, suppose that under $N$ the log likelihood ratio $`\log_2(N/M)`$ exceeds $b$ with probability $`o(1)`$. Assume $`N\ll M`$. Generate $`2^\ell`$ independent proposals and uniform auxiliary numbers on the public tape. For a proposal $w$ accept with probability

```math
2^{-b}\frac{N(w)}{M(w)}\,
\mathbf 1\{\log_2(N(w)/M(w))\le b\}.
```

Take zero probability for zero target mass. The sender names the first accepted proposal using $`\ell`$ bits, or defaults to the first on failure. Each trial accepts with probability $`2^{-b}(1-o(1))`$. If $`\ell-b\to\infty`$, failure has probability $`o(1)`$. On acceptance the selected value has law $N$ conditioned on the retained part. Its unconditional law is within $`o(1)`$ in total variation of $N$. The receiver only needs the public proposals and the name. All following uses have uniform tail bounds. Later steps use fresh independent tape and the selected value alone from this sampling step.

## A code for every fixed input

Choose a strictly feasible finite pair of laws in (1). Put $`d=K(Q\Vert P)`$, $`e_0=\mathbb E_Q z\lt\delta`$, $`R=\mathbb E_P r(z)`$. Fix $`p\lt f\lt f'\lt1`$ with $`f'd\lt1`$ and fix arbitrarily small $`\nu\gt0`$. We give a report of length at most $`h(R+\nu)+o(h)`$. All choices are made by public rules.

**Group the rows.** Use a fixed set $W$ of $o(h)$ exceptional rows and a random partition of the rest, with largest block at most $`b=o(h)`$ on every draw and separation probability at most $`\eta=o(1)`$ for each co-occurring pair off $W$. For the actual [regular lift](https://github.com/amcnamara/research-complexity/blob/4aa73d30032665ec000f1333b3e6d69c0807d9c0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs) take $`W=\varnothing`$. Project the core to $`k_0=\lceil\log_2 m\rceil`$ random distinct base coordinates and use one extra block for the remainder. The maximum size is at most $h/m$ and $`\eta\le2k_0/m`$ since co-occurring core rows have projected base distance at most $`2m^2`$ in dimension $`m^3`$. The parameter $m$ tends to infinity under every cap in the question.

Independently activate each block with probability $f$. The active row count has mean at most $fh$ and variance at most $`\sum_B|B|^2\le bh=o(h^2)`$. If the count exceeds $`f'h`$, declare failure and use fixed default messages. This has probability $o(1)$. For a given request with rows off $W$, fix its first such row as pivot, and let $B$ be its block. The expected number of other rows off $W$ in the request outside $B$ is at most $`\eta |S|`$. For any fixed $`\kappa\gt0`$, the chance it exceeds $`\kappa |S|`$ is $o(1)$ by Markov's inequality. With probability at least $`f-o(1)`$, the pivot is active, the count cap holds and at most this many rows lie outside $`B\cup W`$.

**Protect repeated indices.** The supplier privately specifies a set $J$ containing the letters occurring on $W$ and all letters occurring more than $`T=\lfloor\sqrt D\rfloor`$ times in the entire word. Take exactly the union. Its size is at most $`|W|+h/T=o(h)`$. An enumerative description takes $o(h)$ bits since the log number of subsets of size at most $`l=o(h)`$ is at most $`hH_2(l/h)+O(\log h)`$. The observer includes this set and the corresponding table bits in the report, also $o(h)$ bits. The reader uses them first. In particular a request entirely inside $W$ is covered. All lengths have deterministic caps and are padded.

**Use the private bits.** For each active block and each table index generate a label. The proposal law is independent $P$ throughout. In the target law the labels are independent with law $Q$ at pairs $`(B,i)`$ where $i$ occurs in $B$, and $P$ elsewhere. There are at most $`f'h`$ changed pairs even if a letter occurs often. Under the target, the log likelihood ratio is a sum over changed pairs of independent bounded terms, with mean in total at most $`f'hd`$ and variance $O(h)$. The finite laws are fixed, so zero target masses cause no unbounded term on a target draw. Use the threshold $`h(f'd+1)/2`$, strictly between $`hf'd`$ and $h$. Chebyshev's inequality and the sampling fact implement this law within $o(1)$ total variation using the remaining $`h-o(h)`$ private bits. The observer now knows the selected labels. This step precedes the request and uses no table information.

**Send the report.** On an active pivot use its block $B$. If $`c_i`$ is the label at $`(B,i)`$, the desired reproduction table has independent errors relative to $V$ of probabilities $`z_{c_i}`$. Use a uniform binary table as the proposal. For fixed labels the log likelihood ratio under the target has mean $`\sum_i r(z_{c_i})`$ and variance $O(h)$, by independence and finiteness of the label set. Under the ideal private sampling law that mean is itself a sum of independent bounded variables with expectation at most $`hR+b`$, since only indices occurring in the pivot block changed law. Its variance is $O(h)$. Thus, at the fixed request, the chance the mean exceeds $`h(R+\nu/3)`$ is $o(1)$. With threshold $`h(R+2\nu/3)`$ and $`\lceil h(R+\nu)\rceil`$ report bits, the sampling fact realizes the desired reproduction law within average total variation $o(1)$. This analysis is uniform in the fixed input. The reader obtains the reproduction table from its name and fresh public proposals alone, without the private labels. If the pivot is inactive, use independent fair public guesses for unprotected indices. Activation is public.

**Check the row loss.** Under the ideal laws, on an active pivot block each unprotected index occurring there has error probability $`e_0`$, independently across distinct indices. For a batch, let $`n_i`$ be its multiplicities on these rows of $B$. Each $`n_i\le T`$. The error count on them is a weighted sum of independent indicators with mean at most $`e_0D`$ and variance at most $`\sum_i n_i^2\le TD=o(D^2)`$. Take $`\kappa=(\delta-e_0)/3`$. Except with probability $o(1)$ that count is at most $`(e_0+\kappa)D`$. Allow all off-block unprotected rows to be wrong, which costs at most $`\kappa D`$ on the good partition event. This is below $`\delta D`$ in total and therefore respects the floor. The two sampling errors cost $o(1)$ in probability by conditioning successively. Every fixed batch has success at least $`f-o(1)\gt p`$.

On an unprotected singleton the failure probability is at most $`f e_0+(1-f)/2+o(1)\lt1/3`$ including the inactive case. Protected positions are correct except on a default event of probability $o(1)$. These bounds need no union bound over inputs. Sending $`\nu`$ to zero and taking the infimum over strict laws completes (2).
