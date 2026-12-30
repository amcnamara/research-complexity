# Changes that cannot be named by a small common record

**Signed · author theorem.** Frequent motion of individual responses can be synchronized as in [(14)–(19)](motion.md). Here is a different necessary condition. It measures the labels that still have to change after a short record has named any common behavior. It applies to the whole graph, to the nearly complete assignment in [(8)](packed.md), and separately to the omitted labels in the two controls. The conclusion is a polynomial gain over counting for bounded average changes on a random edge. The hypothesis on changes is open in the unrestricted model.

## Which responses have to carry the target?

Use [(1)–(2)](corners.md) and write $G$ for the total number of physical maxima in the graph being tested. The operators $`\Pi`$ and $`\Delta`$ remove arbitrary separate terms. Take two independent copies of each uniform bank. Use the normalized difference

```math
       \widehat Y=\tfrac12(Y(A,C)-Y(A,C')-Y(A',C)+Y(A',C')) .
```

As in [the parent scalar test](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/scalar.md), $`Z_{ij,ab}=(2A_{ia}-1)(2C_{jb}-1)`$ and $`\Pi M=Z/4`$. Thus $`\widehat Z`$ in pair indices is a product of independent vectors of lengths $`r,s`$, each with independent coordinates distributed as the difference of two uniform signs divided by $`\sqrt2`$. Its matrix arrangement has Frobenius norm equal to tensor Euclidean norm.

Take any set $I$ of participating labels. Require a **fixed** orthogonal projector $`P_*`$ on the $`N=de=rs`$ matrix entries, of rank at least $`\delta N`$ for fixed $`\delta\gt0`$, such that

```math
       \Pr\!\left\{
         \|P_*(4\widehat Y_I-\widehat Z)\|_F
                  \le\sqrt{\delta N}/8
          \right\}\ \ge\ 3/4 .                                             \qquad (21)
```

For the full graph equality of the two projected quantities holds with identity projection. For the particular assignment in (8), take right projection on $`\mathcal X`$. For the omitted set of [the corner control](corners.md) take identity, since the four samples simultaneously miss the exceptional settings with probability tending to one. For the omitted set of [the frequent-motion control](motion.md), one may simply use the subset of original first-copy labels with the same guarantee. For an exact test after exempting an aggregate of dimension $u$ as in [the parent angle theorem](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md), project off that span to retain $`N-u`$. Condition (21) measures the target after summing signed terms, allowing near dependence.

## A projection test for any common list

For any fixed collection of $L$ linear spaces of matrix entries, each of dimension at most $`\delta N/2`$,

```math
   \Pr\{\widehat Z\text{ projects within distance }\sqrt{\delta N}/4
         \text{ of one listed space under }P_*\}
         \le 2L\exp\{-c\delta\min(r,s)\}.                                   \qquad (22)
```

