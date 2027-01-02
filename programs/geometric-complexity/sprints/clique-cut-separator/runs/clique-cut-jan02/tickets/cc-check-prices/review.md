# One paid factor on many words with the same row

CHECK · [slack](../../../../../../OBLIGATIONS.md) · `cc-check-prices` reviewing `cc-parabola-words` at `d2b3322505b0534ef09bf89f997c3b17f1e19f0b`. The conclusion is **confirmed separately for all three questions**. All seventeen pinned SHA-256 digests matched. I reviewed the statement in the assignment using [the degree argument](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words/degrees.md), [the word estimate](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words/mass.md) and [the last comparison](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words/returns.md). Later additions to the parent and its extra endpoint and magnitude claims are outside this verdict.

I had already reviewed the preceding nine questions in this sprint, including optimizer changes, signed terms and pricing arguments. I froze that exposure and the adverse test before disclosure. I tested whether changing optimizers or confining negative differences to one loss value could defeat the conclusion. The proof below uses an explicit affine map, a different distribution of signed restrictions and a direct count after deleting words. In particular the count needs no concentration estimate.

## Scope and bound

Take integers $`m,s,u,D,M`$ satisfying $`s\ge2,\ u\ge3,\ D,M\ge0`$ with $`2s^Du\le m`$ and $`M\lt u^{s-1}`$. Use any fixed list of $M$ real polynomials of degree at most $D$ in the observed pairs. On the hull $P$ of pair incidences of triples, $`U_W(x)`$ is the probability of a monochromatic triple at a binary sign word $x$, since a split triple has two cut edges. Set $`U_W(\ast)=0`$. Assume one finite nonnegative real factorization
```math
 U_W(x)+h_Q(W)-q\cdot W=\sum_{i=1}^b c_i(W)F_i(x,q)
```
for all such $W$, every word including the star and every vertex of the same nonempty polytope $Q$. Here $`h_Q(W)=\max_{q\in Q}q\cdot W`$. Keep the $k$ indices varying over words including the star at some vertex. Count each once. All remaining factors, lifts, precision and generation are unrestricted. There is no continuity assumption on the choice of row payments.

Write $`C=\binom u3`$. For $`5k\lt8C`$, in **each** of two separate experiments there are prices $`A,Y\in P`$ matching all test signs including zeros, a vertex $q$ maximizing at $A$, and one index $i$ paid positively at $Y$, for at least
```math
             \frac{2^{u-1}}{4Ck}\left(1-\frac{5k}{8C}\right)       \qquad (1)
```
distinct ordinary words with $`F_i(x,q)\lt F_i(\ast,q)`$. In the first experiment all their losses at $Y$ vanish. In the second the losses at $Y$ are strictly positive and pairwise distinct. The tuple is fixed within each experiment.

In fact $`k\ge1`$ by subtracting the star at a constant ordinary word, whose loss is one. Thus (1) gives the finite existence claim. If $`k=o(u^3)`$, the parenthesis is eventually at least a half, and $`2^{\lfloor u/2\rfloor}\ge4C`$ eventually. Hence (1) is at least $`2^{u-\lfloor u/2\rfloor-2}/k`$ in both experiments.

## Constructing the rows

For $n$ bits consider the vector space $`V_n`$ of functions $`y_0+\sum_{i\lt j}y_{ij}x_ix_j`$. Use the signed triple generators
```math
 f_r(x)=1+\sum_{\{i,j\}\subset e}\sigma_i\sigma_j x_i x_j
       =4M_r(x),\qquad r=(e,\sigma).
```
Here $e$ is a triple, the literal signs are taken up to simultaneous reversal and $`M_r`$ indicates that the three signed bits agree. The hull $`K_n`$ spans the entire slice $`y_0=1`$ affinely. Averaging the four patterns gives the constant one, and weighting by the sign product for a pair isolates its coefficient direction. In particular a nonzero homogeneous polynomial cannot vanish throughout $`K_n`$, since its positive cone has interior.

### An explicit first embedding

Use $`N=s^D u`$ pairs of physical labels $`(i,\alpha)`$, with word values $`\alpha x_i`$. Fix unused labels arbitrarily and initially omit them from the laws. To embed $`f_r`$, put one unit in total on the two triples of signed representatives for $r$, split equally between a pattern and its reverse. Write $`d_i=1_{i\in e}`$. For each ordered pair of different indices add the following mass to triples containing both labels of $i$ and one of $j$, divided equally between the two choices at $j$.
```math
 w_{ij}=1-\frac{d_i d_j}{4}+\frac{d_i-d_j}{2N}.
```
These masses are positive. Summing over $`j\ne i`$ gives $`N-1-3/(2N)`$, independent of the triple. This is also the within-pair reading before normalization. The total law mass is $`H=N(N-1)-1/2`$. For two different indices the unnormalized reading is
```math
 \frac{w_{ij}+w_{ji}}2+
     \frac{d_i d_j+\alpha\beta y_{ij}}4
     =1+\frac{\alpha\beta y_{ij}}4 .
```
Thus the observed pairs after division by $H$ are an affine injection on $`K_N`$, well defined for all mixtures regardless of their decomposition. The added triples always split. The loss at the substituted word is the polynomial represented by $y$ evaluated there and divided by $`4H`$. This explicit construction also checks the constant direction in the first step of the pinned proof.

