# Necessary packing at the fixed leading value

LIFT · candidate consequence of [the fractional description](partitions.md)

Suppose along a subsequence there are laws in the unrestricted ball with $`b_n^2V(Q)\to7/150`$. All limits below are along it. Write $`\alpha=14/75`$, so $`V(Q)/T\to\alpha`$. Then there exist strict quadratic threshold sets $`S_j`$ on $C$ with positive real multiplicities $`\lambda_j`$, and numbers $`\delta_n\downarrow0`$ such that

```math
\begin{aligned}
 &\sum_j\lambda_j=(\alpha+o(1))T,\qquad |S_j|=(1+o(1))N \quad\text{uniformly in }j,\\[0pt]
 &S_j\subseteq\{z\in C:Q_z\gt(1-\delta_n)h\},\\[0pt]
 &p_z=\sum_{j:z\in S_j}\lambda_j,\qquad
   \frac1m\sum_{z\in C}(p_z-1)_+=o(1),\\[0pt]
 &\frac1m|\{z\in C:p_z=0\}|\ge 4/225-o(1).
\end{aligned}\qquad (15)
```

In fact $`p_z\le1`$ wherever $`Q_z\le2(1-\delta_n)h`$. These requirements are simultaneous for one law. They would fail to constrain separate bad laws chosen for different scores.

## Proof

Take lists from (13) with cost $`k=(\alpha+o(1))T`$ and leakage $`l=o(h)`$. Such lists follow by choosing the leakage accuracy individually for each finite $n$ and the cost within $o(1)$ of the limit. For a weighted label let

```math
 a_j=\frac{\sum_{z\in C}\min(u_j(z),h)}{hN},\quad
 b_j=\frac{u_j(C^c)}{hN},\quad e_j=a_j-b_j\le1.
```

By (11), subadditivity on positive words and the possible extra miss mass at zero words,

```math
 (2H-1-2\epsilon)\le\Phi_h(Q)
 \le hN\sum_j\lambda_j e_j+l
 \le hNk+l=(2H-1-2\epsilon)+o(1).
 \qquad (16)
```

Let $`d_-=\sum_{z\in C}(h-Q_z)_+`$, $`d_+=\sum_{z\in C}(Q_z-h)_+`$. Since $`\Phi_h(Q)=2H-1-2d_-+d_+`$ and $`d_-\le\epsilon`$, we have $`d_-=\epsilon+o(1)`$ and $`d_+=o(1)`$. Also $`\sum_j\lambda_j(1-e_j)=o(T)`$.

Discard a set of indices of total multiplicity $`o(T)`$ so that $`1-e_j=o(1)`$ uniformly on the rest, by taking a tolerance tending to zero slowly. From the unprojected bound of [equation (5)](projection.md), with no hits removed, $`a_j^2-b_j^2\le1+2a_j/N`$. Thus $`a_j=1+o(1)`$ and $`b_j=o(1)`$ uniformly. For instance $`a_j\le3`$ eventually by $`e_j\gt1/2`$, and $`e_j^2+2e_j b_j\le1+6/N`$.

Choose $`0\lt\delta=\delta_n\lt1/2`$ tending to zero slowly enough that $`1-e_j=o(\delta)`$ on retained indices. The same receiving inequality at cap $`(1-\delta)h`$ implies

```math
 \delta\sum_{\substack{z\in C\\ u_j(z)\le(1-\delta)h}}u_j(z)
 \le \left[(1-\delta)(1-e_j)+\delta b_j\right] hN . \qquad (17)
```

Indeed subtract $`(1-\delta)\Phi_h(u_j)`$ from $`\Phi_{(1-\delta)h}(u_j)`$. The contribution of small hits is exactly the left side, larger hits contribute nonnegatively, and misses subtract $`\delta b_j hN`$.

So the capped hit mass on $`S_j=\{z\in C:u_j(z)\gt(1-\delta)h\}`$ is $`(1+o(1))hN`$. Each contributes between $`(1-\delta)h`$ and $h$, proving the uniform size estimate. These sets are strict quadratic threshold sets even for limits. On the finite cube choose an intermediate threshold strictly between the cutoff and the least larger value, then approximate the label by a finite one and take logs.

If a set touches a zero word of $Q$, discard the corresponding index. This costs at most $`l/((1-\delta)h)=o(1)`$ in multiplicity. All remaining sets satisfy the containment in (15) by (12). At each positive word the expected number of parts strictly larger than $`(1-\delta)h`$ in (11) is at most one if $`Q_z\le2(1-\delta)h`$. In general $`(1-\delta)hp_z\le Q_z`$. Summing positive excesses over one yields at most $`(d_++\delta H)/((1-\delta)h)=o(m)`$.

Finally all heavy words used by the sets lose at most $`\delta h`$ each. Since even an unused word loses at most $h$, the unused fraction is at least $`d_-/H-\delta=4/225-o(1)`$. This proves (15).

**Additional structure.** The uniform distribution on each retained $`S_j`$ projects to within $`o(1)`$ of uniform on every quotient of fixed size from (5). The normalized capped hits have this property there. Equation (17) and the range of the remaining hit sizes change them by $`o(1)`$ in sum norm after normalization. This conclusion concerns each set individually and does not assume coordinates shared across labels are independent.

Condition (15) is necessary. A packing of arbitrary thresholds alone would leave (11) unproved, including how the remaining heavy mass is paired with the three other cells.
