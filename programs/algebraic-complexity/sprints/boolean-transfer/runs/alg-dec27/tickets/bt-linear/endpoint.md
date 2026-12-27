# The largest shift guaranteed for every map

**Claim.** For every binary $m$ by $N$ matrix $A$, $m,N\ge1$, ordinary Hamming distance on **all ordered pairs** satisfies

```math
 \mathrm{rank}_+\big(H(x,y)-m^{-1}H(Ax,Ay)\big)
 = O\big((N+m)\log(2m)\big). \qquad (1)
```

The factors are nonnegative reals. They may be taken rational with $O(\log(2m))$ bits per entry. Affine offsets cancel. This holds at **exactly** $1/m$. For smaller positive shifts mix in the ordinary distance at cost at most $2N$ more terms, with the additional precision of the mixing parameter. A matrix with a full column forces this endpoint by testing a cube edge. For an individual matrix the largest admissible shift can be greater, as discussed [below](#individual-maps).

The supervisor supplied the signed averages, blocking and rounded Gram completion for fixed fractions below $1/m$. My contribution here is the reduction to light columns, giving (1) at the endpoint using the same completion. The supervisor also supplied the light-column variance estimate and numerical constants. The proof below spells out their use for this stronger shift. No linear width conclusion for arbitrary maps is implicit in (1).

## Flip heavy columns

Write $H_A=H(Ax,Ay)$ and $d_c=[c(x)\ne c(y)]$. Let $c$ be the parity of exactly the input coordinates whose columns in $A$ have weight **strictly greater** than $m/2$. Define $B$ by flipping every bit of each such column. Thus $B$ has column weights at most $m/2$ and $Ax=Bx+c(x)\mathbf 1$ over the binary field. Consequently

```math
 mH-H_A=(1-d_c)(mH-H_B)+d_c\big(m(H-d_c)+H_B\big). \qquad (2)
```

Multiplication entrywise by $d_c$ or $1-d_c$ costs at most two copies of each product, using the two ordered bit pairs of that kind. A prefix XOR on the support of $c$ gives $H-d_c$ in at most $4N$ terms by charging each unused bit twice and each merge four times. This works also for empty support. The merge of two bits with disagreements $u,v$ has slack $u+v-(u\oplus v)=2uv$, using the four row states and the corresponding opposite column states. Also $H_B$ costs at most $2m$ terms. Thus any width $r_B$ for $mH-H_B$ gives width at most $2r_B+8N+4m$ for (2). Only one common parity is used regardless of how many columns are flipped.

## Two elementary products

For clarity, let $`\Delta f=f(x)-f(y)`$ and $`\ell(k)=\lceil\log_2\max(1,k)\rceil`$ for a nonnegative integer $k$.

**Folding a score.** Suppose $s$ is integer valued in an interval of length $k$. Take integer endpoints and subtract the lower one. For $k\ge2$ take $c_0=\lfloor k/2\rfloor$ and replace $s$ by $`|s-c_0|`$. This now ranges from zero to at most $`\lceil k/2\rceil`$. The loss is

```math
 (u-v)^2-(|u-c_0|-|v-c_0|)^2
 =4\big((u-c_0)_+(c_0-v)_+ +(c_0-u)_+(v-c_0)_+\big)
```

for $u=s(x)$ and $v=s(y)$. This is two nonnegative products. The residue modulo two changes by a fixed bit independently of the word. After $\ell(k)$ steps, or earlier if the range collapses, the remaining squared difference equals the original parity disagreement. Hence $(\Delta s)^2-d_{s\bmod 2}$ costs $2\ell(k)$ terms and the entire square costs at most $2\ell(k)+2$. Compare [Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) for folding squared distances. Here the centers are integral to keep the parity difference.

**Collecting the quadratic form.** Suppose $M$ is real with $`M_{ii}\ge\sum_{j\ne i}|M_{ij}|`$. For a binary word $x$ set $F_i(x)=(Mx)_i$ and $`a_i=\sum_{j\ne i}(M_{ij})_+`$. When $x_i=0$ we have $F_i(x)\le a_i$. When $x_i=1$, even taking every negative off-diagonal term still gives $F_i(x)\ge a_i$. Hence

```math
 (\Delta x)^\top M(\Delta x)
 =\sum_i [x_i\ne y_i]\big(|F_i(x)-a_i|+|F_i(y)-a_i|\big).
```

Split each disagreement into two orientations and distribute the two margins. This costs at most four products per bit. For $`M=T I-\sum_j w_j b_j b_j^\top`$, $w_j\ge0$, the left side equals $`T H-\sum_j w_j(\Delta(b_j^\top x))^2`$. All occurrences of a shared input have already been collected before taking nonnegative products. This step uses the margin idea of [the threshold budget](https://github.com/amcnamara/research-complexity/blob/c02bde197bd325017b1338379dfc80d38e179f1c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#budgets-along-the-circuit).

## Light block

First take $n\le m$ columns of $B$, $n\ge1$. Denote this $m$ by $n$ block by $P$. We show $mH_n-H_P$ has width $O(m\log(2m))$.

**Existence of signings.** Use $t=1024$ copies $S_h$ of $P$ with every nonzero entry independently replaced by a uniform sign. Put $`G=t^{-1}\sum_h S_h^\top S_h`$. We need one list with $G\preceq(3m/4)I$. For a fixed unit vector $v$ in $n$ dimensions, the signed sum in row $i$ has variance

```math
 u_i=\sum_j P_{ij}v_j^2\in[0,1],
 \qquad \sum_i u_i\le m/2.
```

The last inequality uses the actual column weights. For this signed sum $Z$ one has $`\mathbb E e^{sZ}\le e^{s^2u_i/2}`$ by the power series of $\cosh$. Integrating against an independent standard normal $g$ with $s=\sqrt{2\lambda}g$ gives $`\mathbb E e^{\lambda Z^2}\le(1-2\lambda u_i)^{-1/2}`$ for $0\lt\lambda\lt1/2$, by completing the square. Convexity on $[0,1]$ gives

```math
 -\log(1-2\lambda u_i)\le -u_i\log(1-2\lambda).
```

By independence, the moment generating function of $t v^\top Gv$ is thus at most $(1-2\lambda)^{-tm/4}$. For $b=1/4$ use $\lambda=b/(2(1+b))$. Markov's inequality gives

```math
 \Pr[v^\top Gv\ge5m/8]\le
 \exp\big(-tm(b-\log(1+b))/4\big)\le e^{-tm/256}.
```

Indeed $`b-\log(1+b)=\int_0^b s/(1+s)\,ds\ge b^2/4`$, with natural logarithms. A maximal $1/16$-separated subset of the unit sphere has at most $33^n$ points by packing disjoint radius $1/32$ balls into the radius $33/32$ ball, and covers the sphere to distance $1/16$. Since $33^n e^{-4m}\lt1$, some list works throughout this net. For the stacked matrix $S$ of all $S_h/\sqrt t$, approximate a unit vector attaining its operator norm by a net point. This gives $`\|S\|\le\sqrt{5m/8}+\|S\|/16`$, so $`\|S\|^2\le (5/8)(16/15)^2m\lt3m/4`$ as needed. Randomness is used solely for existence of one list for the full matrix.

**Complete the square with bounded denominators.** Choose a real $n$ by $n$ matrix $C$ with $`C^\top C=(7m/8)I-G`$ using the positive square root. Let $Q=32m$, $U$ the entrywise nearest integers to $QC$, and $E=U/Q-C$. Each column of $C$ has norm at most $\sqrt m$ and each column of $E$ at most $\sqrt n/(2Q)$. Thus every entry of

```math
 M=mI-G-Q^{-2}U^\top U
   =(m/8)I-C^\top E-E^\top C-E^\top E
```

differs from the corresponding entry of $(m/8)I$ by at most $`\sqrt{mn}/Q+n/(4Q^2)\le1/32+1/(4096m)\lt1/8`$. The diagonal therefore covers all off-diagonal absolute values since $n\le m$. This keeps the input price **exactly** $m$.

For a row $s_{hi}$ of $S_h$ put $L_{hi}(x)=s_{hi}x$ in ordinary integer arithmetic. Its range has length at most $n$ and its parity is row $i$ of $Px$. Each row of $U$ gives an integer score $R_j(x)=(Ux)_j$ with range length at most $`k_*=\lceil33nm^{3/2}\rceil`$ since each entry has magnitude at most $Q\sqrt m+1/2$. The exact identity is

```math
 mH_n-H_P=(\Delta x)^\top M(\Delta x)
 +\frac1t\sum_{h,i}\big((\Delta L_{hi})^2-d_{(Px)_i}\big)
 +\frac1{Q^2}\sum_j(\Delta R_j)^2 .
```

Here $d_{(Px)_i}$ denotes the disagreement in output position $i$. The two elementary products give width at most

```math
 4n+2tm\ell(n)+2n(\ell(k_*)+1). \qquad (3)
```

The signs are fixed for all words and the rounding error has been paid for exactly. Each margin or folded factor is rational with numerator and denominator polynomial in $m$, since $t$ divides $Q^2$ and there are at most $m$ bits per block.

## Join the blocks

Partition the inputs into $p=\lceil N/m\rceil$ disjoint nonempty blocks of size at most $m$. Sum the block products. They subtract the **sum** of the block output distances, so also pay for their reduction to $H_B$. Merge the $p$ block parities for each of the $m$ output positions by the two-bit identity from (2). This costs at most $4m(p-1)$ products and has no effect on the coefficient of $H$. Products on individual blocks are pulled back by selecting the block bits of the two words, without any multiplicity cost. Since $pm\le N+m$, (2) and (3) prove (1) after dividing by $m$. The auxiliary prefix bits, control bit and final row and column selections require only zero-one entries. Every individual summand vanishes on the diagonal.

## Individual maps

If $b$ is the maximum column weight of the original $A$, then $H_A\le bH$ by a union bound over changed coordinates, with equality on an edge in a heaviest column. For $b\gt0$ the exact limit is $1/b$. If $b=0$, $H_A$ vanishes. The proof above reaches the individual limit whenever $b=m$. When $0\lt b\lt m$ it gives the universal endpoint. A prefix per distinct output, with one unit of demand per occurrence, reaches $1/b$ at width at most $`2N+4\sum_s(|s|-1)`$ over distinct nonempty supports $s$, by [the XOR construction](orbits.md#converse-with-a-price-for-reuse). These estimates allow repeated bits and zero rows.

**Checks.** [Python](endpoint.py) checks (2) on all 512 three-by-three binary maps and all ordered pairs, and instantiates actual products for eight maps with one to seven inputs. It checks the intermediate light comparison and the full comparison at every entry. Decimal square roots only propose integer matrices. Dominance and all factor identities are then checked with integers after multiplying by $Q^2$. [Lean](Endpoint.lean) verifies the two-product fold, the margin bound and orientation identity, the collected score sum, the binary merge and the complementary case split. The net, rounding estimate, iteration of the folds and width and precision counts are hand proofs. These are candidate results pending independent review.
