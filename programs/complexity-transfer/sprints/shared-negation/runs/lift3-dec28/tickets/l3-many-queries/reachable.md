# Many different requests in one live refresh

**PRODUCT · circuit · candidate.** This is a family of inputs of the [common producer](../l3-common-laws/blocks.md) at `0c3d11cfeba262dadb159f21d327160a1b84e977`. It tests simultaneous evaluation on *different* vectors. For a block length $S$ just above $`\sqrt n`$, there will be $`N=\Theta(n)`$ ordinary unit names and $`V=S^{1-o(1)}`$ receiving versions. The $`Q=NV`$ requests are pairwise different even on one mask. The experiment realizes enough independent **differences** on the same matrix to test a matrix product with dimensions $`S,D,Q`$, where $`D=\Theta(S)`$. The [price argument](products.md) uses just these differences. It imposes no requirement to solve the product for all numerical matrices.

## Scales and the promise

Write $`P=16v_0`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell`$, $`m=M+2g`$, $`n=2M`$. Use exactly [the three augmented conditions and (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. For a fixed binary matrix $`[B\mid t]`$ with $m$ rows and $n$ ordinary columns require full row rank, every nonzero row combination and every nonzero dependence of weight above $`M/32`$, and every subset $J$ of rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. The required answer on the mask alone is membership of $t$ in the enabled span when

```math
          M\le |T|\lt M+g,\qquad
          g\le |T|-\mathrm{rank}(B_T)\le7g .
```

Take $`u=\lceil\log_2(n+2)\rceil`$, $`b=\lceil\sqrt u\rceil`$, $`S=b^a`$ with $`a=\lfloor\log_b(n^\sigma)\rfloor`$ and any fixed $`1/2\le \sigma\lt1`$. The calculations also allow any fixed positive $`\sigma`$ below one half. Use the [product code](../l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) with $`p=(16b)^a`$ positions and write $C$ for its $`p\times S`$ binary encoder. Thus $`p=S^{1+o(1)}`$, $`p\ge16S`$ and fewer than $S$ faulty symbols, including erasures, can be handled. Use

```math
 \begin{aligned}
    D&=\lfloor S/8\rfloor,\qquad N=\lfloor P/64\rfloor,\qquad
    E=\left\lfloor \frac{S^2}{4096p(a+1)}\right\rfloor,\qquad V=E,\\[0pt]
    r&=\max\{j\le M-g-20S: j\equiv2S\pmod{4S}\},\qquad
    B_0=M-g-r .
 \end{aligned}
```

Both $E$ and $V$ are $`S^{1-o(1)}`$ and $`20S\le B_0\lt24S`$. Use $V$ versions to receive and the other $`p-V`$ versions to supply coded observations. The withheld $V$ positions together with $E$ further faulty positions fit even the smaller order of exception budget in [the stable routing calculation](../l3-joint-operands/network.md#two-fixed-sets-of-directed-edges) at `9fba0e4da46cda8f982f9163d06109684204dd83`. Every mask below has the same true indices $`(r,r)`$ at a block entrance. Their permitted continuations include **each sign** at each weight $`M,\ldots,M+g-1`$.

## Columns and order

The common row map of the scan is the identity with zero padding to its prescribed length, which exceeds $n$. Use $`\Lambda=8S`$. After $K$ top units, the remaining pivots through row $r$ and their order are

```math
    (e_1,l_1),\ldots,(e_N,l_N),\quad \eta,\quad
      \gamma,\quad x_1,\ldots,x_D,\quad \theta,\quad
      \sigma_1,\ldots,\sigma_f ,
    \qquad f=\lceil\log_2(S+1)\rceil .
