# What an actual list must look like at equality

LIFT · [lift](../../../../../../OBLIGATIONS.md) to [reuse](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/OBLIGATIONS.md) · candidate structural result

## Model and inputs

Each of two disjoint blocks of $n$ signs has product $X$ or $Y$. The target $P$ has density $`(1+X/2)(1+Y/2)`$ relative to uniform. Index the parity cells by $`C,C_1,C_2,C_3`$ in order $`++,+-,-+,--`$. Put

```math
 m=4^{n-1},\quad H=P(C)=9/16,\quad h=H/m,\quad
 (P_1,P_2,P_3)=(3,3,1)/16,\quad \epsilon=1/100 .
```

Here $m$ is the size of each cell, $`P_i=P(C_i)`$. Write $`B_j=\binom{j}{\lfloor j/2\rfloor}`$, $`b_j=2^{-j}B_j`$, $`N=B_n^2`$, $`T=m/N=1/(4b_n^2)`$ and $`D=hN=H/T`$.

One list of $K$ labels is chosen in advance. Its weighted components are $`u_j=w_jq_j`$ where $`w_j\ge0`$, $`\sum_j w_j=1`$, and every $q_j$ is a normalized exponential of any real quadratic on **all** visible signs or a pointwise limit thereof. Fields and cross interactions may change with the label. No auxiliary sites or free shared choices. Set $`Q=\sum_j u_j`$ with whole-law $`\|P-Q\|_1/2\le\epsilon`$.

