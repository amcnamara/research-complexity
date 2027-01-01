# Counting distinct new price vertices despite reuse across simplex faces

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [actual negative deficits and one-way transfer](contacts.md), and the [centered simplex faces](parity.md#the-test-faces) at `e30bbe4f81b5dc57c5fbf4d5519cd335751a5aab`. The number of failed tests there allowed shared new vertices. The following count charges **each new price vertex only once** even if it occurs on many tests or on a tie.

As before, take any three banks of size $`m=\lfloor N/3\rfloor`$. Use the parameters $`L=\lceil512\log_2 m\rceil`$, $`r=\lfloor m/L\rfloor`$ and $`p=(L/m)^{2/3}/100`$. Let $`\mathcal V`$ be the set of distinct non-pure vertices of the closed optimizer regions in the full price polytope lying on at least one of these test simplex faces. Each has a unique law on triples, since every representing law must lie on that simplex face. Write $`A_v\subseteq[m]^3`$ for its support and $`k_v=|A_v|\ge2`$. Keep all ties. Let $a$ bound the nonnegative rank of the pure negative deficits on the three banks, as supplied in particular by any lift of $R$ of that size.

## Result

If $`U\subseteq[m]^3`$ contains no $`A_v`$ in its entirety, then

```mathspace
 \frac{|U|}{m^3}\ \le\
       \left(\frac{4H(R)+3m^2}{m^3}\right)^{1/7}
                         +\frac{8aL}{pm^3} =:\beta .                 \qquad (1)
```

For every $`0\lt\rho\le1`$ with $`2\beta\le\rho`$ this implies

```math
                  \sum_{v\in\mathcal V}\rho^{k_v-1}\ge m^3/2.        \qquad (2)
```

Thus if $`a,H(R)=O(N^2\log N)`$, take $`\rho=2\beta=O((\log m/m)^{1/7})`$. The number of **distinct** new price vertices is at least

```math
                 \Omega\left(N^{22/7}/(\log N)^{1/7}\right).         \qquad (3)
```

If every one of those vertices uses at least $d$ atoms, (2) instead gives $`m^3/(2\rho^{d-1})`$. These are vertices in price space, with no count of alternative probability representations, optimizer choices or row multipliers.

## Preserving a chosen set of favorable comparisons

Use [the sample lemma](parity.md#a-sparse-set-permitting-simultaneous-choices) with two details made explicit.

* First sample on the full bank product as there. When choosing centers and supports, use only $`T\cap U`$, where $T$ is the original sample. In the admissibility test keep the original sampled singles and doubles. The uniformity over **all** matchings permits the restriction.
* In the lemma there are at least $`u/4`$ valid next choices, with fewer than $L$ exceptional centers per matching of size $`u\ge L`$, simultaneously. Indeed before testing the fresh random entries at least $`u-1-3|F|\ge3u/4`$ eligible choices remain. If fewer than $`u/4`$ pass, at least $`u/2`$ independent tests fail conditional on the old entries. Equation (5) there gives probability at most $`2^u(1/64)^{u/2}=2^{-2u}`$. After summing over $F$ the probability for a fixed center and matching, including the old edge bound, is at most $`2^{-u}`$. The read-three step gives $`2^{-uL/3}`$ for $L$ fixed centers. The same union bound over $`m^{3u}2^u`$ possibilities tends to zero when summed over $`L\le u\le m`$. These estimates also hold with the original lower bound $`L\ge512\log_2 m`$ throughout its stated range.

For each center $`e\in U`$ let $`Y_e`$ consist of the favorable far $y$ of [the parity comparison](parity.md#which-centers-cannot-join-the-list) with all three doubles in $U$. We do not require $`y\in U`$. For a test simplex at $e$ keep only its vertices in $U$. If nonempty the resulting subface has a common winner. Indeed an additional region vertex there would have support contained in $U$. The full-region intersection with that subface has only pure vertices, so the simplex argument applies.

We claim at most $`8aL/p`$ centers in $U$ have $`|Y_e|\gt2H(R)`$. If more, the variance estimate, isolation matchings and reciprocal charge of [the hitting argument](parity.md#hitting-all-possible-lift-supports) give one such sampled center for which every isolating matching in increasing size order has size $`u_i\ge iL`$ and $`\sum_i 1/u_i\le1/L`$. All use the stronger choice property. In detail, the number sampled among those centers exceeds $`4aL`$ with high probability, and the two deletions together cost at most $`2aL`$. The zero-rank case has all pure triples in common and the claim is then automatic.

At step $i$ assign to a candidate $f$ the number of members of $`Y_e`$ agreeing with $f$ in at least one position. Costs over the matching sum to at most $`3|Y_e|`$. Among the $`u_i/4`$ or more valid choices, take one of cost at most $`12|Y_e|/u_i`$. Over the entire sequence the number lost is at most $`12|Y_e|/L`$. More than $`H(R)`$ favorable triples remain with no selected value. Every double of each such triple belongs to the retained subface, so it is nonempty. The subface still contains every required hit, since the support sets were restricted to $U$. At any common vertex the negative deficit at the center therefore vanishes by the same nonnegativity proof. The parity comparison forces all surviving favorable triples to win there, contradicting $`H(R)`$. This proves the claim. This choice of a matching avoids the term $`6rm^2`$ from the earlier crude deletion.

## Eight corners and seven powers

Delete those exceptional centers from $U$ and call the remainder $B$. Put $`\gamma=|B|/m^3`$. The number of ordered choices of two values in each bank, with repetition allowed, for which **all eight** triples belong to $B$ is at least $`\gamma^8m^6`$. To verify this, take independent uniform positions and the indicator of $B$. Square its mean and apply Cauchy–Schwarz in the last two positions. This is bounded by the mean product after independently doubling the first position. Square again and apply the same step in the context of the two first positions and the third, doubling the second position. Repeat to double the third. These are exactly the eight indicator factors.

At most $`3m^2|B|`$ choices are degenerate, by specifying one corner and requiring agreement in some coordinate of the opposite corner. In the other choices the two opposite corners are far. Interchanging them preserves membership of the full box and reverses the parity comparison. At least half the oriented choices are favorable. For each first corner $`e\in B`$ there are at most $`2H(R)`$ such opposite corners, since its doubles all belong to $U$. Thus

```math
                    \gamma^8 m^6\le (4H(R)+3m^2)|B|.
```

For $`\gamma\gt0`$ divide by $`\gamma m^6`$ and restore the deleted centers. The empty case needs no division. This proves (1).

## A charge per distinct vertex

Retain every triple independently with probability $`\rho`$. For each fully retained $`A_v`$ remove one member if still necessary. The resulting set contains no such support. Its expected size is at least $`\rho m^3-\sum_v\rho^{k_v}`$, while (1) gives an upper bound $`\beta m^3`$. This proves (2). Since every $`k_v\ge2`$, (3) follows. The estimate on $`\beta`$ uses $`8aL/(pm^3)=O(m^{-1/3}(\log m)^{4/3})`$ under the two stated cost assumptions.

Equivalently, hitting every support requires deletion of at least $`(1-\beta)m^3`$ pure triples. Selecting one pair in each support gives a graph whose independence number is at most $`\beta m^3`$. The random deletion argument keeps the stronger dependence on support size and makes no assumption that different vertices have different supports.

## Verification and limitation

[Boxes.lean](Boxes.lean) checks the one-coordinate Cauchy–Schwarz step, the three powers, the averaging choice controlling lost favorable comparisons and the last sampling inequality. Lean 4.19 at trust zero, warnings as errors, reports only `propext`, `Classical.choice` and `Quot.sound`. [boxes.py](boxes.py) checks the box counts and parity upper bound on all 256 subsets for two values per bank, and 6,144 deletion tests with exact probabilities on four points. Reproduce with [the same commands](contacts.md#evidence-and-scope) and the indicated filenames. Uniformity of the matchings, the restriction to subfaces, the rank and contact arguments and the asymptotics are hand proofs, using the [prior proof and its source limits](parity.md#checks-priority-and-boundary-of-the-result). The moment inequality and elementary random deletion are standard. The application to supports of these full optimizer-region vertices is an author deduction with priority unresolved.

A cheap projected body may have far more region vertices than inequalities. Even the large count (3) does not imply a comparable lift cost. The first missing step is a charge that cannot be reused on the many distinct supports. The argument concerns only the specified mixture family and gives no separate lower bound on the unrestricted joint minimum.

## Formal check of the overlapping events

[ReadThree.lean](ReadThree.lean) checks the simultaneous probability step here and in [the original matching argument](parity.md#uniformity). For the finite set of sample entries use `avg` with a list containing each entry once, any initial Boolean state and the chosen Bernoulli parameter. It successively averages over independent outcomes. For nonnegative functions $`f_i`$ of the entries, if every entry can affect at most three functions, `product_bound` proves

```math
             \left(\mathbb E\prod_i f_i\right)^3
                            \le\prod_i\mathbb E(f_i^3).
```

For one coordinate the mixed coefficients after expanding the cubes are nonnegative by $`x^3+y^3+z^3\ge3xyz`$ on nonnegative arguments. Unaffected factors pull out. Taking cube roots of conditional third moments leaves the dependence on other coordinates within the original sets, so induction applies. `all_events` specializes to indicators with arbitrary individual probability bounds.

In `matching` the center map has no two different indices sharing a position, and an event reads only triples sharing at least one position with its center. The lemma proves the bound of three on coordinate uses and the cubed joint probability bound $`b^{|I|}`$ for a common marginal upper bound $b$ over the centers indexed by $I$. Use the failure event intersected with the local old-edge bound, before selecting the sample. No conditioning on a matching being present in the sample is needed. A listing of the finite entries suffices since all assignments on that list have their product probabilities.

Reproduce with the same Lean command replacing the filename by `ReadThree.lean`. All four axiom checks report only `propext`, `Classical.choice` and `Quot.sound`. Showing that the specific failure events have the required locality and marginal bounds, then summing over all matching choices, remains a hand argument.
