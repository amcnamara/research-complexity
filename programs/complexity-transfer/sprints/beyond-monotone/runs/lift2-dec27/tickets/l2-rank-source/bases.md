# A stronger bound for the very same published columns

**HOST · compare · conditional deduction.** For the binary expansions used in [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, v1, Lemma 4.13, Corollary 4.15 and Theorem 4.16](https://arxiv.org/pdf/2512.19515v1#page=28), take field dimension $n$, evaluation length $`m\gt n`$, extension degree $`b=\lceil\log_2 m\rceil`$, $`r=bn`$ rows and $`p=bm`$ independently selectable columns. As $`\min(n,m/n)`$ grows, the cost in the [full-row-rank model](rank.md) satisfies

```math
 \log_2 D=\Omega(\min(n,m/n)),\qquad
 N=O(mb^3).
 \qquad (1)
```

The lower bound here is a deduction from a later compression lemma and an older rounding argument. The matrix at the specific length of Theorem 4.16 already beats the cube root of the charged network size with this deduction. The proof works for any fixed choice of distinct evaluation points and symbol basis. We may choose any basis for the rows of the same code when realizing the network.

## Sample an entire basis with small containment probabilities

More generally, let a binary matrix of rank $r$ have $q$ pairwise disjoint column bases and every set of at most $t$ columns independent. For any integer $`w\ge2`$ with

```math
 t\ge404w,\qquad q\ge 2^{42}w ,
 \qquad (2)
```

its monotone full-rank price exceeds $`2^w`$. The geometric input for the positive test is the base packing alone. Form the average $x$ of the $q$ incidence vectors of the bases. [Chekuri, Vondrák and Zenklusen, v2, Theorem 1.1 and Sections 3–4](https://arxiv.org/pdf/0909.4348v2#page=4) give a random basis $Y$ with

```math
 \Pr[S\subseteq Y]\le \prod_{j\in S} x_j\le q^{-|S|}
 \quad\text{for every set of labelled columns } S .
 \qquad (3)
```

Choosing just one original basis uniformly need not work. Two columns in that basis would be selected together with probability $`1/q`$.

Here is the swap rounding argument specialized to this setting. Merge any two current bases $U,V$ of positive weights $a,c$. For $`u\in U\setminus V`$, expand $u$ in $V$. Some $`v\in V\setminus U`$ used with nonzero coefficient lies outside the span of $`U\setminus\{u\}`$, since $u$ does. Thus both single exchanges preserve a basis. With probability $`c/(a+c)`$ replace $u$ by $v$ in $U$. Otherwise replace $v$ by $u$ in $V$. Each step reduces the difference until the bases coincide, when their weights add. Repeat to one basis. At each step the current weighted vector changes by a conditionally mean-zero multiple of $`e_u-e_v`$. The product of its coordinates in $S$ is affine along this line or has nonpositive quadratic coefficient, so its conditional mean cannot increase. Its final value is the containment indicator, proving (3).

For $Z$ use the zero indicators of a uniform row combination, including the zero combination. They are unbiased and $t$-wise independent, and full rank occurs with probability $`2^{-r}`$. Use [Sheshadri, v2, Lemma 14](https://arxiv.org/pdf/2608.07611v2#page=24) and the [exact output argument](rank.md#a-full-rank-version-of-the-gate-argument). At each gate the loss sum now has $`R/q\le 2^{-17}`$ in place of $`Rh/p`$, where $`R=2^{25}w`$. The gain estimate is unchanged. All samples of $Y$ have rank $r$, and $`r\ge404w`$ follows from independence and the number of columns. This proves the lower bound under (2). No linear-size implementation is presumed for a general matrix.

## Apply the argument before choosing a host

The evaluations on **any** $n$ symbols determine the polynomial of degree less than $n$, by interpolation. After expanding input coefficients and output symbols over the binary field this remains a bijective linear map. Consequently the $`bn`$ columns in these blocks form a binary basis. Group the $m$ blocks into $`q=\lfloor m/n\rfloor`$ disjoint bases, ignoring any leftover blocks for the positive distribution. Any set of at most $n$ individual columns belongs to at most $n$ blocks, which can be completed to a basis of whole blocks. Thus $`t=n`$ works. Take $`w=\lfloor\min(n/404,q/2^{42})\rfloor`$. This proves the first part of (1) with the original columns. It avoids paying for the worst binary weight of a field codeword in the positive distribution.

For the wire estimate I use the [supervisor's basis choice and cost](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#a-small-enough-network-for-the-hard-matrix), based on [Lin, Chung and Han, v2, Sections II–III](https://arxiv.org/pdf/1404.3458v2#page=2). On nested binary subspaces $`V_j`$ of dimensions $j$ in the field, the monic polynomial with roots $`V_j`$ is additive. Indeed $`S_0(X)=X`$, and adjoining $a$ to the subspace gives $`S_{j+1}=S_j^2+S_j(a)S_j`$. Use products of the $`S_j`$ selected by the bits of an index as the polynomial basis. The first $n$ products are monic of successive degrees zero through $`n-1`$. This invertible row change preserves the rank of every subset, with no change of the output bit coordinates.

Pad by zeros to $`2^b\lt 2m`$ coefficients. On each coset of dimension $j$, split the coefficient list for $`f_0+S_{j-1}f_1`$ at its midpoint. On each child coset the factor $`S_{j-1}`$ is constant, so combine corresponding coefficients by one scalar multiplication and addition and recurse to the leaves. Keep the required evaluations. There are $`O(mb)`$ such field operations. Multiplication by a fixed scalar in the chosen binary basis uses a fixed $`b\times b`$ binary matrix with at most $`b^2`$ input incidences. Binary XOR trees and copy trees cost $`O(b^2)`$ sites and wires per operation including all uses. Sources, terminals, branches and subdivisions to a simple subcubic network fit in $`O(mb^3)`$. This proves the second part of (1). The field constants are chosen when fixing the linear network. The general circuit upper bound for testing rank gives no such encoding price by itself.

## Two choices from the published construction

* At the **exact Theorem 4.16** length $`m=\lceil n^{3/2}(\log_2 n)^2\rceil`$, one can take $`w=\Theta(\sqrt n(\log n)^2)`$. Then $`p=\Theta(n^{3/2}(\log n)^3)`$, $`N=O(n^{3/2}(\log n)^5)=O(w^3/\log w)`$. Thus $`\log_2 D=\Omega((N\log N)^{1/3})`$. Even allowing a logarithmic loss for placement, the required order per copy is $`O(w^3)`$.
* At $`m=n^2`$ in **Corollary 4.15**, $`w=\Theta(n)`$, $`p=\Theta(n^2\log n)`$ and $`N=O(w^2(\log w)^3)`$. Thus $`\log_2 D=\Omega(\sqrt N/(\log N)^{3/2})`$. This changes the evaluated length. Both cases use $`p\le N`$ and $`\log N=\Theta(\log n)`$. Neither changes the host.

## Recovering the earlier exponent independently

[Sheshadri v2, p. 8 and reference 19](https://arxiv.org/pdf/2608.07611v2#page=8) records an earlier full-rank exponent of order $`p^{2/5}/(\log p)^{13/5}`$ and references a working draft dated 14 December 2026. I could verify the rate from public ingredients as follows. This calculation makes no assumption about the matrix or wire count in that draft.

Here is a one-layer-at-a-time alternative to Lemma 14. Keep the same output test with positive probability of full rank at least one half, positive containment bounded by $`q^{-|S|}`$, and unbiased $`2w`$-wise independent $Z$ of full-rank probability $`2^{-r}`$ with $`r\ge2w`$. Suppose for every $`1\le i\le2w`$ any family of more than $`R^i`$ distinct $i$-sets has a subfamily of at least two sets whose residuals after removing their common intersection miss $Z$ jointly with probability at most $`p^{-4w}`$. Assume $`8R\le q\le p`$.

At each gate combine width less than $w$ DNFs. While a layer exceeds its threshold, replace such a subfamily by the intersection. Each replacement removes at least one term on balance and never creates a loss. A gain requires a joint miss of the residuals. At most $`p^{2w+1}`$ replacements per gate suffice since there were at most that many distinct terms initially. Discard terms of width at least $w$ at the end of the gate. The probability of a local loss is at most $`\sum_{i=w}^{2w}(R/q)^i\le2(R/q)^w`$. With at most $`(q/(4R))^w`$ gates, total losses have probability at most $`2/4^w`$ and total gains have probability at most $`p^{1-w}`$. The final DNF has a term but accepts $Z$ with probability at most $`2^{-r}+p^{1-w}\lt2^{1-w}`$ for large $w,p$. This contradiction gives $`D\gt(q/(4R))^w`$. This argument is the sunflower approximation method in the particular range needed here.

For large $n$, take $`m=\lceil C n^{5/2}(\log n)^3\rceil`$, $`K=\lfloor n/2\rfloor`$ and $`w=\lfloor K/\log_2 p\rfloor`$. [Sheshadri v2, Appendix A, Theorem 20 and the proof of Corollary 21, p. 36](https://arxiv.org/pdf/2608.07611v2#page=36) apply to all layers through $`2w\le K`$, since $`2K\le n`$. They give $`R=256K^{3/2}(\ln K)^3`$ and joint miss at most $`2^{-8K}\le p^{-4w}`$. Specifically, maximize $`R^{|S|}`$ times the number of terms containing $S$. The value exceeds $`R^i`$, so $S$ is proper in at least two such terms. Their uniform residual law has containment probabilities at most $`R^{-|T|}`$ for each residual test set $T$, by maximality. This is the law to which Theorem 20 applies. The positive test (3) gives $`q=\lfloor m/n\rfloor\ge8R`$ for sufficiently large constant $C$. We obtain

```math
\begin{aligned}
 w&=\Theta(n/\log n),\qquad p=\Theta(n^{5/2}(\log n)^4),\\[0pt]
 N&=O(n^{5/2}(\log n)^6),\\[0pt]
 \log_2 D&=\Omega\left(\frac{p^{2/5}}{(\log p)^{13/5}}\right),\\[0pt]
 \log_2 D&=\Omega\left(\frac{N^{2/5}}{(\log N)^{17/5}}\right).
\end{aligned}
```

The two estimates refer to the same chosen representative and use an upper bound on its network cost. This reconstruction already beats the cube root after charging wires, independently of the stronger simultaneous compression argument in (1).
