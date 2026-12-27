# Adding whole families of edited positives while retaining live-row recovery

MERGE · Further candidate control. Use the [same decision model](decision.md) with $`N=2^n`$, $`s=n^2`$. The goal is to combine [the information tests](edges.md) with [CHARGE's probe requirement](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md). Simply ORing two circuits accepting subsets of $Y$ preserves the common-family obstruction against all genuine completions. It need not preserve distinct residuals of live patterns. For example, the equality predicate on two bits loses this property on adjoining the disequality predicate.

**Result.** For every fixed $`0\lt\epsilon\lt1`$, one strict subset of $Y$ has linear ordinary decision size, all the properties asserted for $`Y^\dagger`$ in [the final control](edges.md), and contains every quadratic with up to $`p=\lfloor(1-\epsilon)n\log_2 n\rfloor`$ arbitrary edits. The same conclusion extends to the fixed-parameter probes of CHARGE **under the imported center bounds specified below**. The set is built afresh and need not contain every word of $`Y^\dagger`$.

## General condition on the centers

Fix an integer $`d\ge2`$. For each coordinate half $P$ suppose a class $`A_P`$ of binary polynomials on $P$ of degree at most $d$ has the following properties.

* There is a polynomial-size test of its square-free coefficient vector. Every admitted polynomial has a paid inner circuit of size $`o(s)`$ uniformly over the halves.
* The classes are exchanged by the antipodal bijection $`x\mapsto\bar x`$ from each half to its opposite. One may take the union of a test and the transported opposite test.

We can include every word within $p$ errors of a polynomial of degree at most $d$ whose restriction to **each** half belongs to the corresponding class. In particular take all quadratics with $`d=2`$. Splitting into blocks of $`\lfloor(\log_2 n)/2\rfloor`$ variables and forming all subset XORs in each block gives all the $n$ linear forms needed to write a quadratic as a sum of variable times linear form, plus its affine part, in $`O(n^2/\log n)`$ paid gates. Here one combines at most one subset XOR per block for each form.

Retain the [middle words](singleton.md) $M$ and the [fourth kind](edges.md#consequences-for-the-union) $E$. Replace the other parts as follows. Let $r$ be the sparse radius in [the three kinds](singleton.md), so $`p\le r`$ eventually.

1. Take $C$ consisting of the required words near polynomial centers above, together with all words of weight at most $r$.
2. Call a half pattern **marked** if it has weight at most $r$ or is within $p$ entries of a member of $`A_P`$. Every half of a member of $C$ is marked. Marking is invariant under antipodal transport.
3. For every half $P$ and every marked pattern $a$ there, include the word $w$ agreeing with $a$ on $P$ and satisfying
```math
w(x)\oplus w(\bar x)=\psi(x) \qquad\text{for every } x. \qquad (13)
```
Write $W$ for these words. The same function $`\psi`$ works for **all** orientations and all patterns.

### Choosing the common function

Let $U$ be the row span of the stacked maps of [the first control](limit.md), of dimension at most $`n/2`$. Choose $`d+2`$ linear forms $`\lambda_j`$ vanishing at $`\mathbf1`$ and independent modulo $U$ plus **any two** coordinate forms. The $`n-1`$ index forms $`x_i\oplus x_1`$ span the even subspace, so choose a basis subset modulo $U$ of size at least $`n/2-1`$. For each $`\lambda_j`$ take the XOR of **eight** index forms from this subset, with disjoint choices for different $j$. A uniform ordered sample without replacement works with positive probability. Any fixed nonempty sum is the XOR of a uniform subset of size $`8a`$ of this basis for some $`1\le a\le d+2`$. Modulo $U$ all such sums for distinct subsets are distinct. For a given pair of coordinate forms only four residues are forbidden. Thus the union bound is at most $`4n^2 2^{d+2}/\binom{\lfloor n/2\rfloor-1}{8}=o(1)`$ eventually. This choice has the required independence and uses only $`O_d(1)`$ gates on top of the indices. Put
```math
\psi(x)=\prod_{j=1}^{d+2}\lambda_j(x).
```
Thus $`\psi(x)=\psi(\bar x)`$. For a word in $W$ coming from $P$, on its opposite $Q$ the word agrees up to $r$ errors with $`\psi`$ plus a polynomial of degree at most $d$. This is the **modified side**.

On $Q$ or on a coordinate quarter of $Q$ the modified side cannot match a marked pattern from the corresponding larger half, or a middle word. More precisely, on this half or quarter it differs in more than $r$ places from every polynomial of degree at most $d$ and from every middle word. To see this, fix the stacked address and the one or two prescribed point bits. On each nonempty fiber the $`\lambda_j`$ are independent affine coordinates. A middle word is constant there. After subtracting either a middle word or a polynomial of degree at most $d$, the coefficient of the product of these $`d+2`$ coordinates before edits is still one. Holding the remaining coordinates fixed forces at least one disagreement among $`2^{d+2}`$ settings. The total after edits is at least $`N/2^{d+4}-r\gt r`$ eventually.

### Residuals in the union

Take $`M\cup E\cup C\cup W`$. Every word of $W$ is within $`2r`$ changes of a polynomial of degree at most $`d+3`$. Indeed, let $`\tau_P`$ fix points of $P$ and take points of $Q$ to their antipodes. This is an affine map. For the source center $g$ on $P$ (zero in the sparse case) the full center is
```math
g(\tau_P x)\oplus 1_Q(x)\psi(x). \qquad (14)
```
The edits occur in antipodal pairs. Thus on **every** half, $E$ is disjoint in projection from $C$ and $W$. The parity groups of [the construction](edges.md#where-the-parity-groups-go) include at least $`2r+1`$ odd coordinate subcubes within that half. Their dimension eventually exceeds $`d+3`$, so the parity of each polynomial center on them is zero. Each group would require an error. The earlier separation of $E$ from $M$ remains valid.

Fix a split and regard the opposite half as the column.

* Each marked row has a private column by (13). Its modified side excludes $C,M$ by the preceding disagreement bound, and $E$ by the odd groups. Among $W$ the column determines the whole word.
* Two unmarked rows cannot share an accepting column. Neither word can be in $C$. The kinds $E,M,W$ each determine their own word from that column, and $E$ is separated from the other two. In a collision between $M$ and $W$, the column cannot contain a whole modified half or a modified quarter. Thus the column must be precisely the original source half of the word in $W$. It is marked. The row of the middle word is its antipodal transport and so is marked too, contradicting the premise.

Apply [`privateOrUnique` and `subblock`](Recovery.lean). All live residual classes on subsets of coordinate halves are singleton classes, as required. Using one fixed relation (13) matters at splits other than the one that generated the completion.

## Resource checks

**Inner.** A center for $C$ uses its two complementary half circuits and one selector. A center for $W$ uses one half circuit after $`\tau_P`$, plus $`O_d(n)`$ gates. For the nonsparse case the [minterm construction](singleton.md#three-kinds-of-accepted-words) on points or antipodal indices uses at most $`(1-\epsilon+o(1))s`$ gates for the edits. In the sparse case of (14) precompute all indices $`x_i\oplus x_1`$ for $`i\ne1`$ with $`4(n-1)`$ gates. By the sparse choice of the forms above, only $`O_d(1)`$ further gates are needed to compute $`\psi`$. Therefore (14) with zero source center, the last XOR and all index computations fit the $`5n`$ reserve, leaving the full sparse radius available.

**Outer.** Use [CHARGE's interpolation and vote](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md#one-shared-evaluation-on-the-full-input) with degree $`d+3`$ and radius $`2r`$. Take $`4r+1`$ disjoint Hamming balls of addresses of radius $`d+3`$, possible since choosing one excludes only polynomially many centers. Each ball gives all square-free coefficients by interpolation after translation. Vote separately on each coefficient. At most $`2r`$ balls can be spoiled by the edits, so whenever an eligible center exists this recovers its coefficients. These steps cost $`\mathrm{poly}(n)`$ gates for fixed $d$.

Evaluate the proposed center **once** on the full table and count disagreements exactly. Splitting a polynomial into $`f_0+x_i f_1`$ gives the two shorter evaluations, using one layer of XORs to combine them. Induction gives at most $`4(d+3)N`$ gates. Counting costs $`O(N)`$ as before. For $C$ check the degree, all half tests and the radius, or use a sparse weight test. For $W$ check (13) on the input once. On the **coefficients** try each orientation, set $g$ to the restriction of the proposed center to $P$, and verify (14) as a polynomial identity. Require $`g\in A_P`$ with at most $`2p`$ disagreements or $`g=0`$ with at most $`2r`$. Both actual word and center satisfy (13), so the errors come in pairs. This certifies precisely an allowed marked source and gives soundness even for an arbitrary initial vote. All orientation checks together on the coefficients are polynomial in $n$. The full table is never evaluated separately for each orientation.

OR with the linear circuits for $M,E$. The original equality family and the two laws are still supported. The monomial on the first $`d+4`$ variables witnesses strict inclusion. Its distance from every degree-$`d+3`$ center exceeds $`2r`$ by fixing all its other variables. It fails antipodal equality, and its degree also precludes odd parity on the prescribed large groups. Its own inner size is only $`d+3`$.

## Conditional specialization to CHARGE

Adopt [the coefficient and size lemmas in the published ticket](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md#a-test-on-the-coefficients) for fixed sampler order $K$ and fixed restriction rank $`\rho`$. Set $`d=\max(2,K-1)+\rho`$. Start that coefficient test on the affine embedding of each half, with depth budget $`\rho`$ and the original ambient space $V$. Include also the transported opposite test.

Every required global center from CHARGE steps 1–2 restricts to the same keep-or-replace rule with the restricted linear map of rank at most $`\rho`$. Its half test passes by the cited degree-drop induction, including the rank-zero case. Each accepted half is covered by a depth-$`\rho`$ affine decision tree with at most $`2^\rho`$ leaves from the restricted $V$. The cited bounds give polynomial coefficient tests and inner cost $`O(2^\rho(n+n^2/\log n+K n^{\log_2 3}))=o(s)`$. This uses the imported field-sampler cost of Thistlethwaite v3, Theorem 3.3(ii), as in that ticket. The construction therefore includes the whole required probe set with $p$ edits. This transfer is conditional on those center lemmas. It does not assume that every auxiliary center accepted by the earlier circuit passes our half tests. The quadratic case, the combination argument and the information tests do not use that import.

## Finite test across all orientations

Run `python3 -B union_checks.py` here. The [finite control](union_checks.py) uses $`n=10`$, four degree-at-most-two centers, two middle words and $`p=r=1`$. It checks independence on 360 quarter fibers. Adding 38,988 completions gives 43,089 distinct words. Before these completions, live recovery failed in every split. Afterwards the 779,780 live rows summed across twenty halves were distinct in residual within each half. There were 38,988 columns shared between marked and unmarked rows across these tests, so the mixed case is exercised. The finite control omits $E$ and tests only the supplied centers. The separation of $E$ and the general transfer are hand proofs.
