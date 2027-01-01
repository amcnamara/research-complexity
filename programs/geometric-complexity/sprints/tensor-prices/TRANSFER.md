# One distribution for every cut

[Spike](SPRINT.md) · [External statements and prior work](SOURCES.md) · [Exact controls](controls.py)

**Prelaunch arguments for independent challenge.** These are hand proofs and proposed tests. No new bound on unrestricted cancellation is asserted. The mathematical inputs below are elementary except for the indicated rectangle and linear programming results. The arithmetic correspondence motivates the questions. None of its conjectural applications is assumed.

## 1. The actual table

Use the [direct objective family](../objective-mixtures/MODEL.md). Take $`r=\lfloor n/12\rfloor\ge 3`$, $`k=3r`$, $`D=n(n+1)/2`$. The point $`p(x)`$ lists the single bits and pair products of an $n$-bit word. Write $`C_n=\mathrm{conv}\{p(x)\}`$. For an $r$-subset $A$ of the $k$ labels take

```math
 u_A(y)=-y_t+y_{st}+\sum_{i\in A}(y_{tv_i}-y_{sv_i})-\sum_{i\lt j,\ i,j\in A} y_{v_i v_j}.
```

Let $`u_i`$ now denote any probability mixture of these objectives. Every target maximum is zero, attained at the zero word. For every nonempty real polytope $Q$ in the same space take columns $`j=(x,q)`$ for all words and all vertices of $Q$. Write

```math
 M_{ij}=-u_i(p(x)),\quad T_{ij}=h_Q(u_i)-u_i(q),\quad S=M+T, \qquad a=\mathrm{xc}(Q),\quad b=\mathrm{rank}_+(S).
```

Both tables on the right are nonnegative. Width means one shared factorization, with no regularity or bit bound. Keep all pairs even at coincident sums. Lifts count inequalities, allow free equations, arbitrary affine projection and unbounded fibers. Fix a preimage of each column point in any lift of the sum. By LP duality the slacks there, paired with the nonnegative multipliers for each row, give $S$. The identical argument for $Q$ gives $`\mathrm{rank}_+(T)\le a`$. Thus

```math
 B(n)=\min_Q(a+b)\le V(C_n)=\min_Q\{\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)\}.
```

For a fixed body keep just the vertices of every closed optimizer cell in the probability simplex, including lower-dimensional cells. This is a finite row set $I$. On each cell $M,T,S$ are affine. A nonnegative factorization there extends by convex interpolation of row coefficients, with a choice of containing cell for every mixture. The same $I$ works for every positive dilation of $Q$. A grid chosen before seeing $Q$ has no such guarantee.

## 2. A price that allows different cuts

Consider a finite nonzero nonnegative tensor $X$, grouping indices at coincident sites. At each unordered nontrivial bipartition $C$ of the sites flatten to two indices. Let $`K_C(X)`$ be the convex hull of nonnegative rank-at-most-one matrices dominated entrywise by that flattening, read back as tensors. Include zero. For a probability law $P$ supported on the positive entries set

```math
 h_C(X,P)=\min_{R\in K_C(X)}\sum_e P(e)\log_2\frac{X_e}{R_e}, \qquad H_w(X)=\sup_P\sum_C w_C h_C(X,P).
```

Use zero contribution at zero probability and infinite loss for a missing positive entry. Weights are nonnegative with $`W=\sum_C w_C\gt0`$. One common $P$ is essential. Define $`F_w(X)=2^{H_w(X)/W}`$ and $`F_w(0)=0`$. The **support version** first replaces $X$ by its zero-one support. An atom there can be enlarged to the indicator of the rectangle given by its positive entries. A single cell is allowed, so all minima are finite. Compactness gives minimizers.

