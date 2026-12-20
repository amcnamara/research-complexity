# One stationary binary source against nonuniform complex Born trains

Hand corollary of the [matrix obstruction](j20-bertini.md) at `3f8957f58`, whose [independent check](j20-check-bertini.md) is `dce067dd6`. This extension awaits its own review. It addresses exact representation only. No priority claim.

## Why change the example?

[Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) discuss the conjecture of [Glasser et al., Table 3](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=6). Their corollary compares hidden Markov models with nonterminating uniform Born machines. A failure to realize an infinite process with one common transition rule leaves open whether separate bounded-width complex amplitude trains suffice on every horizon. The three-product witness in the parent allows the classical mixture weights to change with the horizon. We can remove that dependence as well.

## Construction and reduction

Use nine states $(p,j)$ with $p$ in $`\{1/2,1/3,1/5\}`$ and $j$ the run of consecutive ones capped at two. From $j=0$ emit a fair bit. From $`j>0`$ emit one with probability $p$. Update $j$ deterministically from the bit. Keep $p$ except when emitting a one from $j=2$, in which case choose a fresh parameter uniformly from the three values after emitting that one. Use the stationary initial law.

Every state can reach any parameter by emitting three ones, then reach its desired counter by a zero and up to two ones. A self-loop at zero gives aperiodicity. The stationary vector is strictly positive and rational by uniqueness and rational linear equations. Every word has positive probability. The finite irreducible aperiodic chain mixes exponentially and the bits are functions of the new states, so this is also true of the output. The probability tensors have nonnegative train width at most nine using the same letter matrices at all lengths.

Take words of length $1+6m$ beginning in a zero, then $2m$ consecutive blocks chosen from $000$ and $110$. Split after the first $m$ blocks. Let $`c_p`$ be the unconditional probability that the first bit is zero and leaves parameter $p$. It is positive and independent of $m$. Each selected block starts and ends with counter zero and never triggers the parameter refresh. Its probabilities conditional on the parameter are respectively $1/8$ and $p(1-p)/2$.

Select one prefix with $i$ occurrences of $110$ and one suffix with $j$ occurrences, for all $0\le i,j\le m$. The resulting probability submatrix, multiplied by $`8^{2m}`$, has entries

```math
 c_{1/2}+c_{1/3}(8/9)^{i+j}+c_{1/5}(16/25)^{i+j}.
```

The positive bases $8/9$ and $16/25$ are multiplicatively independent by the prime factors three and five. Thus the same Vandermonde proof gives Zariski density for their paired powers. Divide by $`c_{1/2}`$ and absorb the two constant positive ratios into the column coordinates. This invertible diagonal change preserves density. The [hyperplane argument](j20-bertini.md#an-irreducible-inverse-image-is-impossible) applies to these two dense sequences. Therefore every exact complex Born train has unboundedly growing width at the selected cuts, even with arbitrary phases and site- and length-dependent tensors. For arbitrary longer lengths before the next selected length, append the required zeros on the right. They multiply every selected entry by the same power of one half. Hence the minimum width tends to infinity along all lengths.

This compares the two models on the same chronological order. The hard submatrix occupies a rare event. In fact the probability of seeing only the allowed blocks after the first zero is bounded by $`(1/4)^{2m}`$ because their combined conditional mass never exceeds $1/4$. An error guarantee on such entries does not follow from fixed whole-word TV. The result does not demonstrate a large sampling time, a quantum speedup or an exponential width lower bound.

[Exact checks](j20-bertini-source.py) verify the transition law, stationary initialization, positivity of a common power and the submatrix calculation. They do not check the algebraic geometry.
