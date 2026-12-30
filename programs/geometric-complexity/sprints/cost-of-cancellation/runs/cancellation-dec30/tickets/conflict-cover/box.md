# A cube absorbs the structured sign and block tests at the counting scale

**Adverse control for the numerical bound.** Fix any one mask pattern in [the sign test](noise.md). One negative image of a box, with $`O(mt)`$ inequalities and unmasked mean support $`O(m^2t)`$, gives a **single** nonnegative factorization of width $`O(tm\log(2m))`$ for the summed slack on all the low menus and every one-high menu of that test. Include all columns, even nonwinning translates. The construction also works on the independent combinations of the structured **binary** block rows from S1, Appendix B, as specified below. When $`t,m=\Theta(n)`$ this is $`O(D\log D)`$ for the entire table. This leaves a scale gap between $`D^{4/3}/(\log D)^{2/3}`$ and $`D^{3/2}`$ in the unmasked sign experiment. This upper bound addresses one fixed mask pattern at a time. The lower bound on mean in the restricted experiment also assumes a polynomial negative lift and a polynomial factorization across the indicated rows.

The input from [the reviewed linear comparison](../../../../../../../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-nine/review.md) at `3c64f224105a661dbfc745cc855d43ea69c05743` is important for the logarithmic overhead. That verdict concerns [the original endpoint](../../../../../../../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md) at `5166a188f680c2e9bab9a9251c8bf4b05a683532` only. The application here is an author argument.

## Paying for patterns outside an affine subspace

Let $`\mathcal X=x_0+V`$ be a nonempty binary affine space on $`l\ge1`$ bits. On rows $`x\in\mathcal X`$ and arbitrary columns $`z\in\{0,1\}^l`$, there is a column function $`\beta`$ vanishing on $`\mathcal X`$, at least $`1/4`$ outside it, such that

```math
 \mathrm{rank}_+\big[H(x,z)-\beta(z)\big]=O(l\log(2l)), \qquad (12)
```

where $H$ is ordinary Hamming distance. Take $s=16l$ independent uniform parity checks from $`V^\perp`$ as the rows of a matrix $F$. Each fixed $`z\notin\mathcal X`$ disagrees with $`x_0`$ on a random check with probability $`1/2`$, since a linear functional vanishing on $V$ separates $`z-x_0`$ from $V$. The probability of fewer than $`s/4`$ disagreements is at most $`2^{-s(1-H_2(1/4))}`$. A union bound over $`2^l`$ words gives a single successful $F$. Take $`\beta(z)=H(Fx_0,Fz)/s`$. The reviewed estimate gives at most $`4200(l+s)\log_2(2s)`$ products for $`H(x,z)-H(Fx,Fz)/s`$ on all pairs. Restrict its rows. The case $V$ equal to the full space uses only zero checks.

For a direct but weaker bound, use a basis of checks and assign each outside column to one failed parity. On that group subtract one from the Hamming distance. On the support of the check, successive XORs telescope the input discrepancies down to the final discrepancy one. The nonnegative excess at a merge with input discrepancies $`a,b`$ is $2ab$, expressible by fixing the two row bits in four ways. Include the remaining single-coordinate mismatches. The total cost is $`O(l^2)`$ across groups. This explains why an arbitrarily small negative shift on an affine separation need not keep a large rank.

## Applying (12) in one slot

A test word $x$ has $`l\le m`$ bits, grouped into blocks of constant size. Each block has a clique of local assignments. Its prices depend only on the corresponding word block and have magnitude at most one. For any independent set $S$ let $`f_z(S)`$ denote the score at an **arbitrary** bit pattern $z$. Assume at most $m$ cliques, and let $`B\ge0`$ bound all scores on $`x\in\mathcal X`$. Also assume there are fixed linear readings of the prices giving the signs $`(-1)^{x_j}`$.

Set $M=1+2m$. Use the transpose of the sign-reading map on $`[-M,M]^l`$ as the negative term. A corner specified by signs of $z$ has support deficit $`2M H(x,z)`$. The complete summed slack with right side $B$ decomposes as

```math
 \begin{aligned}
 B-f_x(S)+2M H(x,z)
 &= B-f_z(S)+4m\beta(z)\\[0pt]
 &\quad+4m\big(H(x,z)-\beta(z)\big)\\[0pt]
 &\quad+2H(x,z)+f_z(S)-f_x(S). \qquad (13)
 \end{aligned}
```

The first line on the right is column-only. It is nonnegative on valid words by hypothesis, and off them because $`f_z(S)\le m`$. The second has the factorization (12). In the last line each block contributes a nonnegative number. A change in at most one selected clique entry costs at most two, and if the local bits agree the change is zero. Fixing the row bits of the block gives a constant number of nonnegative products. This proves the claimed width in one slot. The negative image uses $2l$ inequalities regardless of the number of test words.

## All sign menus on the same columns

Use $`l_i`$ unmasked positions in slot $i$ of [the sign construction](noise.md). The low words form a binary affine space $`\mathcal X_i`$ after erasing masked bits. A fixed assignment per clique with even parity reads the required sign. The exact local maximum on low words is constant. Indeed an independent set extends to a global assignment, and for that assignment one can keep just the agreeing cliques. The maximum is $`l_i`$ minus distance to the projection of the linear image of $B$ from that note. This distance is constant on a translate of the image. Write $`B_i`$ for the local maximum.

