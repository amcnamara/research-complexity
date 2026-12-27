# Matching construction by replaying completed rounds

**Cost candidate, free control.** For every feasible number $R$ of rounds the [lower bound](lower.md) is attained in order. With a fixed schedule chosen in advance, **zero direct positions**, and one endpoint read per pair,

```math
Q=O\!\left(\frac{H}{\log(2R)}+T\log\log n\right).
\qquad (4)
```

All choices for a round are made before seeing any of its readings. The construction is deterministic after choosing the schedule and tables by existence arguments. The lower bound applies to every schedule. The upper bound chooses the matching as well as the rounds.

The local result holds for every known nonempty catalog $`\mathcal A\subseteq\{0,1\}^B`$ with $`\log|\mathcal A|\le h=\lceil C n^2\log n\rceil`$ for a fixed $C$. It applies separately to all the required projections, by counting ordered gate descriptions with two references per gate and an output choice. The goal on a live input $x$ is to recover $x$ exactly. An extra answer identifies absence. We use the [sequential policy construction](../mag-charge-hybrid/selectors.md) at `b0ed86a7d3fdcd82a107fbb1d27df9f3ef436c2c` as a starting point.

## Avoiding repeated charges for correlated errors

An error at a position with small conditional probability consumes many bits of log catalog size when the catalog is updated immediately. Predictions held fixed for a whole batch lose this property. For example in the catalog consisting of zero and $a$ disjoint nonempty sets of ones of size $d$, a batch containing one entire set can observe $d$ surprises of marginal probability $`1/(a+1)`$. Their joint cost is only $`\log(a+1)`$. Here and below the probability assigned by a catalog means its uniform fraction, even for a fixed true word.

Instead of freezing those predictions we do two things.

* Use a fixed **reference word** during several rounds, with relatively few disagreements against the true word. Count as active only the actual disagreements against that reference.
* After each round, reconstruct all its pairs. Replay them in a fixed order, tracking how often each remaining position had appreciable conditional probability of being active. Mark a position for preferential reading once it has accumulated enough such steps. Each actually active position can spend only two batches' worth of steps at high probability while unmarked. Under a random order this gives a tail bound strong enough for **every word at once**.

The second step will be analyzed assuming correct earlier decoding. We then give advice ensuring this decoding by induction. In particular no actual reading is chosen by a prediction obtained partway through its own round.

## Schedule and the first round

Work in one block. Put

```math
u=\min(R,\lfloor n^{1/5}\rfloor),\qquad
\ell=\log u,\qquad
b=\lceil B/u^{1/8}\rceil,\qquad
d_0=\lceil64h/\ell\rceil .
```

For $u$ below a sufficiently large absolute constant, simply supply the index or absence in $`O(h)`$ answers and read arbitrary endpoints in the prescribed rounds. This satisfies (4), with a fixed constant. In the rest of the proof take $u$ above that cutoff, so $`4b/B\le u^{-1/16}`$ and $`d_0\le h/4`$ for large $n$.

Uniformly permute the $B$ positions. Consecutive positions make pairs, in a fixed order with labeled sides. The first $b$ pairs and last $b$ pairs form the first round. Call their $4b$ positions $Z$. The $`M=B/2-2b`$ middle pairs form the main part. Schedule them consecutively in batches of size $`m_0=\lceil M/(u-1)\rceil\le B/u`$, except possibly a shorter final batch. This uses at most $u$ rounds in all. A schedule can always be subdivided to use more nonempty rounds up to the number of pairs, retaining the old choices and ignoring any new feedback. All blocks can use the same round sizes.

In the first round we only need a fixed list of masks, each choosing one of the two sides at every one of the $2b$ pairs in this round. Choose the list **before** sampling the permutation. Require every prescription on at most $d_0$ pairs to be met by a mask. Independent fair masks give this with a list of size at most

```math
\left\lceil(2b\ln 3+1)2^{d_0}\right\rceil\le 2^h,
\qquad (5)
```

