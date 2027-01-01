# Evidence for the binary comparison

[One-gap proof](binary.md) at `3146f021e9bf2c1244c48dad8dbe1745f98e5361`. Author checks. The [rank review](../om-check-rank/review.md) confirms the signed rank input at `5484d957c6d4140c94ab82b02f382b3b2cc972ec`. The [pattern review](../om-check-patterns/review.md) independently confirms the two size bounds of [the bounded-pattern control](profiles.md) at `ed91402ecaccf0d4e955e51fd655cd6822818b95`. The two reviews cover different statements. Neither is a review of (1) in the binary comparison.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/binary_checks.py"
(
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Binary.lean"
)
node graph/github_math.cjs "$`d/binary.md" "`$d/binary-checks.md"
```

* [Exact checks](binary_checks.py) use all 3,003 direct masks of size five on fifteen labels. They compare 27,027 pairs of item changes to (3), including the contribution of the complementary spare. Over all 512 binary arrays in this fixture there are 4,608 checks of the identity matrix, 62,208 tight-mask entries and 192,000 padded entries. This includes empty blocks and simultaneous ties. The checks do not require the asymptotic dimension allowance to be small at size five.
* Five rational linear fixtures for $`e=1,\ldots,5`$ attain both inequalities of (6). Take $`3e`$ columns of a $`2e`$-row Vandermonde matrix, splitting the rows into two blocks of $e$ with opposite signs. Complete by $`2e`$ unit vectors in new coordinates. The resulting matrix on $`5e`$ items has rank $`4e`$. Each of the two pieces can be nonzero at every changed column. This shows why one cannot discard $e$ bad **coordinates** merely from rank $e$. No realization of those five linear fixtures by negative faces is asserted.
* [Lean 4.19.0](Binary.lean) checks the two hit cases, the cancellation of the common contributions in the item comparison, the bound on a directed mismatch set given the local and global ranks, and preservation of any signed combination killing the invisible space under the indicated basis subtraction. All four axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The affine reading argument, duality, simultaneous choice of the generic mixture, cube identification and perturbation, dimension transfer, choice of the two bases and counting remain hand arguments.

## Comparison

The [two bases](../../reports/2027-01-01-pivots.md) and [block order](../om-glue/blocks.md) are earlier arguments. The key difference here is recording the same short visible basis after using the **opposite ends of two separate cubes**. Subtracting two item derivatives at the all-off end would leave terms depending on which other items are forced on. With the two stated origins the difference is fixed on the whole mask slice. This allows the factor count in (1) even when different selectors lose different dimensions. It does not bound the number of possible bases for the invisible space itself.

For the distinction between an intrinsic description and a projected formulation compare [Braun, Fiorini, Pokutta and Steurer, Theorem 1 on page 7 of arXiv 1204.0957v3](https://arxiv.org/pdf/1204.0957v3#page=7) and [the published record](https://doi.org/10.1287/moor.2014.0694). That theorem relates the nonnegative rank of the slack of a nested pair to its extension complexity within one. Here the exponent is conditional on active invisible rank in a **specified** factorization of the negative table. A general projection can have many more facets than the number of inequalities defining its lift.

I compared the programs index and local semantic results for hidden dimension, binary arrays and pivot bases on 1 January 2027. The local legacy shard reported staleness. The academic graph includes arXiv 316 through 29 December 2026, CS S2AG from 10 November 2026, July 2026 Crossref links and selected updates. I checked citation and reference samples for both identifiers above, including the OpenAlex update of 30 December. Reference edges were sparse. The cited preprint is the statement checked, with journal numbering unverified. [Rank coverage](checks.md) records the earlier external inputs. Priority remains open.
