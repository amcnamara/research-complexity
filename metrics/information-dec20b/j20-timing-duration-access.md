# Which charge measurements supply variable duration access?

TIMING · `j20-timing-duration-access` · 21 December 2026 UTC · start `0365f68c4`. External application check only. I knew [the earlier comparison `27984d79c`](j20-timing-charge-status.md), [the pair construction](j20-synth-charge-lists.md) and the assigned references on counting and dephasing. I expected a model specialization and tested for a documented experiment with the same reset, generator, observation and target.

**Decision.** The coherent observation is an exact specialization of a published ideal measurement. The noisy equation is a specialization of a published site-dephasing generator with additional preparation and readout assumptions. I found no demonstration of the full repeated scalar experiment for either, and no basis in these sources for a laboratory duration threshold.

## Operation that must survive the comparison

[COINS `4856e37eb`](j20-coins-charge-duration.md) and [its site-dephased version](j20-coins-site-dephasing.md) fix one unknown list $`0\le p_i\le n^{-1/2}`$, $`\sum_i p_i=1`$, and $`\theta_i=\arcsin\sqrt{p_i}`$. The list and couplings remain unchanged. At each fresh preparation choose one integer stop time $t$ for all pairs, possibly from earlier totals, and return **one** right occupation count. The target in both cases is $`\sum_i h_2(p_i)`$, the ideal pure-state mode entropy at time one before measurement. Time-dependent entanglement of a noisy output is a different quantity.

[Schönhammer v2, II.A, (1)–(5)](https://arxiv.org/pdf/cond-mat/0701620v2#page=2) specifies an initially definite right particle number, coupling for time $t$, disconnection and right number measurement. Put one fermion in each left mode and none on the right. Choose equal site energies within each pair and fixed hopping $`\theta_i`$ with no interpair terms. In units with $`\hbar=1`$, a phase choice puts the one-particle block in the form $`\theta_i\sigma_y`$. Thus

```math
 |L_i\rangle\longmapsto
 \cos(t\theta_i)|L_i\rangle+\sin(t\theta_i)|R_i\rangle .
```

Expansion of the occupied Slater product gives the independent occupation probabilities $`\sin^2(t\theta_i)`$. Measuring right number sums these indicators since the occupation configurations are orthogonal. The initial right number is zero. This is one Hamiltonian for every stop time. Identical independent reinitializations and exact common timing are extra operational premises. Given those premises, conditioning on the previous counts simply chooses the next stop time.

[Celardo et al. v3, IV.A, (10)](https://arxiv.org/pdf/1111.5443v3#page=4) use site off-diagonal decay together with effective Hamiltonian dynamics including losses. Remove trapping and recombination, keep two sites, set the coherence decay rate to one in the same time units, and use independent copies with independent noise. For real coherence $x$ and left-minus-right imbalance $z$ the resulting equations are

```math
 z'=-4\theta_i x,\qquad x'=\theta_i z-x,\qquad
 z(0)=1,\quad x(0)=0 .
```

Consequently $`z''+z'+4\theta_i^2 z=0`$, and the counted probability is $`(1-z)/2`$. Independence across copies matters. A one-pair mean curve alone does not determine the joint count law. The article concerns transport in a light-harvesting complex and supplies the noise term, without the array experiment or the inverse entropy target.

## Closest demonstrated access found

[Chalopin et al., Physical Review Letters 134, 053402 (2025), p. 3, Fig. 2](https://pure.mpg.de/rest/items/item_3641287/component/file_3641288/content#page=3) prepare an imbalanced fermionic optical superlattice and quench to a symmetric double well. They vary elapsed time, observe populations and resolve spatial variation of oscillation frequencies. This is relevant evidence for the timing operation. Three differences limit the inference.

* They prepare about one atom per double well **on average** and postselect on one detected atom. That selection uses local information and does not certify a fixed participating list over fresh shots.
* Their decay is consistent with residual tunnelling between neighbouring double wells, which they identify as the dominant source of decoherence. The fitted imbalance $`e^{-t/\tau_d}\cos(\omega t)`$ has initial slope $`-1/\tau_d`$ for finite decay time. Both target generators give zero initial slope. This compares continuous model equations, without inferring a derivative from integer samples or treating a fit as a microscopic law. Even on an integer grid a strictly damped cosine cannot preserve the allowed uncoupled pair's constant imbalance one.
* Resolved occupations could be summed **if** the fixed independent array were realized. Such deliberate data reduction would support an upper-bound protocol. A lower bound for a scalar-only observer would not restrict a laboratory retaining the resolved record. The reported experiment does not establish the rare-list promises, exact reset law or inference of the ideal unit-time entropy.

[Keraitis v1.0, §§5.4 and 6.1](https://doi.org/10.5281/zenodo.24984215) discusses covariance for estimated cumulants and a static dimer construction. Neither specifies the repeated law for the same array at selectable durations. I searched project records and primary sources on time-resolved charge counting, entropy from free-fermion counts, optical superlattice oscillations and site dephasing. The application check stops at the missing experimental premises. Reopen for a calibrated fixed-array protocol documenting repeatability, accessible statistics and independent evolution over the required time range. No minimax or proof review was performed.
