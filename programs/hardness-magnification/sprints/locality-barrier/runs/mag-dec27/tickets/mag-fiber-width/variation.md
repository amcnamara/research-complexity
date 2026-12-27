# It suffices to distinguish a typical single collision

**Density · consequence of (25)–(26).** Let $U$ be uniform on $`m=2^w`$ words from $`Q=m^2`$ possible labels. Let $D$ require distinctness and $`D^{(1)}`$ require exactly one equal pair. Use an arbitrary fixed seed. Give the observer an adaptive affine prefix of depth $`h\le m^{1-\zeta}`$ for fixed $`\zeta\gt0`$. At each leaf let it additionally see at most $B_0$ bits, each computed by its own adaptive tree of $`r=m^{o(1)}`$ affine tests. The choices of trees and a center for these bits may depend on the prefix. Let $Y$ include the prefix and all these bits. Let $S$ be the number of disagreements with the selected center.

Suppose $`B_0\le m^{2-\varepsilon}`$ with fixed $`\varepsilon\gt0`$, and suppose [the truncated moment condition](thinning.md) (24) holds on all uniform distinct inputs. Then

```math
\boxed{\quad
\left\|\mathcal L(Y\mid D)-\mathcal L(Y\mid D^{(1)})\right\|_{\mathrm{TV}}=o(1).
\quad}\qquad (28)
```

There is no decoder or image assumption in (28). In particular a constant advantage against a **uniform** single collision suffices for a width lower bound. A single designated exceptional pair can always be read cheaply, as in [the first test](paths.md).

## Weight the cells of the adaptive partition

Write $`P=\binom m2`$ and choose $e$ uniformly among pairs. Write $`V_e`$ for $U$ conditioned on equality on $e$ and $`D_e`$ for the lists whose only collision is $e$. Define the finite measure $`\nu_*`$ by sampling $e$ and then $`V_e`$, retaining only $`D_e`$. Its list marginal is proportional to $`U\mid D^{(1)}`$ because every such list has exactly one contributing pair. Its total mass is the distinctness probability for $`m-1`$ words, hence

```math
\nu_*(1)=\rho\,U(D),\qquad
\rho=(1-(m-1)/Q)^{-1}.
```

Use any partition refining the prefix with the following properties for each cell $C$. At most $`l=o(m)`$ positions have been fixed to labels, with complement $I_C$. Each pair in $I_C$ is uniform independent conditional on $C$. For that pair $`V_e(C)=U(C)`$. Summing over these pairs and subtracting from the total probability **before** retaining $`D_e`$ shows that the planted mass of $`e\not\subseteq I_C`$ is at most

```math
\sum_C U(C)\left(1-\binom{|I_C|}2/P\right)=O(l/m).
```

This also bounds the retained mass there. Cells with any repetition among their fixed labels contribute nothing to distinctness or to retained plantings inside $I_C$. Otherwise write $`u_C`$ for conditional uniform measure and $`\nu_C`$ for the retained planting inside $I_C$, as in (20). In the comparison with $`\rho U`$ restricted to $D$, the contribution of $`\nu_C`$ is weighted by $`U(C)\binom{|I_C|}2/P`$. Replacing this by $`U(C)`$ costs $`O(l/m)`$ in total. This handles adaptive choices of the fixed positions.

## Use the sparse moment only where it holds

Use the partition before (25), including the cells with repeated fixed labels until the preceding subtraction is done. The rank proof still works with the present $r$, by taking $`B=(2kr+1)(2J+2)`$, $`J=10w`$, $`l=Bh=o(m)`$ and $`\Delta=m^{-2+o(1)}`$. Use $`r\ge1`$ without loss. Call a cell typical if

```math
\mathbb E_{u_C}[\mathbf1_D A_{2k}(S)]\le e^{\sqrt k}M .
```

Here $M$ is the expectation in (24). The total original probability of atypical cells is at most $`e^{-\sqrt k}`$ by Markov. On the typical cells the displayed upper bound is $`\exp(o(k))`$, uniformly. The proof of (25) and (26) through the polynomial comparison therefore applies uniformly, with $`B_0`$ replacing the number of representatives. It gives

```math
\left|\nu_C[g;G]-\rho\,\mathbb E_{u_C}[\mathbf1_D g]\right|=o(1)
```

for every statistic $g$ of the observed bits in $`[0,1]`$. No lower bound on success on the cell was needed for those steps. To remove $G$, use the same first-transition argument as in (25) starting with the empty set. The loss is at most $`2B_0\Delta\sum_{|T|\lt k}p_T=o(1)`$ by (24) on this cell. Average with the weights above, bound the integrals trivially on the atypical cells and divide by $`\rho U(D)\ge1/2`$. Taking the supremum over events of $Y$ proves (28).

## Recombining a small number of outputs

In the ticket the affine outputs have rank at most $`w^4+2`$ at a seed with accepted mass at least a quarter. They can be supplied in the prefix. One can use (28) for **new** bits each reading $`m^{o(1)}`$ original representatives adaptively, since each such bit still has affine depth $`m^{o(1)}`$. If at most $`Wm^{o(1)}`$ new bits have (24) and distinguish the two laws with constant advantage, then $`W\ge m^{2-o(1)}`$. Shared functions and complement copies are counted once before this comparison. The extra processing is an inference about a map and need not be built into the original encoding.

This is a weaker demand on a projected decoder than preserving every collision. For example in [the indispensable flag test](essential.md), keep just the ordinary flags. With independent directions their expected $`2^S`$ on each fixed distinct input, averaged over seeds, is at most $e$ by the binomial calculation. Hence some seeds have bounded moment over distinct inputs. At every seed the double-hit test on these flags alone rejects a fraction at least $`1-M_{\mathrm{special}}/P=1-o(1)`$ of uniform unique collisions and accepts every distinct list. Here $`M_{\mathrm{special}}=2^{\lfloor3w/2\rfloor}`$ counts special pairs. Thus (28) recovers the exponent in that example, despite (27).

The [masking test](masking.md) explains why it matters whether combinations of the original bits are allowed. A proof for arbitrary maps still needs to produce such a statistic, or replace the moment hypothesis.
