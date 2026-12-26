# Empty-row support over an arbitrary field

**Verdict.** The exponential lower bound on merged input support replicates. I found no discrepancy in the pinned proof. This is a separate PARITY replication for the [surplus obligation](../../../../../../OBLIGATIONS.md), with no CHECK credit.

[First disclosure and adverse test](freeze.md) · [Independent proof](independent.md) · [Finite controls](controls.md) · [Lean coverage](formal.md) · [Replay](replay.py)

## Statement and provenance

On all partial matchings of a $`2n\times n`$ Boolean board, let one finite list of cubes with coefficients in a common field equal one exactly. Each cube enforces an empty row and may impose arbitrary further zeros and ones. Merge identical input cubes and remove zero coefficients. Label each cube by any one eligible empty row. No approximation, extension, symmetry, degree cap or bound on coefficients is used. If $L$ denotes the remaining input support, then $`L\ge\exp(\Omega(n))`$ with absolute constants valid simultaneously for all fields. The field may vary with $n$. Only this partial-matching assertion is reviewed.

The source is [restriction.md](https://github.com/amcnamara/research-complexity/blob/8efb2165427260a5199ea0a8a669903801bc1ce9/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-unrestricted/restriction.md) of `ge-surplus-unrestricted` at `8efb2165427260a5199ea0a8a669903801bc1ce9`. The [first checkpoint](freeze.md) at 09:08:07 UTC on 2026-12-26 preceded the supplied pin. I verified ancestry on `origin/main`, tree and blob before displaying the contents. The first disclosure and test are preserved separately at `55f56fdc65ca6cf10eb30dcc0888e2bbc44eb101`. The name of the source file was known when reconstructing. I recorded hashes of the [independent proof](independent.md) and [adverse test program](adverse.py), published them at `4e23661b9168da55a3589542378cfc617f85164b` and verified their bytes before viewing the argument. The extra finite controls were also checkpointed by hash before viewing it. The replay checks that hash after restoring the one terminal blank line removed for publication. No further prior exposure became apparent. This comparison and the application to the source graph below are post-disclosure work.

## The independent result

For every $`n\ge2`$ I obtain

```math
L\ge\frac78 e^{-1/4}
       \left(\frac{73}{72}\right)^{\lfloor n/1000\rfloor+1}.
```

This uses a graph sampled after placing a partial matching, a normalized linear map on small row sets, and a survival estimate for the number of residual rows hit. It uses no field-valued average. The crucial algebraic point is that a single matching on additional rows, avoiding all old neighbors, extends **every** old saturation. An input-dependent extension can invalidate compatibility even for two rows. The [controls](controls.md) found 225 failures among 639 such pairs in each tested field, and none among 4,639 pairs admitting fixed extensions.

The [first test](independent.md#results-of-the-frozen-test) stressed the constant, both signs and competing labels. For six rows and three columns, the smallest supports within the symmetric empty-row intersection family were 27 over $`\mathbf F_2`$ and 21 over $`\mathbf F_3`$. I checked each solution on all 229 matching inputs. A dense mask fixing every cell to zero contributes minus one on every three-edge alternating test, yet the sum over all 120 tests is zero in either field. Also $`3! = 0`$ in both fields. These effects invalidate attempts to normalize a factorial witness or infer a support price by directly adding signed responses. The new argument counts events over the reals after proving a deterministic assertion over the field.

## Checking the source argument

Use the source's parameters $`q=\lfloor n/2\rfloor`$, $`r=n-q`$, $`a=2n-q`$ and $`s=\lfloor r/32768\rfloor`$. The independent proof uses different letters and rounding. A placement fixes $q$ isolated marks, leaves the six edges of each of $a$ residual rows available on the $r$ residual columns, and fixes the remaining cells to zero. Every partial matching of this graph extends to a permitted input. Drop zero terms on this domain while retaining the original index of each other term. A surviving named row is among the residual rows.

### Graph and external theorem

For fixed $k$ rows, each row's random six distinct neighbors lie in a given set of $`4k`$ columns with probability at most $`(4k/r)^6`$. This is also valid when $`4k\lt6`$. The union bound over both sets is

```math
\binom ak\binom r{4k}(4k/r)^{6k}
\le(48e^5 k/r)^k\le4^{-k}
\quad (1\le k\le s).
```

Here $`a\le3r`$ and $`48e^5/32768\lt1/4`$. Summing over $k$ leaves positive probability that every such set has more than $`4k`$ neighbors. At most $`6k`$ incidences then force more than $`2k`$ columns of multiplicity one. Fix any such graph **before** relabeling.

**External status.** The cited result is published, [Mikša and Nordström, JACM 71(6), article 37, November 2024](https://doi.org/10.1145/3675668). I checked [Theorem 5.8, pp. 37:38–39](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) in the journal text. It gives a strict degree lower bound $`\delta s/(2d)`$ for polynomial calculus on the functional graph pigeonhole principle with left degree at most $d$ and the indicated boundary expansion. The [graph clauses (3.7a)–(3.7c)](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=16) are the row requirements and the two types of conflicting pairs. No onto axiom is included. The parameters here are $`d=6`$ and $`\delta=2`$, giving degree strictly greater than $`s/6`$. The [encoding (2.2) and Definition 2.2](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=6) use a fixed field and encode truth by zero. A mark variable becomes $`1-y`$. Multiplication by this expression takes a multiplication by $y$ and subtraction from the earlier polynomial. This preserves the degree upper bound even in characteristic two. No size preservation is required. I used the explicit degree statement, which carries no field-dependent asymptotic constant. I did not audit the journal proof in full. The independent derivation and the direct replacement below avoid invoking it.

### Recovering the large matching in an original term

Call the free graph $H$ and the planted matching $I$. For a surviving input term let $W$ be its fixed cell set, including the named row. Write $`w=\nu(H\cap W)`$ for the largest matching size there. Positive cells fixed by the placement are constants. All other required positives are graph edges. Expand the extra forbidden factors off the source row by inclusion and exclusion. Keep just the matching monomials, of degree at most $w$, since each conflicting monomial vanishes at every test input. This step does not require the signs to agree.

Multiplication by the six source factors gives multilinear products of degree at most $`w+6`$ because the extra cells are off the source row. In one minus the given linear combination the resulting coefficient at the empty monomial is zero by the blank matching. At any matching $A$ the value is the sum of coefficients of subsets of $A$, so induction forces each matching coefficient to vanish. Each remaining monomial contains a conflicting pair and can be derived from its pair axiom by multiplying by the other variables. Similarly each retained product comes from a row axiom. Adding these lines gives one. No discarded high-degree monomial is needed as a line of this refutation. If all $`w+6\le s/6`$ this contradicts the cited degree statement. Thus some surviving term has $`w\gt s/6-6`$.

**Direct check without polynomial calculus.** The pinned graph has at least $`4k`$ distinct neighbors up to size $s$. Any set of between $s$ and $`2s`$ rows contains an $s$-subset and hence has at least twice its own size in neighbors. Apply the independently proved [sparse graph lemma](formal.md) with range $`2s`$ to the list expanded only off the designated rows. Each projected term is a matching monomial times one empty row, so it touches at most one more row than the number of marks in that monomial. Some projected term touches more than $`\lfloor 2s/10\rfloor`$ rows. Returning to its original index gives

```math
w\ge\lfloor s/5\rfloor\gt s/6-6 .
```

[Rank.lean](Rank.lean) proves this implication as `EmptySupport.Board.large_matching`. Its conclusion names a nonzero original coefficient and a matching contained in that original mask on the free graph $H$. When applied to the surviving list, all projected cells belong to the input cube. Restored source negatives outside the graph cannot be part of the matching. There is no charge for the temporary expansion in this step. Counting expanded terms in the final union bound would leave a gap.

### The probability and its quantifiers

Randomly relabel rows and columns by independent uniform permutations of the fixed placement. For one cube let $P$ and $N$ be the positive and negative sets including the source among the negatives. The positive set is a matching, or the term vanishes everywhere. Thus $`|P|\le n`$. The score $`Y=w-30|I\cap N|`$ is defined even for placements that kill the term. Marginal probabilities per cell are $`6a/(2n^2)`$ for a free edge and $`q/(2n^2)`$ for a planted mark. Using $`w\le |H\cap W|`$ gives

```math
\mathbb E Y\le
\frac{6a|P|+(6a-30q)|N|}{2n^2}\le 6 .
```

Indeed $`6a\le30q`$ for $`n\ge3`$ and $`a\le2n`$. The negative term handles even masks of quadratic size. On survival $`Y=w`$.

A transposition of two row names loses at most two edges of a maximizing matching. Reversing the swap bounds the other direction. The planted overlap loses at most two as well, and the same argument works for column swaps even at unbounded right degree. The absolute score change is at most $`B=62`$. Given any exposure prefix, swapping the two candidate next names couples the completions bijectively, so the next conditional means have range at most $B$. The centered increment has magnitude at most $B$. The chord bound for the exponential and conditional mean zero give moment bound $`\cosh(tB)\le e^{t^2B^2/2}`$ by the power series. After at most $`3n`$ increments, Markov at $`t=u/(3nB^2)`$ yields

```math
\Pr[Y-\mathbb E Y\ge u]\le e^{-u^2/(6n B^2)} .
```

Now $`s/6-12\ge n/(12\cdot32768)-73/6`$. In particular $`n\ge292\cdot32768`$ suffices for $`u=n/(24\cdot32768)`$. For a **fixed input cube** the event that it survives and has $`w\gt s/6-6`$ has probability at most $`e^{-cn}`$ with $`c=1/(6\cdot62^2(24\cdot32768)^2)`$. Every placement has at least one such cube by either proof of the preceding step. The same list covers all placements, giving $`1\le L e^{-cn}`$. The event probabilities need no independence between cubes. Every loss is explicit and independent of the field, the values of the nonzero coefficients and the chosen labels.

## Replay, attribution and limits

[replay.py](replay.py) reads the assigned source and its two companions from Git objects at the stated pin. The source blob is `8550b69e8a8f793c5c17c140c61d1489734de296`. The [Python companion](https://github.com/amcnamara/research-complexity/blob/8efb2165427260a5199ea0a8a669903801bc1ce9/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-unrestricted/restriction.py) is `7e1d7042a1e20e608da9c594bd5c3569ba4366c4` and [Matching.lean](https://github.com/amcnamara/research-complexity/blob/8efb2165427260a5199ea0a8a669903801bc1ce9/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-unrestricted/Matching.lean) is `7cf50a637547a7cd647bdee4b16e26533d8d5503`. The [replay instructions](formal.md#replay) specify the pinned environment.

* The source placement checks gave 24 placements and 352 tested masks at $`n=2`$, with 1,920 surviving pairs. At $`n=3`$ they gave 540 placements and 14 profiles, with 2,808 surviving pairs. The full negative mask survived none, while the mixed version of that profile survived 36. The projection checks covered 729 terms each on three-by-three and four-by-two boards, with 34 and 21 partial matchings respectively. These tiny graphs check the mechanisms only.
* The source Lean lemmas prove coefficient vanishing on a downward closed family and the endpoint deletion estimate. The independent modules prove the graph obstruction. The additional post-disclosure module checks projection and the matching conclusion on the stronger graph. The probability calculations and the translation to polynomial calculus are by hand.
* I checked the program and library indexes, local history and public records for functional pigeonhole support and polynomial calculus degree bounds. The program search included vectors. The local history vectors were stale. Both [the preprint](https://arxiv.org/abs/1505.01358) and the journal DOI resolved to the same work in the local academic graph. The S2AG CS snapshot of 2026-11-10 returned 23 citing records and no indexed outgoing references. The dated OpenAlex update on 2026-12-26 had 25 citing records. Coverage is selective, with Crossref to arXiv from July 2026 and arXiv metadata through 2026-12-25. I used the journal theorem and its actual hypotheses for this comparison.
* [Potechin and Zhang, ICALP 2024, Section 4, item 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) ask about coefficient cost with surplus pigeons and functionality. [Tripodo, version 1, Lemma 15](https://hexagonmath.org/pdf/2611.01187v1#page=6) treats signed coefficient mass on matchings. The count here is the number of nonzero input cubes. Over a field such as the reals, many small coefficients can have small total mass. The result does not settle a lower bound on that mass. No priority claim is made.

**Receiving decision.** Both reconstructions support the same unrestricted partial-matching conclusion. The next distinction for the surplus obligation is whether the same terms must carry substantial coefficient mass under further coefficient hypotheses. This replication supplies no conclusion about a different witness, an approximate identity, or any other ticket.