since there are at most $`3^{2b}`$ prescriptions and each has success probability at least $`2^{-d_0}`$ per trial.

With probability at least $`1-2^{-2h}`$ over the permutation **every** two catalog words agreeing outside $Z$ have distance at most $d_0$. Indeed a given larger difference is confined to $Z$ with probability at most $`(4b/B)^{d_0}\le2^{-4h}`$. Take a union bound over word pairs.

Here is how to use this property. The encoder knows $x$ and takes a fixed canonical catalog word agreeing with $x$ off $Z$. On the pairs of $Z$ require the mask to read one disagreement whenever there is any. At most $d_0$ pairs impose conditions. Give the mask index and, in order among **observed disagreements**, one bit saying whether the other side also disagrees, padded to $d_0$ bits. This costs $`O(h/\ell)`$ answers. Once the entire middle part is known the decoder knows this reference word. Agreement at the chosen endpoint certifies agreement at both. For each disagreement the next bit resolves the other side.

Until that final step use only the $b$ readings in the **first** $b$ pairs as initial data. Do not use unobserved bits or any readings in the last $b$ pairs to compute the main choices. The ignored tail ensures a supply of unexposed positions in the random-order proof. The encoder's mask choice may depend on the whole permutation and word, so all subsequent order tests must hold simultaneously for every mask in (5).

## Analysis of the middle pairs

Fix a live word $x$ and one first-round mask. Expose the leading $b$ pairs and then the middle pairs one at a time in the random permutation. Conditional on the true exposed prefix, the next pair is drawn uniformly without replacement from the remaining positions. This probability calculation does **not** condition on any first-round success or on any choice made by an encoder.

Let $`\mathcal C_j`$ consist of catalog words agreeing with the $b$ initial data and all bits in the first $j$ middle pairs of $x$. The sets are nested and contain $x$. Group successive main batches into phases of one batch, then two, then four, and so forth, truncating the last phase. At the start of a phase let $j$ be its count of completed middle pairs and $`p=b+2j`$ the number of known positions. The phase contains at most $p$ pairs since $`m_0\le b`$ and $`j=(2^a-1)m_0`$ before the phase with at most $`2^a`$ batches. There are $`O(\ell)`$ phases.

Use the first word $y$ of $`\mathcal C_j`$ in a fixed ordering as reference throughout this phase. A position is **active** if $x$ disagrees with $y$ there. With probability tending to one simultaneously for all initial masks and true words the following two properties hold in every phase.

1. Every word in $`\mathcal C_j`$ differs from $y$ in at most $`D_p=\lceil10hB/p\rceil`$ positions.
2. The phase contains at most $`C_1h`$ active positions, for an absolute constant $C_1$.

For the first claim, for each mask the $p$ positions form a uniform sample. The probability of missing any fixed difference larger than $D_p$ is at most $`\exp(-10h)`$. Union over masks, phases and word pairs. For the second, conditional on the phase start satisfying the first claim, there are at most $D_p$ active positions. If $`p\ge B/4`$ this suffices. Otherwise at least $`B-p-b\ge B/2`$ positions remain unexposed and at most $2p$ are taken in the phase. The chance of at least $k$ active ones is at most

```math
\binom{2p}{k}\left(\frac{2D_p}{B}\right)^k
\le \left(\frac{44e h}{k}\right)^k .
```

Choose for instance $`C_1=1024`$ and take a union bound for each $x$, mask and phase. In particular the entire main part has at most $`C_2 h\ell`$ active positions for some fixed $C_2$. This change of reference by phase will keep the advice for favoring marked positions small.

### Replay counters

Number steps $i=1,\ldots,M$ by middle pairs. At step $i$ in a phase, compute for each unexposed position $a$ the fraction

```math
p_i(a)=\Pr_{w\ \mathrm{uniform\ in}\ \mathcal C_{i-1}}[w(a)\ne y(a)] .
```