```

Thus $`K=r-2N-D-3-f`$ and $`m-K\le P`$ eventually. Names here denote coordinate axes or coordinates according to context. Among the following $`B_0`$ positions place the $D$ axes $d$, the $V$ axes $`b'`$ and $`1+\lceil\log_2(N+1)\rceil`$ axes $z$ first, in that order. They all fit before $`r+S`$. Place $S$ axes $y$ in positions $`r+\Lambda+1`$ through $`r+\Lambda+S`$. All remaining positions are ordinary spare axes. There are also $`3g`$ coordinates beyond $`r+B_0`$. For $`i\in[N]`$ write $`z_i^*=(1,\mathrm{binary}(i))`$ padded to the $z$ length. The star here denotes a public word.

In addition to the initial $K$ units use the following columns, with independent fair top parts to be fixed later. We specify their bottom vectors. Write $`\epsilon_j`$ for the unit in the indicated group and use $`\epsilon_0=0`$ for a zero option. At each choice all alternatives are present in the matrix and exactly the stated one is enabled. The independent parameters are

```math
    i_*\in[N],\quad v_*\in[V],\quad k\in\{0,\ldots,D\},
        \qquad A\in\{0,\ldots,S\},\quad B_1\in[D] .
```

* For each $i$ in order, offer $`e_i`$ with $z$ part $`z_i^*`$, with or without the extra $`l_i`$. Take the extra exactly at $`i_*`$, then enable the column $`l_i+l_{i+1}`$, with $`l_{N+1}=\eta`$.
* Offer $`\eta`$ with $`b'`$ part $`\epsilon_j`$ and select $`j=v_*`$. Offer $`\gamma`$ with $d$ part $`\epsilon_j`$ and select $`j=k`$, including the zero alternative.
* For each $`j\in[D]`$ offer $`x_j`$ with $d$ part $`\epsilon_j`$, with or without an additional $`\theta`$. Take that addition exactly at $`B_1`$.
* Offer $`\theta`$ with $y$ part $`\epsilon_j`$ and $`\sigma`$ part the $f$-bit representation of $j$, selecting $`j=A`$ including zero. Then enable the $f$ separate $`\sigma`$ units.

Append fewer than $S$ disabled zero-bottom columns to make the number of raw positions so far a multiple of $S$. The cut is here. These columns lie in the span of the top units. In particular the physical block schedule agrees with the chosen rank alignment. There are only $`O(N+S)`$ nonunit positions so far outside the first $K$ columns.

For the continuation enable the first $`B_0-1`$ ordinary tail units in order, on rows $`r+1,\ldots,r+B_0-1`$. At the last pivot $`r+B_0`$ offer either its unit or a column whose bottom equals that of the mark. Use exactly one. Choose the bottom of the mark uniformly with coordinate $`r+B_0`$ one and coordinate $`r+B_0+1`$ one. Enable $`g+\Delta`$ out of a further $`2g-1`$ zero-bottom columns, $`0\le\Delta\lt g`$. All remaining $F$ ordinary columns are independent uniform vectors and disabled. Here $`F=M-N-O(S+g)`$ up to an additive $`O(1)`$, as follows by counting the alternatives. The mark has its own fair top.

The selected columns through the cut project bijectively in span to the first $r$ coordinates. This follows from the unit triangular leading parts. The same holds through all tail pivots, since the last selected vector has its prescribed pivot one and prior column contributions can be cleared. The weight is $`M+\Delta`$ and the nullity $`g+\Delta`$. Choosing the marked bottom gives success by the top units. Choosing the last unit instead gives failure by coordinate $`r+B_0+1`$. All pivot and choice columns are zero there in this case. This verifies both signs including the top weight.

## The different queries

Use identity mixing in each sending version. In receiving version $v$ replace within the first $r$ rows the tests on $`\gamma,x`$ by

```math
                     \gamma+b'_v,\qquad d+T_v z .
```

