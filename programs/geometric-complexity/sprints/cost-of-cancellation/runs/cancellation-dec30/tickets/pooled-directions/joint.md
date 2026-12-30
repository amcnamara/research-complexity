# The same positions can cancel odd pairs and transmit even changes

**Author control.** At counting width there are choices in the two samples of [the resampling construction (28)](../even-directions/resampling.md) at `87638ddca4e5c667928d3f0b7d49285bab69d1ac` with the following simultaneous guarantees. Use one original encoder with both choices available. In each numerical payment use **one** assignment of signed coefficients per tuple and side. The payment on every ordered pair, the diagonal ties, the prescribed odd maps on the **entire** cube and the zero signed readings on the residual are unchanged.

| Sample | Equal-parity pairs handled simultaneously | Permissions |
|---|---|---|
| First, invisible on $`\mathcal K`$ | Every such pair in a union of $`2^{m+1}`$ cosets of $`\mathcal K`$ including the two original families | Pool the two lists. The same sampled positions carry even changes and cancel odd contributions. |
| Second, visible on $`\mathcal K`$ | The same union and **every translate** of this union on the cube | Keep the lists separate by parity. |

The [earlier impossibility (27)](../even-directions/permissions.md) still holds for the first sample with separate lists, even after reallocating whole positions. The two samples in that source are existence families. Here we specify additional choices **inside** each family. A sample already drawn need not have these extra coincidences. We do not identify the two resulting numerical factorizations with each other.

## Common domain

Take $m$ large, $`17\mid m`$, $`N=m^2`$, $D=3m(3m+1)/2$, $`L=\Theta(\log m)`$. Use the twelve signed changes $`D_i`$ in [(24)–(25)](../even-directions/permissions.md), their disjoint binary supports $`F_i`$ of size $`K=\lfloor N/(2L)\rfloor+1`$, and the base $`B_0`$ which is one exactly on the negative entries. Let $x$ range over even twelve-bit words. The space $`\mathcal K`$ of even combinations of the $`F_i`$ has dimension eleven and minimum nonzero weight $`2K\gt N/L`$. Within it the reference change is $`T(x)=\sum_i x_i D_i`$.

Use the residue shift $P$ of order seventeen repeated on the within-block coordinates. Shifts $9,10,11$ are unused. Put $`J=P^9+P^{10}`$. It is invertible since $P$ has no eigenvalue $-1$. Let $`Z_j`$ consist of row $j$ of $J$ with all other rows zero. Each toggles two cells, disjoint from all other changes. Select the spare single cell $`b_*`$ on shift eleven, also disjoint. Write $`B_*`$ for its matrix unit. Use the domain

```math
      A(x,z,t)=B_0+T(x)+\mathrm{diag}(z)J+tB_*,
      \qquad z\in\{0,1\}^m,\quad t\in\{0,1\}.                       \qquad (6)
```

These are ordinary integer additions giving binary tuples. For each fixed $z,t$ this is an entire coset of $`\mathcal K`$. The tuple parity is that of $`B_0`$ plus $t$ modulo two. The old test has $z=0$. Any choice of a common spare outside the supports worked in that test, and we take the one just chosen.

Write $`M_C`$ for left multiplication by $C$ on $m$ by $m$ real matrices. Precompose the desired difference with $`M_{J^{-1}}`$. At the end precompose all new input readings with $`M_J`$ to undo the change. Put $`T_x=M_{T(x)J^{-1}}`$. Let $`P_j`$ now denote projection to row $j$ of the argument, viewed as a map to $`\mathbb R^m`$, and $`P_j^\top`$ its insertion. With $A=A(x,z,t)$ and $B=A(y,z',t')$, the needed contribution of the two lists on (6) is

```math
     \begin{cases}
      T_x-T_y+\sum_j(z_j-z'_j)P_j^\top P_j & t=t',\\[0pt]
      0                                      & t\ne t'.
     \end{cases}                                                    \qquad (7)
```

