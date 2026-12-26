# What full rejection rules out, including on the unmodified lists

This is a comparison at **larger** gaps. It uses the inverse counts of [spread.md](spread.md#counting-backwards-from-a-final-vector). It applies also to newly designed witnesses if they preserve the bigger rejection promise. The [separate constructed obstruction (24)](spread.md#one-degree-profile-can-defeat-every-candidate) instead gives a specific presentation and one profile defeating all small sets by a compulsory request guard.

## One law before all the entries

Fix constants $`C,D,\beta,\gamma\gt0`$. At each sufficiently large order $V$, choose any central $w$. In the higher-density case (10) fix its constants as well and allow arbitrary star forests. At any central start allow forests with maximum component size at most $`m N^{-\xi}`$ for fixed $`\xi\gt0`$, including matchings. Here $m$ is the size of the forest being tested. As usual take $`N=\binom V2`$.

There is a law on **labelled degree vectors of true graphs of weight $w$**, fixed independently of the signed circuit and forest. For every signed answer $H$ of size at most $`N^C`$ rejecting all false graphs at the indicated higher weight $`w+g_*`$ and every allowed $F$ of size $`m\ge N^\beta`$, one has

```math
\Pr_d\left[
\begin{aligned}
&\forall Y\text{ low true with }\deg(Y)=d,\\[0pt]
&\exists\text{ accepting proof of }H\text{ with }|T\cap F|\le m N^{-\gamma}
\end{aligned}\right]\lt N^{-D}.
\qquad (25)
```

Two choices of gap work, with their respective inputs below. An empty proof family fails the existence test. The order of quantifiers matters. With a polynomial list of length at most $`N^{D/2}`$, a union bound gives one vector on which **each** entry fails on **some** graph. The graph need not be common across entries. In particular (11) is impossible for this list. The law can depend on the displayed constants, size and start.

## From profile mass to positive size

Use a small increasing witness bit on $r$ labels for which every minimal positive word has the same weight $a$ and which has a polynomial-size ordinary verifier with guesses. Suppose $r$ grows at most polylogarithmically in $N$, as do the gap and verifier size, and $`a+g_*\ge r`$. Use the actual verifier for this witness in the [OR layout](spread.md#one-layout-with-variable-attachments) in place of the old HC check. Each variable occurs on one distinct slot edge. The verifier gets the ORs of the groups. All fixed-order estimates in (13), (19)–(23) use only $`r=O(N^{\eta/8})`$, negligible record overhead and room for the reserve. They hold with this smaller $r$ at **every** sufficiently large $V$. For the conflict bound replace $`1+a+g`$ by $`1+a+g_*`$, still polylogarithmic. No ordinary HC upper bound is used in this argument.

Take the uniform labelling law of the resulting final histogram. All its permutations are realizable by low true graphs. Take one minimal positive witness word, use disjoint anchors (one per slot), place the live variables and fill the remaining graph. This realizes the histogram, which can then be arbitrarily relabelled. Its parameters do not use $H$ or $F$.

For any fixed entry, the profiles where the placement estimate fails have mass $`o(N^{-D})`$, by the single-star tail or (20). On all remaining profiles and for **each** fixed minimal positive word, the final probability is at least half the uniform mass by (22) or the symmetric reshuffle. Suppose the event in (25) had mass at least $`N^{-D}`$. Even after discarding the bad profiles, at least half that mass remains. Each graph produced there has a cheap proof. Such a proof, fixed after seeing the graph, survives with conditional probability at least half. One draw of this entry therefore accepts the chosen word with probability at least $`N^{-D}/8`$. The reserve ensures rejection of **all** false words by every draw, since their weights are at most $`a+g_*`$.

Fix $`\lceil8(r+1)N^D\rceil`$ independent draws by the union bound over at most $`2^r`$ minimal positives. The positive OR answers the whole cube by increasingness and has size at most

```math
\lceil8(r+1)N^D\rceil (N^C+1) \le N^{C+D+1}
\qquad (26)
```

eventually. This contradiction test is entirely nonuniform. Neither the event in (25) nor the optimal proof is tested by a gate.

## Two external inputs, separately

* **Polynomial in log length.** Take $`k=\lceil(\log_2 N)^2\rceil`$ and clique on $`s=k^4`$ vertices. Guess a vertex subset and check all pairs. Then $`r=\binom s2`$, $`a=\binom k2`$, and $`g_*=r-a`$ works. By [Cavalar, Kumar and Rossman, v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20), taking $`\delta=1/12`$ gives a positive circuit lower bound $`s^{\Omega(k)}`$, larger than (26). Compare [the earlier whole-cube test](https://github.com/amcnamara/research-complexity/blob/6bd9dd2e8c076247e48b5343c184361c133e6d0a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-mixtures/profiles.md#a-ceiling-independent-of-sparse-matching). This case suffices for every full-cube list.
* **Logarithmic gap under a separate input.** Use [the external degree-three matching statement](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.html) as [translated at 74f22e67f](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/lower.md#external-input-and-hard-distribution) from [the pinned declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L80-L107). For some fixed $`\lambda\gt0`$ and each sufficiently large side $u$ assume a bipartite host with $`u\lt r\le3u`$ edges requiring $`2^{\lambda u}`$ positive size to decide perfect matching on subgraphs. Restrict to those actual edge variables since such a circuit also serves the all-pairs promise. Take $`u=\lceil c'\log_2 N\rceil`$ with $`\lambda c'\gt C+D+1`$. Guess the selected edges and check exact incidence one and presence. Here $`a=u`$ and $`g_*=2u`$ give the contradiction to (26). This uses only the stated size consequence. The external formalization was not rebuilt here.

[The supervisor's larger-gap result](https://github.com/amcnamara/research-complexity/blob/71a741d82f399d753c43692bd819f24fc5eb2f27/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/forest_support.md) forces cost on a **single graph** for a common forest with much smaller supports. Equation (25) allows different forests with polynomial support but only forces a **single profile**, with a separate adverse graph for each entry.

Thus even [TABLE's original exact matching lists](https://github.com/amcnamara/research-complexity/blob/4b62f57a1deddde82c4d9176ae9e5afc1ef2cecb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/matching.md), before adding any guard, cannot have one fixed inverse-power winner on every degree profile at the stated polynomial scales. Their near-perfect masked variants also inherit full rejection. A redesign retaining rejection only at $`\lceil\sqrt{\log_2 N}\rceil`$ avoids both contradiction tests. Neither external input gives (25) at that smaller gap. The implications and exponent comparisons here are hand proofs.