Use the product of the slot boxes. Each projected target generator is supported in a single slot $j$ with independent set $S$. Assign the zero generator to one slot once. For all rows use this same slot designation and box corner tuple in the column.

* On rows with slot $j$ low, use (13) with $`B_j`$. Add the difference of the global support and $`B_j`$, nonnegative even when $j$ loses. This requires one row factor per slot with a column indicator of the designation.
* On rows with that slot high and scaled by $`\lambda`$, it wins with support $`\lambda l_j`$ by the gap in [the sign test](noise.md). For each unmasked clique let $a$ be its unscaled score on the selected column, zero if unused. Its contribution to target slack is $`\lambda(1-a)`$, nonnegative with two possible row signs. Include the ordinary box slack there.
* Each box slot also owes its ordinary slack when the column designation is elsewhere. Use the same mismatch factors on these rows and columns, including the appropriate row scale. The two cases requiring ordinary slack for a fixed box slot occupy two rectangles, hence cost at most twice its ordinary rank.

The factors for a designated slot vanish on other designations. The total cost is $`O(tm\log(2m))`$. The continuum of allowed dampings requires no extra factors. Arbitrary columns are convex combinations of generator pairs. Decompose each once, independently of the price, and average its column factors. The unmasked mean equals $Mmt$. Under S1 the sign experiment forces a large numerical value by (9). Its tested table still admits rank within the counting scale. Here (9) applies with the tested nonnegative ranks because its proof only uses these submatrices.

## Binary block menus with a large local lower bound

Use [Pelleriti and Pokutta, v1, Appendix B, Definition B.6 and Lemma B.7](https://arxiv.org/pdf/2612.35578v1#page=40). There are $m=kh$ equations in $h$ blocks of fixed size $`k\ge8`$. Each block has a clique of assignments to the variables used there, with conflicts on shared variables. Ignore isolated padding vertices in every price. For a bit string $z$ mark exactly the assignments in each block whose equation outputs match $z$ on the block. The rows used for hardness are all $`z=u_0+Bx`$ for one binary matrix $B$ and shift $`u_0`$. The clean columns come from global assignments $y$. Here the parameters follow S1. In the existence version of Theorem B.1 take $L=3k$ in their Lemma 5.2. Then $`d=\Omega(m)`$, any $2d$ rows are independent and the graph has $`O_k(m)`$ nodes. In particular every local output pattern occurs for large $m$. Thus each sign of a row bit is a linear reading of that block's prices. Select one representative assignment per output pattern and sum their entries with the sign of the corresponding bit.

The support is again constant on the shifted image since it is the maximum number of agreeing blocks with an image word. [Lemma B.5](https://arxiv.org/pdf/2612.35578v1#page=39) at factor two permits a shift making this common value $`B_0\le h/4`$. To see the exponential rank specifically on these rows, take the entries $`1/2`$ minus the fraction of agreeing blocks against clean columns. Their pairing with the [kernel in (8)](noise.md#prices-columns-and-the-external-premise) equals

```math
 1/2-\left((1+\rho^2)/2\right)^k .
```

Indeed the equality indicator on a block is the product of the $k$ single-bit agreements $`(1+\phi_j\psi_j)/2`$. Expand in characters and use bounded independence on both sides with $`d\ge k`$. Choose $`\rho`$ fixed sufficiently close to one. By S1 Proposition 3.5 the rank is exponential in $m$. This recovers the local input at common cap $`B_0`$ and tolerance $`h/2-B_0`$, conditional on S1. The upper control (13) uses the true support $`B_0`$ and is elementary given the reviewed comparison.

Concatenate any number of these low slots. The same designation argument with no high rows yields $`O(tm\log(2m))`$ factors for $t$ slots. This includes every low subfamily from row selection on these structured rows. It does not cover all binary weights of the graph, nor arbitrary changes to the price outside this family.

The same estimate holds for their **ambient** menus $`(n^2+1)u+\pi^\top w`$. For clarity let $`C_0`$ bound the size of any clique, a constant depending only on $k$. Use $`M=C_0+2m`$ and all slots at once in (13). Put the conflict penalty in the column-only term and sum the corrections $`4m\beta_i(z_i)`$ there. If every pattern is valid the ambient score is at most $`B_0`$. If some pattern is invalid the raw ambient score is at most $m$, since conflicts lose to zero and a feasible word activates at most one slot. In the last line use $`2C_0 H`$ in place of $2H$ across all slots. Even malformed words can change the score in a block by at most $`2C_0`$. All box directions are embedded in the retained coordinates, so the primary penalty does not affect the negative score. This proves the assertion with one column decomposition per translated word.

## Costs and check

The box and the comparison use only sign readings, bounded block tables and affine parity relations. The shift, ranks and equality bases are existence data. The factorization gives an outer lift on just these rows by [the same slack equations](parity.md#one-factorization-for-every-column). There is no claim of a small lift for the full sum, no general construction for hard optimization, and no transfer from printed bit length to mean slack. A user of (10) must pay for scale or test more than the listed rows to obtain an unrestricted inequality bound.

[Box.lean](Box.lean) checks the off-space column budget and the split (13) using the [pinned invocation](flats.md#checks). Both lists contain only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B box.py` here. On two pairs with fixed parities the check covers 8,704 entries, including 448 excessive raw scores, 3,584 entries after erasures and 136 zeros. This tests the signs and nonnegativity of the split. It does not recheck the earlier full linear-map theorem or S1.
