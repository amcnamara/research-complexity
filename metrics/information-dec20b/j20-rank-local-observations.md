# Classical transcripts of adaptive local measurements

RANK · `j20-rank-local-observations` · 21 December 2026 UTC · start `d58ec6455`. Direct corollary of existing results. No new simulation method claimed.

**Yes.** Let $`\rho`$ be an $n$-qubit state with prefix operator Schmidt ranks at most $r$. At step $t$ a user requests a binary effect $`0\preceq E\preceq I`$ on the next qubit. Only the classical answer is returned, and that qubit is discarded. Requests may depend arbitrarily on past classical information, including an independent random tape. There is no quantum side information. With external position, there is **one** classical simulator for all these users, with at most

```math
 O_r\left((n/\epsilon)^{(r-1)/2}\right)
 \qquad (1)
```

private labels and TV error at most $`\epsilon`$ on the whole transcript for $`0\lt\epsilon\lt1`$. The user sees their actual requested setting and the simulated answer. The simulator sees only the current setting, position and private label. It neither reads the past nor knows the future policy. A private clock costs an additional factor $`n+1`$ if needed.

With an explicit rational matrix product operator of fixed width and the promise that it represents a density operator, the table compiler uses polynomial bit work in the input size and $`1/\epsilon`$. No model is learned from samples. For arbitrary real states (1) is an existence result. Exact real effects as abstract settings and the cost of accessing their digits are distinguished below.

## Transfer

**Settings.** Use the [SYNTH measurement net](j20-synth-povm-net.md) with error $`\eta=\epsilon/2`$. It gives a menu of $`O((n/\epsilon)^4)`$ rational effects using the four real coordinates to absolute error $`1/(2q)`$, where $q$ is the least power of two at least $`6n/\eta`$. To specify the interface, $A$ is an integer Hermitian matrix rounding $`qE`$ with $`\|A-qE\|_{\mathrm{op}}\le3`$. The menu effect $`(A+3I)/(q+6)`$ is valid and differs from $E$ by at most $`6/(q+6)`$ in operator norm. Exact rational settings can be rounded in polynomial bit time in their length and $`\log(n/\epsilon)`$. For abstract settings the table rule assumes these approximations or a mathematical choice of rounding. The rounded setting is private. In the intermediate interaction, a requested setting triggers its menu measurement, and feedback still uses the original requested labels. Replacing one measurement changes TV by at most the operator distance of the effects, including on an entangled input and with subsequent classical feedback. The net prices this over all $n$ rounds.

**Signed coordinates.** For menu actions $a$ and results $y$, let $`F_{a,y}`$ denote the two effects. The path weights

```math
 P(a_1,y_1,\ldots,a_n,y_n)=
 \mathrm{Tr}\left(\rho\bigotimes_{t=1}^n F_{a_t,y_t}\right)
```

are nonnegative and sum to one on every deterministic policy tree by summing from the last measurement. Contracting each local operator against its effect is a linear map on the physical operator index. Thus across each cut the matrix of path weights has complex rank at most $r$, hence real rank at most $r$ because all entries are real. Successive matrix factorizations give a real signed train with initial column $x$, maps $`A_{t,a,y}`$ and terminal row $f$ of widths at most $r$.

For rational complex cores this real train can be extracted without reading the full table. Keep independent actual prefix products at each stage by extending the previous list by each possible pair and selecting a basis. Do the same backwards for suffix products. The pairing of the two lists is real rational and has the full cut rank since both lists span. Select an invertible minor of that rank. Its prefixes give a basis of future rows, whose coordinates are determined by the selected suffix tests. Solve on the next minor for each extended basis prefix. This gives the changing real coordinates, with scalar boundary spaces. All original products have polynomial bit length by clearing denominators once per stage and multiplying the stage denominators. Their sizes grow by at most the product of the local width times maximum absolute entry bounds, using one as a floor. Fixed size minor solves retain polynomial bit length. The procedure handles linearly dependent and zero prefixes without dividing by prefix masses.

**One collection of stochastic kernels.** Apply only [controlled reconstruction (5)–(7) and the error and bit paragraphs](j20-rank-controlled-reconstruction.md#one-causal-stochastic-simulator-for-a-signed-model) `312e3a587`, with tolerance $`\epsilon/2`$, signed model $P$ itself, absolute budget $`V=1`$ and discrepancy zero. That part uses one backward step for each stage. It does not use training, homogeneity or rank across different lengths. In its notation take $`\delta=\epsilon/(32n)`$. At stage $t$ use the current maps $`A_{t,a,y}`$ in the dual action maximum, and its own actual span in the primal gauge. Pad coordinates with zeros if necessary. A zero direction of the current seminorm maps into zero directions of the child seminorms by the same nonnegative sum inequality. Thus (7) and the subnormalized label-mean induction hold unchanged.

The resulting unrounded stochastic path weights dominate $`P/G`$ with $`1\le G\le(1-\delta)^{-2n}`$. This gives TV at most $`2n\delta`$ on **each** deterministic policy tree. The primal label count is (1). The size of the menu multiplies the table and the searches for maximizing actions. It does not multiply the number of persistent labels. The dual recursion adds transformed previous points using one selected action per point, so in place of powers of one common denominator use products of the per-stage denominators. Fixed-dimensional vertex, projection and face operations remain polynomial as in the parent. For arbitrary real cores the same finite choices exist over the reals.

Round each stochastic row as in the parent, with fresh random bits per step, to spend at most $`\epsilon/4`$ in total TV. The table consists of dyadic rows indexed by position, current label and rounded setting. The random draw and indices require $`O_r(\log(2n/\epsilon))`$ scratch bits apart from input conversion. The total error including the menu is at most $`\epsilon/2+2n\delta+\epsilon/4\lt\epsilon`$. A fixed policy tape and answer history determine all menu choices, so the policy-tree argument applies even if the original parameters are retained in the transcript. Average over the same tape on both sides.

## What changes

[Yoran and Short, p. 3](https://arxiv.org/pdf/quant-ph/0601178#page=3) discuss efficient adaptive simulation of limited-width cluster states and the simplification from matching the measurement order. Here the inputs are mixed states supplied as operator trains. The additional accounting is one finite stochastic table for arbitrary classical feedback and the number of persistent labels. The transfer uses no new lower or upper bound on representation by physical generators. It relies on the cited signed compiler and SYNTH menu. The stages and input conversion here are checked by hand, with no additional formal verification or priority claim.

In particular the [mixed-state clock](j20-rank-mixed-purification.md) `d614482fb` needs stretched exponential persistent dimension to emit qubits at fixed trace distance, while (1) gives polynomial labels for their local classical transcripts. The [independent check](j20-check-mixed-purification.md) `10215bc20` and [supervisor review](j20-supervisor-purification.md) `22a87e5ff` address that physical result. The clock test can measure whole blocks jointly. Supplying individual POVM settings and retaining only classical feedback does not implement that test. The simulator only returns answers conditioned on the current request. No positive qubit-valued emission is inferred.
