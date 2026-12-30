# A stronger test for collective relations

Keep the spaces and notation of [the signed grouping construction](grouping.md) at `64f7d86e8c549c8a42333285ed839d759d1efa3b`. For this argument assume the actual [local identity (1)](projection.md) at `34fd785db83bce02e5008f3dd79dd7ec5a45d19c` with $`h=\dim H\le d/8`$. No deletions are required. Put $`\phi(t)=t\log_2(2e/t)`$ with $`\phi(0)=0`$. Write $`H_2`$ for binary entropy in bits. Then

```math
 d-2h\le m k+\sum_g\rho_g n_g+
          2(k+1)\sum_g H_2(\rho_g)\sum_{i\in I_g}\phi(\beta_i).          \qquad (23)
```

In particular take $`s\le C_0 m^{3/2}`$. Suppose every slot participates in at most $L$ groups, and every incident group has $`\rho_g\le K\alpha_i`$, with fixed $`C_0,L,K`$. On **each** bank with such a grouping, (1) requires

```math
                              k=\Omega(m/\log^2 m).                    \qquad (24)
```

This improves the obstruction from (18) at the sampled cost. The direct construction there gives actual signed groups without a decoder. Here the extra conclusion uses the decoder to control ranks of sums of group images.

## Proof

Use the candidate restrictions to $`R^*`$ from §2 of the signed grouping construction. This time choose one basis of $`R^*`$ by greedily keeping the independent candidates in order of increasing

```math
                           c_g=\sum_{i\in I_g}\phi(\beta_i).
```

These candidates span since the restriction to a subspace is surjective. Let $T$ be the resulting lift. For every functional $`v\in E_g^*`$, replace it by $`v-TDv`$ and extend to a genuine word functional as before. It touches only $g$ and at most $k$ groups of price at most $`c_g`$ by the greedy ordering. Let $`S_g`$ denote the image of this corrected family on the left word map, taking all $v$ in the group. Write $V$ for the right vector space of dimension $m$ and

```math
                        r(S)=\dim\pi(S\otimes V).
```

Call a group good if some $`z\in S_g`$ has $`r(\mathbb R z)\ge m/2`$. As in [the original contraction argument (25)](../mf-one-product/groups.md#2-signed-combinations-and-the-dimension-loss) at `1f1a29160dd6f9fb59dd035f0c892c8b06ea1cc0`, we have

```math
                       m/2\le(k+1)c_g \quad\text{for good }g.          \qquad (25)
```

Indeed applying the functional on the left gives an affine image of $y$ generated on the right by the touched factors. Its rank is bounded by their total $`\phi`$ cost. To recall the entropy proof, the support pattern costs at most the sum of the binary entropies. Given the pattern, a rank $j$ affine map lying in the span of $b$ active vectors allows at most $`2^{m-j+b}`$ words by pivot coordinates. Use $`H_2(t)+t\le\phi(t)`$.

The span $B$ of the other spaces and the vectors tensoring $V$ into $H$ satisfies $`r(B)\le h`$. Choose a basis from this union. Each basis vector loses at least half its $m$ tensor directions. The losses are independent in $H$, and the rank of their combined image is at most the total lost.

For any collection $J$ of good groups we have the sharper rank estimate

```math
              r\left(\sum_{g\in J}S_g\right)\le
                           \sum_{g\in J}n_g+mk .                        \qquad (26)
```

Indeed, in the direct sum of their dual spaces, the kernel of restriction $D$ has codimension at most $k$. On that kernel no correction occurs. Each such functional touches only the indicated slots. Its image on the word map, tensored with every right vector and projected, lies in their output span by (1). The remaining at most $k$ basis directions can supply at most $mk$ additional dimensions altogether. This counts the whole pattern's corrections once.

For each $x$ take the pattern $J$ of good groups with nonzero evaluation. The corrected evaluations sum on the factor spaces to actual evaluation by (19). The extension error on $`p(x)`$ tensors into $H$ by (1). Thus all word images for this pattern belong to $`B+\sum_{g\in J}S_g`$. Its dimension times $m$ is at most $`2h+mk+\sum_{g\in J}n_g`$ by (26) and the kernel bound. Count the words in this space by pivot coordinates, add the entropy of the pattern, multiply by $m$ and use (25). This proves (23).

For (24), first remove slots with $`\alpha_i+\beta_i\gt 16C_0/\sqrt m`$ by projecting out their output span. There are at most $d/16$ such slots. The retained groups may keep their original spaces, omitting empty groups. The relation dimension cannot increase. Use (23) with $`h\le3d/16`$, for which its proof is unchanged. On each remaining incidence,

```math
         H_2(\rho_g)\phi(\beta_i)
                =O_{C_0,K}\left((\alpha_i+\beta_i)\log^2 m/\sqrt m\right).
```

For example $`\phi(t)/\sqrt t`$ is increasing up to $1/2$. Bound both arguments by $`16C_0\max(1,K)/\sqrt m`$, use $`\rho_g\le K\alpha_i`$ and apply the arithmetic-geometric mean inequality. Therefore the first support sum in (23) is $`O(m^{3/2})`$ and the unmultiplied entropy sum is $`O(m\log^2 m)`$. This proves (24).
