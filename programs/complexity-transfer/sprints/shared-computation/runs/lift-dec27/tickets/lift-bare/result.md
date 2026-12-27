# Exact term count on the bare binary pyramid

**Candidate for the signed obligation.** For the original pyramid of side $n$ with full Index two, the minimum count is $`2^{\Theta(n)}`$ over **every field**, uniformly in the field. This remains true with only complementary Bob tables. Terms are arbitrary rank-one matrices, may overlap and sum exactly to one on the full indicated product. A term can choose any one input clause violated everywhere it is nonzero. No randomness, absolute mass budget, error or extra output information is used.

The [construction and proof](words.md) compare private words on a smaller triangle. The spare word on Bob's side makes column differences exact point indicators. A rule in the large triangle checks a word comparison using the disagreement of a guarded bit. Adjacent exchanges use three XOR operations on the two parties' own bits. The side increases by a fixed constant, with no change to the clauses or input domain of the large pyramid. The lower bound already follows for a product subset of its inputs.

There are $`N=n(n+1)/2`$ sites. The shared covering DAG still costs $`O(N)`$ nodes including terminals. Thus even the first nonsingleton alphabet on this bare family separates the cost of reusable covers from exact field count. At one address Bob alone gives a disjoint identity with at most $`N+1`$ terms. This is a separation for a specific relation. It supplies no lower bound against shared covers themselves.

## Which rectangles have to be charged

Let $`H(T)`$ be the largest rank of a test matrix $T$ on any nonempty rectangle with a valid common answer. If the identity has $r$ terms, multiply by $T$ entrywise. Each product scales a submatrix by row and column factors. Rank subadditivity gives $`\mathrm{rank}\,T\le rH(T)`$, with no constraint on coefficients.

Suppose a label requires $k$ selected false bits to take prescribed values. For a legal rectangle take the set $`A_i`$ of Alice addresses appearing at each of its $k$ positions. Every Bob table in the rectangle has the required entry at **every** address of $`A_i`$, by the product condition. Conversely these local requirements alone suffice. The $`3^k`$ choices of nonempty address sets give precisely the maximal rectangles on full tables. Enlarging an address set allows more rows but forces more cells on all columns. This includes the case of both addresses at a position.

On complementary tables, any such two-address requirement eliminates **every column**. Each of the $`2^k`$ remaining maximal rectangles fixes one local input bit on each side at each prescribed site, with all other inputs free. The same argument applies to the intersection of an arbitrary full-table rectangle with the complementary product. In particular ignoring noncanonical rectangles in the original definition would have been unnecessary.

### Direct test on the full complementary product

