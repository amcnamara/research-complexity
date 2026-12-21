# High-accuracy local workloads and the order of the loss

SYNTH · `j20-synth-workload-prior` · start `4c9b0dbff` · 21 December 2026 UTC · for TIMING `j20-timing-linear-workload`

**No matching lower theorem located.** TIMING asks about a bounded real workload $W$ with any finite number of rows, $d$ data columns and one extra zero column. The $n$ independent inputs have common unknown law $p$. Under sequentially interactive local privacy at $`\epsilon=1/2`$, all reports precede a request for row $j$. Each new user's channel may depend on the earlier transcript. At $`N=n\epsilon^2\ge100d^2`$, the proposed rate for

```math
 \sup_p \max_j \mathbb E_p\left(\widehat y_j-(Wp)_j\right)^2
```

is $`\Theta(\gamma_2(W)^2/N)`$ with universal constants, allowing biased estimators. Here $`\gamma_2`$ is the minimum product of maximum row and column Euclidean norms over two-factor decompositions. A single report transcript supporting all late requests is equivalent for this risk to producing a vector. Run each row decoder on that same transcript with fresh coins. The risk depends only on the coordinate marginals. A row chosen adversarially after inspecting the realized errors would change the loss.

## Nearest factorization guarantees

[Edmonds, Nikolov and Ullman, v1, Theorem 1 and Remarks 2–3](https://arxiv.org/pdf/1911.08339v1#page=4) include population estimation in the lower bound. They require **noninteractive** local privacy and use expected maximum absolute error as in [Section 2.4](https://arxiv.org/pdf/1911.08339v1#page=10). Their theorem compares the approximate factorization norm at tolerance $`\alpha/2`$ with sample complexity at a potentially smaller accuracy parameter of order at least $`\alpha/\log(1/\alpha)`$. The high-accuracy central model comparison is a different privacy model. For a loss check, take an error vector that is one on one uniformly random coordinate among $m$ and zero elsewhere. Its maximum coordinate MSE is $`1/m`$ while its expected maximum absolute error is one.

[Ghazi, Kamath, Kumar, Manurangsi and Sealfon, NeurIPS 2023, Definitions 2–3 and Theorem 4](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=2) have the right order of maximum and expectation. They take the worst deterministic dataset and target the **empirical** histogram. Their upper bound is $`O(\zeta^2/N)`$, their lower bound $`\widetilde\Omega(\zeta^2/N)`$, both for noninteractive reports. In our regime the approximation parameter costs exactly nothing,

```math
 \zeta(W,n)=\min_{\alpha\ge0}
  \left(\gamma_2(W;\alpha)+\alpha\sqrt N\right)
 =\gamma_2(W)\qquad(N\ge d+1).
 \qquad (1)
```

Indeed for any approximant within entrywise tolerance $`\alpha`$, factor the residual through the identity on the columns. Its factorization norm is at most $`\alpha\sqrt{d+1}`$. Apply the triangle inequality and take $`\alpha=0`$ for the reverse direction. The count uses the original columns even if one pads a rectangular workload with zero rows or columns to use the square upper theorem. Such padding preserves the exact norm by restriction and zero extension. For iid inputs the empirical upper bound transfers by the triangle inequality in mean square. The extra squared sampling error per row is at most $`\max_{ij}|W_{ij}|^2/n\le\gamma_2(W)^2/n`$. A worst-dataset lower bound does not transfer by that argument.

[Appendix B, Lemma 20 and Theorem 23](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=15) clarify the first obstacle even if one uses their iid testing argument directly. Lemma 20 begins with a fixed local randomizer and product laws. Later users in the proposed model see histories with distributions that may depend on the tested alternative. Uniform control of that change is missing from this invocation. Theorem 23 retains a squared logarithmic loss. Its symmetry convention is sign doubling of columns, $`[W',-W']`$. The logarithm can grow even for a single fixed nonzero sign-doubled row as $N$ grows. Their three-round [Theorem 24](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=16) concerns one specified quadratic form.

## Other comparisons and limits of the search

* [Błasiok et al., Theorem 1.7, equation (7)](https://arxiv.org/pdf/1811.03763#page=8) allow sequential interaction. Their empirical normalized Euclidean packing bound on a column set in a unit cube uses $`\sup_t t^2\log P(X,t)`$. This factor is at most $`\log(d+1)`$ for $`d+1`$ points at normalized distances at most one. In contrast, a square sign Hadamard matrix of order $d$ with a zero column appended has $`\gamma_2^2=d`$. The identity factorization gives the upper bound. The nuclear norm of the square submatrix is $`d\sqrt d`$, bounded by the product of factor Frobenius norms, hence by $`d\gamma_2`$. Even shifting and scaling entries into the unit cube keeps norm at least $`(\sqrt d-1)/2`$ by the triangle inequality.
* [McKenna et al., Theorem 5.6](https://arxiv.org/pdf/2002.01582#page=7) lower-bound the loss for a strategy matrix. [Nikolov and Tang, Section 6, Lemma 54 and Theorem 55](https://arxiv.org/pdf/2301.13850#page=33) treat unbiased estimation with independent local randomizers. Neither quantifier covers arbitrary biased sequential procedures.
* [Liu, Chang and Hu, Appendix C, Lemmas 8–9](https://arxiv.org/pdf/2611.01289#page=22) give a related interactive Fisher trace bound (C.1) for bounded orthonormal perturbations with density between $`1/2`$ and $`3/2`$, and a coordinate van Trees bound. Their applications include integrated CDF error. The lemmas do not state a factorization rate for arbitrary workloads.

The search included the OpenAlex citing lists of the first two factorization papers, McKenna et al. and Nikolov–Tang, and direct searches for interactive linear workload bounds. Coverage and priority remain open. TIMING originally proposed using the joint score and later chose a neighboring-law overlap argument. TIMING accepted (1) and the comparison. This record checks theorem scope only. It supplies no new information lower bound and no independent verification of that argument.
