# How much of the separation comes from counting?

**Return for the barrier obligation.** The [proof](closure.md) gives a ceiling of $`O_\delta(ma)`$ bits of choice within every profile when $`k=\lfloor\delta a\rfloor`$ for fixed $`0\lt\delta\lt1`$. At $`\delta=1/8`$ a single profile attains $`8ma-o(ma)`$ bits for every permitted width sequence. Each member has linear gate cost. The profile permits both linear movement and movement of order $`ma`$ under the same freedoms of input layout and preparation. The comparison uses exact decisions, paid gates and physical movement through halt.

I wrote the [parent comparison](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/comparison.md). This extension is retrospective. The assignment supplied the degree-closure argument to check, the suggestion to factor spanning monomials and the idea of padding with functions of the high digits. The proof verifies those steps, uses inclusion counts to reduce the number of coordinates and isolates a profile whose padding is forced. It charges all layouts even when their description length is of the same order as the logarithm of the family size.

## Primary comparisons

**Closure and moments.** Nie and Wang, [v2, 2 March 2014, Proposition 5.2, p. 9](https://arxiv.org/pdf/1402.3018v2#page=9), [Journal of Combinatorial Theory A 134 (2015)](https://doi.org/10.1016/j.jcta.2015.03.011), compare affine Hilbert functions under inclusion in a degree closure. Here the reference population $Y$ is contained in the union $U$. To apply parts 3 and 4 we need $`U\subseteq\mathrm{cl}_d(Y)`$. This follows by squaring over the reals with $`2d\le k`$, including all cross terms. Thus the evaluation ranks on $U$ and $Y$ coincide up to degree $d$. The size of a **finite-field** closure in the ambient dimension would be a different statement. Vanishing of a sum of squares in characteristic two would also be insufficient.

**Known sharper bound.** Golovnev, Guo, Hatami, Nagargoje and Yan, [v1, 16 May 2024, Corollary 1.4, PDF p. 6](https://arxiv.org/pdf/2405.10277v1#page=6), [APPROX/RANDOM 2024, Corollary 4, p. 41:5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol317-approx-random2024/LIPIcs.APPROX-RANDOM.2024.41/LIPIcs.APPROX-RANDOM.2024.41.pdf#page=5), give the minimum Hilbert function on a finite field grid. For the binary grid their inequality with set size $`|U|`$ lower bounds the evaluation rank at degree $d$ over $`\mathbb F_2`$ by $`\sum_{i\le d}\binom{\lfloor\log_2|U|\rfloor}{i}`$. After the real argument, reducing the binary evaluation matrix modulo two can only lower rank. This gives (3) in order, with an improved dependence on $`\delta`$. This implication uses no assumption on the distribution of the rows or the complexity of a representative.

**Shattered sets.** Moran and Rashtchian, [v3, 21 May 2020, Lemma 3.1(1), p. 8](https://arxiv.org/pdf/1511.08245v3#page=8), [MFCS 2016](https://doi.org/10.4230/LIPIcs.MFCS.2016.70), show that monomials indexed by shattered sets span the functions on a Boolean family. This includes the missing-pattern reduction used in the elementary argument. For independence here we restrict to the $`d`$-subsets of **one** shattered set. No assertion about independence for the full collection of shattered sets is needed.

The cardinality ceiling is therefore a deduction from known rank results and the observation model. The general rank theorems do not give the lower construction, exact cost bounds or any conversion from a short table index to a small circuit. The [direct proof](closure.md#bounding-every-profile) uses no external estimate.

**Search coverage.** I checked the shared program and historical indexes, formal libraries, local academic graph and web under bounded degree closure, evaluation rank, Boolean Hilbert function, shattered sets, named pattern counts, low-order marginals and tables with fixed projections. The local history had stale vectors. The S2AG CS v2 snapshot is dated 2026-11-10, with CS-to-CS links from citing years 2020 onward and abstracts since 2018. The arXiv collection is release 316 through 2026-12-25 and Crossref-to-arXiv links are from July 2026.

For both preprint and journal or conference identifiers the local citation pass returned eight citing records and zero references for Nie and Wang, five and zero for Moran and Rashtchian. For Golovnev et al. it returned five and 41 under the arXiv identifier and corresponding arXiv DOI. The proceedings DOI did not resolve locally. I checked both versions of the binary corollary directly. The local Crossref edge results were empty for these lookups. These limits matter for older work and alternate editions. No priority claim or independent verdict is made.

## Verification and replay

[Closure.lean](Closure.lean) checks the finite upper bound in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The statement takes a finite type of distinct rows, a finite column type, a nonempty indexed family of distinct tables with a common address type and a proof that their union covers the row type. Agreement is required for sums of real pattern indicators, exactly the named counts.

* `RowUnion.rank_bound` transfers rank via sums of squares. `shattered` checks the identity matrix on subsets.
* `reduce_degree` propagates from one missing pattern. `rank_power` splits patterns and multiplies spanning families. `all_rows` obtains all functions by point indicators.
* `profile_bound` concludes $`|U|\le m^q`$ and at most $`m^{qm}`$ tables for $`2d\le k`$, $`q\gt0`$ and $`\binom{qd}{d}\gt m`$. All six `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`.

The choice of $q$, asymptotic estimates, lower construction, transfer of the earlier observations, gate and machine costs, permutation count and optional first difference are hand arguments. The hard member is existential.

[profiles.py](profiles.py) exhausts all $`61{,}008`$ admissible tables with $`a=3,w=2`$. All $`31{,}009`$ order-two profiles agreed with grouping by inclusion counts. The largest profile had 48 tables. The maximum union size was 32 rows, with degree-one rank six. Exact elimination checked rank equality on the union and one member in every profile. The script checks both the elementary bound and the binary corollary's numerical inequality against the real rank.

For the padded checks it switches a parity on the even local addresses independently in four blocks, with seven singleton data columns on the odd local addresses and three block indicators. At orders three and four all 16 choices matched on every base count and every doubled-row count, and the high-digit triples forced the padding. These are finite subfamilies, so their unions need not exhaust all compatible rows.

| Order | Rows per table | Columns | Counts per version | Union rows | Rank at half order rounded down |
|---:|---:|---:|---:|---:|---:|
| 3 | 64 | 18 | 7,177 | 96 | 16 |
| 4 | 128 | 19 | 70,491 | 192 | 70 |

[padded.py](padded.py) checks the two one-head controls and evaluates the paid circuit on two members of the order-three example. Each layout was tested on all signed address pairs with both pivot values for a fixed tail per pair, plus every proper prefix and single-bit corruption of a chosen positive, extra suffixes and invalid addresses with consistent mirrors. The head simulator charges each unit move. Only the test harness and preparation see numerical indices. The eight active selectors split into groups of six and two here.

| Layout | Reader tests | Same-length circuit tests | Prepared cells | Maximum measured moves | Gates |
|---|---:|---:|---:|---:|---:|
| Repeated lookup | 10,009 | 9,614 | 546 | 6,542 | 2,380 |
| Separate row records | 10,009 | 9,614 | 994 | 6,972 | 2,380 |

These sizes test the mechanisms. They do not instantiate the asymptotic dimension choices, certify sampled hardness or measure optimality. The scripts reuse the parent's [column utilities](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/finite.py) and [reader primitives](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/reader.py). The circuit harness adapts the parent with header selectors. Run from the checkout root, with assertions enabled. I used Python 3.14.0.

```sh
R=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27
D=$R/tickets/sb-closure
P=f430184e6a5a7bd199f9913a4eda499990e6c178
git diff --exit-code "$P" -- "$R/tickets/sb-marginals/finite.py" "$R/tickets/sb-marginals/reader.py"
python3 -B "$D/profiles.py"
python3 -B "$D/padded.py"
F="$PWD/$D/Closure.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
```

**Decision.** Close the cardinality question in order and retain the movement obstruction. The same count-based comparison that gave both gaps at sublinear order now supports only the movement gap. For a distinct next test, suppose a profile at a fixed positive fraction contains an $`O(m)`$-gate member. Does it always admit an $`O_\delta(m)`$ gate implementation for **each** compatible member when there is no promise of individually forced padding? A proof would need to implement the dependence on the address and column. An enumeration index alone leaves that operation unpaid. This question is open here. No claim about unrestricted complexity classes follows.
