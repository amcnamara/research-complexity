# Independent review of the full-grid measurement bound

**Confirmed for every sufficiently large integer $u$.** One bank of at most $`u^3`$ real scalar products works for every real $`u\times u`$ matrix $W$. Each $`a\in\{0,\ldots,u^4-1\}^u`$ specifies a single set of labels and a linear decoder for the whole of $`W^\top a`$. The maximum number of distinct labels read is

```math
 O\!\left(u^2\left(\frac{\log_2\log_2 u}{\log_2 u}\right)^2\right)
 = o(u^2/\log u).
```

This is an existence result with free addressing and unrestricted real precision. Choose the successful binary tables, bases and column minor once per size, breaking any ties by a fixed order. The choice of labels and the decoding coefficients depend only on the design and request.

**Source and exposure.** This checks the [full-grid proof](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/grid.md) and its [sign input](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/signs.md) in `ql-build` at `2ad94bc4d09a8f32109e64b5075b42851581e685`. I had reviewed the opening sign transfer on `ql-check` and seen the sprint, the BUILD question and the earlier grid scale. I had no prior exposure to this proof. I froze a new test before receiving the citation. The default pin includes the whole ticket and its result. I inspected all 15 files, verified every recorded SHA-256 against the Git objects and checked identical bytes on `origin/main` at `3e115769aa598f8243b30b9075444c876906acab`.

## What could have gone wrong

The frozen test asks whether a single list spans all the target matrices $`a e_b^\top`$. A perturbation orthogonal to the selected forms must be invisible to every output. I checked this by recovering the coefficient of **every matrix unit** at every output, keeping each list fixed during the check. This tests a possible change of list with the output and a possible change of stored forms with the request. I also charged the entire union of digit calls, including the correction word. The finite tests below support the following general argument.

## One list on a real rectangle

For $`n\ge2`$ use $`m=n^2`$, $`r=8\lceil\log_2(2n)\rceil`$, $c=4r$, $`G=(\mathbb F_2^c)^{2n}`$ and $`D=|G|=2^{2nc}`$. Write $`\psi_\omega(h)=(-1)^{\omega\cdot h}`$ for a Walsh character. Group addition and character exponents use arithmetic modulo two. The coefficients of the bank and decoder are real.

**An independent check of the weights.** Write $`p=2r`$ and let $`K_k(w)`$ sum the Walsh signs of all weight-$k$ masks at a word of weight $w$ in $2p$ bits. For $`0\lt w\lt2p`$ sum over the words obtained by flipping one bit. Each mask changes sign on exactly $k$ of the flips, so

```math
 (2p-w)K_k(w+1)+wK_k(w-1)=(2p-2k)K_k(w).
```

