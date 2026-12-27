# Private centering with arbitrary shared positions

**Confirmed for (6) under [locality](../../../../../../OBLIGATIONS.md).** One law depending only on $n$ suffices. In particular, an absolute exponent works. With $`s=n^2`$ and $`H=s\log_2 s`$, for all sufficiently large $n$ the bound can be taken to be

```math
 \Pr\!\left(\left|\sum_j f_j(X_n)\right|\gt\epsilon B\right)\le 2^{-H/8192}.
```

The starting length can depend on the integral schedule $`B=\Theta(n^4\log_2 n)`$, the fixed positive integer $u$ and the fixed $`0\lt\epsilon\lt1/2`$. At a given length the bound holds uniformly for every fixed list of at most $B$ functions with values in $`[-1,1]`$, each reading at most $u$ raw positions among $`N=2^n`$. Each has a designated private subset, read by no other function, with mean zero over independent fair private bits **for every fixing** of the other arguments. Shared arguments count toward $u$ and can have arbitrary multiplicity. Empty private subsets force identically zero terms. The disjoint case takes the entire support as private.

The sample is a truth table computed on its address in at most $s$ paid gates. Binary AND and OR, unary NOT and constants cost one each. Inputs, fanout and output choice are free. There is no conditioning on actual table values or choice of the list after seeing the sample. The probability is per fixed list. For example, after seeing a table one could aim every singleton sign at its observed bit.

## Source and exposure

