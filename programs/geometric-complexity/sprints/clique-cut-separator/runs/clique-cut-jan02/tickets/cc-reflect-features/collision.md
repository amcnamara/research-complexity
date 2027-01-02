# Identical feature laws after adaptive cut tests

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** On the [full signed promise](../../../../MODEL.md#the-registered-test), a family of shared nonlinear signs has **identical joint laws on every short sublist** under two uniform distributions, one on genuine and one on strictly forbidden words. The family allows entire incident rows, overlapping nonlinear gates on groups of fields or individual digits, and adaptive cut tests whose proposed subsets can use dense nonlinear polynomials. This prevents any strict norm reserve for their Gram errors. It also obstructs certain arbitrary replacements of the **total** error allowing a different reading in each column. The statement puts no rank charge on an individual factor.

This concerns the choice of observations. The [payment calculation](payment.md) continues to buy a Gram error for any supplied network. The collision does not exclude different observations, a different continuation or a repair without a strict norm reserve.

## Operations covered

For all sufficiently large $r$ let

```math
 3\le h\le(\log_2 r)/32,\qquad a=\lceil r^{1/4}\rceil,\qquad
 b=\lfloor r^{1/2}\rfloor,\qquad c=\lfloor r^{1/8}\rfloor .
```

Use at most $`e^c`$ sign outputs and at most $`e^c`$ successive cut queries. This includes polynomial and quasipolynomial counts. All choices are deterministic at each size, fixed before the distributions are chosen, with unrestricted sharing. A **star** consists of the full signed fields on all pairs incident to one specified label. A star sign is any sign function of that entire observation. The elements of a star may be read jointly, including every cancellation digit.

**Products of local signs.** Multiply any number of the following signs to make one sign $T$.

* Arbitrary star signs.
* Arbitrary sign functions on specified sets of full edge fields. For this product count distinct unordered pairs of **vertex-disjoint edges** jointly included in at least one such function. Allow up to $`r^2`$ such pairs.
* Arbitrary sign functions on specified sets of individual physical digits. Allow up to $`r^{16}`$ distinct pairs of digits on vertex-disjoint edges jointly included in at least one such function. Ordinary translated binary fields and their [complemented Gray digits](../cc-reflect/packed.md) can be included as separate indexed digits as well.

Each product has its **own** two bounds. Supports may overlap, and even the graphs of which inputs interact may be completely different across products. A constant, a parity on any subset of physical bits, or a parity of any matching of two-input Boolean functions on the entire physical input is allowed. So is a parity of arbitrary nonlinear functions placed separately at all stars plus interactions on any matching of full edges. The bounds concern the functions used in such a representation. A circuit sharing intermediate values need not follow any chosen expansion.

**Queries.** An answer is the exact sign, including zero, of the homogeneous cut loss $`f_Y(S)`$ on the decoded array. Permit arbitrary dependence on earlier answers. With these answers fixed, each proposed membership sign $`(-1)^{[i\in S]}`$ must be a real sum of at most $`e^a`$ terms of the form

```math
                         \lambda\,(-1)^{P} T,                    \qquad (11)
```

where the sum of absolute coefficients is at most $`e^a`$. Here $P$ is any polynomial of degree **less than** $h$ over the two-element field in arbitrary Boolean star observations. Different membership signs and terms may use different stars, coefficients and polynomials. For fixed earlier answers these membership formulas must be signs on the whole input domain, including inputs that would have given other earlier answers. This holds for a branching Boolean network with those answer wires fixed when the formula represents that network. The degree bound allows a decision tree of depth less than $h$ inspecting entire stars. Use indicators of individual star answers, multiply on a path and add disjoint accepting paths modulo two. Arbitrary interactions among all pairs of star bits inside one quadratic $P$ are allowed. Testing every prefix of any ordering by one local score per vertex also fits. Ask for the set preceding each named vertex with ties broken by label. Membership compares two stars, hence has degree at most two in indicators of star answers.

Include for free the entry signs and any number of rejection bits from equivariant proposed subsets or equivariant graphs followed by the canonical selection in [the symmetric triple test](twins.md#signs-symmetry-and-the-encoding). Include also the level tests there with a proposed pin. A skipped test reports no rejection. Only the stated answers are exposed. In particular the internal graph, failed-level flag, cut values and proposed subset are not supplied as additional output bits unless covered separately. The all-positive path of ordinary queries and no-rejection path of the additional tests suffice. Hence even a choice among a fixed menu of up to $`e^c`$ ordinary queries by some other rule is harmless if it exposes only those sign answers and the output rule below is retained.

**Outputs.** Conditional on the above answers, each output sign is any real linear combination of at most $`e^a`$ products $T$, without any coefficient bound. Again the linear combination gives the value, without an extra threshold. All answer bits themselves may be output. Arbitrary nonlinear processing of the replies is allowed. For example one may use arbitrary truth tables of the replies and up to $c$ further local products when their combined sets of interactions obey the two bounds. Expand the table on the additional signs, keeping the replies fixed. A general dense $`(-1)^P`$ in (11) is allowed in **selecting cuts**. As a standalone output it needs the stated output representation. In particular this result leaves unrestricted dense quadratic phases as direct outputs open.

**Conclusion.** There exist equally large lists of distinct actual words with uniform measures $`\mu`$ on $X$ and $`\nu`$ on $`Y^-`$ such that every sublist of at most $c$ output signs has exactly the same joint distribution. Both lists have $`2^{b-1}`$ members. All ordinary queries on their common path have strictly positive loss, every edge is positive, and all free extra tests give no rejection. There is no sign convention for points in the free gap. The proof needs no such points.

## Choose labels and slots simultaneously for all products

Use [the paired switches](https://github.com/amcnamara/research-complexity/blob/4ad81628060c2548aa1f9b824088dc55ad30d8ed/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features/twins.md) including the common positive low block, with $t$ the smallest odd integer at least $h$ and

```math
                       m=\left\lfloor\frac{r-2}{t+5h}\right\rfloor .
```

This uses $`2m(t+5h)+3\le2r-1`$ variable labels. It has $`mh=\Theta(r)`$ free input bits. Choose a uniform permutation of the labels. Place all switches by a uniform injection into the entire pool of $R$ slots, independently of the labels. Set $`K=R-2a=\Omega(r^7/\log r)`$. These are choices of adversarial words, with no randomness in the network or proposed lift.

On every such section each star depends on at most one free bit. A free bit affects only eight edge fields, on eight labels disjoint from those for all other bits. A varying digit of one of those fields must read the corresponding switch slot. With the Gray option a digit can name at most two possible adjacent slots. A pair of whole fields contributing **different** bits therefore has disjoint endpoints.

Fix a product $T$. Draw a graph on the free bits, joining two if both vary among the inputs to some one local function in $T$. To obtain a matching of size $a$ in this graph we can choose $a$ witnessing pairs of physical fields or digits, one per matched pair. The $`2a`$ witnessed physical edges have disjoint endpoints, and they use $`2a`$ distinct switches. Suppose $j$ pairs come from the whole-field budget and $`a-j`$ from the digit budget. For any fixed witnesses, the probability all these physical edges are varying is at most $`(C_0/r)^{2a}`$ for an absolute constant $`C_0`$. Indeed only $`O(r)`$ edges can vary, and we may expose the preimages of two distinct labels at a time. After the previous exposures $`\Omega(r^2)`$ possible unordered preimages remain for each next pair. This upper bound applies also when we require distinct controlling bits. Conditional on these preimages with distinct bits, the digit witnesses cost a further factor $`(2/K)^{2(a-j)}`$, by exposing only the specified slots without replacement. Each exposure still has at least $K$ choices. Impossible disjointness patterns cost zero. Consequently the probability of a matching of size $a$ is at most

```math
 \begin{aligned}
 &\sum_{j=0}^{a}\binom{r^2}{j}\binom{r^{16}}{a-j}
                  (C_0/r)^{2a}(2/K)^{2(a-j)}\\[0pt]
 &\qquad\le \frac{1}{a!}
    \left(C_0^2+4C_0^2 r^{14}/K^2\right)^a .
 \end{aligned}
```

The bracket is $`O(\log^2 r)`$, giving $`\exp(-\Omega(a\log r))`$. It matters here that the switches use a random injection into the **whole** slot pool. Dividing it into dedicated smaller pools first would lose two powers of $r$ in this estimate.

Take the union over the at most $`(3r+1)e^{a+c}`$ products on the fixed reply path. This has failure probability below one. The optional score scans and star decision trees use only the degree condition after restriction, with no added local products. Fix a good placement and labeling for the rest of the proof. The same choice works for all outputs.

Take endpoints of a maximal matching in each local interaction graph, obtaining a cover of fewer than $`2a`$ bits. Fixing those bits leaves each local function dependent on at most one other bit. Each resulting product is a signed parity. Expanding over assignments to that cover using their subcube indicators therefore gives at most $`4^{2a}`$ Walsh characters for the whole product. Here a character is a parity sign on any chosen subset. The sum of absolute Fourier coefficients is also at most $`4^{2a}`$ since each coefficient has magnitude at most one. This accounts even for arbitrary, overlapping truth tables inside a product. A sign output on the fixed reply path has Fourier support of size at most $`e^a 4^{2a}`$. These support statements hold before removing any exceptional inputs.

## Positive replies on a whole subcube

Call a segment's terminal product $`u_j=\prod_{i=1}^h x_{ji}`$. The [necessary condition](twins.md#signs-symmetry-and-the-encoding) for any nonpositive loss is $`b_j\oplus b_{j+1}=u_j`$ at every segment. Here $`b_j`$ is the proposed membership of its first terminal. It suffices to control this event under uniform independent input bits for every ordinary query **at the fixed replies**.

First consider any set $J$ of segments and any polynomial $P$ of degree below $h$ on the input bits. We use

```math
 \left|\mathbb E(-1)^{P+\sum_{j\in J}u_j}\right|
 \le (1-2^{1-h})^{|J|/2^h}
 \le \exp(-2|J|/4^h).                                          \qquad (12)
```

Here is the full calculation. Group bits by their $h$ positions within segments. For a sign $F$, squaring its mean and using Cauchy–Schwarz over the other groups bounds it by the expectation of the product with one group duplicated independently. Repeat, squaring the bound and duplicating another group each time, keeping all earlier duplicates among the other groups. After $h$ steps $`|\mathbb E F|^{2^h}`$ is bounded by the average product over all corners of the random box. Every monomial of $P$ misses a group and cancels in pairs. The contribution of $`u_j`$ to the binary exponent across the corners is the product of the $h$ bit differences in that segment. It equals one with probability $`2^{-h}`$ independently across segments, proving (12). This is the classical box calculation, compare [Viola and Wigderson, Lemmas 3.4–3.5](https://theoryofcomputing.org/articles/v004a007/v004a007.pdf#page=20).

Take $`p=\lceil r^{3/8}\rceil`$ consecutive segments per interval, using $`l=\lfloor m/p\rfloor`$ disjoint intervals. A necessary equality on each interval $B$ is

```math
                 (-1)^{\sum_{j\in B}u_j} C_B=1 ,
```

where $`C_B`$ is the product of the two endpoint membership signs. For any $z$ distinct intervals the product of their $`C_B`$ expands by (11) into signs of polynomials of degree below $h$, with coefficient absolute sum at most $`(e^a4^{2a})^{2z}`$. Indeed binary polynomial exponents add modulo two, every star is constant or a literal after placement, and Walsh characters have degree at most one **in the binary exponent**. The degree here does not grow with the number of multiplied signs.

Expanding the product of equality indicators and using (12) on the union of each selected group of intervals bounds the probability of nonpositive loss for this query by

```math
 2^{-l}\left(1+\exp(2a+4a\log 4-2p/4^h)\right)^l
                  \le 2^{-l+o(1)} .                             \qquad (13)
```

Indeed $`p/4^h\ge r^{5/16}`$, dominating $a$ and $`\log l`$. The same estimate holds when two neighboring intervals share an endpoint or the intervals fill the ring. The indicators need no independence.

Any first failure to give the fixed positive transcript occurs at one of the at most $`e^c`$ queries on that path. Additional equivariant rejections are already impossible. Thus the exceptional density is at most $`e^c 2^{-l+o(1)}`$. Leave the first $b$ segments free. The probability over the other bits that **some** completion is exceptional is at most $`2^{bh} e^c 2^{-l+o(1)}`$, which tends to zero since $`l=\Omega(r^{5/8}/\log r)`$. Fix the other bits so that every completion gives the stated replies.

## Exact distributions on the two lists

Write $z$ for the last column of the $b$ free segments. Take all products of at most $c$ output signs, including the empty product. After restricting the other columns to any constants, the union of possible Fourier supports in $z$ has size at most

```math
             (1+e^c e^a 4^{2a})^c
                         \le \exp(O(r^{3/8})) \lt 2^b .           \qquad (14)
```

In fact take the projections to $z$ of the original character sets and their sums. This bound holds simultaneously for every restriction of the other columns. Pick a missing frequency $`\eta\in\{0,1\}^b`$. It is nonzero because the empty product was included. Set the first column of the free segments to $`\eta`$ and all other columns except $z$ to ones. The parity determining the promise is now

```math
             \mathrm{constant}\ \oplus\ \bigoplus_{j=1}^b\eta_j z_j .
```

Take uniform distributions on the two parity halves of $z$, choosing the odd total as genuine and the even total as forbidden. The names are distinct because each surviving control changes actual entries. Every product tested in (14) is orthogonal to the missing parity sign, so its two conditional expectations coincide. Expanding indicators of sign patterns proves equality of all the claimed joint laws, including adaptively reading up to $c$ outputs. The same measures work for all these observations and all coefficients. No lower bound on a nonzero gap in a proposed threshold was used.

## Consequence for changed products

Let $`\mathcal V`$ be the linear span of all products of at most $`\lfloor c/2\rfloor`$ output signs, including the constant. The collision gives

```math
           \mathbb E_\mu fg=\mathbb E_\nu fg
                     \quad\text{for all } f,g\in\mathcal V .     \qquad (15)
```

This applies in particular to every quadratic threshold on the original signs. No such threshold strictly separates the promise lists. More strongly, at **any** positive shift $e$ take any list of nonnegative products $P$ on the promised rectangle with total normalized error $`E=(P-D)/e+1`$ for the [physical square](payment.md), or any other target $D$ with zero self values. Suppose for each forbidden word $y$ there is a possibly different $`F_y\in\mathcal V`$ agreeing with that column of $E$ on required words and satisfying $`F_y(y)\ge1`$. Then

```math
                              \gamma_2(E)\ge1 .                  \qquad (16)
```

There is no common coefficient bound or assumption on the separate products. For instance, a normalized total taking this form on the whole square has the required self value whenever its underlying payment is nonnegative at equality.

To prove (16) restrict to the two supports. Suppose $`E(x,y)=u_x^\top w_y`$ there with both lists of norms strictly below one, as would follow by balancing if $`\gamma_2(E)\lt1`$. Project $`u_x`$ to the span of the $`w_y`$. In an orthonormal basis of that span each projected coordinate is a linear combination of columns of $E$, since each basis vector is a linear combination of the $`w_y`$. Use the same combinations of $`F_y`$ to define a vector $v$ of functions in $`\mathcal V`$. It agrees with the projected row vectors on the first support. For every fixed $y$ in the second support, $`v^\top w_y-F_y`$ vanishes on the first support. Its squared mass is zero also on the second support by (15). Evaluating at $y$ gives $`v(y)^\top w_y\ge1`$, so $`\|v(y)\|\ge1`$. But $`\mathbb E_\nu\|v\|^2=\mathbb E_\mu\|v\|^2\lt1`$. This proves (16), also if the projected span is zero.

For the [unit sign Gram errors](payment.md#pay-the-network-once) this gives equality since the unit vectors themselves work. It holds with any nonnegative tap weights summing to one, even if chosen after seeing the two lists. It also applies to arbitrary new products when only the **total column** condition is retained. For the [small rectangular test](https://github.com/amcnamara/research-complexity/blob/ff2e74ce65c228a99d5a7e01a13c140662e4ee05/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-local-gram.md#why-local-vectors-suffice), its full-rectangle implication would give the strict norm reserve prohibited here, even with arbitrarily tiny positive margins. The obstruction is independent of the choice of shift. A self value for an arbitrary continuation is a real hypothesis. In particular an exact payment on the promise alone has zero error there, which always extends as zero and need not have a continuation in $`\mathcal V`$ meeting the diagonal requirement.

**Accounting and escapes.** The lower test gives the observations for free and permits all sharing. Physically computing a proposed family still costs its entire network. For example degree-two expressions on actual input bits use binary AND and XOR gates, each chosen query needs the arithmetic of its memberships and $`O(k^2(w+\log(2k))^2)`$ further binary gates for exact loss at width $`w=dJ`$, and an explicitly supplied network of size $g$ for all outputs has the $`6N+4g`$ shared Gram price including fold. Arbitrary star truth tables or real expansions have no uniform price asserted. The term bounds apply to **representations**, even if the gates are reorganized. On a single known literal layout the sign of the parity of all segment products together with a constant still pays exactly with polynomially many gates. The proof chooses a section after the entire family has been specified. It gives no unrestricted lower bound on the number of inequalities, and no restriction on assigning answers to free corners.

## Comparison and verification

The closest local calculation is the [supervisor's short parity list](https://github.com/amcnamara/research-complexity/blob/ff2e74ce65c228a99d5a7e01a13c140662e4ee05/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-local-gram.md#why-the-cheap-parity-list-cannot-use-this-reserve). It removes a small set of Walsh coefficients for individual parity signs. Here a parity of conjunctions already recovers its original layout. We change the graph, preserve weighted degrees, move every switch and freeze an adaptive transcript. This yields matching joint laws, with a one-sided continuation test in place of identical feature formulas at the two ends. The earlier [count results](../cc-reflect-suffix/decision.md) concerned additional conditions on factor readings. No such bound on the factors enters (16).

The repeated box inequality and the step from correlations to simultaneous successes are classical. I checked [Viola and Wigderson, 2008, Proposition 1.4 and its proof](https://theoryofcomputing.org/articles/v004a007/v004a007.pdf#page=6) and Lemmas 3.4–3.5 cited above. Their argument bounds success via averages over parities of subsets. Here (13) sums the estimates directly with the cost of the two terminal expansions per interval. It is the cut identities and the positioning of the local observations that permit the exact distribution comparison. The use of small integer threshold weights in [the payment](payment.md#a-repair-using-only-two-readings-per-sign) follows the classical bound discussed by [Alon and Vũ, section 3.3](https://web.math.princeton.edu/~nalon/PDFS/av1.pdf#page=14).

I searched the program and local semantic indexes and paper metadata using shared disagreement, cut signs, moment matching, Walsh support, box and generalized inner product terms. A [prior use of the box estimate](../../../../../../../../branches/when-two-affine-tags-omit-opposite-parts-of-the-measurement.md#stop-after-one-pairing) points to the same lemma. I checked the offline academic graph in both citation directions for the [2007 conference](https://doi.org/10.1109/CCC.2007.15) and [2008 journal](https://doi.org/10.4086/toc.2008.v004a007) identifiers, [the antecedent conference record](https://doi.org/10.1145/73007.73008) and [the threshold reference](https://doi.org/10.1006/jcta.1997.2780). The graph here uses S2AG CS v2 of 2026-11-10 with limited citation years, arXiv 316 through 2026-12-29 and Crossref to arXiv of 2026-07. These title searches found no paired arXiv identifiers for those older records. Reference lists were empty in these slices, the local graph warned of staleness and program vectors could lag new publications. External paper and author sites supplied the primary statements. Earlier editions, full citation coverage and priority remain unresolved.

[Moments.lean](Moments.lean) checks squared-mass transport for arbitrary finite linear combinations, vanishing from zero mass and the final norm contradiction given the transported coordinates. All three printed declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. Placement, counting, box estimates, Fourier supports, projection, geometry and the asymptotics are hand deductions. [collision.py](collision.py) checks (12) for two three-input products against all 2,097,152 quadratic signs up to global sign, with maximum absolute numerator 36 of 64. It also checks 512 local products, a missing frequency giving 560 equal triple laws on two lists of 128, and 128 nonsymmetric columns with a redundant coordinate relation. The small tests operate on the literal bits, using the terminal obstruction for fixed replies. The [separate switch tests](twins.md#checks) check the underlying arrays. No independent verdict claimed.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features
python3 -B "$d/collision.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Moments.lean")
```