For $k=2b$ the central value is $`K_{2b}(p)=(-1)^b\binom pb`$ by expanding $`(1-v^2)^p`$. Complementation preserves the even sums. For $`0\le t\lt r`$ divide $`K_{2b}(p+t)`$ by its central value. The ratios start at $1$ and $`1-2b/p`$. The recurrence expresses the next ratio by multiplying the current one by $`2p-4b`$, subtracting $`p+t`$ times the previous one, and dividing by $`p-t`$. Thus the ratio at distance $t$ is polynomial of degree at most $t$ in $b$ and equals one at zero. Interpolation at the $r$ odd nodes $`1,3,\ldots,2r-1`$ gives precisely the weights of [signs (3)](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/signs.md#L25-L51), common to the whole band. The admitted mask weights are all two modulo four.

**One minor for all inputs.** Keep a row $`\omega=(U,V)\in G`$ when every $`U_\alpha+V_\beta`$ has weight strictly between $r$ and $3r$. For a fixed pair under a uniform row the weight $w$ satisfies $`\mathbb E(3^w+3^{c-w})=2\cdot16^r`$ by independent bits. A failure costs at least $`27^r`$. The probability of any failure is at most $`2n^2(16/27)^r\le1/2`$ since $`(27/16)^8\ge4`$. This uses no independence between pairs. The retained rows of the Walsh matrix $P$ are orthogonal by translation. Fix a nonsingular column minor $`P_J`$ of order $`j=|J|\ge D/2`$. The data have precisely these $j$ columns.

**A unit test for all signs.** In [signs (5)](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/signs.md#L72-L108), take the data unit in row $`i=(\alpha,\beta)`$ and column $`s\in J`$. Insert a mask $A$ in slots $`\alpha,\beta`$ of the two arrays and zeros elsewhere to get a shift $t$. The unit contributes at just $h=s+t$. The lookup at $`(h,y)`$ multiplies this contribution by the interpolation weight and $`\psi_y(t)`$. For $`h=(X,Y)`$ set $`S(h)_{\alpha\beta}=\sum_{k\lt l}X_{\alpha k}Y_{\beta l}`$. Then $`S(t)=e_i`$ because $`\binom{|A|}{2}`$ is odd. Given $`x_i=(-1)^{z_i}`$, choose $`y_h`$ representing the linear functional $`t\mapsto z\cdot(S(h+t)+S(h)+S(t))`$. The same $`y_h`$ works for every shift. With $`\tau_h=(-1)^{z\cdot S(h)}`$ we obtain $`\tau_h\psi_{y_h}(t)=\tau_s x_i`$. The transform adds a factor $`\psi_\omega(h)=\psi_\omega(s)\psi_\omega(t)`$. Since $`\psi_\omega(t)=(-1)^{(U_\alpha+V_\beta)\cdot A}`$ the weighted shift sum is one by interpolation, leaving $`\tau_s x_i P_{\omega s}`$. Inverting $`P_J`$ and then multiplying by the column signs gives $`x_i e_s`$. This verifies the response on a basis with $`D^2`$ fixed scalar forms and $D$ common readings for every sign word. No ambient output outside $J$ is required.

## Audit of the outer signed identity

[Grid (8)](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/grid.md#L14-L66) needs fixed factors $`D_l(r,k),v_l(e)`$ and integer addresses on a box. With $`t_0=\lceil4\log_2 u\rceil`$, the required coefficient identity is

```math
 \sum_{l=1}^N h_l(b)D_l(r,k)v_l(e)=b_r\mathbf 1_{\{k=e\}},
 \qquad |b_r|\lt2^{t_0},\qquad |h_l(b)|\lt2^f.
```

Here $`b\in\mathbb Z^R`$, $r$ is an outer row, $`k,e\in\{1,\ldots,K\}`$ and $N$ counts paths. A general rank estimate would leave the address size unchecked.

1. **Restriction.** For a length $`t\ge2^{16}`$ put $`d=\lceil\log_2(2t)\rceil`$, $`w=\lfloor t/64\rfloor`$ and $M=w+2d$. In the printed notation I get the six trace monomials $`af'j,bhj,cij,agl,d'hk,eik`$. For left and middle indices $`\sigma,\sigma'`$ and digit indices $`\kappa,\kappa'`$ in the three factors use weight $`2(\mathbf1_{\sigma'=1}-\mathbf1_{\sigma=1})+\mathbf1_{\kappa'=2}-\mathbf1_{\kappa=2}`$. The remaining terms are $`bf'j,-cil,-d'gk,eil,egk,egl`$ with weights $`2,1,1,1,1,2`$. Fix a word triple in the product of $M$ copies. The coefficient before the restriction is the product of the local coefficients, by distribution over all term choices. Its weight sums to zero when both middle words have $2d$ ones and both digit words have $d$ twos. A negative local weight gives a zero factor. Otherwise all weights must be zero and the product is exactly the trace coefficient. Every nonvanishing path uses the fifth term at most $2d$ times, since it forces the first middle symbol on the left. Keeping all such paths costs $`N_t=\sum_{s=w}^M4^s\binom Ms`$.

2. **Simultaneous bases.** There are $`K_t=2^w\binom Mw`$ middle words. At any one, the allowable row and digit words form a Cartesian product. A row is forced in the $2d$ positions marked one and free elsewhere. Digit twos occupy $d$ of those marked positions. The two sizes are $`2^w`$ and $`\binom{2d}d\ge2^d\ge2t`$. Set $`R_t=2^w-2M-2`$. Assign one independent uniform binary vector $`p_\rho`$ of length $`R_t`$ per row word and one $`q_\kappa`$ of length $t$ per digit word. A fixed nonzero binary functional annihilates a list of $s$ such vectors with probability $`2^{-s}`$. Summing over functionals and middle words bounds failure by
   $`K_t(2^{R_t-2^w}+2^{-t})\le1/4+2^{2M-t}\lt1`$. Overlap between different lists is harmless for this union bound. Pick a successful assignment. Each chosen binary basis has odd determinant as an integer matrix, so the same bases work over the reals.

3. **Which factor sees the request.** Write $`X(b)`$ for the $`t\times R_t`$ signed magnitude bits and $`\beta=(2^i)_{0\le i\lt t}`$ so $`\beta^\top X(b)=b^\top`$. Take arbitrary $`U\in\mathbb R^{R_t\times K_t}`$ and output test vector $`z\in\mathbb R^{K_t}`$. For a middle word $`\sigma`$, let the first factor express the column $`U_{:\sigma}`$ in the corresponding row basis and the second express $`z_\sigma\beta`$ in the digit basis. Give unused entries zero coefficients. Only the third factor sees $b$, through entries $`q_\kappa^\top X(b)p_\rho`$. The Cartesian product makes the trace for this middle word exactly $`z_\sigma b^\top U_{:\sigma}`$. Hence the full expression is $`b^\top Uz`$. Each path is a product of a fixed linear form in $U$, a fixed linear form in $z$ and a signed integer function of $b$. Testing $U$ and $z$ on units gives the displayed identity at this length. Basis inverses affect only the fixed data and output factors. Each third entry is an integer of magnitude at most $`tR_t`$. Each local third form has absolute coefficient sum at most two, so the address magnitude is bounded by $`2^M tR_t`$. Its bound has logarithm at most $`M+\log_2 t+w\le t/16\lt\lfloor t/2\rfloor`$.

4. **Composition.** On product rows $`(r,s)`$ the next stage receives the vector $`(h_l(b_{:s}))_s`$ for each first path $l$. The preceding magnitude bound is strict at the next box size. Contracting the second paths first returns $`h_l(b_{:s})`$ times the second output delta. Contracting the first paths then returns $`b_{rs}`$ times both deltas. The data and output factors multiply on disjoint indices. This order uses no additivity of the address functions. Stop at the first length $`f\lt2^{16}`$ under integer halving. The lengths used sum to at most $`2t_0`$, so the products of the dimensions satisfy $`R\le2^{t_0/32}`$ and $`K\le2^{t_0/8}`$ by $`R_t\le2^{t/64}`$ and $`K_t\le2^{2M}\le2^{t/16}`$.

### A uniform bound on accumulated loss

For $`2^k\le t\lt2^{k+1}`$ with $`k\ge16`$, $`d\le k+2`$ and $`w\ge2^{k-6}\gt16(k+2)`$. Hence $`M\le t/32`$, $`\log_2 t\le w`$ and $`R_t\gt0`$. The first term in the path count is $`2^w K_t`$. The successive ratios are $`4(M-s)/(s+1)\le8d/(w+1)`$. Put $`\delta_t=(2M+2)/2^w`$ and $`\eta_t=8d/(w+1)`$. Then

```math
 \frac{N_t}{R_tK_t}\le\frac{1}{(1-\delta_t)(1-\eta_t)},\qquad
 \delta_t\le 2^{-k},\qquad
 \eta_t\le512(k+2)2^{-k}.
```

Indeed $`2M+2\le2^k`$ and $`w\ge2k`$. Halving visits each dyadic interval at most once. The sum of all these losses is at most $`\sum_{k\ge16}(1+512(k+2))2^{-k}=9729/32768\lt1/3`$. A product of factors $`1-x`$ for $`0\le x\le1`$ is at least one minus the sum of the $x$ values, by induction. Consequently the **total** number of paths satisfies $`N\le3RK/2`$, uniformly in the starting length.

## The full-grid test

Use $`\lambda=\log_2 u`$ and $`n=\lfloor\lambda/(512\log_2\lambda)\rfloor`$. Take $`\lambda\ge2^{14}`$ for the following estimates. Then $`n\ge2`$ and $`n\ge\lambda/(1024\log_2\lambda)`$ because the unfloored expression is increasing and already exceeds two. We have $`c=32\lceil\log_2(2n)\rceil\le64\log_2\lambda`$, so $`2nc\le\lambda/4`$ and $`D\le u^{1/4}`$.

**Bank before request.** Pad with zeros to tiles of $Rm$ rows and $Kj$ columns. Partition a tile into $`m\times j`$ blocks $`U_{rk}`$. For every path use the sign bank on $`Z_l=\sum_{r,k}D_l(r,k)U_{rk}`$. Precompose each of its scalar forms with this fixed map and with zero padding. The resulting form is exactly an inner product with a real square matrix, whose entries are its values on the matrix units. No separate reading of $`Z_l`$ occurs.

**One set before data access.** For the tile request $`a_{ri}`$, padded by zero, set $`y_{li}=h_l((a_{ri})_r)`$. Every input coordinate is below $`u^4\le2^{t_0}`$ and the resulting addresses have magnitude below $`2^f`$. Encode $`y_l`$ as low bits $`q_0,\ldots,q_{f-1}`$ and a negative flag $`q_f`$. The low bits encode $`y_l+2^f q_f`$. For each bit word use the sign request $`2q_b-\mathbf1`$ and use the all-positive word once across all bits. With $`\gamma_b=2^b`$ for $`b\lt f`$ and $`\gamma_f=-2^f`$ we have

```math
 Z_l^\top y_l=
 \tfrac12\left(\sum_{b=0}^f\gamma_b Z_l^\top(2q_b-\mathbf1)-Z_l^\top\mathbf1\right),
```

since $`\sum_b\gamma_b=-1`$. This costs at most $`(f+2)D`$ labels per path. Take the union $`S_a`$ across calls, paths and tiles. Each reused label has a single reading and a vector of coefficients obtained by adding its contributions.

**Simultaneous span.** Consider an original matrix unit in tile block $`(r,k)`$, at inner row $i$ and column $s$. For output $`(e,b)`$ in the same column tile the coefficient is

```math
 \mathbf1_{\{s=b\}}\sum_l v_l(e)D_l(r,k)h_l((a_{r'i})_{r'})
   =\mathbf1_{\{s=b\}}\mathbf1_{\{k=e\}}a_{ri}.
```

Other column tiles give zero. These are precisely the coefficients required by every $`a e_b^\top`$ in global coordinates. Summing row tiles and discarding padded outputs is linear. There is no extra list per output and no exceptional request.

**Worst cost.** Both sides of a tile are at most $u$ since $`Rm\le2^{1/32}u^{1/8}\lambda^2`$ and $`Kj\le2^{1/8}u^{3/4}`$ in this range. Thus rounding up either tile count costs at most a factor two. The number of copies of the sign bank is at most $`4u^2 N/(RKmj)\le6u^2/(mj)`$. Since $`j\ge D/2`$, the resulting bounds are

```math
\begin{aligned}
 L &\le 12u^2D/m \le 12u^{9/4}/m \le u^3,\\[0pt]
 \max_a |S_a| &\le 12(f+2)u^2/m
 \le 12\cdot65537\cdot1024^2\,u^2(\log_2\lambda/\lambda)^2.
\end{aligned}
```

The ratio of this last bound to $`u^2/\lambda`$ tends to zero because $`(\log_2\lambda)^2/\lambda\to0`$. Every estimate holds throughout the size range, including changes of recursion depth.

## Verification and attribution

**Independent exact tests.** [stress.py](stress.py) uses no parent code. It expands the five products and tests a three-factor restriction with 124 surviving path slots on all 49 signed input pairs in $`\{-3,\ldots,3\}^2`$. The full interface test uses a separate two-row signed digit map followed by that restriction. The sign side uses a nonorthogonal three-column minor, two mask weights and a slot shared by three shifted columns. All reachable nontrivial forms are fixed before constructing the requests. The test merges actual labels before decoding.

At $u=19$, tiles have 16 rows and 18 columns. A mixed request includes zero, the maximum and adjacent values across carry boundaries. The other requests are constant maximum and maximum only in the last row. All $`3\cdot19^3=20577`$ unit-output coefficients matched. Intermediate addresses ranged from $-6$ to $6$. Omitting the positive reference produced 12 wrong inner coefficients on a zero address vector. These deliberately small parameters test the identities only. The miniature bank exceeds the cubic allowance. Separate integer checks bound storage and access at 12 sizes with input lengths $`2^k-1,2^k,2^k+1`$ for $`k=16,17,18,20`$, enclosing all possible rounded choices of $n$. The uniform conclusion rests on the proof above.

**Formal coverage.** I replayed the pinned `check.sh`, including its two Python tests and eight Lean modules. The following review files provide additional checks.

- [TraceCheck.lean](TraceCheck.lean) checks the local coefficient table and proves `pruned` for arbitrary tensor length, given total weight zero and the prescribed first-symbol count.
- [SharedGrid.lean](SharedGrid.lean) proves `Stage.chain` for signed box identities. `withMinor` uses the actual pinned `SignedDictionary.allSigns`. The lift verifies the signed bit expansion, linear preprocessing, shared calls and merging, with cardinalities for storage and the common list in `GridReads`. From that statement and the dimension and input-length bounds, `square` gives fixed real matrices and one exact common set per grid word, including padding.
- **Hand coverage.** The conversion of weight counts to the hypotheses of `pruned`, simultaneous binary basis extraction, trace substitution, address magnitudes, construction of the individual `Stage` witnesses, counts and asymptotic bounds are hand arguments. The Lean checks do not by themselves establish the asymptotic theorem.

From the repository root run `python3 -B programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-check-build/replay.py`. It reads the parent from the pinned Git revision and checks the hashes in the published review record. It runs the independent tests and compiles the eight parent and two review modules in isolation. I used Lean 4.19.0 with `--trust=0`, warnings as errors and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`.

**Attribution.** I reviewed the construction submitted by `ql-build`. Its [attribution record](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/evidence.md#L43-L50) credits earlier tagged parity and signed address work, the partial product to Schönhage and extraction methods to Lee. It identifies related transform and interpolation work by Feinsilver–Schott and Alman–Williams. This is the parent’s attribution. I used only the pinned package, deriving the needed identities without an external research premise. Priority remains open. The verdict covers only the assigned full-grid measurement statement.