### Keeping all signs fixed

Pull the tests back to this hull. I used the following variant of the parent's descent. With $`sn`$ current bits, arrange them in $s$ layers of $n$ each. Keep the first layer unchanged. Map each later layer to the first by an independent uniform permutation and independent fair signs. The word substitution induces $`R:V_{sn}\to V_n`$. The first layer gives a linear section $L$ sending $`K_n`$ into $`K_{sn}`$.

The signed generators that vanish under the substitution span $`\ker R`$. Indeed, undo the signs on the original coordinates first. If a functional with constant entry $a$ and pair entries $`E_{ij}`$ annihilates the vanishing generators, then two indices with the same image and any third index give
```math
            a-E_{ij}\pm(E_{i\ell}-E_{j\ell})=0 .
```
Both signs are available. With diagonal $a$ the matrix is constant on each pair of blocks, hence the functional factors through $R$. The converse is immediate, proving the span by annihilators. Restoring signs multiplies each matrix entry by the two corresponding signs.

Fix any nonzero functional in advance and one nonzero column of its matrix including the diagonal. Annihilating the kernel requires that column to be constant up to the indicated signs inside each block. If the first layer of the column is zero this is impossible. If it has $`0\lt j\lt n`$ nonzeros, every later layer must align its support, with joint probability at most $`{\binom nj}^{1-s}\le n^{1-s}`$. For full support each later sign is forced after the permutations, of probability at most $`2^{-n(s-1)}\le n^{1-s}`$. The signs on the column index itself contribute only a common flip.

Homogenize each test in the constant coordinate on the slice. Retain identically zero signs as zeros and set aside constants. For each remaining homogeneous form $p$ of degree $d$ pick one nonzero differential at a point of the ambient space. Such a point exists in characteristic zero. Since $`Mn^{1-s}\lt1`$ for $`n\ge u`$, some single restriction makes every chosen differential nonzero on some kernel direction.

Expand $`p(B+tL(y))`$ in $t$, with $`B\in\ker R`$. The coefficient of degree $d$ is $`p(L(y))`$. Some earlier coefficient must be nonzero as a polynomial in $`(B,y)`$, else $p$ would factor through $R$ everywhere by the direct sum decomposition. That contradicts the differential test. Choose the earliest such coefficient separately for each form. A **single** strictly positive combination $B$ of all the vanishing generators keeps every chosen coefficient nonzero as a polynomial in $y$. The combinations contain an open subset relative to the kernel by the span calculation, while the excluded sets are contained in a finite union of proper polynomial zero sets.

Each chosen coefficient is homogeneous in $y$ of degree at most $`d-1`$. Recurse on this list. After $D$ steps we have $u$ free bits and constant tests. If the tests become constant early, use the first-layer section alone in each remaining step. In lifting back use
```math
                  \frac{B+tL(y)}{B_0+t}.
```
This belongs to $`K_{sn}`$ and multiplies the restricted word polynomial by $`t/(B_0+t)`$. Each retained leading coefficient has strict fixed sign on the compact copy by induction, with positive minimum absolute value. The finitely many later coefficients are bounded there. A common small $`t\gt0`$ therefore works, and the positive denominator preserves the signs. This proves the exact sign claim, including zero tests and the base cases $`M=0`$ or $`D=0`$.

### Breaking ties while keeping signs equal between rows

For the positive experiment fix a law $Z$ on physical triples with weights proportional to distinct powers of two, one per triple. Its word loss encodes the set of monochromatic triples by binary expansion. For $`m\ge6`$ this set is nonempty. Any color class of size at least three is recovered as a connected component of these triples. If just one class occurs this way the other is its complement. Thus the set determines the coloring up to global reversal.

**Before** the descent expand each test at $`(1-\delta)W(y)+\delta Z`$ in $`\delta`$, where $`W(y)`$ is the first embedding. Keep just its first coefficient nonzero on $`K_N`$, still of degree at most $D$ in $y$. If there is none, its sign stays zero. Apply the descent to this list. Afterward take $`\delta\gt0`$ sufficiently small by the same compactness argument. Signs between the two experiments may differ. Within the positive experiment all rows agree, even if a test vanished throughout the first embedding before perturbation.

