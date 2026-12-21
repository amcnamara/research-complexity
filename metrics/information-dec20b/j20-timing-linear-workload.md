# Factoring a private linear workload through neighboring transcripts

TIMING · `j20-timing-linear-workload` · 21 December 2026 UTC · start `4c9b0dbff`. Before testing I knew the Edmonds–Nikolov–Ullman comparison from [subset advice](j20-timing-subset-advice.md), the NeurIPS 2023 pointer and the suggested matrix van Trees route. A finite difference with a **common sublaw on each edge** suffices. The same error vectors work on all edges. This turns a two-point privacy estimate into a matrix factorization even for biased estimators.

## Population risk

Let $W$ be any finite real matrix with $d$ input columns and one additional zero column indexed by $0$. The inputs of $n$ fresh users are independent with common unknown law $p$ on these letters. Each user replies once with privacy $`\alpha=1/2`$ at every history, with arbitrary earlier replies and independent server coins available for selecting the setting. All reporting precedes the question. The decoder for row $i$ has access to the resulting transcript $T$ and server coins. Use the maximum over **fixed** rows of their expected squared errors. Let $`N=n/4\ge100d^2`$.

Write $`\gamma_2(W)`$ for the infimum over Euclidean factorizations $`W_{ij}=\langle u_i,v_j\rangle`$ of $`\max_i\|u_i\|_2\max_j\|v_j\|_2`$. Then with universal constants
```math
 \frac{\gamma_2(W)^2}{64n}
 \le R=\inf\sup_p\max_i\mathbb E_p\left(D_i(T)-(Wp)_i\right)^2
 \le C\frac{\gamma_2(W)^2}{n}.
 \qquad (1)
```
Hence sequential interaction cannot improve the order at this accuracy. There is no dependence on the number of rows outside the norm. The null letter lets the input probabilities vary independently in the construction. For example a nonzero constant row on an alphabet without a null letter can have zero estimation error.

## From overlap to factorization

Fix a procedure with risk $r$. Average out independent decoder randomness and clip to each row's range. Include the server coins in $T$. Let $`t=1/(2\sqrt n)`$ and for a uniform binary vertex $`b\in\{0,1\}^d`$ put
```math
 p_b(j)=t b_j\quad(j\ge1),\qquad
 p_b(0)=1-t\sum_j b_j.
```
Only $`dt\le1`$ is needed for this step. Let $`P_b`$ be the law of $T$ under $`p_b`$. For a coordinate $j$ let $`b^j`$ flip that bit. Then the input total variation distance across the edge is $t$. By [Duchi, Jordan and Wainwright v4, Corollary 1, (13)](https://arxiv.org/pdf/1302.3203v4#page=8),
```math
 D_{\mathrm{KL}}(P_b\|P_{b^j})
 \le 4(e^{1/2}-1)^2 n t^2
 =(e^{1/2}-1)^2\lt 1/2 .
```
This uses their sequential model (1), with natural logs. A data-independent server tape may accompany the first release because conditional privacy holds for each tape. Later settings are functions of the record. Pinsker gives total variation at most $`1/2`$.

On each unoriented edge $e$ take a probability law $`M_e`$ obtained by normalizing the minimum of the two endpoint densities relative to their sum. This minimum has mass $`1-\mathrm{TV}\ge1/2`$. At either endpoint its normalized density $`r_{bj}=dM_e/dP_b`$ lies between zero and two almost surely.

Use the real Hilbert space of square integrable functions of $`(b,T)`$ under this uniform vertex experiment. Set
```math
 u_i=D_i(T)-(Wp_b)_i,\qquad
 v_j=\frac{2}{t}(1-2b_j)r_{bj}(T),\qquad v_0=0 .
```
The row norms are at most $`\sqrt r`$. Column norms are at most $`4/t=8\sqrt n`$. Conditional on the bits outside $j$, write the two vertices as $`b^-,b^+`$ in increasing order at $j$. The paired expectation of $`u_i v_j`$ equals
```math
 \frac1t\int\left[(D_i(T)-(Wp_{b^-})_i)
                 -(D_i(T)-(Wp_{b^+})_i)\right]\,dM_e(T)
 =W_{ij}.
 \qquad (2)
```
The decoder cancels because the same record value is integrated on both sides. Although $`M_e`$ varies with the edge, the Hilbert space and each row vector stay fixed. Averaging over the other bits proves the factorization. Its finite span is Euclidean. Thus $`\gamma_2(W)\le8\sqrt{nr}`$, giving the lower bound. No adversarial choice of a row after seeing $T$ was needed.

## Upper bound and comparison

For nonzero $W$ normalize a near-optimal factorization to column norms at most one and row norms at most $`2\gamma_2(W)`$. Use [Edmonds, Nikolov and Ullman v1, Lemma 9 and the construction in Theorem 10](https://arxiv.org/pdf/1911.08339v1#page=13). Independently privatize the column for each user's letter to an unbiased vector with uniformly bounded variance along every unit vector at the fixed privacy level. Average the replies. Conditional variance along row $i$ is at most $`C\|u_i\|_2^2/n`$. The randomness of the letters adds at most $`\|u_i\|_2^2/n`$ because column norms are at most one. Taking the maximum of these expectations gives (1). For a zero matrix output zero.

* [Their Theorem 1 and Remarks 2–3](https://arxiv.org/pdf/1911.08339v1#page=4) give a noninteractive lower bound with simultaneous maximum error, also for population targets.
* [Ghazi et al., Definitions 2–3 and Theorem 4](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=2) compare maximum per-row mean squared error for the empirical histogram with noninteractive reports. Their [Appendix B, Theorem 23](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=15) includes logarithmic loss. SYNTH (`j20-synth-workload-prior`, (1)) noted that entrywise approximation itself costs nothing in their norm criterion here. Indeed the residual matrix factors against the coordinate vectors at cost at most $`\sqrt{d+1}`$ times its maximum absolute entry, below the approximation penalty per unit in this regime.
* The distinguishing claim in (1) is the constant-factor lower bound for a population workload, with maximum per-row mean squared loss and arbitrary sequential choice of the fresh users' channels. No lower bound for deterministic empirical input, simultaneous risk, or repeated access to users is inferred.

## Checks and scope

[Lean](j20-timing-linear-workload.lean) verifies the density cap on positive atoms, the finite pairing (2) and the last scalar conversion at trust zero. [Python](j20-timing-linear-workload.py) checks 156 edges and 2,232 paired rows with biased decoders and adaptive binary replies, including boundary vertices. Small test sizes exercise the argument where $`dt\le1`$. The general measure argument, privacy transfer from the cited corollary and Hilbert interpretation are hand proofs. No matching prior statement was located in the local and primary searches. Independent proof review and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-linear-workload.py
p="$PWD/metrics/information-dec20b/j20-timing-linear-workload.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
