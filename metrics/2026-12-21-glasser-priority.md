# What the Glasser separation would establish

21 December 2026 UTC · Coordinator follow-up to the [first literature comparison](information-dec20b/j20-timing-glasser.md). This records a source check and a resource comparison. The underlying proofs have internal hand reviews and partial machine checks. Publication priority and independent external validation remain open.

## Identity and significance

The [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-030-25027-0_11) and [retraction notice](https://link.springer.com/chapter/10.1007/978-3-030-25027-0_25) name Titus Dose. C. Glaßer appears in references. See [Christian Glaßer and Dose](https://eccc.weizmann.ac.il/report/2019/050/). The tensor-network authors are [Ivan Glasser, Ryan Sweke, Nicola Pancotti, Jens Eisert and J. Ignacio Cirac](https://proceedings.neurips.cc/paper_files/paper/2019/hash/b86e8d03fe992d1b0e19656875ee557c-Abstract.html). I located no withdrawal or correction affecting their Table 3.

The [NeurIPS meta-review](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-MetaReview.html) assesses the paper positively. [Adhikary et al., p. 7](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) explicitly discuss this conjecture. These are direct signs of specialist interest. Citation counts for the whole paper cannot measure the importance of the stars. Applications of these architectures include [learning distributions on handwritten digits](https://arxiv.org/pdf/1709.01662#page=1) and [models with partial decoherence](https://arxiv.org/pdf/2209.01195#page=6). Neither application shows that the separating distributions arise in such data.

## What survives the prior work

[Table 3 and the paragraph below it](https://arxiv.org/pdf/1907.03741v2#page=7) already give the sufficient condition. The [supplement](https://arxiv.org/pdf/1907.03741v2#page=24) supplies the tensor reduction. Their [Lemma 9](https://arxiv.org/pdf/1907.03741v2#page=21) gives a strict finite gap. Count the three stars as consequences of one result. The source has bounded nonnegative train width, hence bounded real and complex locally purified widths. The target has one complex scalar amplitude per word with arbitrary phases and independent tensors at each position and length. The minimum width must diverge. A fixed strict inequality does not suffice.

* The [exact candidate](information-dec20b/j20-bertini.md) and [internal review](information-dec20b/j20-check-bertini.md) give positive matrices with entries $`1+2^{-(i+j)}+3^{-(i+j)}`$. They have nonnegative rank three while the minimum complex rank of any matrix whose squared entry magnitudes equal them diverges. The proof uses algebraic geometry, including [Poonen and Slavov](https://arxiv.org/pdf/2001.08672#page=2). The resulting laws approach uniform in total variation. This example alone has little force at a fixed error tolerance.
* In the [second proof](information-dec20b/j20-rank-born-tv.md) and [review](information-dec20b/j20-check-born-tv.md), a two-state generator suffices. Every fixed scalar complex width eventually gives total variation distance near one, even allowing the proposal to reorder the sites. A [stationary two-state example](information-dec20b/j20-check-ratio.md) works in chronological order. It uses positivity under repeated matrix operations and amplification over blocks. These arguments are independent of the [cubic interaction investigation](information-dec20b/j20-check-dense-background.md).
* The [constructive upper bound](information-dec20b/j20-check-compile.md) is essential. At fixed positive tolerance and fixed classical width, explicitly listed rational nonnegative trains admit polynomial-time conversion to polylogarithmic scalar width. For two states the bound is $`O(\log^2 N)`$. The [stronger lower bound for purified sources](information-dec20b/j20-check-fixed-puri.md) has a different input promise.

### Why a single cut misses the two-state result

Across **each** split into a prefix and suffix, sum over the classical state there. Write the probability matrix as $`P=uv^\top+st^\top`$ with nonnegative vectors. Set

```math
 C_{ij}=\sqrt{u_i}\sqrt{v_j}+\mathrm i\sqrt{s_i}\sqrt{t_j}.
```

The two terms are orthogonal as real and imaginary parts, so $`|C_{ij}|^2=P_{ij}`$ and the complex rank is at most two. This works even with zero entries. It chooses phases anew for each cut. One physical sequence of tensors must make a **single** phase choice per word work across every cut. With the reviewed two-state lower bound, this gives a concrete failure of any bound based only on these separately optimized cut ranks, even at fixed whole-word error. It also explains why a one-cut proof needs at least three nonnegative terms.

### What changes if the machine can forget

Let $`T_x(j,i)`$ be the probability of emitting $x$ and moving to $j$ given state $i$, with column totals one after summing over outputs. Use quantum operations with hidden labels $i,j$,

```math
 K_{xji}=\sqrt{T_x(j,i)}\,|j\rangle\langle i|,\qquad
 \sum_{x,j,i}K_{xji}^\dagger K_{xji}=I .
```

For a diagonal state with entries $p_i$, the unnormalized state after output $x$ is diagonal with entries $`\sum_i T_x(j,i)p_i`$. Its trace gives the next-output probability. Induction reproduces every word law with the same persistent dimension. This is the [standard stochastic-generator embedding, Eqs. 19–20](https://arxiv.org/pdf/1002.2337#page=11). A two-state generator uses one persistent qubit in this model with access to fresh systems and disposal. This counts neither all hardware nor the gate cost of exact real rotations. A scalar Born train has no comparable sum over hidden alternatives.

Ordinary quantum circuits can execute classical randomized algorithms [as explained by Watrous](https://cs.uwaterloo.ca/~watrous/Papers/QuantumComputationalComplexity.pdf#page=13). A meaningful extension would charge for resetting or discarding information and ask how much is needed to keep persistent dimension bounded at fixed accuracy. Width $D$ counts dimensions, corresponding to a register of $`\lceil\log_2 D\rceil`$ qubits. The current claims give no general runtime advantage or change to the project's complexity-class obligations.

## Expanded prior-art screen

**No matching theorem found in the material checked.** An earlier result would count if it gives the fixed-source, unbounded arbitrary-phase matrix separation, a direct tensor proof under the same quantifiers for any star, or a bound contradicting one of them. For the approximate results also match whole-word error, field, ordering, stationarity and freedom to change the competitor with the horizon. The exact and approximate claims have different novelty tests.

| Closest material | What it establishes or why it differs |
| --- | --- |
| [Adhikary et al., Thm 4.2 and Cor. 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) | An HMM can escape every finite nonterminating uniform Born model. The rules must work across lengths. Allowing separate tensors at each site and length removes this premise. This qualifies any broad claim that classical versus Born separation itself is new. |
| [Goucha and Gouveia](https://arxiv.org/pdf/1909.02417v2#page=13), [phase rank](https://arxiv.org/pdf/2111.01962#page=2), [complex PSD minimality](https://arxiv.org/pdf/2110.08158#page=3) | Full phaseless rank, varying magnitudes at fixed phase, and excluding one threshold respectively. The desired minimum may be far below full rank while increasing indefinitely. See the [technical comparison](information-dec20b/j20-timing-glasser.md) for tracts, determinantal amoebas and Hermitian roots. |
| [Gillis et al., 2026](https://arxiv.org/pdf/2607.04875#page=2), [component-wise squared factorization](https://orbi.umons.ac.be/bitstream/20.500.12907/49427/1/39%20Component-wise%20squared%20Factorization%20MSLP%202024.pdf) | Sign choices, real powers or fitting algorithms. A real square gives fewer choices than an arbitrary complex modulus square. |
| [Loconte et al.](https://arxiv.org/pdf/2408.11778v3#page=3), [Wang and Van den Broeck](https://arxiv.org/pdf/2408.00876#page=3) | The pertinent single-square lower bounds use real roots. One complex amplitude has two real squares. A lower bound against a single real square leaves this case open. |
| [Tractable probabilistic models](https://arxiv.org/pdf/2506.01824#page=8), [non-monotone circuits](https://arxiv.org/pdf/2612.18359#page=1), [continuous noisy-loop models](https://arxiv.org/pdf/2611.24213#page=2) | Positive unital circuits, monotone competitors and shared decomposition assumptions have different resource promises. No direct bounded-chain source versus arbitrary complex scalar chain theorem located. |
| [Squaring without materializing the square](https://arxiv.org/pdf/2512.17090#page=1), [MPO approximation complexity](https://arxiv.org/pdf/2605.11471#page=4), [correlation generation](https://bimsa.net/doc/publication/3384.pdf#page=1) | Costs of inference, construction of a KL approximator, or unrestricted PSD factors. A classical factorization already supplies diagonal PSD factors. Restricting to one complex amplitude imposes an additional condition. |

### Search record

The [screening index](2026-12-21-glasser-screen.tsv) contains identifiers, titles and search flags only. The earlier eight [OpenAlex seed records](information-dec20b/j20-timing-glasser.md) were queried again with the works filter `cites`. The 392 rows gave 337 distinct IDs. Semantic Scholar Graph citation queries returned 159 records for [Glasser](https://arxiv.org/abs/1907.03741), 30 for [sum of squares](https://arxiv.org/abs/2408.11778), 17 for [mixed states](https://arxiv.org/abs/1907.03664) and 114 for [PSD rank](https://arxiv.org/abs/1407.4095). These sets overlap. Additional requests encountered rate limits.

| Citation group | Normalized titles | With abstract | With extracted text | Distinct arXiv IDs with text |
| --- | ---: | ---: | ---: | ---: |
| All seeds combined | 388 | 328 | 280 | 276 |
| Direct citations to Glasser in either index | 206 | 162 | 145 | 142 |

Titles were grouped by lowercasing and deleting everything except ASCII letters and digits. This may join unrelated records or split versions. The original paper also appears as a citation to other seeds. No row count is a count of independent validations. For each group, the first available abstract and first identified arXiv ID were used. The text screen used PDF-to-text extraction including references with case folding, Unicode normalization, joining hyphenated lines and collapsing whitespace. Public versions can differ. `NA` denotes unavailable text and a dash denotes no match or missing ID. The rank flag covers Born rank, phaseless rank, complex square-root rank and complex PSD minimality. The claim flag covers nonuniform Born language and proximity of Glasser, conjecture, separation or expressivity to relevant model terms. Broader scope, test and complex flags detect model names, lower-bound or approximation language and complex amplitudes or squares respectively. Flags are retrieval aids. For example two amoeba surveys triggered on a bibliography.

I screened metadata and extracted texts automatically, then compared selected primary statements by hand. Separate web and arXiv searches covered title and author corrections, follow-ups to the conjecture, finite versus nonterminating machines, stochastic processes, NOOMs, hidden Markov models, quantum generators, Hadamard roots, entrywise powers, complex signings, rank-one PSD factors, tensor trains, purifications, squared circuits, and approximation. Unindexed, inaccessible or differently worded proofs could be missed. The priority judgment is provisional. The strongest reason to retain this line is the simultaneous phase obstruction at fixed error together with an explicit upper bound. Neither a priority claim nor a general classical speedup follows from this search.