Swap the $x$ and $d$ rows first, then add the prescribed $`b'`$ and $z$ forms. The later rows at $d$ now read $x$. The entire operation is invertible in one length-$`4S`$ mixing block centered at $r$, all other blocks and the second stage being identity. Choose $`T_v`$ so $`\tau_{vi}=T_v z_i^*`$ is a distinct word for every $`(v,i)`$ at pairwise distance at least three. For example concatenate the padded digits of $`v,i`$ repeated three times and use the remaining positions for fixed ones. The constant coordinate of $`z_i^*`$ permits this by linear maps. Thus even the unperturbed queries can be dense.

Use zero auxiliary columns in all lists. Consider the true record of the name $`e_i`$ with auxiliary zero in version $v$. On the first $K$ coordinates the top parts can be cleared. The $l$ pivots successively carry $`[i=i_*]`$ into $`\eta`$ and its zero target forces that same coefficient at the $`\eta`$ column. Hence $`b'=[i=i_*]\epsilon_{v_*}`$ and $`z=z_i^*`$. The $`\gamma`$ equation gives $`\gamma=[(v,i)=(v_*,i_*)]`$. By the columns $`d=x+\epsilon_k\gamma`$. Clearing the new $x$ equations, and then $`\theta`$ and the fingerprint rows, gives

```math
 \begin{aligned}
 X_{vi}&=\tau_{vi}+\epsilon_k[(v,i)=(v_*,i_*)],\\[0pt]
 y_{vi}&=U X_{vi},\qquad
             U=\epsilon_A\epsilon_{B_1}^{\,\mathsf T}\in\mathbb F_2^{S\times D}.
 \end{aligned}                                                        \qquad (1)
```

Here $`X_{vi}`$ denotes the actual $x$ coordinates of the requested vector. All $`Q=VN`$ words are different on each mask. Holding the first three parameters fixed keeps the full requested boundary fixed as $`A,B_1`$ vary. In particular $`\theta`$ and $`\sigma`$ are zero on the requested vector, and the varying group $y$ is strictly beyond $`J_r`$. Since $r$ is a multiple of $S$, it is exactly the first aligned group to be decoded at this cut.