The earlier [fractional characterization (11)–(14)](https://github.com/amcnamara/research-complexity/blob/216680fa433d0e6f650dcff60f6a01c54c89031a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive/partitions.md) and [packing test (15)](https://github.com/amcnamara/research-complexity/blob/216680fa433d0e6f650dcff60f6a01c54c89031a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive/rigidity.md) allowed nonintegral multiplicities. Here the same scalar estimates are applied **directly to the given list**. They are the [receiving price (11)](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product.md) and the [paired-word proof](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md#paired-words) before dropping pairs from different miss cells. For one label write $`a=\sum_C\min(u,h)`$, $`b_i=u(C_i)`$, $`b=\sum_i b_i`$. Then

```math
 a-b\le D,\qquad a^2-\sum_i b_i^2\le D^2+2ha .
 \qquad (1)
```

Indeed the ordered pairs of each miss cell separately occur on summing over masks preserving both products. For the two possible exceptional masks the positive part is at most $ha$ each. The first estimate also holds with $h$ replaced throughout by any positive cap. The price includes the weight inside the cap. These statements extend to limits by continuity.

## A decomposition with a common occupied set

Put $`L=2H-1-2\epsilon=21/200`$, $`\alpha=L/H=14/75`$. The old lower bound is $`K\ge L/D=7/(150b_n^2)`$. Suppose along any subsequence $`b_n^2 K\to7/150`$. The following conclusions concern that subsequence.

* There are $`(\alpha+o(1))T`$ main labels with high sets of size $`(1+o(1))N`$ each in $C$. These can be made disjoint by deleting a total of $o(m)$ incidences. If $U$ is their original union then $`|U|/m\to\alpha`$. In sum norm on the whole cube the main labels together give $`h\mathbf1_U+o(1)`$.
* There are three disjoint groups of $`r_i=o(n)`$ further labels with laws $`F_i=\sum_{j\text{ in group }i}u_j`$. Their total mass on $U$ tends to zero. Group $i$ carries all but $o(1)$ of the mass of $C_i$ and only $o(1)$ on the other light cells. **Within** each group the sum over labels of $`|u_j(C)-u_j(C_i)|`$ tends to zero.
* All other labels together have mass $o(1)$. Writing $`\lambda_i=Q(C_i)`$, we have $`\lambda_i\ge P_i-o(1)`$ and $`\sum_i(\lambda_i-P_i)\to\epsilon`$. The small groups incur a separate list cost in (6) below.

The occupancy of the main family is almost Boolean. With fractional coefficients the mean and the upper excess constraint in the earlier (15) did not force this union size or a Boolean profile.

## Proof

Use $`d_-=\sum_C(h-Q)_+`$, $`d_+=\sum_C(Q-h)_+`$, and the loss from combining the capped masses $`J=\sum_j a_j-\sum_C\min(Q,h)\ge0`$. There is an exact slack identity

```math
 \Delta=KD-L
 =\sum_j(D-a_j+b_j)+J+2(\epsilon-d_-)+d_+ .
 \qquad (2)
```

All right-hand terms are nonnegative by (1), subadditivity of the cap and TV. Thus $`\Delta=o(1)`$, $`d_-\to\epsilon`$, $`d_+\to0`$, and total loss outside $C$ tends to zero. Also $`\sum_j(u_j(C)-a_j)\le d_+`$.

Let $`\nu=\Delta+1/N`$, $`M=\nu^{-1/4}`$, $`t=\nu^{1/3}`$, $`\delta=\sqrt t`$. Let $`A=a/D`$, $`B=b/D`$, $`e=A-B`$ for each label. By (1),

```math
 e^2+2eB\le1+2A/N,\qquad e\le1 .
 \qquad (3)
```

**Main labels.** Choose those with $`e\ge1-t`$. By (2) all but at most $`\Delta/(tD)=o(T)`$ qualify. On these, (3) gives $`B=O(t+1/N)`$ uniformly, since $`2(e-1/N)B\le1-e^2+2e/N`$. Thus $`A=1+o(1)`$. Applying (1) at $`(1-\delta)h`$ and subtracting $`(1-\delta)(a-b)`$ yields

```math
 \delta\sum_{\substack{z\in C\\u(z)\le(1-\delta)h}}u(z)
 \le (1-\delta)D(1-e)+\delta b .
 \qquad (4)
```

This is $`o(\delta D)`$ uniformly. Hence each $`S_j=\{z\in C:u_j(z)\gt(1-\delta)h\}`$ has size $`(1+o(1))N`$. It is a strict quadratic threshold on $C$ by taking logarithms, moving the threshold slightly upward before approximation for a limiting label on the finite cube. Let $p$ count memberships. The main sum differs from $hp$ in sum norm by at most the sum of low hit masses, miss masses, excesses over $h$ and $`\delta h\sum_j|S_j|`$ on these labels, hence by $o(1)$. Since $`(1-\delta)hp\le Q`$ on $C$,

```math
 \frac1m\sum_C(p-1)_+\le\frac{d_+/H+\delta}{1-\delta}=o(1),
 \qquad
 p=\mathbf1_U+(p-1)_+ .
 \qquad (5)
```

The equality in (5) uses integer incidence. Keep one occurrence at each occupied word to get the disjoint version. Integration gives the claimed size of $U$. The total mass there from all other labels is at most $`d_++\delta H`$ since the main sum is already at least $`(1-\delta)h`$ there.

**Large light masses.** Choose all labels with $`B\ge M`$. They are disjoint from the main family eventually. Equation (3) with $`A\le B+1`$ implies $`e\le1/(2M)+(1+1/M)/N=o(1)`$. Thus their number $r$ satisfies $`(1-o(1))rD\le\Delta`$. In particular $`r=o(n)`$ and the sum of their $`|a-b|`$ is at most $`rD+\Delta=o(1)`$. Assign each to a group according to its largest light mass, breaking ties by least index. For such a label,

```math
 b-\max_i b_i
 \le\frac{b^2-\sum_i b_i^2}{b}
 \le 2(b-a)_++D^2/b+2ha/b .
```

Use (1) and $`b^2-a^2\le2b(b-a)_+`$. The last two terms sum to $o(1)$ since $`b\ge MD`$, $`a\le b+D`$ and $`rD=o(1)`$. This proves the single partner and mass matching assertions, using $`d_+`$ to restore uncapped heavy mass.

**Leftovers.** The labels in neither class number at most $`\Delta/(tD)`$. Their combined mass is at most $`(2M+1)\Delta/t+d_+=o(1)`$, by $`a\le b+D`$. This completes the decomposition.

## A separate cost for each partner

Let $`b^{(1)}=b^{(2)}=b_n`$ and $`b^{(3)}=b_{2n}`$. For $`C\cup C_i`$ use the single parity common to the two cells, respectively $X,Y,XY$. Conditioning on any unused signs and applying the receiving one-block estimate gives price $`4m b^{(i)} s`$ per label at cap $s$. Use $`s=P_i/m`$ on group $i$. Its clipped heavy sum is at least $`(P_i/H)(\lambda_i-o(1))`$ by comparison with cap $h$. Its clipped sum on $C_i$ is at least $`P_i-o(1)`$ since the group supplies this cell apart from $o(1)$ and its deficit from $P$ is $o(1)$. Clipping before addition only increases the two sums. The other cells cost $o(1)$ in total. Therefore

```math
 r_i\ge\frac{1+\lambda_i/H-o(1)}{4b^{(i)}},\qquad
 K-\frac7{150 b_n^2}\ge(1-o(1))\sum_i r_i .
 \qquad (6)
```

The second bound comes from the slack on these labels in (2). This rules out equality to within $`o(\sqrt n)`$ labels even without a priori assuming leading equality, since such a subsequence would itself imply leading equality. The point is the simultaneous charge to three different sublists of the proposed representation. It does not decide a strict leading gap.