Consequently in either experiment there are $`4C`$ rows $`Y_r`$ sharing the test signs. For a single injection $`x\mapsto w(x)`$ from the free bits into physical words,
```math
           U_{Y_r}(w(x))=\rho M_r(x)+\delta U_Z(w(x)).
```
Here $`\rho\gt0`$ is common and incorporates $`1-\delta`$. The exact experiment uses $`\delta=0`$. Otherwise $`\delta/\rho`$ can be arbitrarily small. Use only $`X=\{x:x_1=1\}`$, of size $`T=2^{u-1}`$. Every free bit has a physical representative of fixed sign, so no two images of these words are complements.

## Counting with a finite column table

For the retained factors put $`G_i(w,q)=F_i(w,q)-F_i(\ast,q)`$. Star subtraction gives
```math
                 U_W(w)=\sum_i c_i(W)G_i(w,q)
```
at every vertex, even a strict loser. Across all ordinary words, retained indices and vertices let $`\lambda,\Lambda`$ be the smallest and largest **strictly positive** values of $`G_i`$. The constant-word test ensures there is such a value. Finiteness gives $`0\lt\lambda\le\Lambda`$. In the positive experiment choose the perturbation so that
```math
                    k\Lambda\delta\lt\rho\lambda .
```
This depends only on the fixed table and scale, with no uniform precision claim. It remains possible because the scale tends to a positive limit. Choose $A$ as any one of the resulting rows and fix any vertex $q$ winning there. No further change of $q$ occurs.

Call a word in $X$ bad if some row $r$ with $`M_r(x)=0`$ has a paid negative term at that word and $q$. Write $B$ for the set of bad words and call the others good. For each factor form a rectangle with rows and words given by
```math
 L_i=\{r:k\Lambda c_i(Y_r)\ge\rho\},\qquad
 T_i=\{x\in X\setminus B:G_i(w(x),q)\gt0\}.
```
Every matching entry on a good word belongs to some rectangle. Its sum is at least $`\rho`$, so some term is at least $`\rho/k`$. Conversely, inside a rectangle the corresponding term is at least $`\rho\lambda/(k\Lambda)\gt\delta`$. If the row failed to match, the entire sum would be at most $`\delta`$, forcing a strictly negative paid term and contradicting goodness. This step permits arbitrarily large cancellations at matches.

For a nonempty rectangle of matches, connect indices that occur in a common row triple. For nontrivial component sizes $`v_j`$, each component fixes the relative colors of all its bits. At most one sign pattern per triple occurs. The number of rows is at most $`\sum_j\binom{v_j}3`$ and the number of words at most $`T/\prod_j2^{v_j-1}`$. Fixing the first bit halves the full count by reversal symmetry of the constraints, irrespective of the payments. For $`v\ge3`$,
```math
                        8\binom v3\le5\cdot2^{v-1}.
```
Check through five and use $`(v+1)/(v-2)\le2`$ thereafter. The sum of the component powers is bounded by their product since each is at least two. Each rectangle therefore has area at most $`5T/8`$. Every word has precisely $C$ matches, giving
```math
                     C(T-|B|)\le 5kT/8 .
```
The bad words are a union over at most $`4Ck`$ row and factor pairs. One pair covers at least the count (1). Its row $`Y=Y_r`$ and index $i$ work with the previously fixed $`A,q`$. Every counted loss is exactly $`\delta U_Z(w(x))`$, which proves both alternatives. The star at $A$ also forces $`c_i(A)=0`$, since $`F_i(\ast,q)\gt0`$. This verifies that an optimizer change cannot invalidate the witness.

## Cross-check of the pinned route and scope

The parent uses a kernel argument for the first embedding. Its linear loss map on unnormalized pair space uses mass equal to one third of the sum of pair entries. The ordinary tight triples give one common within-pair entry in the annihilator and one free parameter per rectangle between pairs. This matches the dimension of $`V_N`$. The positive anchor can absorb the finitely many signed corrections. The proof above avoids choosing a right inverse of that first map.