Here distance is measured between $`P_*\widehat Z`$ and the projected space, with Frobenius norm. For one space project further onto its orthogonal complement in the range of $`P_*`$. The composite orthogonal projector has rank $`a\ge\delta N/2`$. Apply [Vershynin, arXiv 1905.00802v5, Theorem 1.4](https://arxiv.org/pdf/1905.00802v5#page=3) with two factors. Pad the shorter factor with independent coordinates of the same law, ignoring them in the map. The factor entries are independent, centered, variance one and bounded by $`\sqrt2`$. The map has operator norm one and Hilbert–Schmidt norm $`\sqrt a`$. A deviation of $`\sqrt a/2`$ is in the theorem's range and gives exponent at least a positive constant times $`a/\max(r,s)`$. A union bound proves (22). This concentration step is an application of that theorem.

For another derivation of the single-space estimate use [Rudelson and Vershynin, Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=2) twice. Write the two random factors as $`x,y`$ and the composite projection as $P$. Given $x$, the squared norm is $`y^\top B(x)y`$ with $`B(x)`$ positive semidefinite of norm at most $`\|x\|^2\le2r`$. Its trace is $`x^\top D x`$ where $D$ is the partial trace of $P$ over the second factor, of trace $a$ and norm at most $s$. The latter follows by summing the quadratic forms on $x$ tensored with the $s$ coordinate units. For any positive semidefinite matrix, squared Hilbert–Schmidt norm is at most trace times operator norm. Thus the probability of trace below $`a/2`$ is at most $`2\exp(-c'a/s)`$, and above that trace the conditional probability of squared norm below half the trace is at most $`2\exp(-c''a/r)`$. This suffices with a changed constant factor.

Suppose a common record can specify one among $`2^b`$ baseline subspaces of dimension at most $`\delta N/4`$. Give the responder arbitrary freedom to replace the contributions of up to $k$ labels after seeing the entire quadruple, with $`dk\le\delta N/4`$. Replacing a label adds at most the space of matrices $`v u_g^\top`$ with arbitrary $v$, since its forward row is fixed. If the projected total $`4\widehat Y_I`$ can be approximated this way to error $`\sqrt{\delta N}/8`$ with probability at least $`1/2`$, then

```math
      b\ln 2 + \ln\sum_{i=0}^k\binom Gi
                \ \ge\ c\delta\min(r,s)-\ln 8 .                             \qquad (23)
```

Indeed intersect success with (21), to get probability at least $`1/4`$ in (22). The list uses one choice of baseline and one set of exceptional physical labels. The values of these exceptions need no encoding. Arbitrarily large coefficients and exact cancellations inside a space are harmless.

## Many labels must leave their likely lines

Here and below take balanced sizes. Permit a discrete shared record $`D_0(w)`$ of entropy $`o(n^2)`$ bits, chosen arbitrarily from the table. This is an accounting device. The original scalar graph receives no advice. For each label $g$ first subtract any functions of the two **separate** banks from $`v_g`$, fixed independently of the record. Then let $`J_g(w)`$ select an affine line containing the residual. The list of lines can depend on $g$ and the record. The index is a deterministic function of the setting. Line numbering may even be rearranged separately for each record.

For $`G\le \delta N/32`$ put

```math
       m_*=\left\lfloor\frac{\delta N}{32G}\right\rfloor,\qquad
       L_G=1+\log_2(1+G/e).
```

At each label and record retain the $`m_*`$ most probable indices conditionally on that record, or all if fewer. Write $`B(w)`$ for the number of labels in $I$ missing their retained sets. Then for some constant $`c_\delta\gt0`$, also depending on the fixed size proportions,

```math
         \Pr\{B(w)\ge c_\delta n^2/L_G\}\ge 1/16
               \quad\text{for sufficiently large }n.                     \qquad (24)
```

To prove this, discard record values of probability less than $`2^{-b_0}`$ for a choice $`b_0=o(n^2)`$ with $`\mathop{\mathrm{H}}(D_0)/b_0=o(1)`$. This discards probability $`o(1)`$ by Markov's inequality. Give the four retained record values. For each gate take the linear span of the lines in its four retained lists, using at most $`8m_*`$ vector dimensions including translations. Multiply each such span by its fixed forward row. The total baseline dimension is at most $`8m_*G\le\delta N/4`$. Any label retained at all four corners contributes within it, since the fixed separate terms cancel. Others can be replaced as exceptions in (23).

Take $`k=\lfloor c_1 n^2/L_G\rfloor`$ for a small fixed $`c_1\gt0`$. We have $`G\ge e`$ by the calibrated ranks in (2) and $`dk\le\delta N/4`$ for sufficiently small $`c_1`$. Also

```math
          \ln\sum_{i=0}^k\binom Gi
                 \le k\ln\!\left(\frac{\exp(1)G}{k}\right)
                 =O\big(c_1(1+\ln(1/c_1))n^2\big).
```

The inequality follows by weighting the binomial expansion by $`(k/G)^i`$. For the last bound use $`\ln(G/e)+\ln L_G=O(L_G)`$ and $`e=\Theta(n^2)`$. With $`b=4b_0`$ this violates (23) if at most $k$ exceptions suffice with probability at least $`1/2`$. If fewer than $`1/16`$ of the single settings have more than $`k/4`$ misses, all four corners have at most $`k/4`$ misses each with probability at least $`3/4`$. Discarding the rare records still leaves more than $`1/2`$. This proves (24) with a small enough constant.

## An edge statistic with a polynomial consequence

Let $`w^{(j)}`$ flip a single uniformly random bit among the $`r+s`$ bits of $w$. Define

```math
             \nu=\mathbb E_{w,j}\sum_{g\in I}
                   \mathbf1_{\{J_g(w)\ne J_g(w^{(j)})\}} .
```

A missed index has conditional probability at most $`1/(m_*+1)`$. By (24),

```math
 \begin{aligned}
       (r+s)\nu
          &\ge\sum_{g\in I}\mathop{\mathrm{H}}(J_g)
           \ \ge\ \sum_{g\in I}\mathop{\mathrm{H}}(J_g\mid D_0)\\[0pt]
          &\ge \Omega_\delta\!\left(
                  \frac{n^2\log_2(m_*+1)}{L_G}
                    \right).                                               \qquad (25)
 \end{aligned}
```

For the first inequality, condition on all bits but one. The entropy of an index is then one bit if its two values differ and zero otherwise. The sum of these conditional entropies over bits dominates the unconditional index entropy. Indeed expand mutual information with the full word in bit order. Each bit has entropy one given the prefix, and given the index its entropy can only decrease when we also give the suffix. This is the partition form of [the weak edge-isoperimetric inequality, Corollary 1.2](https://arxiv.org/pdf/1702.01675v2#page=2).

At counting cost, at least $`\Omega(n^2/\log\log n)`$ labels must miss their likely lines on a constant fraction of settings. Also $`\nu=\Omega(\log n/\log\log n)`$. All choices of lines, separate functions, shared records and numberings are covered. The result concerns **indices** of pieces, not changes of their scalar coefficients. The affine-line count need not be polynomial for this necessary condition.

Conversely a fixed upper bound $`\nu\le v`$ for one such description implies $`G\ge n^{2+\epsilon(v)}`$ for some $`\epsilon(v)\gt0`$ at large $n$. Indeed if $`G\ge n^3`$ this already holds. Otherwise $`\log_2(m_*+1)=\Omega_\delta(\log n)`$, so (25) forces $`L_G=\Omega_\delta(\log n/(1+v))`$. In the same way $`\nu=o(\log n/\log\log n)`$ forces $`G=\omega(D\log D)`$.

For [the frequent control](motion.md), one shared address plus a flag for exceptional settings and the exceptional setting itself when needed use $`O(\log n)`$ bits. All assigned gates can then have **constant** line indices, since the direction is in the shared record. For [the corner control](corners.md) only the rare settings need naming. Thus (25) has to be paid elsewhere in these small assigned parts. In contrast, if the class at counting size is nonempty, the [packed assignment](packed.md) satisfies (21) with a constant retained fraction, so it must pay (25) within its own labels. There is no bound here on how many line indices a physical gate can cause to change elsewhere in an unrestricted signed graph.
