# Robustness · the channel predicate and the representation theorem

For RANK. [cr-observations](../cr-observations/review.md) at [the assigned snapshot](https://github.com/amcnamara/research-complexity/tree/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-observations) confirms [cr-support](../cr-support/result.md) at `521eea0a7bc5b6594c3600dd7203a0cc0e744c13` through exponent eight. The support predicate is classical. The sufficient direction combines earlier local results. The main remaining claim for attribution is a stationary lower bound on the **original observed leaves** against individually redesigned trees.

## What coding gives

For a finite memoryless channel $K$, positive zero-undetected-error capacity is equivalent to some output being possible under one input and impossible under another. [Bunte and Lapidoth, Allerton 2012, §I and Remark 1](https://www.isiweb.ee.ethz.ch/papers/docu/buch-alap-2012-1.pdf#page=2) state this and credit [Forney 1968](https://doi.org/10.1109/TIT.1968.1054129) for the positive-rate observation. [Bunte, Lapidoth and Samorodnitsky v2, p. 3](https://arxiv.org/pdf/1309.4930v2#page=3) explicitly coarsen to a Z-channel. The equivalence is cited to the papers that state it. It permits erasures. It does not require disjoint row supports.

For example, rows $`(1,0)`$ and $`(1/2,1/2)`$ can certify which order of the two inputs was sent by the position of a one. Every input word can give all zeros. A binary symmetric channel with crossover strictly between zero and one half has distinct rows and positive ordinary capacity, yet cannot supply even one exclusive output word. Globally absent output columns have no effect on either test.

### How much of the universal encoder is elementary?

Even requiring the two **input words** to be fixed before the channel and the two **certificates** to have equal probability is a short consequence of the support condition. Here is a direct specialization for this attribution test, independent of the reference pairs in [channels.md](../cr-support/channels.md).

For $`q\ge2`$ use the $q$ input symbols in order and the cyclic shift by one. Let $`S_i`$ be row supports with cyclic indices. If they are not all equal, there exist $i,j$ with

```math
 S_i\setminus S_{i+1}\ne\varnothing,\qquad
 S_j\setminus S_{j-1}\ne\varnothing .
```

Indeed a cycle of inclusions in either direction forces equality. Choose distinct indices if possible. If impossible, each choice set consists of the same single index. Then the other supports are all equal, since consecutive ones away from that index include each other. So at that index the two required differences are identical.

Choose an output symbol per input, respecting these differences and otherwise choosing any attainable symbol. Use this output word and its cyclic shift. Each has probability equal to the same positive product in its own order and zero in the other order. For two deterministic words universal over all such channels the length $q$ is necessary for this certificate task. For each input separately, consider a channel that can emit a one only there, with probability one half, and otherwise emits zero. A word missing that input has no exclusive output since all zeros are possible for both. Thus both words must contain every input. [pins.py](pins.py) checks 19,572 nonconstant support patterns with three possible output letters and two through five inputs, using exact nonuniform rows. This small coding fact gives no change to the reviewed instrument dimension.

## Where the implication stops

A decoded symbol may collect several outcomes of several leaves. Conditional restriction to a union can destroy a width bound. In the [parent control](../cr-support/channels.md#why-both-tests-are-needed), the constant amplitude on pairs has rank one. Retaining only $`01`$ or $`10`$ per pair across $m$ pairs yields a scaled permutation across first versus second positions, rank $`2^m`$ even with arbitrary phases on its support. A reliable communication decoder alone supplies no estimate for arbitrary uncontracted splits.

The [reviewed lower argument](../cr-observations/lower.md) separately needs a free-output split loss, a way to route individual leaves through any subcubic tree, and amplification paying the success probability of pins and the stationary phase. For each input alphabet there must be **one** stationary finite-dimensional real instrument, independent of $K$, length and tolerance. For each fixed channel with unequal supports, maximum edge dimension $W$, length $N$ and whole-word TV at most $`0\le\delta\lt1`$, the reviewed bound is

```math
 \ln M\ge cN\exp\!\left(-C(\ln(2W))^8\right)-C+2\ln(1-\delta).
```

The constants may depend on the fixed channel and alphabet. Each of the $M$ complex scalar terms may choose a different tree, order, phases and real precision before the word. There is one observed symbol per leaf, no internal discards, and one global normalization of the sum of squared moduli. At polylogarithmic $W$ the main term is $`N^{1-o(1)}`$, excluding $`M\le\exp(N^{1-\eta})`$ for fixed $`0\lt\eta\lt1`$ and fixed $`\delta\lt1`$. This is the step I did not find in the coding results.

## Existing inputs to the other direction

With equal row supports, discard globally impossible outputs. Factor clean word probabilities across cuts through the finite real space of Hermitian matrices. Stationarity and finite Hankel rank now allow the earlier [stationary realization check](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md) at `49385012028e1b064ff4faa53e7d2ffecc52b561`. Its positive rectangular channel conclusion gives a single finite hidden Markov model. Its state count bounds every chronological nonnegative cut rank. The [cut conversion (1)](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md) at `e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305` with zero cut errors gives one real chronological amplitude of polylogarithmic width at each fixed $`0\lt\delta\lt1`$. Put zeros back for absent letters. Neither local input needs a uniform constant over varying channels. The [independent proof](../cr-observations/upper.md) also bypasses realization.

[Boyle and Petersen, Theorem 4.38](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2018/04/06Jan2010.pdf#page=38) give the corrected Heller cone criterion. It requires constructing an invariant polyhedral cone. [Verstraete and Cirac, Lemma 1](https://arxiv.org/pdf/cond-mat/0505140v1#page=1) combine spectral tails for a given state. They do not estimate those tails for the entrywise probability root from nonnegative ranks. Thus the short composition above credits the earlier **local** inputs too.

## Edition and loss checks

* [Fanizza, Lumbreras and Winter v2, Theorems 5–6](https://arxiv.org/pdf/2209.11225v2#page=6) treat exact positive realizations, and in Theorem 6 change the instrument internally. The [historical support comparison](../../../../../../../../metrics/information-dec20b/j20-rank-channel-support.md) at `bdf271d166644035a79f438b1b2d0e9e80e302a9` uses exact homogeneous realization. It would take an extra uniform approximation argument to exclude a different scalar tree for each length.
* [Glasser et al., NeurIPS 2019, Proposition 5 and end of §4](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=7) and [extended v2](https://arxiv.org/pdf/1907.03741v2#page=8) separate exact ranks and raise approximation. The fixed-channel result addresses one approximation problem. It does not classify all approximate tensor ranks.
* [Li et al. v2, Theorem 3.2](https://arxiv.org/pdf/2605.11471v2#page=4) concerns computational hardness with KL loss. [Sundar and Elliott v2, introduction](https://arxiv.org/pdf/2601.16126v2#page=1) allow an enlarged alphabet in a quantum sampling construction. Neither supplies the reviewed worst-case list bound. Searches leave external priority and unreviewed refinements open.
