# When deleting cross interactions in a restriction is enough

DEPEND · `cr-two-marks` · hand proof. Use the [two separate tilts and one-sided clipping (1)–(2)](counts.md) at `332d02e3e0857b3c96ee097344009e6690e6cab2`. All restrictions in this proof are taken under the fair reference. The proposals are still normalized on entire words, with one label for both blocks.

## A descending set of pairs

Take two independent strings of $r$ and $s$ fair signs and prescribe either value of each block parity. Let $u,v$ be arbitrary quadratic scores in the respective blocks and $`S=\{u(x)+v(y)\gt t\}`$. Write $E$ for the event that both prescribed parities hold. The joint imbalance satisfies

```math
 A(S\cap E)-A(S\setminus E)\le b_r b_s. \qquad (3)
```

Here $`b_r=2^{-r}\binom r{\lfloor r/2\rfloor}`$, including $`b_0=1`$. Sort each list by decreasing score. Refine ties by adding an arbitrarily small generic linear field to each score, first adjusting the threshold to create a strict margin on the finite set. The indicator of $S$ is decreasing in both list indices. By [the one-block parity estimate](../cr-reuse/reuse.md#how-to-compute-a-threshold-bound), each prefix in the first ordering contains at most half the prefix size plus $`2^r b_r/2`$ desired signs. This uses the event discrepancy version of [Aspnes, Beigel, Furst and Rudich, Theorem 3.1](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf).

Thus against any nonnegative decreasing sequence the indicator of a desired sign has sum at most that of $`(1+a_i)/2`$ with the same weights, where $`a_i`$ is one on the first $`2^r b_r`$ indices and zero thereafter. Decompose the weights into nonnegative multiples of prefix indicators. Use the analogous majorant $`(1+c_j)/2`$ for the second list. Replace the first indicator in each column, then the second in each row. This gives

```math
 2 A(S\cap E)-A(S)\le
 2^{-r-s}\sum_{(i,j)\in S}\left(\frac{(1+a_i)(1+c_j)}{2}-1\right)
 \le 2^{-r-s}\sum_{i,j}a_i c_j=b_r b_s.
```

The second inequality is pointwise for binary $`a_i,c_j`$. The corner is charged just once. Both uses of the prefix bound concern the same threshold set.

## Component-dependent restrictions

For every competing component suppose there exist $r$ variable sites of the first block and $s$ of the second with **no interactions between the two chosen subsets**. They may differ from label to label. All other fields and interactions, including arbitrary interactions within the two subsets, are allowed. Conditioning on the complement gives precisely the additive score above and two prescribed parity bits, whatever the fixed signs. Integrate (3) and apply [clipping (2)](counts.md#an-imbalance-test). For possibly different sizes $`r_\ell,s_\ell`$,

```math
 \sum_{\ell=1}^K b_{r_\ell} b_{s_\ell}\ge 7/150
```

at TV $`1/100`$. Indeed $`(1/8-2/100)/(9/4)=7/150`$. Thus the price is $`\Theta(n)`$ when both sizes are at least a fixed positive fraction of $n$ for every label, even if the union of the cross graphs is complete. For example, bounded average cross degree yields such subsets. Keep a sufficiently small constant fraction of first-block sites of smallest cross degree. Their union of neighbors covers at most half the second block.

This tolerates weak dense perturbations on the retained subsets. If in each label the sum of the absolute omitted cross coefficients is at most $`\eta`$, deleting those terms changes the component likelihood ratio by factors between $`e^{-2\eta}`$ and $`e^{2\eta}`$, including the normalizer. This changes the whole mixture by TV at most $`(e^{2\eta}-1)/2`$. Use the same lower bound with the enlarged error, which is still useful whenever $`1/100+(e^{2\eta}-1)/2\lt1/16`$. The one-sided bound also extends to limits of such lists.

This proof leaves open competitors with strong, dense cross interactions on all large restrictions. A different row order for each choice of the other word can defeat the descending-set premise. There is no componentwise error guarantee after conditioning, and none is needed here.
