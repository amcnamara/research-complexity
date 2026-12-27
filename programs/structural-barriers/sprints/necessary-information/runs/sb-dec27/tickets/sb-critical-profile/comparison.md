# What changes below half order

**Candidate on the barrier question.** In the [signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) let $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2-\Delta\rfloor`$. At $`\Delta=\sqrt{a\log_2 a}`$ the answer to the assigned question is **yes**. Any linear source reader suffices for [sublinear movement relative to the proposed gap](kernel.md). The same full observations can still conceal a [logarithmic ratio in the optima](gap.md), even with linear paid gate cost for both members.

| Resource at the assigned deviation | Universal guarantee | Attainable in one profile |
|---|---|---|
| Log of the number of named tables | $`O(m(\ln a)^3)`$ | $`\Omega(m\ln a)`$ |
| Worst movement of a second member if one is linear | $`O(m a^{2/3}(\ln a)^{4/3})`$ | $`\Theta(m\ln a)`$ |
| Local information on the changed rows | Both complete words and the flags in $`O(m(\ln a)^3)`$ bits | Fixing the first member, the flags and target words require $`\Omega(m\ln a)`$ bits in the worst case by counting |

The first and third statements require no source reader. The movement statement permits any source layout, constructs a single common prepared tape for each size and decision and uses one fixed control per fixed source. It charges every work move through halt on every finite input with zero error. The upper bound has no gate hypothesis. The lower bound allows the hard member to redesign its reader completely.

## What the deviation costs

The [fixed-fraction construction](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md) kept a positive fraction of $a$ active columns. For a shrinking fractional deficit that count estimate loses its force. The smaller choice $`r=\lfloor\Delta^2/a\rfloor`$ still works from the requested deficit through fixed fractions. For this subfamily, placing active column pairs first lets one traverse a prepared column strip per skipped name. The resulting exact upper bound matches the lower bound that reconstructs the row names. At fixed fractional deficits this recovers the order $`ma`$ gap.

The previous [three-part decoder](https://github.com/amcnamara/research-complexity/blob/915639417fa403f7c9d2c56db2144386e1a1b349/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-scrambled-rows/words.md) loses spectral coverage before the requested deficit. Here the product kernel uses both a spectral cutoff and a distance cutoff. The projected matrix alone can give the wrong bit even for an isolated endpoint. Subtracting the distant entries after projection makes the local identity exact and still permits sampling. The effective radius is $`O(\ln a+\Delta^2/a)`$. This also improves the half-order storage estimate from $`O(m a^{1/4}(\ln a)^3)`$ to $`O(m(\ln a)^3)`$.

The [arbitrary-layout replay](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interleaving/transfer.md) needs the whole target word on changed rows. Storing a list of changed coordinates would leave the common positions unpaid. Even with complete records, this replay requires $`R\ln a=o(a)`$ for the grouping factor to grow. With the new records this proves transfer for $`\Delta=o(a/(\ln a)^{3/2})`$. It includes every fixed multiple of the assigned deviation. The constants at that scale do not separate the two possibilities. The proofs leave a range of deficits between this guarantee and fixed fractions.

## Primary comparisons

* Ryan O’Donnell, [Analysis of Boolean Functions, May 21, 2021 edition, Definition 2.46 and Proposition 2.47, p. 55](https://arxiv.org/pdf/2105.10386v1#page=55), [book record](https://doi.org/10.1017/CBO9781139814782), gives the Boolean noise operator and its Fourier multipliers. On $n$ bits use $`\rho=(1-\theta)/(1+\theta)`$. Then $`M=(1+\theta)^n T_\rho`$ exactly. The eigenvalues used here are standard. The subtraction of the same spatial tail on both sides of the signed identity is a separate step.
* Krotov, [October 31, 2018, Lemma 1, p. 3](https://arxiv.org/pdf/1811.00015v1#page=3), [journal record](https://doi.org/10.1002/jcd.21592), gives the subcube condition for a trade. Deleting common rows gives two such sets of digit-data words. The decoder also exploits the named digit projection with a unique word per side over each address.
* Navon and Samorodnitsky, [February 14, 2007, Proposition 1.3 and Lemma 1.4, p. 3](https://arxiv.org/pdf/math/0702425v1#page=3), [journal record](https://doi.org/10.1007/s00454-008-9128-0), connect dual distance, eigenvalues on a set and covering by translates. Here the signed tests depend on the endpoint and each row of an estimator needs a squared norm bound. A covering fraction by itself leaves the signs and the other bits unresolved.
* Canfield, Gao, Greenhill, McKay and Robinson, [September 17, 2009, Theorem 1.2 and Remark 1.2, p. 4](https://arxiv.org/pdf/0909.3321v1#page=4), [journal record](https://doi.org/10.1007/s12095-010-0019-x), enumerate single Boolean functions under uniformity requirements. Their condition (1.1) fails at the linear orders here. Potapov, [October 7, 2019, Theorem 1, p. 2](https://arxiv.org/pdf/1910.02621v1#page=2), [related proceedings record](https://doi.org/10.1109/REDUNDANCY48165.2019.9003342), gives a lower count for a single balanced function of order $`n/2-1`$ on $n$ variables. I use the theorem statement for the order. We need agreement among mixed tests of many labelled columns and allow nonuniform counts.
* Horvitz and Thompson, [1952, pp. 669–670, equations (6) and (8)](https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf#page=8), [journal record](https://doi.org/10.1080/01621459.1952.10483446), give the inverse-inclusion estimator and its variance. Freund and Schapire, [1997, Section 4, Theorem 6, p. 127](https://www.cs.cmu.edu/~bhiksha/courses/mlsp.fall2009/class11/freund.boosting.pdf#page=9), [journal record](https://doi.org/10.1006/jcss.1997.1504), analyze successive weak hypotheses and a combined classifier. The present argument reuses the elementary independent sampling and weight doubling steps of the parent, with one deterministic sample for all tests after exceptions. The new kernel estimates let these steps work at the lower order.

I checked the shared historical and program indexes, formal libraries, the academic graph and public texts. Search terms included joint counts, signed differences, trades, orthogonal arrays, noise operators, the Hamming cube, projection, local decoding and high-order enumeration. Program vectors were available, while some historical vectors were stale. The [academic graph](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/graph/knowledge/README.md#coverage-and-attribution) includes S2AG CS v2 of November 10, 2026, arXiv release 316 with updates through December 25 and Crossref links from July 2026. Its CS subset needs both endpoints, with citing years since 2020 and abstracts since 2018.

For the first five works I queried preprint and published identifiers in both directions. S2AG returned respectively 71, 2, 24, 4 and 3 citing records and zero outgoing references. Crossref showed seven citing links for the book, two for Canfield et al. and one outgoing reference for Navon and Samorodnitsky. These sources may overlap. The journal identifiers for sampling and boosting did not resolve to S2AG papers here. I used the specific texts linked above. Differences between editions are unchecked. I found no direct implication giving the movement result among those statements. Priority remains open.


## Verification and limits

I also authored the pinned counting and replay arguments. The two new proofs are hand deductions awaiting independent review. I use the arbitrary-layout transfer with the new record width, including its counter setup, simultaneous placement for two parities and exact suffix continuation. No class claim follows.

**Formal coverage.** Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked 11 declarations with warnings fatal. All `#print axioms` outputs use only `propext`, `Classical.choice` and `Quot.sound`.

