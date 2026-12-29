# Can the printed computations provide an orientation?

**Candidate for [uniform](../../../../../../OBLIGATIONS.md).** A negative result for one use of ordinary gate descriptions. Inlining the verifier, both uniform tests and any previously printed computations, then seeking a **sparse multilinear certificate** for discarding the wrong orientation, fails in general. The result allows joint predicates, arbitrary circuits inside those predicates, independent choices of mixed answers, arbitrary polynomial clocks and repeated padding. A certificate can address many queries simultaneously with shared terms. The lower bound applies after an arbitrary invertible affine change of the bits of each query's witness tuple.

The example is ordinary and explicit. Its answer can be computed cheaply by a different method. No conclusion about unrestricted uniform separability follows.

## Exact proposed use of the gates

Use the [ordinary canonical pair](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md) with source $`P(0)=0\ne S(0)`$, a witness at a forward failure or a nonzero reverse failure, and a dummy for a malformed relation instance. A valid query $`u=(I,C)`$ permits exactly the bits attained by the supplied circuit $C$ on the valid witnesses of $I$. Ill-typed pairs have no obligation. Two deterministic polynomial-time tests give a profile. At each length no opposite promise sides may have the same profile. Equivalently, one common table labels the profiles correctly on the promised inputs of that length. The tables at different lengths need not be related.