**A. One cut.** With a single cut of unit weight, $F$ is the least total nonnegative weight of a cover of $X$ by dominated atoms. A cover may exceed the table after summation. Indeed, write $`v_e=R_e/X_e`$ on positive entries. The largest minimum coordinate of the compact convex set of vectors $v$ equals $`1/c`$ for minimum cover cost $c$, by normalizing the weights. A separating probability vector $P$ has $`\mathbb E_P v\le 1/c`$ for every $v$ by finite-dimensional minimax. Jensen gives $`h_C\ge\log_2 c`$ for this law. A maximizing $v$ proves the reverse inequality for every law. Consequently

```math
 \mathrm{fc}(\mathrm{supp}\,X)\le c(X)\le\mathrm{rank}_+(X)
```

for matrices, where $`\mathrm{fc}`$ is fractional positive-rectangle cover cost. The first inequality replaces atoms by their support rectangles and the second uses the terms of an exact decomposition. For the support version the first inequality is equality.

**B. Operations.** For local nonnegative linear maps at the sites, $H_w$ cannot increase. For $`Y=LX`$ and a law on its positive entries, lift each output entry $f$ to input entry $e$ with probability $`L_{fe} X_e/Y_f`$. This one lift of the law works for every cut. For each cut, $`LR\in K_C(Y)`$, and the new ratio $`(LR)_f/Y_f`$ is the conditional average of $`R_e/X_e`$. Apply Jensen to negative log. For supports, select one contributing input per positive output, and push each rectangle to its Cartesian image under the local relations. Membership in the image has at least the old probability for the selected input.

For a direct sum tagged at **every** site, any nonzero atom on a cut lives in one block because both crossed blocks vanish. For block probability $p$, optimizing the split of the atom weights adds the binary entropy of $p$ to the conditional average of the two losses. Optimizing $p$ gives $`F_w(X\oplus Y)=F_w(X)+F_w(Y)`$. Forgetting the tags locally therefore gives

```math
 H_w\Big(\sum_{i=1}^L X_i\Big)
 \le \max_i H_w(X_i)+W\log_2 L .
```

Take nonnegative summands on the same sites. Signed alternatives can cancel and do not satisfy the hypotheses. For tensor products, product atoms and the marginals of any joint law give $`H_w(X\otimes Y)\le H_w(X)+H_w(Y)`$.

**C. Support product law.** For each cut and its rectangle hypergraph, the support loss is also $`\min I(E;J)`$, with $`E\sim P`$ and $J$ a random allowed rectangle containing $E$. Indeed minimize the mean relative entropy of the conditional rectangle laws from a reference law on rectangles. Fixing the channel makes its marginal optimal, giving the mutual information. Fixing the reference gives its conditional law on rectangles covering $e$, with loss minus log of the covering probability. This is exactly the convex hull formula.

For independent input laws on two tensors, project any rectangle of their product flattening onto the two factors. Both projections are allowed rectangles. Independence and the chain rule give

```math
 I(E_1,E_2;J)\ge I(E_1;J_1)+I(E_2;J_2).
```

Use independent near-maximizing laws shared over all cuts. Together with B this proves multiplicativity of the support $F_w$. The argument uses only the support channel. Section 4 tests its numerical analogue.

## 3. Geometric normalization and the cost of alternatives

For finitely many points in a real Euclidean space, project onto a standard Gaussian vector, sweep a threshold from minimum to maximum, and give each cut its expected interval length times $`\sqrt{\pi/2}`$. The expected absolute projection of a difference vector is its length times $`\sqrt{2/\pi}`$. The total weight separating any two sites therefore equals their distance. More generally the total weight splitting a nonempty subcollection $U$ is

```math
 W(U)=\sqrt{2\pi}\ \mathbb E_g\max_{u\in U}\langle g,u\rangle .
```