This review concerns only [powers.md, assertion (6)](https://github.com/amcnamara/research-complexity/blob/aed723a49dd785655dc160ed677268652d4dad10/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-load/powers.md) of `mag-oracle-load` at `aed723a49dd785655dc160ed677268652d4dad10`. I checked the supporting parity interval (7), the field and circuit construction (8)–(10), the moment argument and the relevant [field-cost calculation](https://github.com/amcnamara/research-complexity/blob/aed723a49dd785655dc160ed677268652d4dad10/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-load/load.md#every-choice-fits-the-paid-basis). I verified both files against the hashes in the [single pin](../../results/mag-check-load.json). The [supervisor's authorization](https://github.com/amcnamara/research-complexity/blob/1cc852124a55cf5efa140fb5a6849500eeef4248/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-125444-coverage.md#L110) followed my freeze at 13:02:04 UTC. These were my test and disclosure.

> Try to break the tail with private singletons or parities times signs selected by one repeated hub or by many shared bits. Put disjoint tuples in a low-dimensional affine flat so a rank drop or a short dependency in a shared label map affects many tests at once. Test whether the cost of that bad map is only polynomial and whether conditioning on the shared values is legitimate. Independently expand signed moments or randomly subsample witnesses of a deviation, counting surviving private monomials and repetitions. Check whether a loss depending on arity or epsilon can be absorbed uniformly at the stated scale. Check paid constants and the quantifier requiring a single law from n alone, and try small exact distributions.

> I reviewed earlier statements in this run including exact counts, bounded group sums and most recently signed thresholds. I know affine lookup tables, sparse parity bias and limited independence arguments. In the earlier review I saw part of a supervisor report mentioning lifted pair variance, an unlifted affine plane bias, a conditional moment test and a proposed stronger concentration law including repeated positions. This is material prior exposure to related methods and motivation. I have not examined the proof for this assignment or its parent evidence for this law.

Before the 13:08:01 UTC pin I recorded a sufficient parity interval, an estimate by counting repeated draws and an affine collision test. The high-moment strategy overlaps the pinned one. I learned the three power blocks from the pin. Below I check that construction, give separate elementary arguments for the necessary rank and multiplication estimates, and mark the limits of the formal coverage.

## From an interval of parity estimates to the tail

Set $`k=n^2`$ and $`t=2^{\lceil(3/4)\log_2 n\rceil}`$. The sufficient input is

```math
 \left|\mathbb E\,(-1)^{\sum_{x\in S} X_n(x)}\right|
 \le 2^{-H/4096}\quad\text{for every set of distinct addresses }S
 \text{ with } k\le |S|\le t^3.
```

Pad to $B$ functions with zero terms. Regard the normalized moment $`\mathbb E[(\sum_j f_j(X_n)/B)^{2k}]`$ as an average over $`2k`$ independent uniform choices of a function index. These choices only expand a power. They impose no independence on the table.

If fewer than $k$ indices occur exactly once, then at most $`3k/2`$ distinct indices occur. At least $`\lceil k/2\rceil`$ draws repeat earlier ones. For any prescribed set of repeat times, expose the draws in order. Each required repeat has conditional probability at most $`2k/B`$. Each product has magnitude at most one, so the union bound gives a total contribution in absolute value of at most

```math
 2^{2k}(2k/B)^{\lceil k/2\rceil}\le 2^{-H/3}
```

eventually, since $`\log_2(B/(2k))=2\log_2 n+\log_2\log_2 n+O(1)`$. This also verifies the scale of the pin's distinct-index count.

For each remaining tuple, expand each occurrence separately in the binary sign characters of its input bits. The coefficients are uniform averages of the function times a sign and have magnitude at most one. Any coefficient whose support misses the entire private set vanishes by averaging first over those bits. In each nonzero product choose one such private support coordinate for each singleton occurrence. These coordinates are distinct and occur in no other factor. In the symmetric difference of supports all the chosen coordinates survive. Consequently every resulting character has support of size at least $k$ and at most $`2ku\le t^3`$ eventually. There are at most $`2^{2ku}`$ terms even before combining equal characters. Apply the parity estimate directly to their expectations under the actual law. The uniform averaging occurred only in computing coefficients.

Markov's inequality for the even power now gives

```math
 \Pr\!\left(\left|\sum_j f_j(X_n)\right|\gt\epsilon B\right)
 \le \epsilon^{-2k}\!\left(2^{-H/3}+2^{2ku-H/4096}\right)
 \le 2^{-H/8192}.
```

Indeed $`2k(u+\log_2(1/\epsilon))=o(H)`$ for the fixed parameters. This is where the absolute constant is preserved. A shared hub never takes the place of a private coordinate in the argument.

## Trilinear estimate on the required sets

Use the pin's $`d=\lceil n^{1/16}\rceil`$, $`D=(d+1)t`$ and $`\delta=n^{-1/64}`$. Let $K$ be a field of binary dimension $`r=\Theta(n)`$ with $`r\ge n`$. Pad addresses injectively into it, including zero. Let $`E_i(x)`$ be the binary vector of length $`m=rD`$ encoding the powers from zero through $`D-1`$ of $`x^{t^i}`$, for $`i=0,1,2`$. The zeroth power is one even at zero. For a set $S$ in the interval define the binary form

```math
 F(y_0,y_1,y_2)=\sum_{x\in S}\prod_{i=0}^2 \langle y_i,E_i(x)\rangle .
```

### The common shifts cannot all vanish

Suppose $F$ vanishes on a product of three subspaces, each of codimension at most $d$. Take binary defining equations and extend scalars to $K$. The same equations define the extended subspaces by row reduction. Trilinearity on triples of basis vectors gives vanishing on their product over $K$.

For the basis $`(\theta_b)`$ of $K$, form the vector $`v(p)_{a,b}=p_a\theta_b`$ from the coefficients of any polynomial $p$ of degree below $D$. Its pairing with the binary power vector in block $i$ is $`p(x^{t^i})`$. In each block impose all defining equations on $`v(z^j h_i)`$ simultaneously for $`0\le j\lt t`$. There are at most $`dt`$ linear equations over $K$ on $`dt+1`$ coefficients of $`h_i`$. Thus one **nonzero common polynomial per block** works, with every shifted degree at most $`dt+t-1=D-1`$. This common choice is essential to obtaining a single coefficient vector in the next step.

With $`c_x=\prod_i h_i(x^{t^i})`$ the shifted evaluations imply

```math
 \sum_{x\in S}c_x x^{j_0+t j_1+t^2j_2}=0\qquad(0\le j_0,j_1,j_2\lt t).
```

The exponents cover every integer from zero through $`t^3-1`$. In particular the first $`|S|`$ equations force $`c_x=0`$ at each address by the Vandermonde determinant on distinct addresses. But each powering map is injective, since $t$ is a power of two. The three factors together can cover at most $`3dt\lt k`$ addresses by the root bound. This contradiction proves the claimed obstruction to vanishing.

### The rank input and an elementary check

Killing the linear factors of any decomposition into at most $d$ slices gives exactly such a product of subspaces. Hence the slice rank exceeds $d$. The uniform sign mean is the probability that the contraction in the last variable is zero, by orthogonality of binary linear characters. For its negative binary logarithm $a$, [Lampert, Theorem 1.2 and Definition 1.3, p. 2](https://arxiv.org/pdf/2404.19704#page=2) give the upper bound $`5a+4\log_2(a+1)+29`$ on slice rank. This proves the pin's stronger estimate $`2^{-\Omega(d)}`$ on the mean.

Here is a separate proof of the weaker bound $`\delta`$ needed for (6). Write $`M_y`$ for the matrix of the last two variables at the first input $y$. The mean is $`\mathbb E_y 2^{-\mathrm{rank}(M_y)}`$, since the second variable must be in the left kernel. If the mean were at least $`\delta`$, the set $A$ of first inputs with rank at most $`b=\lceil\log_2(2/\delta)\rceil`$ would have density $`\rho\ge\delta/2`$.

On the first binary space of size $P$ write $`M=|A|`$ and $`c_\xi=\sum_{y\in A}(-1)^{\langle\xi,y\rangle}`$. Orthogonality gives $`\sum_\xi c_\xi^2=PM`$. Impose $`\langle\xi,z\rangle=0`$ for every $`\xi`$ with $`c_\xi^2\ge M^3/(2P)`$. This defines a subspace $W$ of codimension at most $`2/\rho^2`$. For every $`z\in W`$,

```math
 \sum_\xi c_\xi^4(-1)^{\langle\xi,z\rangle}
 \ge M^4-\frac{M^3}{2P}\sum_\xi c_\xi^2
 = M^4/2\gt0.
```

Indeed the trivial character gives $`M^4`$, all large coefficients contribute nonnegatively and the rest are bounded by the indicated charge. Expansion and character orthogonality identify the left side as $P$ times the number of representations by four members of $A$. Thus every $`M_z`$ with $`z\in W`$ has rank at most $`R=4b`$ by linearity and rank subadditivity.

For clarity, a common vanishing rectangle for this matrix space follows by a greedy argument. Begin with both remaining variable spaces unrestricted. Whenever some $`M_i`$ in the space is nonzero on the current rectangle, choose $`v_i,w_i`$ there with $`v_i^{\mathsf T}M_iw_i=1`$. Intersect the two spaces with its left and right kernels. Each step increases the codimension on either side by at most $R$. If there were $`R+1`$ steps, a linear combination of the chosen matrices would have rank at least $`R+1`$. To see this, evaluate the combination on the chosen rows and columns. Choose its binary coefficients in **reverse** order. At step $i$ the block with both indices greater than $i$ is already invertible, starting with the empty block. In the trailing block starting at $i$, the current coefficient toggles just the first diagonal entry, since every later row and column is in the respective kernel of $`M_i`$. Its cofactor is nonzero, so choose the coefficient to keep the enlarged block invertible. Earlier coefficients cannot change this block. The resulting rank contradicts the bound $R$.

The process therefore gives two subspaces of codimension at most $`R^2`$ each, with $F$ vanishing there for all first arguments in $W$. But $`2/\rho^2\le8n^{1/32}`$ and $`R^2=O((\log n)^2)`$ are each at most $d$ eventually. This contradicts the common-shift argument. This fourfold sum proof only needs the polynomially small mean. It does not reprove Lampert's quantitative theorem.

## Producing the law within the gate bound

### Power vectors

Use $`r=2q`$ with $`q=3^h`$ minimal so that $`r\ge n`$. For large $n$ this gives $`r\lt3n`$. Over the binary field $`z^{2q}+z^q+1`$ is irreducible. Its roots are exactly those of order $`3q`$ by factoring $`z^{3q}-1`$, which is separable. The exponent of three in $`4^{3^j}-1`$ starts at one and rises by one per cubing by the binomial expansion. Hence the order of two modulo $`3q`$ is $`2q`$, so each Frobenius orbit has the full degree. Reducing monomials first modulo $`3q`$ in the exponent and then sending $`z^{2q+i}`$ to $`z^{q+i}+z^i`$ for $`0\le i\lt q`$ uses linear work on a product. The same wiring after multiplying exponents by a power of two implements a fixed Frobenius map in linear work. Form all three lists of powers using $`O(D)`$ field products and these maps.

The [Cantor–Kaltofen theorem, p. 700](https://kaltofen.math.ncsu.edu/bibliography/91/CaKa91.pdf#page=8) counts coefficient multiplications and additions or subtractions for arbitrary algebras. For the unreduced polynomial product over the binary field the stated $`O(r\log r\log\log r)`$ total is therefore in constant-cost Boolean operations. XOR is the AND of the OR with the negated AND, using four gates.

For an independent upper bound, pad the binary polynomials to length a power of 256 and work over the **fixed** field of order 512. Split into 256 consecutive coefficient blocks of length $l$, introducing an outer variable in place of $`z^l`$. The product has outer degree at most 510. Evaluate in the outer variable at 511 fixed distinct field points, recursively multiply the length-$l$ inner polynomials and interpolate each coefficient back in the outer variable. Replacing that variable by $`z^l`$ just adds overlapping blocks. Evaluation and interpolation use fixed matrices over the constant field and take linear total work at a node apart from its recursive products. Each operation can use a fixed Boolean circuit. The output coefficients lie back in the binary field. Charging at most 512 children gives cost $`O(r^{9/8})`$, including the padding factor. Thus even this estimate suffices, since $`D=O(n^{13/16})`$ and $`Dr^{9/8}=O(n^{31/16})=o(n^2)`$.

### All substitute linear tests at once

The input length in each block is $`m=rD=O(n^{29/16})`$. Let $`Q=2^w`$ be the least power of two at least $`m/\delta`$. View the $m$ bits as polynomial coefficients over the field of size $Q$. Evaluate at every field point. At each evaluation apply the same fixed list of $`J=\lceil 4w/\delta^2\rceil`$ binary linear tests on the $w$ output bits. For large $n$ a list with absolute mean sign at most $`\delta`$ at each nonzero word exists. For uniform independent tests on one nonzero word the signs are independent fair signs. The exponential moment bound $`\cosh z\le e^{z^2/2}`$ gives failure probability at most $`2e^{-J\delta^2/2}`$. A union bound over $`Q-1`$ words is below one. Fix one such list with its multiplicities. On every nonzero block input at most $`m-1`$ evaluation points are roots, so a uniform output wire has absolute mean sign at most $`m/Q+\delta\le2\delta`$. Every output is linear in the input bits.

To check simultaneous cost, follow a full flag of binary subspaces of the small field. The monic vanishing polynomial $`L_V(z)=\prod_{v\in V}(z-v)`$ starts at $z$ for the zero space. Adjoining a basis vector $b$ replaces it by $`L_V(z)^2+L_V(b)L_V(z)`$ since the old polynomial is additive. This proves additivity and sparsity inductively. On a coset just subtract the value at the shift. Split each coset in two and reduce the parent remainder modulo each child polynomial. The child modulus divides the parent modulus, so each remainder stays correct. With a fixed monic divisor there is no variable inversion. At each level the parent degrees sum to $Q$, and each coefficient elimination uses $`O(w)`$ field operations for each child. After $w$ levels the leaves are the evaluations. Schoolbook multiplication with fixed linear reduction uses $`O(w^2)`$ paid gates per field operation. Including the inner tests, the three lists together cost

```math
 O(Qw^4+QJw)=O(n^{119/64}\log^4 n)=o(n^2),
```

since $`Q=O(n^{117/64})`$ and $`J=O(n^{2/64}\log n)`$. Constant bits use two shared paid gates. These are actual lists of circuit wires.

### Independent choices of wires

For each of $`p=\lfloor k/12\rfloor`$ trials choose independently one uniform list entry per block with replacement, and AND the three bits. For a fixed $S$ the parity of this product over $S$ equals $F$ on the chosen covectors. Change the uniform covectors to these lists one block at a time. For every fixing of the two other covectors the form is linear in that block. The zero linear functional gives identical signs under both laws. Every other one changes its mean sign by at most $`2\delta`$. Thus one triple has absolute mean sign at most $`\delta+6\delta=7\delta`$.

XOR the $p$ products. At a fixed $S$ the sign factors over independent choices even though the lists share gates. For large $n$, $`7\delta\le n^{-1/128}`$ and $`p\ge k/16`$. Therefore the absolute bias is at most

```math
 (7\delta)^p\le n^{-k/2048}=2^{-H/4096}.
```

Each triple uses two ANDs and the final XORs cost at most four gates per triple. Total cost for every draw is at most $`6p+o(n^2)\le n^2`$. Choosing wires fixes the circuit before the address is evaluated. There is no paid selector, random gate or long-word unit operation. Choose the field data and a successful list once per length, for example the first in a fixed ordering, and take the zero table on the finitely many lengths where the construction does not fit. None of these choices involve the observed list, $u$, $B$ or $`\epsilon`$. This proves the needed input estimate with the same law throughout.

## Adverse examples and replay

* An affine lookup by itself fails. Use $B$ disjoint pairs of addresses differing by the same nonzero vector. Each function is the sign of the XOR of its two private bits. A uniform binary affine label map with $q$ labels kills that vector with probability $`1/q`$. Then every pair agrees for every lookup table. For polynomially many labels this is much too likely. [probe.py](probe.py) enumerates all linear parts on sixteen addresses and all lookups on eight labels, using eight parallel pairs. Offsets only permute the lookup entries. The collapse probability is $`1/8`$ and the probability of absolute sum above two is $`1313/2048`$.
* The same probe uses four private pairs and two shared bits, one selecting which member of each pair to read and the other supplying a common sign. All 256 ordered quadruples pass the private-coordinate test. Their product expectations sum to 40 under fair bits and 52 after imposing a parity relation on one bit from each pair, in agreement with direct enumeration of the fourth power. If all private bits copy the common sign bit, every marginal is still fair but the sum is always four. These checks distinguish the centering identity in the uniform expansion from a conditional assertion about the sampled law.
* [shifts.py](shifts.py) uses a field of size sixteen with $`t=2`$, $`d=1`$ and $`D=4`$. It checks all 65,536 binary equations on a block, including the zero equation, using one polynomial for both shifts. For adversarial roots covering exactly six addresses it evaluates all eight shifted identities on sets of sizes six, seven and eight. All moments vanish at six, illustrating the strict root-count requirement for this argument. At eight, the initial moment is zero but the next is nonzero, and the three binary images each have just 128 words among 256. The exact uniform triple bias there is $`821/8192`$. No independence of evaluations at different addresses is assumed.
* [Private.lean](Private.lean) checks cancellation over a private assignment when the other factors are fixed, survival of one distinct coordinate per marked occurrence in an odd-support product, and even-moment transfer to a tail from supplied tuple estimates. [Spectrum.lean](Spectrum.lean) checks Parseval from orthogonality, the bound on the number of large coefficients, positivity of the weighted fourth powers and the fourfold representation given the character identities. In that file $N$ denotes the ambient group size and $`2N\tau=M^3`$ is the cutoff on squared coefficients. All seven printed declarations use only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 at trust zero with warnings as errors.

Character identities, the Fourier expansion of the local functions, the repeat count, codimension and rank arguments, the power and shift construction, gate bounds, probabilistic estimates and all asymptotic conclusions are hand arguments. The Python checks are finite controls. Neither the scripts nor the Lean declarations certify the full assertion.

Replay from the checkout root with mathlib built.

```sh
set -e
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-load
python3 -B "$dir/probe.py"
python3 -B "$dir/shifts.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for file in "$PWD/$dir/Private.lean" "$PWD/$dir/Spectrum.lean"
do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
done
node graph/github_math.cjs "$dir/review.md"
```

## Related inputs and limits

The two quantitative external inputs in the pin were checked at statement level in the linked primary texts. Lampert's published [Theorem 1.2](https://discreteanalysisjournal.com/article/145198-slice-rank-and-analytic-rank-for-trilinear-forms) applies to trilinear forms over finite fields. His [Lemma 2.3 and discussion](https://arxiv.org/pdf/2404.19704#page=4) credit the bounded-rank subspace method to Haramaty and Shpilka. The elementary check above combines the classical fourfold sum argument with a weaker rectangle estimate. Cantor and Kaltofen's [1991 theorem](https://kaltofen.math.ncsu.edu/bibliography/91/CaKa91.pdf#page=8) applies before reduction to the large field. The fixed-radix calculation independently suffices for the gate budget. Neither theorem alone provides the requisite family of truth tables.

The use of polynomial roots to control bias is related to [Alon, Goldreich, Håstad and Peralta, Section 5](https://johanhastad.se/almostindep.pdf#page=10). Here one needs the simultaneous cost of the full short list, followed by independent choices of triples, with control only on a size interval. [Skorski, Theorem 1](https://arxiv.org/pdf/2209.01587#page=2) concerns moments under limited independence. Our functions can share arguments without a multiplicity bound, and the required independence of the summands is unavailable. Private centering and the surviving parity interval do the work here.

I compared program and local searches, semantic results, public primary texts and available academic reference and citation links. I checked preprint and proceedings identifiers for Haramaty–Shpilka and Skorski, the journal DOI for Cantor–Kaltofen and both arXiv and DOI records for Lampert. The latter lacked a resolved S2AG record in this cache. Coverage includes the November 10, 2026 S2AG computer science snapshot, with citing links restricted to computer science pairs from 2020 onward, July 2026 Crossref links to arXiv and arXiv metadata through December 25, 2026. Local and DOI vectors were stale in some searches. Reference coverage was partial. Priority is unresolved.

The verdict addresses only (6) with fixed parameters and the absolute exponent. It supplies an input estimate for locality. A deduction for adaptive observations would have to justify the effect of selecting or conditioning on a list. No later application, unrestricted decision bound or priority claim is reviewed here.
