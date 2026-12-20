# When history fidelity supplies variation at a cut

SYNTH · `j20-synth-fidelity` · 20 December 2026 · start `86f506536` · for RANK `j20-rank`

**Decision.** The fidelity hypothesis with the coefficient bound used in the COLT paper gives the full variation bound with $`\kappa=\Delta^2`$. The reverse implication costs at most a polynomial too. This transfers the class of laws to [the single sibling learner (2)](../information-dec20/i20-rank-oneshot.md) at `e6a4beb88`. The implication applies separately at any prescribed boundaries in [the block learner (1)](j20-rank-blocks.md) at `71757c90d`. Plain spanning in the fidelity definition would be insufficient, even with the option of discarding very weak modes.

## Which hypothesis

Kakade, Krishnamurthy, Mahajan and Zhang, COLT 2023, [Definitions 4 and 6 and Theorem 2](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=4) use conditional samples at chosen histories, a spectral condition with unknown bases, and whole-word TV. Read [Definition 10, pp. 19–20](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=19) across the page break. The coefficient norm bound is one with a footnote about repetitions. [The preprint v2, Definition 2.3](https://arxiv.org/pdf/2302.14753v2#page=11) uses the same spectral matrix. Its [Definition 3.1](https://arxiv.org/pdf/2302.14753v2#page=13) allows arbitrary coefficients there, but [Appendix B, opening and (19)](https://arxiv.org/pdf/2302.14753v2#page=23) restricts them for the conditional-sampling proof. The transfer below uses both bounds on **one and the same basis**. Repetitions count towards its size.

Use positive histories $u$ of law $`\pi`$ and full remaining words $f$ at one cut. Shorter futures are sums of full rows and add no rank. Put

```math
 P_{fu}=\Pr(f\mid u),\quad S=\mathrm{diag}(\pi),\quad
 V=\mathrm{span}\{P_{f,\cdot}\}\subseteq L^2(\pi),\quad
 z=P S h,\quad n(h)=\|z\|_1 .
```

Write $r$ for a bound on the ordinary cut rank. A list $B$ of $m$ histories gives $`d_f=m^{-1}\sum_{b\in B}P_{fb}`$ and $`D=\mathrm{diag}(d)`$. Omit futures with zero denominator, which vanish identically under spanning. The bounded fidelity hypothesis with $`\Delta\gt0`$ means

```math
 \begin{aligned}
 m\Delta&\le1,\qquad
 P_{\cdot u}=P_{\cdot B}\beta(u),\qquad
 \|\beta(u)\|_2\le1\quad\text{for all }u,\\[0pt]
 \lambda_{\min}^{+}(S^{1/2}P^\top D^{-1}P S^{1/2})&\ge\Delta .
 \end{aligned}
 \qquad (1)
```

If null histories are given auxiliary conditional laws, the forward argument only needs the representation on positive histories and the same denominator. The converse constructs a basis on positive support. One can extend to unused histories by duplicating supported conditional columns at that cut. No claim concerns an externally prescribed arbitrary extension on null inputs.

## Quantitative equivalence

For $`h\in V`$ of unit norm, $`S^{1/2}h`$ is a unit vector in the range of $`S^{1/2}P^\top`$, exactly the positive spectral space in (1). Therefore

```math
 \Delta\le\sum_f z_f^2/d_f .
```

Since each coefficient is at most one and the columns are nonnegative, $`P_{fu}\le m d_f`$. Cauchy–Schwarz gives $`|z_f|\le\|P_{f,\cdot}\|_{L^2(\pi)}\le m d_f`$. The last sum is at most $`m n(h)`$. Thus

```math
 n(h)\ge(\Delta/m)\|h\|_{L^2(\pi)}
       \ge\Delta^2\|h\|_{L^2(\pi)}
       \qquad(h\in V).
 \qquad (2)
```

A coefficient bound $`\|\beta\|_\infty\le C`$ instead divides the guarantee by $C$. This estimate uses the actual prefix weights in the quadratic form and the **uniform basis average** in its denominator. It needs no lower bound on the probability of a particular history.

Conversely assume $`n(h)\ge\kappa\|h\|_{L^2(\pi)}`$ throughout $V$. For any spanning basis and unit $`h\in V`$, weighted Cauchy–Schwarz gives $`\sum_f z_f^2/d_f\ge n(h)^2\ge\kappa^2`$ because $d$ is a probability law. To meet the coefficient requirement, take coordinates for the columns of $P$ in their $s$-dimensional span. Stack the coordinates as rows. When there are fewer than $2s$ histories, select all of them and use unit coordinate representations. Otherwise select $m=2s$ distinct histories maximizing the determinant of the sum $A$ of their row outer products. By [Mikhalev and Oseledets, v4, Theorem 4.2](https://arxiv.org/pdf/1502.07838v4), each outside row has a representation of squared norm at most $`s/(m+1-s)`$.

Indeed for an outside vector $x$, put $`u=x^\top A^{-1}x`$. This is the squared norm obtained with coefficients $`b^\top A^{-1}x`$ indexed by selected vectors $b$. Add $`xx^\top`$, then subtract each possible $`bb^\top`$ individually. By the determinant lemma the sum of the resulting determinant ratios to $`\det A`$ is

```math
 (1+u)\big(m-\mathrm{tr}((A+xx^\top)^{-1} A)\big)
 =(m-s)(1+u)+u\le m ,
```

where maximality bounds each ratio by one. Selected rows use their own unit coordinates. Thus (1) holds for $`\Delta=\min(\kappa^2,1/(2r))`$, without any repetitions. This is an existence argument. The learner need never enumerate histories or find this determinant maximizer.

### Operational consequence

At each independent training word take at most one fresh continuation at a predetermined cut of that word. No probability oracle or repeats at a chosen address are needed. With (1) at every cut, use (2) and zero weak spaces in `e6a4beb88`. For ordinary rank at most $r$ this gives the signed matrix product and evaluable reverse sampler with work and samples polynomial in horizon $N$, alphabet bound $q$, $`r,1/\Delta,1/\varepsilon,\log(1/\beta)`$ and input lengths at whole-word error $`\varepsilon`$ and failure probability $`\beta`$. With nonnegative cut rank at most $r$, the paid forward quantum generator uses the corresponding polynomial in $2^r$ in place of $r$, including all persistent memory. If (1) holds only at block boundaries, retain the separate interior context and third likelihood moment assumptions and costs in `71757c90d`. Single-letter blocks need only unit context width and unit moment bound.

This uses the local learner under a transferred hypothesis. The chosen-history oracle in the cited Theorem 2 would allow repeated continuation samples and cannot simply be called here.

## Stress test for plain spanning

Consider a pair of letters $`(U,F)`$ with $`0\lt p\le1/8`$. The first letter takes values $`0,1,2`$ with masses $`((1-p)/2,(1-p)/2,p)`$. The conditional probabilities of $F=1$ are

```math
 a=(p,2p,1-p).
```

Use a binary second letter or split its zero outcome equally over two labels to get full support on a common ternary alphabet. Splitting divides both the signed row and reference on those cells in the same ratio and preserves the two norms. The columns at histories zero and one span. Their uniform reference has mass $`d_1=3p/2`$. Write $`\mu=\mathbb E a_U`$ and $`\sigma^2=\mathrm{Var}(a_U)`$. Then

```math
 p/4\le p(1-p)(1-5p/2)^2\le\sigma^2
 \le\mathbb E a_U^2\le p+4p^2\le3p/2 .
```

The lower bound uses just the split on $U=2$. With the two outcomes merged back to binary, the positive eigenvalues in (1) equal those of $`D^{-1/2}P S P^\top D^{-1/2}`$. The determinant is $`\sigma^2/(d_1(1-d_1))\ge1/6`$, the trace at most $`1/(1-d_1)+(p+4p^2)/d_1\le3`$. Thus the spectral and size tests hold for $`\Delta=1/18`$. Yet the rare column needs coefficient $`(1-2p)/p`$ on history one. Repeating the two columns equally preserves the reference but the aggregate coefficient on those copies still has to equal that value. Unit Euclidean norm would require at least its square in copies.

For the centered unit column $`g=(a-\mu)/\sigma`$ the signed masses are $`(-\sigma,\sigma)`$. More generally $`h=c+eg`$ has signed mass $`z_1=c\mu+e\sigma`$ and total mass $c$. Hence $`|c|\le n(h)`$ and $`|e|\sigma\le2n(h)`$. Since $`\sigma\le1`$,

```math
 \frac{\sqrt p}{6}
 \le \min_{\substack{h\in V\\[0pt]\|h\|_2=1}} n(h)
 \le 2\sigma\lt 3\sqrt p .
 \qquad (3)
```

**One common gap fails.** Concatenate $L$ independent such pairs with $`p_j=2^{-2(j+3)}`$ for $`1\le j\le L`$, so $N=2L$. Between pairs the rank is one. Inside each pair the conditional future appends an independent probability vector to the two outcomes, and the prefix adds unrelated past letters. Choose one actual prefix ending at each of zero and one. Summing over the extra future cancels its common density in the weighted quadratic form, and the prefix inner products reduce to the pair marginal. All cuts have nonnegative rank at most two and pass the spanning-only test at $`1/18`$.

Fix accuracy $`\varepsilon=1/4`$ and use $`H=\lceil10^6 Nqr/(\kappa\varepsilon)\rceil`$ as in `e6a4beb88`. For any inverse-polynomial lower bounded $`0\lt\kappa\le1`$, eventually there exists a first $j$ with $`3\sqrt{p_j}\lt\kappa`$. Then $`\sqrt{p_j}\ge\kappa/16`$, including $j=1$. By (3) every unit direction has variation at least $`\kappa/96\gt H^{-40}`$, leaving zero weak space. But the centered direction fails the strong bound. Thus even a common polynomial strong and negligible weak split cannot be inferred from plain spanning. Grouping the independent pairs as blocks restores rank-one boundaries and uses a three-state context remembering the first letter, with exact block law and moment one. This example only excludes the proposed inference at the specified cuts.

**Noisy parity control.** In the finite probability model of [COLT Proposition 17](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=25) take all positions in the parity, so the word has uniform density multiplied by $`1+\theta\chi`$ with $`0\lt\theta\lt1`$ and $`\chi`$ its sign product. At every interior cut the prefix sign $b$ is fair. Take both signs for the basis, yielding uniform $d$ and unit representations. For $`h=c+eb`$, the signed future density relative to $d$ is $`c+\theta e`$ times the constant one on positive suffix signs and $`c-\theta e`$ on negative signs. The quadratic form and variation are

```math
 c^2+\theta^2 e^2,\qquad \max(|c|,\theta|e|).
```

Thus the eigenvalues are $`1,\theta^2`$ and the minimum unit variation is $`\theta/\sqrt{1+\theta^2}`$. At $`\theta=2^{-N}`$ the weak split succeeds for fixed accuracy and large $N$ by keeping constants and discarding the sign. Yet any basis average is at least $`1-\theta`$ times uniform, so the sign Rayleigh quotient is at most $`\theta^2/(1-\theta)`$. The weak variant therefore covers laws beyond inverse-polynomial bounded fidelity.

## Handoff and verification

Before transfer RANK was testing a supplied likelihood reference by a projected gradient and asked if fidelity alone prevents small modes at block boundaries. RANK accepted the COLT equivalence for `71757c90d` and the warning about dropping the coefficient bound. This leaves the supplied reference investigation separate. The [earlier local access comparison](../information-dec20/i20-rank-samples.md) and [affinity comparison](../information-dec20/i20-synth-affinity.md) used different observations or target estimates. The archive search for fidelity and rectangular maximum volume supplied no closer variation result. For comparison [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) address chosen histories. The evidence here concerns the implication to the existing sibling learner. General learning without a gap or interior reference remains open. Independent review and literature priority are open.

[Exact checks](j20-synth-fidelity.py) use 60 rational tables, 292 leverage tests, 1908 signed directions, 256 rare scales, 241 common gap choices and 1176 parity tests. [Lean](j20-synth-fidelity.lean) checks the coefficient envelope, finite variation transfer given the envelope on signed masses and spectral bound, and the last scalar exchange estimate. Lean 4.19.0 with Mathlib `c44e0c8ee` reports only `propext`, `Classical.choice` and `Quot.sound`. The spectral argument, matrix selection, examples and learner composition are by hand.

```sh
f=metrics/information-dec20b/j20-synth-fidelity
python3.13 -B "$f.py"
p="$PWD/$f.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs "$f.md"
node --test graph/test_markdown_math.cjs
```
