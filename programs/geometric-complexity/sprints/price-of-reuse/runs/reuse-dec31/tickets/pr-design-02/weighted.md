# A sharp cost for several response spaces on one supplied lift

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · author result.** The supervisor's [response space estimate (2)](../../reports/2026-12-31-143400-response-spaces.md) at `473a023e0ac75430cdec11096241aa13a53b2979` needs an **upper** bound on the weighted cost to infer a physical lower bound. At every child of a single parent we can force cost $`\Theta(dm^2)`$ on $`\Theta(dm)`$ active positions. This holds even if the spaces are chosen after the child, with an arbitrary invertible change of payload coordinates at every end for each space. The lower bound applies to spanning the target functions alone. The simultaneous mixed responses at fixed left coefficients and zeros are unique in the new system. The active count here concerns that system. Old auxiliary positions in Section 5 can add up to $a$ further active positions.

This strengthens a test on one supplied list. It **does not** refute (2). The example is already large at that parent and a redesign at the same width eliminates the high cost. It leaves open a bound on thin stages or on a whole path after paid replacements. Section 5 realizes the example on exact pairs for all real prices, separates the old lift and gives the width and choice quantifiers. Section 4 prices arbitrary old residuals.

## 1. A mixed version of the distinct controls

Use the [brief](../../../../SPRINT.md) and [the actual identity (1)](masks.md) with $`d=2f`$ data bits and $`m\in\{2f,2f+1\}`$ payloads. Write $`A=(a,s)`$, $`V=(v,t)`$ for the start and end masks, with $f$ free bits and $f$ control bits. Assign each payload $p$ to one control $`\sigma(p)`$, with two or three payloads per control. Use $f$ sufficiently large. The supervisor's Section 3 assigns distinct selectors to separate payloads. On that table the raw scalar functions require quadratic dimension but separate spaces are cheap. On [our earlier blocks](masks.md) even a single common space is cheap, despite the cost of affine grouping. We mix **across** the control classes at each free bit, independently at different bits.

Let $`r_c=1+c`$ and $`R_A=\mathrm{diag}(r_{s_{\sigma(p)}})_p`$. For each free bit $i$ and color $`c=0,1`$ choose a strictly positive $`m\times m`$ matrix $`B_{ic}`$ sufficiently close to identity that $`B_{ic}^{-1}R_V^{-1}\mathbf 1`$ is strictly positive for every $V$. Choose all entries together algebraically independent over the rationals. An open box of admissible matrices exists by continuity. Choose one number in each interval successively, avoiding the countably many reals algebraic over the field so far. This choice uses the real model of the brief.

Define the nonnegative matrix $U$ with rows $`(A,p)`$ and the following columns. Use $`u_{\ell p}(A)=-U_{A,p;\ell}`$ and let $`S_A`$ be the union of row supports at $A$.

* Use the $m$ constants $`[p=j]`$.
* For each free $`i,c`$ use $m$ signal positions with coefficient row $`[a_i=c]\,(R_A B_{ic})_{p,*}`$.
* For each payload $j$, control $`k\ne\sigma(j)`$ and color $c$, use a direct position $`[p=j][s_k=c]`$.
* For each $`j,c`$ use $`f+1`$ positions with coefficients $`[p=j][s_{\sigma(j)}=c]g_l(a)`$, called gates. Use the positive affine basis $`g_0=1-\sum_i a_i/(2f)`$, $`g_i=(1+a_i)/(2f)`$ for $`1\le i\le f`$. Its sum is $`3/2`$. The slopes and the sum show it spans all affine functions.
* For **every** pair of data bits $`i\lt j`$ use the four common columns $`L_{ij}^{ce}=[A_i\ne c]+[A_j\ne e]+(A_i-c)(A_j-e)`$ from masks.md.

Thus for $`P=\binom d2`$ the width and active count are
```math
        F=m+6fm+4P,\qquad |S_A|=m+3fm+3P .                         \qquad (16)
```

Use the space $`\mathcal W`$ of functions of $`(A,p)`$ spanned by affine functions of $A$ separately at each $p$, the products $`a_i s_{\sigma(p)}`$ separately at each $p$, and common quadratic monomials $`A_i A_j`$ independent of $p$. The common monomial coefficients are unambiguous. For a free-control pair choose a payload assigned to a different control to read its coefficient. All other pairs have no private product.

