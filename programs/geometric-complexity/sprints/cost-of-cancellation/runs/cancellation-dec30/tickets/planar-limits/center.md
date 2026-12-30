# Retaining one list of row factors across sectors

The [sector sums](sharing.md) require actual off-sector support values. There is a different use of the original inequalities. It keeps exact **differences between columns** on the other sectors, with room to raise all entries in a block together. This step has no angular or radial margin hypothesis.

Use the simultaneous subsequence, sector labels $`J_s`$ and translated limits $`q_j^s`$ of [the extraction](sectors.md). A block $s$ consists of the columns $`c=(x,j)\in X\times J_s`$. Write $`b_{sc}=x+q_j^s`$. Designate a patch $u$ and any price $w$ in its closure. There are fixed nonnegative columns $`G_{sc}`$ independent of this choice. For each such choice there is a single nonnegative row $F(w)$ serving every block, with heights $`H_s(w)`$ that may also depend on the designation,

```math
 \begin{aligned}
 F(w)\cdot G_{sc}&=H_s(w)-w\cdot b_{sc} &&(\text{all }s,c),\\[0pt]
 H_s(w)&\ge h_{Q_s}(w) &&(\text{all }s),\\[0pt]
 H_u(w)&=h_{Q_u}(w) &&(\text{designated patch}).
 \end{aligned}                                                        \qquad (16)
```

There may be more than one available row at a boundary price. A construction using (16) must specify which one it uses.

## A bound measured on the one input factorization

On menu $m$ normalize each factor coordinate $i$ by dividing its row entries by their maximum and multiplying its columns by that maximum, using zero for unused coordinates. Call the resulting row $`f_m(w)`$ and the column entries $`g_{msic}`$. **In each column block**, subtract the minimum over $c$ separately for every $i$. Write

```math
 a_{msic}=g_{msic}-\min_{c'}g_{msic'},\qquad
 v_{msi}=\max_c a_{msic}.
```

Pass to a common subsequence with each $`v_{msi}`$ bounded or tending to infinity. Let $`I_s`$ be the set tending to infinity, $`e_s=|I_s|`$. In the real space of vectors indexed by the columns of $s$, subtract the entry at one fixed reference column from the entire vector. Denote this linear map by $`\Delta_s`$. Let $`l_s`$ be the eventual dimension, on a subsequence, of

```math
 V_{ms}=\mathrm{span}\{\Delta_s a_{msi}:i\in I_s\}.
```

Then the designated-row version of (16) holds at width

```math
 R\le r+\sum_s(e_s+2l_s)\le r+3\sum_s e_s .                           \qquad (17)
```

Only the oscillation within a block counts. A coordinate may diverge uniformly throughout that block without any extra charge.

**Proof.** For $`i\notin I_s`$ take limits of the vectors $`a_{msi}`$, placing them in their original positions among $r$ common coordinates. Put zero there on blocks where $`i\in I_s`$. For each $`i\in I_s`$ add a coordinate used only on block $s$, with column vector the limit of $`a_{msi}/v_{msi}`$. Discard any initial zero denominators. Choose a convergent subsequence of orthonormal frames of each $`V_{ms}`$, giving a limit space $`V_s`$ of dimension $`l_s`$. All these choices are simultaneous.

Take $w$ strict for the designated block $s$ and menu rows $`w_m\to w`$. Take limits of the common rows $`f_m(w_m)`$ in the unit box. At $s$ a kept point eventually wins. The entry of a zero-word winning column is zero, so subtracting the coordinate minima in this block leaves every dot product unchanged by nonnegativity. Moreover $`f_{mi}(w_m)v_{msi}`$ is uniformly bounded by the within-block entry bound of the extraction. Take simultaneous limits of these products on $`I_s`$ as the extra local row entries. This gives the required exact entries on $s$.

Now fix another block $t$. After applying $`\Delta_t`$, the desired column list at $w$ is independent of its height. Subtract the contribution of the common coordinates already chosen. This remainder belongs to $`V_t`$. Indeed before taking limits the actual remainder at $`w_m`$ was

```math
 \sum_{i\in I_t} f_{mi}(w_m)\,\Delta_t a_{mti}\in V_{mt}.
```

It converges because the total differences equal the differences of the negative evaluations of the word and centered label, and the common contribution converges. No individual summand bound is needed. Convergence of frames proves membership of the limit. This use of **other sectors' losing columns on the very same rows** is essential.

For each vector $v$ of the fixed orthonormal basis of $`V_t`$, include the two nonnegative column lists $\mathbf1+v$ and $\mathbf1-v$, zero off the block. Their differences under $`\Delta_t`$ are $v$ and $-v$ since the reference coordinate of $v$ vanishes. Use the positive and negative parts of the corresponding expansion coefficient as row entries. Set the local $`I_t`$ entries to zero. At the designated block set these signed-pair entries to zero. We now have the exact differences on every block. This determines an additive height per block. Its inequality in (16) follows from nonnegativity at $x=0$ for every label. Each row is bounded uniformly at fixed size because the remainder has bounded norm. Taking limits from the designated strict patch gives a row at every boundary price, proving (17).

For polytopal $W$ the designated rows can be made continuous and piecewise affine **within each closed patch** by vertex interpolation on a compatible triangulation where its own support is affine. Heights interpolate with the rows. Across distinct patches there is no requirement of continuity of these preliminary choices.

**What the test does not charge.** The $`e_s`$ are observations on one sequence of factorizations. They are invariant under inverse scalar rescalings of individual factors. They can change under other redesigns. The [maximum construction](maximum.md) explains how to use this weaker data without separately paying for all the local lifts.