By the [anchor and complement argument](https://github.com/amcnamara/research-complexity/blob/717bff1404b2d3980f33efe1937b91c0ca1f3e57/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-pair-advice/calibration.md#what-constants-and-complements-determine), the difficult case has four names. It suffices to test a particularly simple subcase. The constants have profiles $00,11$. One coordinate is correct for the whole length. The question is whether $01,10$ should be read by the first or the second coordinate. Either orientation predicts an answer to every query and selects one of two opposite labels on an ambiguous promised input.

Here is a proposed proof of orientation that can use the actual Boolean gates. Choose a list of queries at any lengths and any hypothetical orientations. For each distinct query $u$ let $`b_u`$ be its predicted bit. Give it its own raw witness $`w_u`$. Within one query there can be a joint witness with many fields and the circuit may use any field repeatedly. The two sets of assignments to the complete list are

```math
V=\prod_u\{w_u:R(I_u,w_u)\},\qquad\space
D=\prod_u\{w_u:C_u(w_u)=b_u\}.
```

The products use the same witness coordinates on the two sides. Suppress fixed canonical padding, and allow unused bits to be fixed to their canonical values. Repeated identical requests need only occur once. A query inside another circuit is evaluated according to the printed gates of that circuit. Its mixed answer is not required to share a witness with a different external query.

To disqualify the proposed orientations, separate $V$ and $D$ by a list of polynomials vanishing on $V$ and jointly nonzero on $D$, meaning that each point of $D$ has some nonzero entry. A straightforward attempt is to arithmetize gates, using multiplication for AND and subtraction from one for NOT, then reduce powers by Boolean idempotence. For instance one can combine the failed verifier checks or the predicted-bit indicators. Allow **any** other derivation of the final polynomials. Charge only the number of distinct square-free monomials across the final list in the witness coordinates. Coefficients may be in any field. In particular one can try exact arithmetic or reduction modulo a prime. Allow a common invertible binary affine layout for each query, possibly different between queries. Layouts can mix all components within a query. Polynomials can use arbitrary products across queries. Allow coefficient cancellation, circuit redesign and arbitrary preprocessing of both tests and the verifier, even without a time limit, to choose the queries and certificate.

This is a sound and complete certificate type with unlimited support, as in [the single query criterion](affine.md#certificate-and-result). Indeed $`D\cap V`$ is nonempty exactly when **every** predicted answer is attainable. Inlining every auxiliary wire is important. A circuit name for a complicated polynomial is not its list of monomials. The proof method would need to find and justify sufficiently short certificates in polynomial time to yield a polynomial-time calibration. The lower bound even grants the justification for free. An algorithm that reads an orientation directly, or verifies a compact factored identity without producing that list, is outside the proposed method.

## An ordinary graph with many actual answers

Use $`Z_n,W_n`$ and the sample procedure $B$ of [the affine bound](affine.md). These are uniformly explicit, with $`0^n\in Z_n`$, $`|Z_n|\le(256n)^2+1`$ odd and $`W_n=\{0,1\}^n\setminus Z_n`$. For each positive $t$, print a graph $`I_{n,t}`$ on $`tn`$ raw bits whose nonzero answers are exactly $`W_n^t`$. This also realizes joint predicates on $t$ independent copies of $`I_{n,1}`$ with **no** decoding ambiguity.

Order the tuples in $`W_n^t`$ lexicographically from rank zero. Their number $`L=|W_n|^t`$ is odd. Put a single edge from the all-zero source to rank zero. Put disjoint edges from each odd rank to the following even rank. All other unused names have self-loops. On a missing side of one of the single edges use a self proposal. All actual edges are reciprocal. The source has its required predecessor and a confirmed outgoing edge. Every tuple is incident on exactly one side, hence has exactly one failed check. Loops have no failures. In particular the same nonzero witness set works with the non-isolated endpoint convention.

Generate the exceptional list in polynomial time, remove duplicates and sort it. To rank a word outside it, subtract the number of smaller exceptions from its integer index. To unrank, binary search for the first prefix of the ordered domain containing the desired number of nonexceptions. Compute tuple indices by mixed radix with base $`|W_n|`$. Membership, comparison, arithmetic on $`O(tn)`$ bits and the calls to rank and unrank have polynomial bit cost. Unrolling gives deterministic polynomial-time printable Boolean proposal circuits. No oracle or large list of valid vertices is stored.

Fix a recognizable explicit syntax for these circuits and padded descriptions. For example include ignored literal fields giving $n,t$ and compare both printed maps against the regenerated layout. Reject out-of-range fields before generating anything, in particular $`tn\gt m`$ on a string of length $m$. A unary length frame with ignored trailing zeros permits padding. The family includes every circuit $C$ on the raw tuple, with any gates and dependencies. For a marked query of **full length** $m$ require

```math
n\ge256,\qquad n\ge64\lceil\log_2(8m)\rceil,\qquad\space
n\ge\lceil\log_2(m+2)\rceil^2 . \qquad (2)
```

Thus every fixed polynomial expansion of the basic one-slot examples stays eligible for sufficiently large $n$ when printed in this layout. Padding an old bounded-width instance to arbitrary new lengths eventually loses eligibility. This prevents cheaply orienting every length with the same tiny exception. The syntax need only be supported as a subfamily of the ordinary pair. All other explicit inputs are treated below.

## Two tests and a full-domain quantifier

On the marked family let the first test evaluate $C$ on the tuple of first nonexceptional words. Let the second return $`B(n,t,C)`$. The first is correct on both sides. The second may be wrong, but on the constants it agrees with the first. Take as target $`C_*(w)=[w_1\in Z_n]`$, a polynomial-size Boolean circuit, and also its complement. Their profiles are $01$ and $10$ respectively because all first-slot samples are exceptional. This realizes both forced answers and all four profiles. At fixed $n,t$ give the constants and both target queries a common padded length. The entire family and these tests are unconditional. They work on mixed predicates as well, with no requirement that answers supplied as bits at different queries be jointly coherent.

To be precise about the **full** canonical pair, consider the following universal proposed implication.

> Given any two uniform tests satisfying the within-length condition on every promised explicit input, one can orient ambiguous cases uniformly in polynomial time by ruling out alternative length tables with certificates of the indicated type, of polynomial total cost.

There are two levels to the counterexample.

1. If an ordinary uniform separator $S$ of the full pair exists, use the two tests just defined on marked inputs and let **both** run $S$ on every other input. Set any common default on ill-typed pairs. This gives two fixed, ordinary, uniformly clocked programs satisfying the hypothesis at every length. One can even swap them by any fixed polynomial-time bit of the length. The correct coordinate then changes accordingly. No advice is used to run these programs. An unattained bit can come only from a marked request. The proof below rules out the certificate requirement for this full menu.
2. Suppose just that some full two-test menu exists. If there is no uniform separator, the universal implication already fails at its uniform conclusion. If there is one, apply step 1. Equivalently, applying a putative universal calibration theorem to the starting menu would first supply $S$, and applying it again to the constructed full menu contradicts the bound. Thus **conditional on nonemptiness of the full premise**, that proposed universal implication is false. This reasoning does not exhibit unconditional full-pair tests or an unconditional ordinary separation. It does not say that every possible starting menu resists this method.

## A single certificate can cover a whole transcript

Consider the ambiguous target at length $M$. Take the alternative coordinate at length $M$ and the correct one at **every other** length. This is a legal hypothesis to challenge since the tables are independent per length. To justify the target orientation solely by the proposed refutations, this alternative must be excluded. It is enough to consider the certificate excluding this particular choice, even if the procedure uses many other certificates. If the questions were adaptive, take the actual finite questions used against this choice. The proof does not need them fixed ahead of time.

For every predicted bit attained by a valid witness, fix that query's variables at one such witness. This includes all mixed questions, regardless of how their answers were chosen. A whole query in its chosen layout becomes constants. The number of monomials cannot increase. Every failed prediction $u$ now left is a marked query of length $M$. If there is none, the proposed orientations have a simultaneous valid assignment on these questions and there is no refutation.

For each failed query use Section 3 of [the affine bound](affine.md#3-a-subcube-after-arbitrary-affine-mixing) in its chosen layout. Take the sample in its predicted fibre with many zero coordinates in the specified minors. These choices for distinct queries are independent existential choices. Together they give one point of $D$, so some certificate polynomial is nonzero there. Fix all its transformed one bits to one, leaving a subcube of some dimension $k$ with this point at its origin. For failed query $u$ with parameters $`n_u,t_u`$ the fraction of that subcube that fails validity there is at most $`t_u|Z_{n_u}|2^{-n_u/4}`$. The polynomial is zero wherever all queries are valid. If its monomial count before restriction was $s$, the [corner support inequality](affine.md#1-support-at-a-corner) therefore gives

```math
1\le s\sum_{u\ {\rm failed}} t_u|Z_{n_u}|2^{-n_u/4}\space
\le s\,r M\big((256M)^2+1\big)2^{-\lceil\log_2(M+2)\rceil^2/4},\qquad (3)
```

where $r$ is the total number of queries. This also prices shared monomials across any number of residuals. For every fixed polynomial bound on $r$ the required support grows faster than every polynomial in $M$. All hidden constants in (2) and (3) are independent of the machine exponents. The growing witness count is essential to this example.

The same estimate, with the minimum failed width in the exponent and the maximum printed width in the polynomial factor, applies to **any** wrong predictions confined to lengths in $`[N^{1/e},N^e]`$ for fixed $`e\ge1`$. In particular an attempt to calibrate at a polynomially larger length and transfer the answer back to the input incurs the same obstruction when the marked target and its complement are padded there. Alternatively one may take the wrong coordinate throughout that window and the correct coordinate outside it. This does not assume the true orientations are independent random variables. Only the proposed rule for excluding alternative tables is at issue.

## Why the scope matters

There is a cheap direct inspection on these very instances. Rank zero supplies a true tuple. Checking the target on it recovers the common bit. Recognizing that the first component of a valid tuple is outside the exceptional set immediately identifies the erroneous test on the membership question. A circuit for the exceptional set is a disjunction of point tests of polynomial total size. Even the validity bit of the verifier may be used as a query. The result says that its **expanded certificate** in the stated coordinates cannot be short. Treating a computed wire as a fresh indeterminate at unit cost can bypass the bound.

The full-menu patch in step 1 also makes unmarked re-encodings easy by construction. A rule that simply obtains a correct answer elsewhere can succeed without recovering the original table by a sparse refutation. A fixed swap schedule can be read from sufficiently transparent program text. Those options are allowed in the original unrestricted question. Equation (3) concerns a real restriction on the proposed **justification**, even when the algorithm already knows the correct answer. It does not obstruct all ways to orient printed gate descriptions.

## Checked part of the bound

[Corner.lean](Corner.lean) encodes an array recursively as a leaf or two subarrays. In coefficient space the two children are $a,b$ in $`a+zb`$. In value space they are the two restrictions to $`z=0,1`$. The recursive `values` transform evaluates the multilinear polynomial. `support_product` proves the corner inequality for an arbitrary additive commutative group with decidable equality. `restrict_values` proves that evaluation commutes with setting any variables to either bit. `restrict_count` proves that the substitution does not increase monomial support. `rare` gives the final inference, with the fraction bound represented by a multiplication of natural numbers.

In (3) one may take denominator $`2^{\sum_u n_u}`$ after replacing each projection bound by its exact rank, or any common power of two clearing all the actual projection fractions. More generally use the exact count on the final subcube divided by $`2^k`$ and then apply the displayed upper bound on that fraction. No rounding of the real exponent $`n_u/4`$ is required.

Run `bash replay.sh` in this directory. The pinned Lean 4.19.0 replay at trust level zero with warnings as errors reports `propext` for `restrict_values` and `propext` and `Quot.sound` for the other three named results. Neither the affine sample selection nor the application to programs is formalized in Lean.
