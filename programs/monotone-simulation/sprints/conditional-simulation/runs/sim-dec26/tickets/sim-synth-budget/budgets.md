# Which interval counts reach the same-length lower bounds?

**SYNTH for BAND, obligation `compare`.** Before transfer, BAND predicted that summing the rounded counts for separate ordinary runs and adding the exception slots gives a diverging saving exactly for a sublinear total, assuming one polynomial for all certificates. The proposed control kept the ordinary mass fixed while moving the exceptions. This note tests a different consequence of that prediction. How small must the *charged* count be to reach the lower witness?

**Decision.** Sublinear count is the right test for a growing saving in this selector. At both fixed targets the stronger, degree-matched test has scale $`n/\log n`$. Even at this scale the constant matters. With just the ordinary-size assumption I find all fixed additive savings and no diverging one. There is no largest fixed saving. No lower and upper rows below intersect asymptotically.

## Targets and uniformity of the size bound

Use the [opening conventions](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/negation-bounds.md). All logs are binary. Count binary AND, binary OR and unary NOT, including input inversions, once per gate in an arbitrary nonuniform DAG. Constants, wires and fan-out are free. Require one exact output everywhere. Fix integer $`A\ge1`$ and assume ordinary size $`\le n^A`$ eventually **for the indicated family**. No premise about a special implementation or an effective conversion.

* Native HC has $`n=\binom v2`$ independent labelled edge bits and threshold $`k=\lceil v/2\rceil`$. Compare every sufficiently large triangular length, using zero off that sequence. Write $`a=\binom{k}2`$. Below weight $a$ the answer vanishes.
* K3 uses [Kardeş v1, Section 3, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7), at every large $n$ with $`\varepsilon=1`$. Write $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$, and $`j=\lfloor\log(Q/m)\rfloor`$. Each child is the depth $`j-1`$ recursive ternary majority with $`2^j-1`$ disjoint copies of the **same** Harnik–Raz seed on $m$ bits. The third root input is HC on $w$ vertices. Put $`p=2m(2^j-1)+Q\le3Q`$ and keep all $`n-p`$ ignored bits in the ambient length. Complete undefined small lengths by zero.

Pin the seed choices **before** varying any size exponent, sharing them across all occurrences and comparisons. In the paper's notation a polynomial of degree below $`c_0`$ contributes its evaluation set on $`1,\ldots,k_0`$ if that set has at least $`\lceil k_0/2\rceil`$ elements. [Cavalar, Kumar and Rossman v2, pp. 11–12](https://arxiv.org/pdf/2012.03883v2#page=11) write $`k_0=\sqrt m`$ and $`c_0=k_0/(18B_0\log m)`$ for their fixed Lemma 2.11 constant and suppress integrality. [Published version](https://doi.org/10.1007/s00453-022-01000-3). Use the common admissible integer convention throughout. The upper and root rows below hold **simultaneously for every such convention**, requiring only an increasing seed with opposite Boolean endpoints. In particular rounding to floors with a fixed sufficiently large $`B_0`$ needs no rounded sunflower estimate for those rows. The historical $j$ row separately invokes the paper's seed lower bound (3) for the chosen integers. No independent verification of its rounding is assumed.

## Explicit upper charge

Fix $`c\ge1`$ an integer and set $`D=2^c`$. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give the opening upper $`U_0=\lceil\log n\rceil-c`$ for all sufficiently large lengths. The theorem uses $`\lceil\log n\rceil`$. The abstract's $`\lceil\log(n+1)\rceil`$ is one larger precisely at powers of two.

A direct variant uses $`P=p`$ positive weights on the active K3 block after tying the other inputs low, or $`P=n-a+1`$ weights starting at $a$ on native HC. The resulting circuit on the original inputs can ignore unused wires. Split those weights into intervals of at most $D$ layers. With $`P>D`$ the charge is

```math
K=\lceil P/D\rceil,\qquad U_c=\lceil\log K\rceil=\lceil\log P\rceil-c,\qquad
B=\max(A,2)+D+2.
```

The ceiling identity follows by testing $`P\le D2^q`$ at integers $q$. One conservative eventual gate cap is $`n^B`$. Indeed, the recursion in Lemma 5.1 has at most $`1+n+\cdots+n^D\le2n^D`$ nodes per block. At a node, restrictions cost nothing, carrying both signs of an ordinary gate costs at most two binary gates, and positive weight tests cost $`O(n^2)`$ by the prefix threshold recurrence. The pseudo-complements are shared per child. Multiply by $`K\le n`$ and absorb the absolute constants into one more power of $n$. This explicitly spends the degree even if a better implementation exists.