The real signed directions on the old parity groups already implement the entire odd map in original coordinates, including the spare change.

## Paying for the two special samples

Retain [the original payment (21)–(22)](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`. Each list has $L$ copies of each raw bit and $R$ copies of each of $w$ sampled outputs, in **both** orientations. Set

```math
    w=\lceil128(N/L)\ln(2\mathrm e L)\rceil,\qquad R=\lceil8N/w\rceil .
```

For exact batching use an infinite subsequence with $`24R\mid m`$. For example take integers $`L\to\infty`$, put $`R_0=\lceil L/(16\ln(2\mathrm e L))\rceil`$ and round $`2^L`$ up to a multiple of $`17\cdot24 R_0!`$. Then $`\log(R_0!)\le R_0\log R_0\le L/8`$ for all sufficiently large $L$. Thus $`\log m=\Theta(L)`$, and $`1\le R\le R_0`$ gives the divisibility. Also $`R\to\infty`$ and $`wR/(8N)\to1`$.

Write $`b_i`$ for a fixed pivot cell of $`F_i`$. The projection $`\pi`$ is the binary linear map adding $`\sum_{i\ne0} A_{b_i}(F_i+F_0)`$ to its input. It kills exactly $`\mathcal K`$. Denote by $`a_j`$ one of the two cells of $`Z_j`$. A spare bit in a binary form below denotes the bit at the given cell. On (6), $`a_j`$ reads $`z_j`$ and $`b_*`$ reads $t$.

Use ordinary independent final forms $g$ from [the last-layer construction](../even-directions/encoder.md#choosing-the-sample-in-the-original-construction). Choose the fixed number of trials large enough that for every nonzero padded input the probability of a one is in $[0.49,1/2]$. This is possible by the lower fraction $`1/(256\cdot65)`$ in the intermediate list. Reserve a constant number of additional trials. Repeated forms and the addition of individual raw bits are possible outcomes of the same original sampling rule. In particular corrections using $`\pi`$ require at most eleven additional raw bits. We do not charge a circuit for calculating $`\pi`$.

**First sample.** For each $j$ and each of the two triggers $`q=a_j,a_j+b_*`$, with arithmetic in the binary field, use $m/R$ pairs of sampled masks

```math
                f,\quad f+q.                                      \qquad (8)
```

Choose a different row index $l$ from $j$, for instance its successor cyclically. In each pair independently take

```math
          f(A)=g(\pi A)+A_{a_l}(1+g(Z_l)).
```

This guarantees $`f(Z_l)=1`$ and $`q(Z_l)=0`$. Both masks are nonconstant, vanish on $`\mathcal K`$ and have the required form of a last trial on $`\pi A`$, since the spare bits survive projection. On a nonzero input $A$ of weight at most $N/L$, the argument $`\pi A+A_{a_l}Z_l`$ of the random part is nonzero unless $`A=Z_l`$. Indeed adding $`Z_l`$ cannot reduce the weight of a nonzero word in $`\mathcal K`$. In the exceptional case both outputs are one. Otherwise deterministic toggles preserve the lower probability $0.49$. This uses $`4N/R\le w/2`$ sampled outputs. Fill the rest with independent $`g(\pi A)`$, replacing any identically zero outputs by one fixed spare bit. Such replacements preserve every lower weight guarantee on the true input cube.

**Second sample.** Index the $N$ scalar output coordinates $k=(j,s)$ by row and right column. Select half as mixed coordinates, in batches of $R$ within one row. For each mixed batch take twelve masks, one for each label,

```math
                       g(\pi A)+A_{b_i}.                           \qquad (9)
```

Use the same $g$ within the batch, independently across batches. For every batch of $R$ coordinates, mixed or otherwise, choose one label $p$ and supply the two further masks

```math
                       A_{b_p},\qquad A_{b_p}+A_{a_j}.               \qquad (10)
```

Distribute $p$ equally over the labels, possible by divisibility. This uses $`(6N+2N)/R\le w`$ outputs. Fill the rest evenly with (9) using independent ordinary forms. Every output reads its assigned label on $`\mathcal K`$, exactly as in (28). The deterministic choices in (10) use either zero or a spare raw bit as the ordinary form. The counts per label differ by at most one.

**Simultaneous existence.** For a fixed nonzero sparse input as above and a group of $s$ dependent samples with sum $Z$, each having probability at least $0.49$ of a one, convexity gives

```math
  \mathbb E[4^{-Z/12}]\le 1-0.49(1-4^{-s/12}).
```

For $`1\le s\le12`$ this is at most $`(0.6325)^{s/12}`$ by convexity of the logarithm of $`0.51+0.49\cdot4^{-s/12}`$ as a function of $s$. Apply to the independent pairs and singletons of the first sample before replacement, and just to the twelve-mask groups in (9) of the second sample. In either case at least $2w/3$ outputs are covered for large $m$, since $`6N/R\sim3w/4`$. The probability of total weight below $w/8$ is bounded by

```math
          4^{w/96}(0.6325)^{w/18}\lt\exp(-w/100).
```

A union bound over both samples and at most $`(\mathrm e L)^{N/L}`$ sparse words tends to zero. In the common padded encoder on $`n_0`$ bits there remain at least $`112n_0`$ ordinary final outputs because $`w\le8n_0`$. As in the original proof, the chance that these alone fail the $`32n_0`$ distance test for any nonzero input is at most $`2^{33n_0}(4/5)^{112n_0}\lt1/2`$. Fix one successful outcome. Each group of $w$ outputs is a possible sample with replacement from this encoder. No high probability for the special arrangements under uniform sampling is claimed.

The same linear-size gate count and original positive payment rule apply, including all truth-table residuals and every physical repetition. The complete exact Hamming equations, $O(NL)$ width and the earlier weighted rank controls are retained. All choices precede the pairs.

## First sample, using both lists on each parity

For a bit function $u$ write $`\Delta u=[u(A)\ne u(B)]`$ and $`\sigma_u(A)=1-2u(A)`$. A pair of directed positions for $u$ implements $`\Delta u`$ times a column depending on $B$ times a row depending on $A$. Each side uses only its allowed orientation. Recall the elementary XOR identity

```math
       \Delta q=\Delta f+\sigma_f(A)\sigma_f(B)\,\Delta(f+q).         \qquad (11)
```

Thus (8) can implement one such transmission through $q$ by using the two actual masks, with the sign on each side fixed locally. It can do so for a whole matrix factored through $2m$ scalar rows, since the $m/R$ pairs with $R$ repetitions and two lists give exactly $2m$ copies per mask type and orientation.

On (6) the pooled raw readings give $`T_x-T_y`$ on **all** pairs as in [the two-coset repair](../even-directions/permissions.md#repair-by-allowing-the-same-slots-on-both-parities). Indeed, for each label $i$ every raw bit in $`F_i`$ toggles exactly with $`x_i`$, and $`2LK\ge N`$. Take the first $N$ copies in both orientations for the identity input and the corresponding columns of $`M_{D_i J^{-1}}`$ multiplied by $`1-2y_i`$.

It remains to give the even diagonal changes and to cancel the raw transmission on odd pairs. Define the maps

```math
   U_j(x)=\begin{pmatrix}P_j\\ P_jT_x\end{pmatrix},\qquad
   V_j(y)=\begin{bmatrix}T_yP_j^\top&-P_j^\top\end{bmatrix},\qquad
   S(u)=\begin{pmatrix}I&0\\ uI&I\end{pmatrix}.                     \qquad (12)
```

The identities inside $S$ have size $m$. Through $`a_j`$ use $`V_j(y)U_j(x)`$. Through $`a_j+b_*`$ use

```math
     (1-2z'_j)V_j(y)S(z'_j)^{-1}
              \ \cdot\ (1-2z_j)S(z_j)U_j(x).                        \qquad (13)
```

On opposite parities exactly one trigger differs. If it is the second, then $`z_j=z'_j`$, so (13) is just $`V_j(y)U_j(x)`$. Summing over $j$ gives $`T_y-T_x`$, cancelling every cross contribution. On equal parities both triggers differ or neither does. In the former case (13) equals

```math
             -V_j(y)U_j(x)+(z_j-z'_j)P_j^\top P_j .
```

This proves (7) on every pair simultaneously. Extend the new readings by zero outside (6). The old odd groups retain all odd maps on the full cube.

The two roles really can use the same physical positions. For example consider a lower row in (13) with $x=y=0$ and $`z_j=1`$. Take $`z'_j=0`$ and equal parity. Its nonzero product contributes to the new even change. With $`z'_j=1`$ and opposite parity the very same row is also nonzero, as part of the cancellation. Changing just $`z_l`$ switches $f$ while preserving the trigger and the row in (13). Thus either member of a pair in (8) can be made responsible for the transmission, in either orientation by also varying $`z'_l`$. These are fixed coefficients. The computation does not choose a new factorization when the other tuple arrives.

## Second sample, retaining separate lists

Let $`\mathcal H`$ be the binary span of $`\mathcal K`$, the $`Z_j`$ and $`B_*`$. We handle every pair in every coset of $`\mathcal H`$ with one assignment. Assign one list to each total parity and set both of its signed sides to zero at the other parity. All new products are zero on opposite parities.

For every binary tuple $A$ let $`x_i(A)`$ be the pivot bit $`A_{b_i}`$ relative to $`(B_0)_{b_i}`$, and let $`z_j(A)=A_{a_j}`$. Write $`s_i(A)=1-2x_i(A)`$ and $`r_j(A)=1-2z_j(A)`$. Define $`D_i(A)`$ on $`F_i`$ by entries $`s_i(A)(1-2A_{uv})`$ at each cell $(u,v)$, with zero elsewhere. It is constant within each coset of $`\mathcal H`$, and equals $`D_i`$ on (6). Define $`J(A)`$ on the support of $J$ analogously, with entries $`r_u(A)(1-2A_{uv})`$ on row $u$. It too is constant within each such coset and equals $J$ on (6). We never invert $`J(A)`$. Put

```math
        C_{ik}(A)=\text{row } k\text{ of } M_{D_i(A)J^{-1}},\qquad
        W_k(A)=\text{row } k\text{ of } M_{J(A)J^{-1}} .
```

Fix a scalar output coordinate $k=(j,s)$, where $`W_k(A)`$ is the coordinate row $`e_k^\top`$ on (6). Every term below is a row of the answer at $k$. Output columns use the corresponding coordinate vector with the indicated scalar. On the required pairs of equal parity we want

```math
       \sum_i \Delta x_i\,s_i(B) C_{ik}(A)
              +\Delta z_j\,r_j(B)W_k(A) .                          \qquad (14)
```

On (6) this is exactly (7). In every translate each support $`F_i`$ or $`Z_j`$ either flips in full or stays fixed. The spare bit is fixed on equal-parity pairs within that translate. Thus (14) gives the transformed difference there as well.

On an unmixed coordinate use one raw copy from $`F_i`$ for each $i$, with input $`C_{ik}(A)`$ and scalar $`s_i(B)`$ at the output. Both orientations are provided. Each raw bit in $`F_i`$ has difference $`\Delta x_i`$ on every required pair. There are enough copies because $`LK\ge N/2`$ in each list.

On a mixed coordinate let $`\gamma=g(\pi A)`$ denote the common bit in its batch. The masks $`l_i`$ in (9) have differences those of $`x_i+\gamma`$ over the binary field. Starting with the same input and output as on the unmixed coordinates gives an excess over the first term of (14) of

```math
         \Delta\gamma\, E(A),\qquad E(A)=\sum_i s_i(A)C_{ik}(A).
```

Indeed $`(\Delta l_i-\Delta x_i)s_i(B)=s_i(A)\Delta\gamma`$. Use the batch's label $p$ from (10). Since $`\Delta\gamma=\Delta x_p+s_p(A)s_p(B)\Delta l_p`$, replace the input at $`l_p`$ by $`C_{pk}(A)-s_p(A)E(A)`$ and use the pure pivot in (10) with input $-E(A)$ and output scalar one. This removes the excess exactly. On an unmixed coordinate set $E(A)=0$ and omit the mixed positions.

Finally the second mask in (10) with input $`W_k(A)`$ and output scalar $`r_j(B)`$ gives the last term of (14) plus $`\Delta x_p\,r_j(A)W_k(A)`$. Change the input of the **same** pure pivot to

```math
                       -E(A)-r_j(A)W_k(A) .
```

This subtracts the last excess with no additional position. The formula holds also when $E(A)=0$. Every coordinate is paid once, with one scalar copy of each indicated mask per orientation in its list. Thus (14) holds inside every coset of $`\mathcal H`$. On all other even pairs the assignment is defined but its answer is unconstrained.

These readings have degree at most three on each fiber of the sampled values and total parity. Indeed $`C_{ik}`$ and $`W_k`$ have degree at most two, and $`s_i C_{ik}`$ and $`r_j W_k`$ have degree at most one by cancellation of the pivot sign. Multiplication by a raw gate costs at most one more. This places the second control directly under [the obstruction (2)–(5)](fibers.md) at `609c8cc26a74c3374bf55f7063e0d717ead6743b` if one tries to impose the missing equations while retaining these low-degree choices.

## Explicit missing pair and necessary edits

Take $`A=B_0`$ and let $B$ flip two cells on shift twelve. None belongs to any $`F_i,Z_j`$ or the spare. This is an even pair in different $`\mathcal H`$ cosets. In the first assignment the new readings at $B$ are zero. In the second, all raw and pivot differences and the $z$ differences are zero. The changes in $`\gamma`$ cancel by the identity leading to (14), even on this pair. Both assignments therefore give zero, while the desired change has rank at least $m$. For the earlier two-coset assignment this pair also has zero contribution. For the earlier alternate internal repair one can order its copies by support independently of the coset. That specific choice need not vanish on this particular pair, but it has the following obstruction.

Count a position once if its specified side is changed anywhere, even when used at many tuples. Fix either side in turn, leaving the other side completely free within the permissions. For the original separate-list repair in (28) use the fixed order just described. On a fiber of the sampled bits and parity its input readings are constants times raw gates or constants. On output the signed change, including the bit sign, is left multiplication by the matrix with entries $`1-2B_{uv}`$ on $`F_i`$ and zero elsewhere. So the output readings have degree at most two. For the new separate-list control both sides have degree at most three. For the earlier pooled repair and the new pooled one fix also one unused cell outside the displayed supports, at the value opposite to the base. Both extended repairs vanish on this entire slice. The extra equation increases $a$ in [(4)–(5)](fibers.md) by at most one.

* With the same raw and sampled permissions and zero residual, any full solution must therefore edit at least $`\Omega(NL/\ln L)`$ positions of the specified side of **each** of these repairs. Apply (5) with $d=3$, $b=2L$ and $`a\le w+2`$. The argument allows arbitrary values on edited positions and arbitrary use of both lists. A joint edit of both sides costs only once.
* Even if edits can change permissions arbitrarily or add entirely new products, at least $N-o(N)$ edits are needed. Apply (3) after putting all edited or added slots aside. Their opposite vectors span at most the number of edits. This conclusion permits changes to residual or parity products. An arbitrary change of the opposite readings within unchanged permissions is still free.

These edit lower bounds measure change from specified assignments. For arbitrary assignments on the original supports the intrinsic necessary conditions are (2)–(5). At $`L=\Theta(\log m)`$ the edit count can diverge relative to $D$ and still be smaller than $`D\log D`$. Replacing a signed reading on a paid position need not increase width at all.