The columns outside $`S_V`$ form a basis of the subspace $`\mathcal W_V`$ vanishing at $V$ for every $p$. First subtract the common quadratic terms using the unique surviving column for each pair. For each $p$ on the slice $`s_{\sigma(p)}=t_{\sigma(p)}`$ the rest is affine, zero at $V$. Direct positions give all other control differences. The signals give all free-bit differences by the invertible matrices $`R_V B_{i,1-v_i}`$. After subtracting these uniquely determined terms, the remainder vanishes on the slice. On the opposite slice it is affine in $a$ only, so the surviving gates give it uniquely. Adding the constants spans $`\mathcal W`$.

In particular the solution of
```math
       \sum_\ell U_{A,p;\ell}D_\ell(V)=(V-A)e_p^\top,\qquad
                 D_\ell(V)=0\quad(\ell\in S_V)                      \qquad (17)
```
is unique entry by entry. Here $`e_p`$ is a payload unit vector. The common quadratic and constant slots are zero. For signal $`i,c`$ only $`v_i\ne c`$ can respond, and then only in free row $i$, with the $m$ slots there forming the rows of
```math
                    (v_i-c)B_{ic}^{-1}R_V^{-1}.
```
Direct positions supply the corresponding control coordinate only. At payload $p$ the remaining correction at color $`c\ne t_{\sigma(p)}`$ in free row $i$ is
```math
           (v_i-a_i)(1-r_c/r_{t_{\sigma(p)}}).
```
The selector coordinate needs $`t_{\sigma(p)}-c`$. Expand both corrections in the gate basis at that color. These formulas follow by substitution on both slices. All rows, including those at losing crosses, use the same coefficients.

## 2. The cost and a way to remove the coordinate changes

Fix any child $A$. Use any finite collection of scalar function spaces on the full end cube. In one space of dimension $r$ form a list of combinations of the $`D_\ell(V)`$ supported on $`S_A`$, with coefficients common across ends. Multiply all resulting matrices on the right by any common invertible $`T(V)`$, possibly different at each end. Require every scalar entry to belong to the space. Their linear span must contain $`(A-V)h^\top T(V)`$ for all $h$ in a subspace $H$ of dimension $k$. Different spaces can use different lists, transformations and subspaces, with $`\sum_g H_g=\mathbb R^m`$. Write $`s_*`$ for the sum of support sizes in this list. We will prove
```math
           \frac rd s_*\ \ge\ c_0 dm k,\qquad
           \sum_g\frac{r_g}d s_{*,g}\ \ge\ c_0 dm^2                 \qquad (18)
```
for an absolute $`c_0\gt0`$. The upper bound follows using the $m$ given coefficient vectors and the space of affine functions with $`T(V)=I`$. We need no restriction on the number or timing of the spaces.

Assume $`k\ge1`$. We have $`r\ge d`$ by evaluating one nonzero transformed target on the $d$ one-bit flips of $A$. Each resulting matrix has a different single nonzero row, so the evaluation rank is $d$. More generally stack all entries in a list into a vector per end. These vectors span at most $r$ dimensions by the function space condition.