Call it high at this step if $`p_i(a)\ge1/u`$. Count high steps for each position from the beginning of the phase. At the **start of a batch**, mark the positions with at least $m_0$ high steps so far in that phase, and freeze these marks throughout the batch. Reset the counters at phase changes. Knowing all completed pairs allows this computation by replay. The analysis is allowed to compute the fractions step by step for the true prefix. The reader uses the steps from a given batch only after decoding that batch.

The first property gives $`\sum_a p_i(a)\le D_p`$. Put $`D=\lceil 10hB/b\rceil=O(h u^{1/8})`$. At any step there are at most $uD$ high positions. In a batch there are at most

```math
M uD/m_0\le D u^2
```

marked positions by summing all previous high counts. We now prove two more simultaneous properties. For probability estimates only, stop counting events at the first failed phase-start diameter check. This stopping decision is known before drawing that phase. No conditioning on the future good event is used.

### Active positions without a mark

At a step with any low active endpoint the true next pair has conditional fraction below $`1/u`$ in the current cell. All true pair fractions telescope to $`|\mathcal C_M|/|\mathcal C_0|\ge2^{-h}`$. Hence there are at most $`h/\ell`$ such steps. The high test in this calculation uses the actual pre-step cell, even within a batch.

For the other steps let $E_i$ be the unexposed positions that are active, high and unmarked just before pair $i$ is drawn. Write $W_i$ for the indicator the pair meets $E_i$ and $q_i$ for its conditional probability given the prefix. Use zero after stopping. The remaining population always contains the $2b$ tail positions, so $`q_i\le |E_i|/b`$.

**The sum of these conditional probabilities is bounded on every path.** Within one phase the active set is fixed. Each active position can occur in $E_i$ fewer than $`2m_0`$ times. At the start of the last batch in which it occurs there were fewer than $m_0$ high steps for it. The entire last batch adds at most $m_0$. Therefore

```math
\sum_i q_i\le \frac{2m_0}{b}\,O(D\ell)
=O(h\ell/u^{3/4})=:V .
\qquad (6)
```

For any $`z\gt1`$, the product of factors $`z^{W_i}\exp(-(z-1)q_i)`$ has expectation at most one, by conditioning each step in succession. This follows from $`1+(z-1)q_i\le\exp((z-1)q_i)`$. For $`k=\lceil16h/\ell\rceil`$, choose $`z=k/V`$ using a deterministic positive upper bound in (6). For sufficiently large cutoff on $u$,

```math
\Pr\left[\sum_i W_i\ge k\right]\le(eV/k)^k
\le u^{-k/2}\le2^{-8h}.
\qquad (7)
```

Thus only $`O(h/\ell)`$ pairs have an active unmarked endpoint, simultaneously over all live words and masks after a union bound. In particular the same holds when the mask is chosen using the true word. The pathwise bound is needed here. A bound only in mean for a typical word would not pay for the union.

### Double errors and competing marked endpoints

Count a collision whenever a pair has one active endpoint and the other endpoint is active or marked. Given the prefix, both sets are fixed and the next pair is uniform. Before stopping, its chance of a collision is at most

```math
\frac{2D(D+Du^2)}{2b(2b-1)}
=O\left(\frac{h^2u^{5/2}}{B^2}\right)
=O(n^{-7/2}).
```

Here $`h/B=O(n^{-2})`$ and $`u\le n^{1/5}`$. Set $`K=\lceil8h/\log n\rceil=O(s)`$. Multiplying conditional bounds at any prescribed $K$ steps and taking a union bound gives probability of at least $K$ collisions at most

```math
\binom{M}{K}\left(O(n^{-7/2})\right)^K
\le n^{-K}\le 2^{-8h}
```

eventually, using $`M/K=O(n^2\log n)`$. Thus a single permutation satisfies the first-round diameter test, both phase properties, the unmarked bound and the collision bound for every $x$ and every initial mask. Fix it.

## Policies and actual decoding

For each pair number and possible pattern of the two frozen marks, a policy chooses a side. For a random policy use independent entries. When exactly one side is marked, favor it with probability $`1-\alpha`$, where $`\alpha=1/\ell^2`$. Otherwise choose fairly. For each word and initial mask, use the true history to specify the marks. Require the policy to read an active endpoint on **every** pair with any active endpoint. No reading is prescribed for other pairs.

