# Two affine observations on balanced blocks

**Confirmed.** The implication from (1) to injectivity on (2) holds for all sufficiently large $n$. Fix the prefix coordinates, a typical prefix $p$, a suffix literal $`\lambda`$ of either sign and an attainable exterior value $u$. Each distinct pair of patterns in (2) admits a common balanced exterior of value $u$ on which exactly one table belongs to $Y$. Hence any deterministic message satisfying (1), of arbitrary width and cost, is injective on (2) at $u$. The exterior may depend on the pair.

I checked [the balanced assertion](https://github.com/amcnamara/research-complexity/blob/63b08adbd47ceb8991102f6585849567100db4ee/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-balanced/branches.md) at `63b08adbd47ceb8991102f6585849567100db4ee` and its [walk count](https://github.com/amcnamara/research-complexity/blob/99bd581b7e04babdd915afc102d954994301ec46/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-two/branches.md#count-walks-before-changing-the-starting-distribution) (7)–(8) and [sampling bound](https://github.com/amcnamara/research-complexity/blob/99bd581b7e04babdd915afc102d954994301ec46/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-two/range.md#a-cheaper-distribution) (12) at `99bd581b7e04babdd915afc102d954994301ec46`. The assigned exterior weight list in (1) is constant. The verdict excludes extensions in rank, ordinary cost, novelty and decision claims.

The statement-only freeze was recorded at 07:32:38 UTC on 2026-12-27. Earlier reviews covered affine images, adaptive depth, one-sided error, randomized De Morgan circuits and capped cuts. I had seen related translations, sparse row counts, the program background and references to exterior parity and fixed completions. I had no known exposure to this balanced proof. I tried to confine a branch to rejecting completions, concentrating coefficients near $p$, allowing dependence modulo block weights and taking patterns one exchange apart. The alternative pair selection and sampling argument below were developed after reading the pin. They retain the transported tests and the weighted minor idea.

## The slice and an adverse test

All logs are binary. Put $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log n)`$, $`h=n-m`$ and $`T=\lfloor s/16\rfloor`$. Each block has weight $`B/2`$. The two distinct patterns $a,b$ differ from $`\lambda`$ in at most $T$ positions each. A table belongs to $Y$ if some deterministic circuit on the $n$ address inputs computes it with at most $s$ gates. Every binary AND or OR, unary NOT and constant costs one. Wires, inputs, fanout and output designation are free.

Write the affine observation as $`z_0+\sum_{q\ne p,t}c_{q,t}y_{q,t}`$ over $`\mathbb F_2^2`$. Start with the literal everywhere outside $p$. Compared to any exterior realizing $u$, in each block pair each lost one with a gained one. The sum of the pair effects is the required change. A shortest subcollection with this sum has independent effects, since a zero subsum could be removed. Thus at most two exchanges suffice. Detecting their at most four addresses and prefix $p$ takes $`O(n)`$ gates. Using the pattern cost proved below, this same exterior permits small circuits for **both** patterns. This rules out the all-rejecting explanation. Separation requires a different exterior.

Let $V$ be the span of all $`c_{q,t}+c_{q,t'}`$ within exterior blocks and $`r=\dim V\le2`$. Pairing differences shows that the balanced image lies in $`u+V`$. Constant coefficients on a block add no directions. We need disjoint pairs realizing a basis, so that the image persists in a family of restricted tables.

* In the pinned proof a most frequent coefficient occurs at least $`B/4`$ times per block. Differences to it generate every difference. Independent choices in the same block have distinct non-anchor coefficients and can use distinct copies of the anchor. If $e$ pairs replace $c$ literal ones on their endpoints by exactly $e$ ones, then for $`c\gt e`$ one needs $`c-e`$ of the $`B/2-(2e-c)`$ unused zeros. For $`c\lt e`$ one needs $`e-c`$ of the $`B/2-c`$ unused ones. Both inequalities reduce to $`e\le B/2`$.
* A second construction avoids compensation. In each literal half choose any repeated coefficient as its anchor, possible since $`B/2\gt4`$. Offer every opposite-half pair with at least one endpoint of its side's anchor color. These edges connect all suffixes through the anchors, so their effects span by telescoping. Choose a nonzero effect if possible and a different nonzero one if available. If the two chosen edges in a block share a non-anchor endpoint, both opposite endpoints have the same anchor color, forcing equal effects. A shared anchor endpoint has a spare copy in its half. Replace it on the second edge. Every selected pair already has one literal one. This includes the case where both directions lie on a single neighbor of $p$.

## Transport and cost of a start

Suppose for contradiction that no common exterior of value $u$ separates $a$ and $b$. Indeed, equality of $`M(a,u)`$ and $`M(b,u)`$ would imply equal membership for every fixed balanced exterior at $u$ by (1). Reserve at most $r$ coordinates to distinguish $p$ and the distinct pivot prefixes. Each new coordinate can split a remaining nonsingleton class. As $p$ has at least $`h/4`$ occurrences of each bit, $`h/4-r\ge\ell=\lfloor n/5\rfloor`$ eventually. Swap any subset of $`\ell`$ disjoint opposite pairs of unreserved prefix coordinates. The resulting $`d=2^\ell`$ prefixes form a family $F$ disjoint from all pivot signatures. The permutation $`\pi_i`$ sending $p$ to $`i\in F`$ is an involution preserving $F$, all reserved signatures and all suffixes. Relabeling input references preserves the exact size threshold.

For parameters $`X\in\{0,1\}^N`$ use $`X(i,0^m)`$ to select $a$ or $b$ in each family block. Elsewhere start with $`\lambda`$. Repeat the pivot prescription for each prefix $v$ with the corresponding reserved signature. For every assigned pair, on the two suffixes $`s_j,t_j`$ use $`X(v,s_j)`$ and its complement, with the fixed compensation above if needed. This gives a balanced table $`D(X)`$ affine in the parameters. In a family block each output bit is a constant or a representative bit of either sign.

Pull the table back by $`\pi_i`$ and test the exterior at $p$ for value $u$. The test $`E_i`$ ignores its own representative. For each pivot prefix $`q_j`$ the parameter at $`(\pi_i q_j,s_j)`$ affects just the two transported endpoints. For this test those $r$ parameters are distinct and change the response by a basis of $V$. With every other bit fixed they biject onto $`u+V`$. Thus each test has uniform probability $`\alpha=2^{-r}`$, including rank zero, and takes $r$ affine equations in image coordinates. Tests may share parameters. A passing toggle preserves membership of $`D(X)`$ in $Y$ by the assumed failure of separation on this very exterior. The block swapped can differ by just one exchange.

To compute $`D(X)`$, split the suffix into $`g=\lceil m/\lfloor\log n\rfloor\rceil\le6`$ chunks for large $n$. For a chunk of length $j$, shared negations and partial conjunctions cost at most $`j+\sum_{v=2}^j2^v\le4n`$ for all indicators. Each changed suffix needs at most $`g-1`$ conjunctions and one OR into its pattern mask. Allow a constant for an empty mask. A negative literal costs one NOT, and XOR costs four gates via $`(x\lor y)\land\neg(x\land y)`$. Both patterns together cost at most

```math
 4gn+2gT+O(1)\le 3n^2/4+O(n).
```

Fixed bits and opposite pairs recognize $F$ in $`O(n)`$ gates. The signatures and constantly many endpoint and edit masks take $`O(m+1)`$ more. Feed **one** circuit for $X$ the unchanged prefix and a multiplexed suffix, zero on $F$, $`s_j`$ at either endpoint of pair $j$ and arbitrary elsewhere. Select its result, the complement, the chosen pattern or the edited literal as appropriate. This costs another $`O(m+1)`$ gates beyond the circuit for $X$. Consequently the circuit for each draw in either of the two sampling constructions below fits $s$ eventually.

## Counting legal lists

On the full parameter cube, including starts whose tables might lie outside $Y$, put an edge labeled $i$ for each allowed toggle. The test ignores the toggled bit, so the graph is undirected. Its average degree is $`d\alpha`$ by summing the marginal probabilities. Deleting vertices of current degree below $`d\alpha/4`$ costs at most $`2^N d\alpha/4`$ edges. At least that many edges survive, hence at least a fraction $`\alpha/2`$ of vertices survive by maximum degree $d$. Take $`k=\lceil64n\log n\rceil\le d\alpha/8`$ eventually. From a surviving vertex there are at least $`d\alpha/8`$ choices at each step staying inside and avoiding labels used so far. The uniform mean count of legal ordered lists of $k$ distinct labels is at least $`(\alpha/2)(d\alpha/8)^k`$.

For any such **fixed** list, legality on the original graph is

```math
 \bigcap_{j=1}^k E_{i_j}\left(X+\sum_{v\lt j}e^*_{i_v}\right),
```

where $`e^*_i`$ flips the family representative. The first failing test, if any, is tested at exactly this translated vector. Thus there are at most $`rk`$ affine equations on the initial parameters. No independence of the successive tests or conditioning of a sampling law is required.

Suppose one distribution supported on cheap starts gives each list at least $`2^{-L}`$ times its uniform probability. Summing the comparisons before choosing the seed yields a single start with at least $`2^{-L}(\alpha/2)(d\alpha/8)^k`$ lists. Its table lies in $Y$ by the gate count. Each legal step propagates membership without constructing a circuit for that intermediate table. From the fixed start, different sets of toggled labels give different endpoint tables because $`a\ne b`$. Divide by at most $`k!\le k^k`$ orders per set. For either loss proved below,

```math
 \log |Y|\ge k(\ell-r-3-\log k)-L-r-1
 = (64/5+o(1)) n^2\log n .
```

Padding to $s$ gates and using three bits for the gate type, two indices and one final output index gives $`\log |Y|\le(s+1)(2\lceil\log(n+s+1)\rceil+3)\lt 6n^2\log n`$ eventually. This contradiction proves separation.

## Why the starting distribution suffices

Write $q$ for the equation budget and $b$ for a bit length in this section. Both distributions use the following calculation. For a consistent event take the independent rows $R$ of its coefficient matrix, with rank $`\rho\le q`$. Rank zero and inconsistent events are automatic. Order the addresses as integers and greedily retain columns increasing the rank. In the resulting basis $I$, the $j$-th index is the first prefix reaching rank $j$, hence at most the $j$-th index of any basis in increasing order. Every other basis has strictly larger total index.

Let $P$ be a binary matrix with a row for each address and a column per slot. Suppose some $`\rho`$ columns restrict on $I$ to an identity matrix up to permutation. Use $`w_x=\prod_{i:x_i=1}v_i`$ and $`W=\mathrm{diag}(w_x)`$. In the corresponding minor of $`RWP`$, determinant expansion by column subsets gives a nonzero coefficient for the term from $I$. Equal monomials force equal counts of each bit position, hence equal total address integers. No other basis can cancel this term. The degree is at most $`nq`$.

Independently evaluate the $`v_i`$ uniformly in a binary extension field of the smallest power-of-two size above $`2nq`$. The minor survives with probability at least half. Indeed a nonzero polynomial of degree $D$ vanishes with probability at most $`D/|K|`$ over a field $K$, by induction on variables. For last-variable degree $j$ the leading coefficient costs at most $`(D-j)/|K|`$ failure and otherwise there are at most $j$ roots. With independent uniform binary linear functionals $`f_j`$ on the field, set

```math
 X_x=\bigoplus_j P_{xj} f_j(w_x).
```

The functionals give one uniform binary functional on the direct sum of slot spaces. Full row rank over the field implies binary independence there, so $`RX`$ is uniform and the target has conditional probability $`2^{-\rho}`$, the uniform baseline. Choosing a different basis for each event only enters the analysis. All random choices defining the law are independent of that event.

**A simpler distribution for the assigned two observations.** Take $`q=2k`$ and $`b=2\lceil\log q\rceil+2`$. Draw a uniform binary linear map $H$ from $n$ bits to $b$ and independently draw $q$ uniform $b$-bit strings $`h_j`$ with replacement. Set $`P_{xj}=[H(x)=h_j]`$. Pair collisions on $I$ cost at most $`\binom q2 2^{-b}\le 1/8`$. The first $`\rho`$ strings then match the hashes of $I$ in order with probability $`2^{-b\rho}`$. This provides the required identity submatrix regardless of other collisions. Including the field evaluation, $`L=bq+2`$ suffices.

A fixed draw computes $H$ by XORs, the $q$ comparisons directly, and the $q$ linear functionals followed by masking and XOR. Field elements have $`O(\log n)`$ bits. In a polynomial basis, schoolbook binary polynomial multiplication followed by a fixed linear reduction costs $`O(\log^2 n)`$ per product, including XORs. Select a factor or one using each address bit to compute the monomial in at most $n$ products. The total paid size is $`O(nb+n\log^2 n+q(b+\log n))=O(n\log^2 n)=o(n^2)`$. Constants can be shared. The same estimate on $L$ suffices in the count.

**Check of the pinned (12).** Here $`q=\max(n,rk)`$ lies between $n$ and $`n^2`$ eventually. The matrix $P$ has one unit row per address pointing to its slot. With $`a_0=\lceil\log q\rceil`$, $`J=2^{a_0}\lt2q`$, $`b=2a_0+2`$, the first compression separates $I$ with probability at least $`7/8`$ as above. Given this, a fresh linear map to $J$ buckets gives expected sum of squared loads at most $`q+q(q-1)/J\le 2q`$. With probability at least half that sum is at most $`4q`$. A uniform guess among all nonnegative load vectors of sum at most $q$ succeeds with probability $`1/\binom{q+J}{J}\ge2^{-3q}`$.

For a good guess give a bucket of load $t$ the next power-of-two capacity at least $`\max(1,t^2)`$. Total capacity is at most $`J+8q\le10q`$ and each offset fits $b$ bits. For two distinct compressed addresses, multiplying their difference by a uniform element of $`\mathbb F_{2^b}`$ gives a uniform difference. Truncating to a bucket of capacity $c$ yields pair collision probability $`1/c`$. The union bound costs $`\binom t2/c\lt1/2`$ per bucket. Independent multipliers give success at least $`2^{-J}`$ across buckets. Thus separation costs at most a factor $`2^{5q+2}`$, with a further factor two for field evaluation, giving $`L=5q+3`$. Bad load guesses with excessive squared sum can output a constant.

For either fixed lookup table with $`2^v=O(q)`$ rows and $`O(v)`$ output bits, precompute equality indicators on the low $`u_0=\lfloor\log(v/2)\rfloor`$ bits and on the high bits separately. Build every low subset OR incrementally in at most $`2^{2^{u_0}}\le2^{v/2}`$ gates. Selecting these functions by high indicators across outputs costs $`O(v2^{v-u_0})=O(2^v)`$. This pays for bucket parameters and slot functionals. The maps, products, masks and addition fit $`O(n\log^2 n)`$. Hence the pinned bound $`O(q+n\log^2 n)`$ also leaves room for both patterns.

The [1984 paper of Fredman, Komlós and Szemerédi, Section 2](https://www.cs.princeton.edu/courses/archive/fall09/cos521/Handouts/storingasparse.pdf#page=2) provides the two-level storage comparison. Here the law has to work before the set is specified. Guessing loads, retaining the weighted minor and paying for lookup circuits require the separate arguments above. Local semantic and academic searches supplied context only. The academic index has partial computer science coverage from S2AG (2026-11-10), arXiv metadata through 2026-12-25 and Crossref from July 2026. I checked the journal source and did not verify a separate preprint.

## Replay and limits

[Balanced.lean](Balanced.lean) checks the opposite-half trichotomy (`pivots`), translation to a list of the same length (`fixedList`), induction on legal steps assuming the preservation implication (`propagate`), and summing per-list bounds before choosing one finite seed (`transfer`). The finite law can count repeated draws by multiplicity. With Lean 4.19.0, `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for `pivots` and `transfer`, just `propext` and `Quot.sound` for `fixedList`, and none for `propagate`. The application to tables, graph bound, probability estimates, circuit sizes and asymptotic contradiction are hand proofs.

[controls.py](controls.py) exercises both constructions on 27,225 ordered pairs of coefficient histograms for $`B=16`$. Ranks zero, one and two occurred 4, 474 and 26,747 times. At the excluded size $`B=4`$, using each coefficient once makes complementary pairs have identical effects. The walk checks use two prefix swaps, a nearest neighbor or a shared fixed pivot block, repeated coefficients, either literal sign and two patterns one exchange apart. Across 798,720 start/list cases translated tests agreed with current tests. Testing the unchanged start instead gave 26,976 false passes and 26,928 false failures. For all 210 full-rank binary two-row matrices on four addresses and all separating two-slot maps per matrix, the greedy monomial survived in all 1,680 cases. Evaluating every weight at one canceled 840 of these minors. These are finite checks of proof steps only.

Run from the repository root with the sibling Mathlib build available.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-balanced
python3 -B "$ticket/controls.py"
file="$PWD/$ticket/Balanced.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$ticket/review.md"
```