At the sender, the projected name $`x_j`$ with auxiliary zero gives $`y=\epsilon_A[j=B_1]`$, and every other named unit gives zero in that group except $`\theta`$ which gives $`\epsilon_A`$. The zero fiber has zero payload. Hence the scalar coefficient row at sender $`h'`$ on the $D$ variable terms is precisely $`(C U)_{h',:}`$. On the special request (5) of [the common scan](../l3-common-laws/blocks.md#refresh-only-between-blocks), the sender equations use only the initial $r$ positions. Of those, the address name contributes zero payload, the $x$ terms give (1), and no $`\theta`$ correction is needed. The label is computed from the actual common boundary and zero auxiliary. So these different products occur as the simultaneous true scalar replies. The optional extra $`\theta`$ coefficient at the sender conveys only the same scalar $`C_{h',A}`$, taken as zero for $`A=0`$.

## Reachability and global conditions

Here we check the rank and separation events of [the positive scan](../l3-common-laws/blocks.md#parameters-and-random-choices), including the tests away from the indicated cut. All statements about random choices below are existence statements with one fixed choice for all our masks.

1. **Prefixes.** The selected columns until the cut have full rank on the initial number of selected coordinates in both kinds of version. Through the $`\eta`$ pivot the rows are unchanged. The modified $`\gamma`$ equation retains the coefficient one of its pivot. For each $`x_j`$ the new pivot row reads $`d_j`$ plus old data from $z$, with only a possible earlier contribution from $`\gamma`$. The $`\theta`$ and fingerprint rows still have their pivots. During the tail, the new $d$-position rows read $x$. To check independence at any stage, clear the first $r$ equations. Varying a tail $d$ unit then produces exactly that unit on the $x$ coordinates when $`b'`$ and $z$ changes are zero. The other later $`b'`$ and $z$ rows are unchanged, so subsequently adding them preserves rank. All other later rows are unchanged too. The final marked option keeps its last pivot. Thus every cut at row index $j$ has rank $`\min(j,\rho)`$ on the true span of current dimension $`\rho`$. The common unmixed sequence has this property too.
2. **Incoming columns.** At a pair of alternatives for $`e_i`$, after the selected one the possible difference is the still unused $`l_i`$ pivot. The next selected carrier then moves this information to the following pivot. A difference at $`\eta`$ or $`\gamma`$ is visible in $`b'`$ or $d$ within the next $S$ rows since $`D+D+V+f+O(\log n)\lt S`$ eventually. At an $`x_j`$ pair the unused $`\theta`$ pivot distinguishes the variants. At the $`\theta`$ alternatives the temporary fingerprint distinguishes any two choices, including after the selected column but before the clearing units. Before the first selected alternative of any kind its own pivot suffices. Thus the unmixed first $`\rho+S`$ rows separate the old span enlarged by the incoming column in every case. No claim about all the alternatives together is necessary. At either choice of the final pivot and thereafter these rows cover the entire physical ambient space, since $`3g+1\lt S`$. The same holds throughout the last $`3g+1`$ rows before that choice once $S$ is large enough.
3. **Mark and labels.** For the earlier prefixes the random mark fails the enlarged injectivity condition with probability at most $`2^{3-S}`$ per case, by the dimension bound $`\rho+1`$ for the first enlarged space and the two fixed bits. Use this bound when $`\rho+S\lt m`$, and full ambient injectivity otherwise. These earlier spaces are independent of the mark. The last marked choice occurs only when all rows are visible. There are polynomially many masks under test and prefix positions. For every rank slot $j$ with $`\rho\le j+g-1`$, the boundary and auxiliary observation of the scan is injective on the zero fiber by inverse bandwidth and common injectivity. Its dimension is at most $`g-1+d_0`$, where $`d_0`$ is the auxiliary length of the scan. Each true system is onto with zero auxiliary columns. Choose $`q=g+d_0+O(\sqrt u)`$ with at least seven bits of surplus over this dimension, as in the scan, and use enough independent maps and basis votes to protect all polynomially many indices simultaneously. For example the per-map failure is at most $`1/64`$ by a union over nonzero vectors. A failed majority of $`64u+1`$ costs at most $`2^{-128u}`$. The same tail works for the hybrid bases by the scan's extra $`\lceil\log_2(4q_0)\rceil`$ bits. The polynomial family here has at most $`n^{10}`$ words, and the prefixes, rank slots, versions, lists, maps and choices of endpoints add fewer than $`n^{12}`$ factors eventually. Thus good choices exist. The affirmative induction then supplies the actual complete tables at every good key at the true cut. This construction does not assume the circuit is told which keys are good.
4. **All subsets and supports.** Among the $`2M+1`$ columns there are fewer than $`2^{M/3}`$ supports of length through $`M/32`$ eventually. A possible dependence involving any nonunit has probability at most $`2^{-K}`$ by the fair independent tops. Units alone are independent. For nonzero row combinations use just the $K$ units and $F$ disabled columns. A short pattern costs in total at most $`2^{M/3+m-K-F}`$ by fixing the top coefficients and testing the remaining random evaluations. This includes row rank failure. In a subset with $i$ top units and $j$ other columns, quotient out the selected units and use the fair $`(K-i)\times j`$ top rectangle. Union over subspaces in the smaller kernel gives loss greater than $`\lceil3\sqrt M\rceil`$ anywhere with probability at most $`4\cdot2^{2M+1-\lceil3\sqrt M\rceil^2}`$. Since $`m-K\le P`$, the subset requirement follows. These bounds hold with the given bottom choices for the structured columns and random bottom choices on the final disabled columns. Intersecting the events proves existence of the one fixed matrix and wiring.

This is a reachable batch for a specified legal choice of projections. It supplies a test for universal refresh replacements. It does not force this wiring in a circuit designed for the matrix, or require a separator to materialize these outputs. In particular the two signs of the example have a simple last-column distinction.