* [Kernel.lean](Kernel.lean) proves the distance formula, coordinate and full character eigenvalue identities, the count of signed frequencies, the exponential estimate `decay` under the cutoff inequality, the identity `subtract` under the high projection equation and a bound `squared` for the difference of two small rows. The product identity uses `Fintype.prod_sum`.
* [Tail.lean](Tail.lean) proves the spatial bound independently of the termwise estimate. For fixed $x$, weighting each squared entry by $`4^{r(x,y)}`$ gives total $`(1+4\theta^2)^n`$. At $`8n\theta^2\le d`$ this is at most $`2^d`$, so the sum of squares past distance $d$ is at most $`2^{-d}`$. The declarations `generating`, `weighted`, `small` and `bound` check these steps.

The formalization leaves the Walsh projection and its operator norm consequence, passage from matched tests to projected differences, the asymptotic choices, sampling and exceptions, fixed-control compilation and the counting argument to the hand proofs. It does not verify the whole theorem.

**Finite kernel tests.** [kernel.py](kernel.py) uses integer scaling for two exact controls.

1. On eight digits, put the signed function $`(1_{00}-1_{11})^{\otimes4}`$ on four pairs of digits. It has degree four only and its support has minimum distance two. With $`h=3`$, $`d=1`$, $`\theta=1/2`$, the corrected expression on each of the 16 support points gives one after multiplying by its sign. Using just $`MP`$ gives $`(1-1/4)^4=81/256`$. Every threshold decision would fail. This tests the need for the identity at these toy parameters.
2. Use [the pinned example](https://github.com/amcnamara/research-complexity/blob/915639417fa403f7c9d2c56db2144386e1a1b349/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-scrambled-rows/words.py) with eight digits, 64 data columns and 22 differing columns. All 1,153,328 sets of size at most four agree on all-ones counts for base and doubled rows, giving all patterns by inclusion-exclusion. On the seven free digits take $`h=3`$, $`d=2`$, $`\theta=1/8`$, $`U(r)=1-r`$, and test the distinguishing bit plus one extra position varying by address. Each signed component is parity times a polynomial of degree at most three. All 16,384 signed identities and their full-sum decisions pass. Omitting the tail subtraction changes 14,482 sums. Sixteen component checks also use all 256 affine masks on the seven digits for the mean and variance at inclusion rate one half.

For a fixed sample of 96 of the 128 pairs there are 607 bit errors before exceptions. The strict error test stores 242 of 256 words literally and decodes the remaining 896 bits from that sample. Keeping all but the first pair instead yields 15 bit errors before exceptions and one exceptional word. These are deterministic small controls. Neither verifies a useful compression rate at that size.

The script separately checks the large-parameter inequalities with exact integers for $`a=2^e`$ at $`e=100,144,196,256,400,1600,4096`$. It rounds up the construction using $`\theta=512\sqrt{ae}/a`$ and $`t=100de`$. It checks the spectral cutoff, norm exponent, off-diagonal bound, rounding, list and voting inequalities, grouping scale and the counting exponent. It constructs no table at those sizes.

**Finite reader tests.** [gap.py](gap.py) uses ten digits, seven high digits, three active columns, 97 indicator columns and order two. The active bits are parities on the three low digits with masks seven, three and six, independently complemented in whole blocks for the second member. This gives distinct base columns up to complement and equal counts on 6,217 sets through order two, including doubled rows. The repeated-array and strip readers each agree with a separate decoder on 2,270 valid and 8,418 invalid inputs. Tests include each signed row, each column, every truncation of one valid word per reader, extra symbols, empty selectors, multiple hits, mirror damage and parity failures. They test the iterator, pair and header logic. The program uses direct access for the small table calculations. The lower bound selects a member by counting and makes no claim that this particular test member is hard.

Run from the repository root with the adjacent math checkout prepared.

```sh
T=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
D=$T/sb-critical-profile
git diff --exit-code 915639417fa403f7c9d2c56db2144386e1a1b349 -- "$T/sb-scrambled-rows/words.py"
python3 -B "$D/kernel.py"
python3 -B "$D/gap.py"
F="$PWD/$D"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F/Kernel.lean" &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F/Tail.lean")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Review the subtraction, simultaneous exception budget and single-head replay at the new width independently. A separate threshold test is $`\Delta=a/\ln a`$. The displayed record estimate then has order $a$, so it no longer gives the needed grouping factor, while the strip family gives only $`\Theta(ma/(\ln a)^2)`$ movement. The missing step is either a more efficient representation and placement, or a larger lower bound surviving unrestricted layouts.