First take the [old polynomial](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md#a-polynomial-with-a-controlled-set-of-surviving-monomials) on the **physical** side $n$, and test with $`T(x,y)=P(x\oplus y)`$. For characteristic two, summing $P$ over all words gives one by the full coefficient. In $`T^2`$ the off-diagonal summands pair by translation by the difference of the two indices, while on the diagonal the sum of squares is one. Hence the rank is $`2^N`$. Root and internal labels have rank zero. At a leaf $j$ the exact largest rank is the dimension of the span of all translates of $`P|_{w_j=1}`$ on the remaining $`N-1`$ bits. Indeed a maximal rectangle from the preceding paragraph gives the whole translation matrix. **Every** other legal rectangle with that label gives a submatrix.

For side two the global rank is eight and the strongest leaf rank is two, both on full tables and on complementary tables. On side three the earlier [complementary computation](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/result.md#a-restricted-table-experiment) gives $`64/12`$ as the ratio of the two counts. The full-table computation gives $`64/16`$. For the latter, a zero false table and one-hot tables or, equivalently, the word calculation at $`M=2`$ below give precisely the same column spaces. These direct tests alone do not prove an asymptotic separation on complementary tables.

### An exact rank test depending separately on the inputs

Use the [word construction](words.md) with $`M=256`$, $`s=\lfloor(n-1)/C\rfloor\ge2`$ and $`B=s(s+1)/2`$. Use the words with high bit zero on Alice's side and the same words plus one high-bit-one spare on Bob's. At every logical site keep a frame of raw bit disagreements, with the actual bit on each side. This is possible because complementing both local literals does not change a disagreement. The two separate input maps are injective, by reading these frames. Put the word matrix of $P$ on the product of their images and zero elsewhere. Call the resulting physical matrix $W$, on either the complementary or full domain.

Write $`\mathcal S_j`$ for the supports on fixing logical leaf $j$ to one as in the proof, and $D$ for independent site inclusion of probability $`1-1/M`$. The **exact** ranks are

```math
\mathrm{rank}_K W=M^B,\qquad H(W)=M^B\max_j\Pr[D\in\downarrow\mathcal S_j]. \qquad (1)
```

For the upper bound intersect any legal rectangle with the image product. The result pulls back to a rectangle for one fixed logical label or is empty. The word calculation bounds its rank. To see equality for the logical restriction, change variables to $`z_v=1-w_v`$. The downward closure of the monomial supports stays the same, because both affine substitutions expand only to subsets. In $z$ the spare column supplies an identically zero coordinate and the matching words give all point indicators. For each nonzero monomial put spare symbols outside it and difference point columns against spare columns on it. This isolates its nonzero coefficient times any prescribed point indicator on those sites. The resulting column space attains every dimension counted in the downward-closure bound.

Finally fix Bob's word at $j$ to the spare, with all other words free on both sides. Its high bit disagrees, so this is a valid rectangle for the associated **physical bottom site**. The restricted matrix ignores both inputs at $j$, so this rectangle retains its full restricted rank. This proves attainability in (1), in particular over characteristic two.

Simultaneously flip both parties' apex bits on the complementary domain at a nonzero entry of $W$. The decoded physical word is unchanged, and the pair has left the image since the apex evaluations are fixed. Now $W$ is zero. This explicitly separates the test from the [polynomial ceiling for matrices depending only on the decoded word on full tables](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/barrier.md). The small-side values for the direct complementary test are not needed in (1).

## A cheap exact decomposition with the same local projections

There is a genuine limit to the transfer if inputs can be correlated arbitrarily **within** each party. Choose $`1\le r\lt n`$. On levels $`0,\ldots,r-1`$ let Alice choose all addresses freely and let Bob use one common table. On the remaining levels let Bob choose tables freely and Alice use one common address. The sides are still a Cartesian product. Every local projection is full, using either arbitrary tables throughout or complementary tables throughout. For $`r=\lfloor n/2\rfloor`$ each party still has $`2^{\Theta(n^2)}`$ inputs.

Exchange the common table and common address. Alice knows all upper values. She checks the root and follows a false child, preferring left, until she can answer or reaches a false site on level $`r-1`$. In the latter case she sends the position of that site. Bob knows the incoming bit is false and can check its two children, continuing by the same rule. Include the final answer in the transcript. Deterministic transcripts are disjoint rectangles. Their indicators give an exact decomposition with at most

```math
8(r+1)(N+1)
```

terms over every field, including all terminals. This control permits the same labels and clause search. It removes the independent choices across the cut needed by the hard subset. Complementarity alone still permits (1).

## Scope, attribution and checks

The [earlier regular result](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/result.md) supplied extra parity representatives and switches. This proof uses only bare sites. The [real mass estimate](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/binary.md) concerns a different resource and even admits examples with cheap field count. No conversion from mass is assumed. The contour argument and ordered interpolation are inherited from my two preceding records. This work is not an independent check.

* [Göös, Kamath, Robere and Sokolov, ITCS 2019, Theorem 6](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) use a polynomially growing Index alphabet in the field-count statement. [Pitassi and Robere, STOC 2018, Definition 2.11, Theorem 3.5 and Appendix](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf) give related canonical outputs, degree comparisons and a pyramid application. Here the label can omit all addresses.
* [de Rezende et al., v1, Theorems 3.1 and A.8](https://arxiv.org/pdf/2001.02144v1#page=24) treat much more general gadgets. The degree estimate with its exponential loss in variables divided by rank does not yield this fixed-rank result on the pyramid. The local XOR table matrix has rank two, also below the rank hypothesis of A.8. [Loff and Mukhopadhyay, STACS 2019](https://doi.org/10.4230/LIPIcs.STACS.2019.50) study deterministic communication with an equality gadget. A lower bound for deterministic transcripts alone would not control arbitrary overlapping field terms.
* The [earlier bibliography and searches](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/comparison.md#attribution-and-priority) cover the underlying rank methods. I checked the project and historical index for pyramid, XOR, equality and pebbling, searched public papers and the academic graph for XOR lifting, and checked citations around the STACS paper. [The discovery sources](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/2026-12-27-search.md) include the November 10 S2AG subset, July Crossref links and arXiv metadata through December 25, 2026. Historical vectors were stale, so the local checks used lexical retrieval. Coverage and editions are incomplete. Priority remains unresolved.

The next check is independent reconstruction of the fixed-label map and of the contour estimate. In particular audit step 2 of the [guarded comparison](words.md#checking-one-logical-rule) on words containing the spare and the merge after each XOR addition. Failure of either implication would reopen (1). The proof does not claim optimal side dilation or a general lifting theorem for other relations.

[The rank replay](comparison.py) exhausts Alice subsets and their largest compatible Bob sets on side two. It checks the word ranks by elimination on sides two and three, including fields of orders two, three and five on side two. It also verifies the cheap transcript rectangles on small sides. [The layout replay](layout.py) checks failures on all 4,096 private pairs for a three-row one-bit source through all 58,764 physical steps, including merges, ports and blanks. For a two-row two-bit source with three Alice words and a spare Bob word it checks the ordered operations on all 1,728 pairs, omitting the long interpolations. This includes 2,982 exchanges. Neither finite replay substitutes for the general argument.

[Disagreement.lean](Disagreement.lean) checks eight local implications or identities. [Spare.lean](Spare.lean) proves the tensor product of the column differences is a right inverse, giving full row rank for any finite sites and alphabet over any field when the full coefficient is one. The twelve printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The complete layout, restricted dimension formula, contour probability and partition bounds remain hand proofs.

From the repository root run

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare"
python3 -B "$work/comparison.py"
python3 -B "$work/layout.py"
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

For Lean use the pinned sibling checkout, starting at the repository root

```sh
set -eu
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Disagreement Spare
do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$file.lean"
done
```