For clarity, the ordered thresholds need only linear additional selector size after computing the thresholds. Pad the ordered list of blocks on the right to a power of two with empty blocks starting beyond the last weight. At the root use the threshold for the first covered weight as the active flag. At each level OR together each active flag AND the threshold for the start of its right half. Complement this single decision once. Split each flag by AND with the decision and with its complement. At a covered input exactly one flag survives, in the correct half. At smaller weights none survives. Mask each interval answer by its leaf flag and take their union. This costs $`O(K)`$ gates and one NOT per level, also for arbitrary off-interval behaviour. A single block needs zero NOTs. This is an ordered special case of the [joint inversion step](https://doi.org/10.1007/3-540-07407-4_9).

This derivation prices the fixed intervals explicitly. Substitution of $`c=c(n)\to\infty`$ gives an unbounded degree **in the estimate**. The estimate proves no necessity for other designs.

## An integer lower comparison in edge bits

For $`N\ge2`$ set $`r(N)=\lfloor\log N\rfloor`$ and $`h(N)=r(N)-\lfloor\log r(N)\rfloor`$. Use [Artsemyeu, `halfClique_negations`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L201-L221). For each fixed natural $E$ there is a constant $`D_E`$ such that eventually, at **every** vertex count with $N$ edge bits, the NOT cap $q$ must satisfy

```math
q\ge h(N)-D_E.
```

Choose the ceiling half threshold. The theorem permits either rounding, requires success at least two thirds at each input for a finite distribution, and bounds size by $`N^E`$ and NOTs by $q$ for **each** realization. A point mass at an exact DAG qualifies. [Basis](https://github.com/cslib-community/cslib/blob/b4c4db6e49352b4aafc625fd2a1e793002aca4dd/Cslib/Computability/Circuit/Boolean/Basic.lean#L27-L51) and [NOT charge](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NotCost.lean#L59-L65) match after adding at most two shared constant gates. The [clique predicate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Clique.lean#L168-L178) uses a set of exactly the threshold size, equivalent to containing a clique of at least that size.

For a proposed size $`n^B`$, use $`E=B+1`$ and the **excluded** budget

```math
L_B(N)=h(N)-D_{B+1}-1.
```

For K3 fix one child block high and the other low. Majority becomes native HC on exactly $`N=Q`$ free bits, with no additional NOT. This holds separately at each ambient $n$, including repeated values of $w$. Since $`Q/n\to1/16`$, $`n^B+2\le Q^{B+1}`$ eventually for fixed $B$. For native HC use $`N=n`$. Both $N$ sequences tend to infinity. This restriction supplies hardness even **without** using the seed's monotone lower bound. For the older $j$ row, Kardeş Lemma 3.1 uses both the seed and the root monotone lower bounds, equations (3) and (5). The printed asymptotic for $j$ requires an additive $`O(1)`$ for scaling and rounding. Use its defining floor.

| Target and lengths | Lower budget excluded | Conditional upper budget at the same length | Upper minus lower |
|---|---|---|---|
| K3, all large $n$, opening | $j$, every polynomial given (3) and (5) | $`U_0`$ | $`2\log\log n+3\log\log\log n+O_c(1)`$ |
| K3, all large $n$, root | $`L_B(Q)`$, size through $`n^B`$ | $`\lceil\log p\rceil-c`$ | $`\log\log n+O_{B,c}(1)`$ |
| Native HC, all large $`n=\binom v2`$ | $`L_B(n)`$, size through $`n^B`$ | $`\lceil\log(n-a+1)\rceil-c`$ | $`\log\log n+O_{B,c}(1)`$ |

The root and native rows compare to the actual size degree being tested. To instead have **one** lower budget excluding **every** polynomial, fix any integer loss $`g(N)\to\infty`$ with $`g(N)=o(\log N)`$. Use $`L(N)=h(N)-g(N)`$. For each $B$, eventually $`g(N)\ge D_{B+1}+1`$, so this budget excludes size $`n^B`$ on the same lengths. Its gap is $`\log\log n+g(N)+O_c(1)`$. For a single comparable row one may take $`g(N)=\lceil\log\log\log N\rceil`$ eventually. A degree-independent **constant** in this step does not follow.

## Test for BAND

For a profile with charged count $K$, use the entire implemented degree $B$, including selectors. The budget $`\lceil\log K\rceil`$ reaches the excluded row exactly when

```math
K\le 2^{L_B(N)},\qquad
\frac{N}{2^{D_{B+1}+2}\log N}\lt 2^{L_B(N)}\lt
\frac{N}{2^{D_{B+1}}\log N}.
```

Indeed $`N/2\lt 2^{r(N)}\le N`$ and $`(\log N)/2\lt 2^{\lfloor\log r(N)\rfloor}\le\log N`$. Thus even an infinite subsequence with $`K=o(n/\log n)`$ contradicts the fixed-degree lower bound there. This supplies a necessary limit on such a profile for the actual targets, independent of any ordinary-size premise. It does not claim a lower bound on the NOTs used by every implementation of a given profile.

A count $`\lceil n/\sqrt{\log n}\rceil`$ is sublinear and still misses this test by a diverging number of NOTs. Even knowing $`K=\Theta(n/\log n)`$ cannot decide the integer comparison. The two counts $`2^{L_B}`$ and $`2^{L_B}+1`$ differ by one slot and pay different budgets. These are arithmetic controls, with no claim that positive circuits realize the counts. The fixed-degree constants are existential. The remaining question is to supply **actual** common interval circuits at a growing width from the same ordinary-size assumption, or to change the selector model.

[Integer controls](counts.py) run with Python 3. They compare both sides at and one slot beyond the exclusion boundary for three trial offsets, test the upper rounding through 4,096 inputs and 2,048 vertices and compute exact K3 lengths at $`n=2^{2^t}`$ for $`5\le t\le8`$. Respectively $j$ is 11, 40, 101 and 226. These checks do not estimate the external constants or theorem onset.