Write $J$ for the number of combinations. In free row $i$ divide by $`\delta_i=1-2a_i`$ and put $`x_i=[v_i\ne a_i]`$. Let $`F_i`$ be the $`J\times m`$ list coefficients on the active signals of bit $i$. Put $`B_i=B_{i,a_i}`$ and $`C_i=F_i B_i^{-1}R_A^{-1}`$. At each payload $p$ each list member's gate coefficients define a functional on affine functions of a variable free mask $`a'`$ by pairing with their coordinates in the $`g_l`$ basis. Let $D$ be the $`J\times m`$ array of these functionals applied to $`1`$, and $`K_i`$ the array applied to $`\delta_i(a_i-a'_i)`$. Here the letter $D$ without a subscript denotes the gate array only in Sections 2–4. The same array $D$ occurs for **all** free rows. Before applying $`T(V)`$ the scaled free rows of the list form the matrices
```math
        M_i(V)=x_i C_i+\big(x_i(D-C_i)+K_i\big) W,
        \qquad W=I-R_A R_V^{-1}.                                   \qquad (19)
```
Indeed the signal term is $`x_i C_i(I-W)`$, and $`\delta_i(v_i-a'_i)=x_i+\delta_i(a_i-a'_i)`$ gives the gate term.

For $`h\in H`$ choose its spanning coefficients $`\lambda`$. Cancel $`T(V)`$ at each end. At unchanged controls, flipping free bit $i$ gives $`\lambda^\top C_i=-h^\top`$. With all controls flipped compare $`x_i=1`$ and $`x_i=0`$. Now $W$ is invertible, so $`\lambda^\top D=-h^\top`$ also. In particular each $`C_i`$ has row space containing $H$ and $`\mathrm{rank}(D)\ge k`$.

**Batch test.** Take any disjoint batches $b$ of free bits. Stack the matrices $`C_i`$ in each batch to form $`C_b`$ and write $`D_b`$ for a stack of copies of $D$. On the list rows of that batch project by $`\pi_b`$ onto the quotient by the column space of $`C_b`$. Use the direct sum $`\pi`$ of these maps, discarding unused bits. Then
```math
               3r+m\ \ge\ \sum_b\mathrm{rank}(\pi_b D_b).           \qquad (20)
```

Indeed flip exactly the free bits of one batch $b$ and flip exactly one control. After applying $`\pi`$, the list stack in (19) becomes
```math
           \big(\iota_b\pi_b D_b+\pi K\big) W T(V)
```
with $K$ the stack of $`K_i`$ and $`\iota_b`$ the inclusion in the indicated summand. Its rank is at most three because only two or three payloads use that control. The resulting matrices span at most $r$ dimensions. Choose a basis **from** these matrices. Their combined column span has dimension at most $`3r`$. Right multiplication by $`T(V)`$ preserves each column span. Running over all controls therefore puts every column of $`\iota_b\pi_b D_b+\pi K`$ in that combined span. Adjoin the at most $m$ baseline columns of $`\pi K`$ once. The batch images left over are in direct sum, proving (20). This step uses a projection on list and free indices only. It requires no regularity of the changes on payloads.

## 3. Two parameter counts

We use the elementary fact that $N$ algebraically independent real numbers cannot all be rational functions over the rationals of fewer than $N$ reals. Indeed the monomials of degree at most $L$ in those numbers grow in count as $`L^N`$. Clearing a common denominator to power $L$ expresses them by polynomials of degree $`O(L)`$ in the parameters, of smaller order in dimension if the parameter count is lower. A nontrivial rational relation would follow. Inverting any of the mixing matrices preserves algebraic independence of the full collection because it is an invertible rational substitution. Supports, choices of pivots and other finite index sets can be fixed at the putative solution. The parameter arguments below do not assume the list is independent of the chosen matrices.

Write $`s_i`$ for the number of nonzero entries of $`F_i`$ and $`l_i=\mathrm{rank}(F_i)`$. In particular $`s_*\ge\sum_i s_i`$. First suppose at least $`f/2`$ indices have $`l_i\lt m/2`$. Denote these by $I$. Express a single row basis $N$ of $H$ as combinations of the rows of each $`C_i`$. Thus $`N R_A B_i`$ is given by a $`k\times l_i`$ matrix times $`l_i`$ independent rows of $`F_i`$. The matrix $`N R_A`$ has rank $k$. Given $N$, the $`s_i`$ entries, the combination coefficients and all but $k$ pivot rows of $`B_i`$, one can solve for those $k$ rows. Algebraic independence of the $`B_i`$ gives
```math
            \sum_{i\in I}s_i\ \ge\ \sum_{i\in I} k(m-l_i)-km
                              =\Omega(fmk).                         \qquad (21)
```
The cost $`km`$ of the common $N$ was paid once. Since $`r\ge d`$, this proves the first inequality of (18) in this case.

Otherwise group the at least $`f/2`$ indices with $`l_i\ge m/2`$ into disjoint batches of eight, discarding at most seven. There are $`\Omega(f)`$ batches and already $`s_*\ge fm/4`$. For a batch with $`\mathrm{rank}(\pi_b D_b)\le k/2`$, the column space of $`D_b`$ meets that of $`C_b`$ in dimension at least $`h=\lceil k/2\rceil`$. This follows by rank-nullity on the column space of $`D_b`$. Choose $h$ independent columns in that intersection, allowing linear combinations. Each is a repeated vector across the batch. Thus for some $`m\times h`$ matrix $Y$ of rank $h$ and a common $`J\times h`$ matrix $Z$ of rank $h$ we have
```math
              F_i B_i^{-1} R_A^{-1} Y= Z\qquad (i\in b).            \qquad (22)
```
Pay for $`mh`$ parameters of $Y$ and the $`s_i`$ entries for the whole batch. Keep one inverse matrix in full. Equation (22) there determines $Z$. For each of the other seven inverse matrices the linear map $`X\mapsto F_i X R_A^{-1}Y`$ has rank $`l_i h`$. Indeed select $`l_i`$ independent columns of $`F_i`$ and $h$ independent rows of $`R_A^{-1}Y`$. The corresponding $`l_i h`$ entries of $X$ give independent images and suffice to span by expansion of the remaining factors. Solve for those entries from (22) and the others. All these operations are rational in the retained entries. Hence for any chosen first index $`i_0`$,
```math
          \sum_{i\in b}s_i\ \ge\ h\left(\sum_{i\in b,\ i\ne i_0}l_i-m\right)
                              \ \ge\ 5mh/2.                         \qquad (23)
```

If at least half the batches have this small projected rank, summing (23) gives the required support cost. Otherwise (20) gives $`3r+m=\Omega(fk)`$, hence $`r=\Omega(dk)`$ since $`r\ge d`$ and $`m\le d+1`$. Now use $`s_*\ge fm/4`$. This finishes the one-space proof. Sum the inequalities over spaces, using $`\sum_g\dim H_g\ge m`$. This accounts for every repeated appearance at its own weight, without adding the same estimates as physical costs.

## 4. Keeping the old residual

Here is a version of (18) for an arbitrary perturbation of the list readings. In Section 5 it applies to all choices of old preimages. At a fixed $A$ include the original positions of the old auxiliary lift in the lists if desired. Define the canonical list by putting the old mixed readings to zero and using (17) on the new coordinates with **exactly the same list coefficients**. For each space $g$, let $`E_g(V)`$ be the stack of the actual scaled free rows minus the canonical ones, **before** $`T_g(V)`$. Define
```math
   e_g=\dim\mathop{\rm span}\nolimits_{V}\mathrm{col}(E_g(V)),\qquad
   z_g=\dim\mathop{\rm span}\nolimits_q E_{g,q}(\cdot),
```
where $`E_{g,q}`$ is the matrix function of all scaled free rows at list index $q$. The second dimension uses functions, the first uses columns in the stacked row space. For some absolute $`c_1,c_2\gt0`$ we have
```math
 \frac{r_g}{d}s_{*,g}
    \ \ge\ c_1 dm \max\{0,\ \dim H_g-z_g-c_2 e_g/d\}.               \qquad (24)
```

In fact take linear spanning coefficients for a basis of $`H_g`$ and extend linearly. On a subspace of codimension at most $`z_g`$ these combinations kill the error as functions on all ends. Thus the canonical list spans those targets on the free rows. This suffices for the conclusions on $`C_i,D`$ and the parameter counts, using the remaining dimension as $k$. Still $`r_g\ge d`$ for every nontrivial **actual** group, from the actual full targets.

In the batch test project further by the image under $`\pi`$ of the combined error column space, of dimension at most $`e_g`$. This kills every error even after applying $`T_g(V)`$. The projected matrices again have rank at most three and span at most $`r_g`$ dimensions. When lifting back from this extra quotient the combined dimension can grow by at most $`e_g`$ in total. Consequently (20) holds with $`3r_g+m+e_g`$ on the left. In the last case of Section 3 this gives $`r_g\ge c dk-e_g/3`$ for an absolute $`c\gt0`$ by absorbing $`m\le 2r_g`$ into the left. The other cases are unchanged. This proves (24). Both losses in (24) can be recomputed from the supplied readings. Neither is independently a charge on the number of old inequalities.

## 5. One exact presentation at all prices

Use [the outer lift, detector and exact completion (7)–(14)](exposure.md) at `92480cb0c26e4d5740c87ddbb67b14b293c14d67`. In this section $`D=n(n+1)/2`$ again denotes output dimension. We give the changes and verify the needed hypotheses. Use (16) and the new $`\mathcal W`$ in (7). The elementary price evaluations $`\mathcal F z`$ belong to this space because all their quadratic coefficients in $A$ are common across $p$. All gate products added to the space are private. We keep the $m$ physical directions $`e_p^0`$ realizing constant columns.

**Reserve.** Replace the distance $`|A\triangle V|`$ in (8)–(9) by
```math
          b_V(A)=\sum_i [a_i\ne v_i]+N\sum_j[s_j\ne t_j],
```
with corresponding weights on the singleton marginal terms and detector directions. Use all pairs in (9). Choose $N$ sufficiently large first. The distance $`b_V`$ has strictly positive coefficients on every surviving signal, direct position and gate. Indeed the signal at orientation $`1-v_i`$ has coefficients $`B_{i,1-v_i}^{-1}R_V^{-1}\mathbf 1`$. Direct controls have coefficient $N$. On the opposite selector slice for payload $p$, with $`z=t_{\sigma(p)}`$, the gates supply the affine function
```math
            N+(1-r_{1-z}/r_z)\sum_i[a_i\ne v_i].
```
The leading constant has all positive gate coefficients by the constant sum of the basis. This proves strict positivity simultaneously for all $V$. The common quadratic coefficients of the distance are zero.

Now choose $M$ large. For a binary word image $c$ represent $`M b_V(A)+F_{A,p}\cdot c`$ just as in exposure.md Section 2. The constant part $`F_{V,p}\cdot c`$ is nonnegative, and each common pair coefficient on $`L_{ij}^{V_i V_j}`$ is the nonnegative product of the two corresponding data bits of the word. All remaining coefficients are positive for large $M$ by the distance calculation on the inactive basis, uniformly over the finite set of words and ends. This gives $`Z+C_n\subseteq O`$ by averaging. Here $Z$ is the bounded summand of (8) and $O$ is (7).

**Detector.** Use the weighted (9) with all pairs, choosing the cube bound last. After taking out the reserve, expand the remaining distance with the product law of the singleton marginals. Put the local pair probabilities on their own common quadratic columns. At a deterministic end $V$ this is strict exactly on the inactive basis, so the cone of minimizing normals at the anchor is precisely (10), by the same displacement proof. For a random singleton take two masks of positive product probability differing only on that bit. The first supplies the full noncommon part vanishing there. The second supplies arbitrary evaluations at the first mask. For a free flip this follows from the invertible signal matrix. For a control flip it follows from the direct positions at other payloads and the positive gates at assigned payloads. Thus all affine and private terms are spanned, and one positive column per pair supplies each common monomial. The detector point is interior in $Z$ by signed displacements. This proof uses no joint law of the pair probabilities.

**Completion and coefficients.** Begin with any fixed pair $`Q,R=Q+C_n`$ of widths $`a,b`$ in the full model. The same facet argument gives (11) with negative body $`Q+Z`$ and positive body $`R+Z`$. Costs in (12) now have $`z_0=2D+F+2d`$ and $`k_0=2d+4P`$, giving
```math
                 3a+b+2z_0+k_0+2D+2+F=3a+b+O(D).                  \qquad (25)
```
This preserves benchmark order for any benchmark starting pair, eventually under the $`n^3`$ cap. It need not preserve the cap for an arbitrary starting pair.

For each first child $A$ strict slack at an old minimizer plus the anchor rules out the exact convex hull block and the inactive columns of the outer lift. To determine actual coefficients one needs the further argument of exposure.md Section 5. Every nonconstant position occurs positively in some anchor. Their average with small positive increments on the $m$ constants therefore gives a common preimage strict on all outer coordinates. Perturbing in $`\ker U`$ annihilates the multiplier on that kernel. The inactive basis includes every common quadratic direction modulo the affine and private terms. The multiplier thus factors through evaluation at $A$. Varying the constants along $`e_p^0`$ gives exactly (14), hence (17) for successive differences with the sign of (1). This works for **every** optimal positive dual at the cumulative first payload prices. The old auxiliary $Q$ multipliers still pay exactly the old loss at each such price.

**Choices.** Use any continuations and any terminal negative optimizers. As in exposure.md Section 6, all common positive columns using one fixed old auxiliary preimage per end give the unique new table and zero old mixed rows. The old raw losses are retained on every cross. Thus (18) holds on this family for every starting pair. With $Q$ a point presented without inequalities it holds for all preimages and even for arbitrary re-solutions of the full mixed system with the same left coefficients. This unconditional example uses an exponential positive simplex. For general preimages at general $Q$ use (24). The deviations on the new slots are fixed by the old mixed terms via the inactive basis in (17), since the same dual differences retain the old contributions. These deviations need not be small. The $`Q=C_n`$ simplex example of exposure.md Section 6 can again shift the entire word into the old lift, leaving zero mixed readings on the new block. That starting pair is expensive too.

**Replacement test.** Keep the same bodies and convex hull completion. Replace just the $`B_{ic}`$ in (7) by identities. Each old signal column is a positive combination of its new group, so the outer projection can only grow. It still implies all the elementary bounds, hence every touching facet used in (11). The intersection remains exact at identical width. The natural cumulative multipliers and the common old preimages now allow a space per payload $p$, spanned by the affine functions and the products $`v_i t_{\sigma(p)}`$. Indeed this contains every entry of the signal, gate and direct responses for that payload, by the two-slice formulas. Use singletons once, omitting the zero responses. The weight is bounded and the total is $`O(dm)`$ at every first child. Thus (18) tests a supplied presentation. The earlier block argument in masks.md handles affine grouping even after large restrictions. The restriction boundary for the present weighted test is different.

**Restricting the ends after solving the full equations.** Fix every control bit of the ends. On the resulting $`2^{d/2}`$ masks the entire table (17) has affine entries. The signal denominator is constant, the gate coordinates are affine in the free bits, and the direct responses are constant. One space with singletons therefore costs $`O(dm)`$ at every start, including starts outside the slice. This escape holds on the specified common preimages.

Conversely suppose a set of ends projects onto the whole cube of all controls together with at least $`\eta d`$ free bits for fixed $`\eta\gt0`$. Keep just those free rows. Formula (19) there is independent of all omitted bits. Choose one actual end above each required pattern, with its actual invertible change. The single-free-flip tests give $`r\ge\eta d`$ for every nontrivial group by restriction to these rows. The two slope tests and the batch test still have every required pattern, and Section 3 now uses the retained number of free bits. This proves (18) with constants depending on $`\eta`$. These two cases leave arbitrary larger restrictions unclassified.

## 6. Verification and comparison

The [supervisor's selector example](../../reports/2026-12-31-143400-response-spaces.md) supplies the separate controls. [The earlier obstruction](masks.md) supplies positive mixing and the [exact presentation](exposure.md) builds on CUT and REGISTER as credited there. [JOINT's paid replacement](../pr-joint-02/pin.md) changes the available list. Bound (18) leaves such an operation available. The distinction from binary systematic storage in masks.md still applies. The parameter counts use independent real entries of a family we choose. They give no genericity premise for the pair in the unrestricted question.

In addition to the search in masks.md I checked local semantic results for sparse factorization and the offline academic graph titles for sparse linear factorization. The title scan over the same snapshots returned seven arXiv and 43 paper hits, with the leading matches about matrix computations. The targeted scan is incomplete. No new external theorem is used and priority remains open.

[Weighted.lean](Weighted.lean) checks the scalar rearrangement in (19), recovery of all batch columns modulo the shared baseline in (20) given the combined dimension bound and the control readouts, and pivot injectivity for (22). Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](weighted.py) solve all 16 inactive bases and check strict distance coefficients, 16,384 mixed entries and 2,048 entries of signed lists at four data bits and four payloads. They also check that the response entries are affine on each of four fixed-control slices. A separate two-batch example checks column recovery after invertible changes, with evaluation dimension four and combined dimension eight after adjoining the baseline. The examples use rational matrices and cannot establish algebraic independence. The rank estimates beyond the stated Lean coverage, parameter counts, residual, geometry and asymptotics are hand arguments. No independent review.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design-02
python3 -B "$d/weighted.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Weighted.lean")
node graph/github_math.cjs "$d/weighted.md"
```