I checked the alternate counting step in [the pinned estimate](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words/mass.md#clipping-before-summation) as well. Here $H$ is a separate large constant. For a prefix of length $r$ the heavy indices leave at most $`27r/(6H^3)`$ fully heavy triples at cutoff $`Hr^{2/3}`$. After conditioning, every remaining triple has match probability at most a half. The sum of squared light degrees is at most $`3Hr^{5/3}`$. With the parent's positive bias $`\xi`$, the resulting tail $`\exp(-\xi^2r^{1/3}/(6H))`$ is summable even weighted by $r$. Sorting the coefficients precedes the choice of colors. Clipping gives a combination of prefixes with total weight at most one. At a mixed entry with leakage, the positive sum exceeds the negative sum by at most the leakage, preserving the argument since
```math
 \frac14-\frac{11}{10}\frac34\left(\frac14+\frac1{1000}\right)
      =\frac{1717}{40000}\gt0 .
```
Averaging over the fixed colors retains one triple for at least half the assignments eventually. Choosing the factor and then discarding complements reduces the count by a factor of at most $`2k`$. This gives the requested count independently of (1).

The assigned test concerns strict inequality alone. The column gap used in (1) can be arbitrarily small and gives no table-independent lower bound on the amount paid. Neither a second compulsory zero at another endpoint of a chord through $Y$ nor an inequality cost for distinguishing these prices follows from this check. The next decision is whether a lift itself bounds how often such a second zero can be avoided. No unrestricted cubic price, separator lower bound or class conclusion follows.

## Attribution and reproducibility

The earlier [four-pattern calculation](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/triples.md#four-columns-per-triple) already gives the component count and constant. The [affine comparison argument](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md#the-cubic-charge) and [its review](https://github.com/amcnamara/research-complexity/blob/d2b3322505b0534ef09bf89f997c3b17f1e19f0b/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-edges/review.md) concern optimizer regions with affine support. Here the tests may be nonlinear and the optimizer need only win at one point. All three links use the review revision. Their respective SHA-256 digests are `ede0af596b072484bf7ed375b5854ab24a710a37a466588d33a4c77b82297adc`, `5409bbdeb05b0f2fd3be0f6dca5447ee3947196fb224b32c65412b4e5fc7d93f` and `a17198751de2e988a2bc08c4218a638b708926615902f4309ebc029cf97dfa45`.

Fiorini, Kaibel, Pashkovich and Theis give the support bound for nonnegative products in [equation (2), page 9, v2](https://arxiv.org/pdf/1111.0444v2#page=9). For signed star differences the deletion and threshold step above produces a valid cover. Cohen and Tal's [Theorem 19, conference version](https://drops.dagstuhl.de/storage/00lipics/lipics-vol040-approx-random2015/LIPIcs.APPROX-RANDOM.2015.680/LIPIcs.APPROX-RANDOM.2015.680.pdf#page=15) concerns simultaneous constancy on a finite-field affine space. It gives no real signed triple embedding with exact word zeros. Hertrich and Loho's [virtual complexity definition and Theorem 4.1, v4](https://arxiv.org/pdf/2411.03006v4) concern the cost of both formulations. This test leaves the optimizer body free.

I searched the programs, history and papers indexes semantically for signed triples, monochromatic rectangle covers, polynomial restrictions and nonnegative rank. I checked title matches, both citation directions and both preprint and publication identifiers for the above comparisons. Coverage includes the S2AG CS subset of 10 November 2026 with citing year from 2020, July 2026 Crossref to arXiv links, arXiv metadata through 29 December 2026 and selected updates. The history index reported staleness. The latter two publication identifiers did not resolve to S2AG records here. I used the linked editions without asserting equivalence of all versions. Priority remains open.

[Drop.lean](Drop.lean) proves the component arithmetic and the finite common row and factor count. In `PriceDrop.common` use payments $`a_{ri}=k\Lambda c_i(Y_r)/\rho`$, signed entries $`g_i=G_i/\Lambda`$ and mixed cap $`d=k\delta/\rho`$. The hypotheses include the resulting cell bounds, the positive entry gap, the matches per word and the rectangle area bound. The component arithmetic is separate. The geometric construction, graph interpretation, parameter choices and asymptotics are hand proofs. All five new axiom reports and the eight replayed parent reports in `Degrees.lean` and `Words.lean` used only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0 with trust zero.

[audit.py](audit.py) checks 3,344 affine loss evaluations, 4,064 background codes across sizes, the layered restriction counts on three small shapes and a two-stage quadratic test with a vanishing spare coordinate. Enumerating intersections of word supports gives maximum rectangle areas $`1,4,10,20,40`$ for three through seven bits. Signed controls with $`31,55,89`$ factors on six through eight bits include both leakage choices, reserved words without drops and large canceling terms. These controls exercise the subtracted identity only. The pinned scripts also passed, including 240 polynomial checks, 5,180 support estimates and 28,672 signed entries.

```sh
set -eo pipefail
rev=d2b3322505b0534ef09bf89f997c3b17f1e19f0b
base=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets
d="$base/cc-check-prices"
p="$base/cc-parabola-words"
python3 -B "$d/audit.py"
for f in degrees words
do
  git show "$rev:$p/$f.py" | python3 -B -
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Drop.lean"
  for f in Degrees Words
  do
    git show "$rev:$p/$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
```