On each collision the probability of success is at least $`\alpha`$. On a noncollision with one active unmarked endpoint both sides are unmarked, giving probability one half. All other active pairs without collisions succeed with probability at least $`1-\alpha`$. Events on different pairs use different entries, because the histories for this test are the true ones. The chance of success throughout is at least

```math
p_*=\alpha^K 2^{-C_3 h/\ell}(1-\alpha)^{C_2 h\ell},
\qquad
\log(1/p_*)=O(h/\ell+s\log\ell)
\qquad (8)
```

with a sufficiently large constant $C_3$. For the last cost use $`-\log(1-\alpha)=O(\alpha)`$. A list of $`\lceil(2h+1)/p_*\rceil`$ independent policies misses some word and initial mask with probability at most $`2^{2h}\exp(-2h-1)\lt1`$. Fix a covering list. Its index costs $`O(h/\ell+s\log\ell)`$ bits.

Every pair with two active endpoints is a collision. Record the indices of these pairs among the at most $`\lceil C_2h\ell\rceil`$ **observed** disagreements in the main part. The number of bits is at most

```math
\left\lceil\log\sum_{j=0}^{K}\binom{\lceil C_2h\ell\rceil}{j}\right\rceil
=O(s\log\log n)
```

by the binomial bound and $`h\ell/K=O((\log n)^2)`$. Encode each record in a fixed width. The main policy index and this record are advice, in addition to (5), the first-round double bits and the absence flag.

At a batch start the reader knows the correct phase reference and frozen marks by induction from the leading readings and the completed batches. It makes **all** choices from the policy before looking at this batch's readings. Every observed agreement certifies the pair is unchanged from the reference. For a disagreement, the recorded indices specify whether to complement the other bit too. Thus the whole batch is decoded, proving the induction hypothesis for the next one. The replay counters use stored information only. The initial round is completed after the main part using the reference determined off $Z$. No step rereads a raw position. On an absent input, the protocol can use a fixed dummy policy in every round and output the failure symbol.

## Gate and query accounting

Each advice digit is a Boolean function of the raw block. All digits at the bottom can be issued at once with arity $B$ before the first round. Computation of the compact local index or failure from the record and readings is free here, giving fixed local lists of width $`O(Lh)=o(N)`$. The local cost is

```math
O(h/\ell+s\log\log n)\quad\text{answers per block}
```

when $u$ exceeds the cutoff. For $`R\gt n^{1/5}`$, $`h/\ell=O(s)`$. Since $`Lh=\Theta(H)`$ this proves (4) for the lists. All choices of tables and schedules are nonuniform and fixed before the input.

The exact decision is determined by the lists. Even charging separately for it, use [the projection tree](../mag-charge-hybrid/controls.md#for-full-projections). With fan-in $`2^{\lfloor\log s\rfloor}`$ each internal node returns the index of its children's concatenation in that joint projection or failure, at most $`O(h)`$ digits. Each digit is one arbitrary query on the child lists. Failure propagates, and the root needs just the membership bit. The true input is determined by every valid child list, so root success is equivalent to membership. This takes $`O((L/s+1)h)=o(T)`$ extra queries, arity $`O(B)`$, $`O(QB)`$ total pins over all levels, and $`O(n/\log n)`$ queries on any path, including the initial advice layer. One language with $`O(n+\log h)`$ tag pins per query and two shared paid constants suffices. If every answer must be given initially, the lists already suffice for free final decision. Alternatively the parent digits can be computed from child lists as just charged, without feeding these digits back to selectors.

A supplied selector and two inputs need only four paid gates to read the specified bit by a multiplexer, at most $2N$ over all pairs. No small paid implementation has been supplied for choosing from the policies, tracking conditional fractions, reconstructing earlier bits and forming the compact lists. The upper bound is for free control between readings. In particular the number of reading rounds and the nesting of arbitrary queries are distinct resources.