This is the normalized mean width used in the [OpenAI paper](SOURCES.md#euclidean-prices). For a shared $q$-valued equality label on $U$, each splitting cut has a diagonal flattening on the active labels and other cuts have a rectangle. The uniform law gives exactly $`W(U)\log_2 q`$ in both versions. Independent equality labels have additive prices by the support product law, since the tensor is binary. Adjoining trivial sites changes no price because the restricted cut weights aggregate to the old ones. Thus supply sites can be chosen separately before comparing the resulting tensors at fixed terminals. If all sites coincide use price zero on nonzero tensors.

Two cautions govern every application.

* Taking the weighted average of separately optimized log ranks loses the sum bound. On three collinear sites spaced one apart, a wire of alphabet $q$ on the first gap and a wire on the second each cost $`\log_2 q`$. For their tagged sum the two independently optimized cut ranks are both $`q+1`$. Their log sum exceeds the allowed $`\log_2 q+2`$ when $`q\gt1`$. One common law removes the excess.
* In a nonnegative sum exactly supported on graph-consistent tuples, a rectangle across a cut must fix all crossing edge labels. For independent uniform labels and $L$ summands, each of rank at most $R$ across its own cut with at least $d$ crossing edges, $`LR\ge q^d`$ follows just by counting. Recovering this on equality wires alone is a calibration. A new use must handle leaked entries, a genuine mixture, or a model allowing signed amplitudes with a justified conversion.

## 4. A numerical obstruction at a fixed law

Take five labels modulo five, $`\delta=1/32`$, and $A$ with diagonal one, entries $`\delta`$ at differences $`\pm1`$, and $`1/\delta`$ at differences $`\pm2`$. Use the uniform law $P$ on the five diagonal entries. Every dominated nonnegative rank-one atom can have at most two diagonal entries above $`\delta`$, since adjacent diagonal products are at most $`\delta^2`$. Its diagonal mass is at most $`2+3\delta`$. Jensen gives $`h(A,P)\ge\log_2(5/(2+3\delta))`$ for the sole cut.

In the tensor square take the five indicators of square submatrices on indices $`(i,2i+s)`$, one rectangle per residue $s$. Each is dominated since multiplication by two interchanges short and long differences. They partition the diagonal between them. The average gives $`h(A^{\otimes 2},P^{\otimes 2})\le\log_2 5\lt 2h(A,P)`$. This defeats the independent-law step for numerical products. The optimizing law for the full matrix could differ. No conclusion about multiplicativity of the supremum follows here.

For another obstruction, take a nonconstant Boolean predicate on $N$ bits and its accepting-by-rejecting Hamming distances $L$. For $`0\lt\epsilon\lt1`$, each oriented bit disagreement indicator multiplied by $`1-\epsilon`$ is dominated by $`L-\epsilon J`$. Giving each weight $`1/(1-\epsilon)`$ covers that matrix. Thus the infimum of the numerical cover cost over shifts is at most $`2N`$. Even demanding equality in the [FP gauge](SOURCES.md#nonnegative-analogues) fails here. Write

```math
 L-\epsilon J=(1-\epsilon)L+\epsilon(L-J).
```

Pay one per oriented indicator scaled by $`1-\epsilon`$. Split $L-J$ by rows or by columns, whichever is fewer. The pieces are nonnegative rank at most one, each dominated by $`L-\epsilon J`$, and each has weight $`\epsilon`$. Hence the exact gauge is at most $`2N+\epsilon\min(\#\mathrm{rows},\#\mathrm{columns})`$. Its infimum over shifts is at most $`2N`$ for every predicate. Taking products of this decomposition still gives that ceiling per copy in the infimum. The [Boolean transfer](SOURCES.md#program-transfers) counts the number of summands even if their coefficients are arbitrarily small. The order of choosing a shift and taking powers matters.

## 5. Contact reduction after arbitrary dilation

On the finite table in Section 1 call a cell a **contact** if $`T_{ij}=0`$. Define $`\eta(Q)`$ as the infimum of the total weights of nonnegative rank-one atoms on the **whole** table, each bounded above by $M$ on contacts and whose weighted sum dominates $M$ there. There is no entry bound off contacts. All atom entries must be finite. Write $`f(Q)`$ for the fractional cost of covering positive contacts by rectangles allowed to contain any cells except those with $`M=T=0`$.

```math
 f(Q)\le\eta(Q)\le\inf_{L\ge 1}c(M+LT)\le\eta(Q)+a .                 \qquad (1)
```

Replacing each atom by its support gives the left inequality. Restricting any numerical cover gives the next. For the upper bound take a finite near-optimal contact cover and a number $`\delta\gt0`$. Choose one finite $L$ large enough for every atom to be dominated by $`M+LT`$ and for $`M\le\delta LT`$ on all noncontacts. Add the at most $a$ terms of an exact decomposition of $LT$, each with weight $`1+\delta`$. This covers every entry. Take infima. Finite covers suffice by definition, even if a minimum is absent. Interpolate on each cell as in Section 1. This proves the comparison for the continuum too. For the support variant, rectangles from a factorization of $T$ cover the noncontacts, so

```math
 f(Q)\le \mathrm{fc}(\mathrm{supp}\,S)\le f(Q)+a .
```

A lower bound for $`a+\eta(Q)`$ valid for **every** $Q$ transfers to $B$. An inexpensive cover gives no exact factorization. Compare [DUAL's exact contact problem](../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md), which retains equality and common lifted columns. This relaxation allows overpayment. It might lose the whole gap.

## 6. Coordinated recovery

Fix one $Q$ first. In each of $t$ tests choose one actual mixture $`i_s(A)`$ for each subset $A$ of $m$ positions and one actual column $`j_s(B)`$ for each subset $B$. The choices can depend on the body and the test number, but each side sees only its own subset. Require

```math
 \prod_{s=1}^{t} S_{i_s(A),j_s(B)}\begin{cases}\gt 0 & A\cap B=\varnothing,\\[0pt]=0 & \lvert A\cap B\rvert=1 .\end{cases}\qquad (2)
```

Other entries are free. Intersecting pulled-back rectangles across tests multiplies their fractional cover costs at most. Disjoint pairs number $`3^m`$, and a positive rectangle avoiding single hits contains at most $`2^m`$ of them by [Kaibel–Weltge](https://arxiv.org/pdf/1307.3543v6#page=3). Hence

```math
 (3/2)^{m/t}\le\mathrm{fc}(\mathrm{supp}\,S)\le\min\{b,f(Q)+a\}. \qquad (3)
```

For continuum rows the support is the union of their participating finite-row supports. Extend each rectangle on $I$ to mixture rows using a chosen convex decomposition, including the mixture if some positively weighted constituent row belongs. This preserves legality and the cover. Conversely restrict to $I$. The price of a product is paid even when all tests use the same factors. If every $Q$ with $`a\le n^K`$ admits $`m=\Theta(n)`$ and $`t=o(m/\log n)`$ for each fixed $K$ at all sufficiently large sizes, then $B$ exceeds every polynomial. A polynomial $`a+f(Q)`$ on an unbounded sequence precludes that route. It leaves numerical tests available.

**Control in both directions.** Put $`q_B`$ at $`y_t=|B|`$, $`y_{tv_i}=2\mathbf1_{i\in B}`$ and all other coordinates zero. Their hull is an affine cube of lift cost at most $`2k`$. At a pure $A$, its deficit is $`|A\triangle B|`$. Cover the positive support on pure prices by $`2k`$ oriented disagreements and one column-only test that $B$ has mask size and the word loses at $B$. Thus pure probes alone need $`t\ge m\log_2(3/2)/\log_2(2k+1)`$.

Set $`m=r`$. Use $m$ free labels, a pin and $m$ fillers. For row $A$ use $`m+1`$ equally likely recipes. The first takes $A$ and no pin. Recipe $i$ takes the pin and takes label $i$ just when $`i\notin A`$. Fill uniformly to size $m$ from the fillers in every recipe. Free, pin and filler marginals are respectively $`1/(m+1),m/(m+1),(m-1)/(m+1)`$. All rows have the same cube optimizer. Use the word with $`(s,t)=(0,1)`$, the pin and the requested subset $B$ of free labels. The pin recipes hit once or twice, so only the first pays. The entry is $`g(|A\cap B|)/(m+1)`$ with $`g(j)=(j-1)(j-2)/2`$. Thus one test works on this same cube. The [earlier threshold argument](../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#5-why-2r-positions-are-also-necessary-in-rank) uses a larger display. This example checks the mechanism. Its singleton marginal premise fails for genuine pair readings.

## 7. A test that distinguishes numbers from support

Keep $Q$ fixed and use only laws giving **every mask positive probability**. Then the positive entries of $M$ are a set of entire columns. Indeed one positive loss on one mask suffices. The support of the sum has fractional cover cost at most $`1+a`$ by adding the rectangles of $T$.

In contrast, the numerical cover cost $c$ of the full table is exactly the supremum of the costs of its finite submatrices on such laws. Start with the finite row list $I$ of Section 1. Simultaneously replace each of those laws by its mixture with a fraction $`1/j`$ of the uniform distribution. The resulting matrices converge entrywise to the original finite matrix, including at ties, by continuity of the support function. For a matrix with $d$ entries, a cover with total weight at most $K$ can be written with at most $`d+1`$ atoms by convexity and Carathéodory, padding with zero. For a bounded sequence of matrices all dominated atoms remain in a compact box. Take a convergent subsequence of the atoms and weights. Nonnegativity, the vanishing of two-by-two minors, domination and the covering inequalities are closed. Thus a uniform cost cap survives at the limiting list. Interpolate as before. Restriction proves the converse. This argument also works for exact nonnegative rank at a fixed integer cap by taking the bounded summands themselves.

For the cube of Section 6, numerical cost on full-support laws is therefore at least $`(3/2)^m`$, even though their support costs at most $`2k+1`$. The order matters. Choosing a new unbounded body at every approximation scale breaks the compactness argument. The [fixed-frequency neighborhood claim](../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/interior.md) concerns a substantially smaller set of perturbations and a comparison across sizes. Test that stronger localization separately.

## 8. Small positive losses

Here is a quantitative starting test for the supervisor. In Section 6 form the actual product table $`Y`$ and allow positive row and column scalings. Let $`K\ge1`$ be an alleged cap on the numerical cover cost of $`S`$, so product covers cost at most $`C=K^t`$. Indeed multiply the atom weights and the pulled-back atoms term by term, then apply the same row and column scalings to each product. Each remains rank at most one and dominated by $`Y`$.

Suppose every disjoint entry of the scaled $`Y`$ is at least one, every single hit is strictly below $`1/(4C)`$ and every entry including the unrestricted pairs is at most $`U\ge1`$. Then

```math
 (3/2)^m\le 2C(1+\lfloor\log_2(2CU)\rfloor).                         \qquad (4)
```

At each disjoint entry discard atom values below $`\tau=1/(2C)`$. This loses at most one half in total value. Since every individual value is bounded by the entry, the surviving **weight** is at least one half. For each nonzero atom write it as $`z_i v_j`$ with $`\max_j v_j=1`$ and $`0\le z_i\le U`$. For each integer $`d`$ from zero through $`\lfloor\log_2(U/\tau)\rfloor`$ use the rectangle

```math
 \{i:2^d\tau\le z_i\lt 2^{d+1}\tau\}\ \times\ \{j:v_j\ge 2^{-d-1}\}.
```

Their union contains every cell of that atom at or above threshold. Throughout each rectangle the atom is at least $`\tau/2`$, excluding all single hits. Give each rectangle twice the atom weight and apply the rectangle bound as in (3). A finite table has an attained cover optimum by compactness as in Section 7. One can always restrict to the finitely many rows appearing in the maps.

For polynomial $`K`$, $`t=o(m/\log n)`$, $`m=\Theta(n)`$ and $`\log_2 U`$ polynomial in $`n`$, (4) is impossible for large $`n`$. The unresolved part is to realize these three inequalities on actual mixtures after seeing an arbitrary real body. A lift can have a small inequality count and coefficients of unbounded magnitude. An uncontrolled $`U`$ on multiple hits is a genuine gap. A proof using only a limiting zero pattern recovers Section 6.
