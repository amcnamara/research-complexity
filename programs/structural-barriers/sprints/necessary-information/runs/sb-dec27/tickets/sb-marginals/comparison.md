# Reconstruction and cost under named projection counts

**Return for the barrier obligation.** The [candidate proof](marginals.md) gives the same obstruction in both models for every prescribed $`2\le k=o(a)`$. In one observation class, a repeated table has linear implementations and a second decision has optimal costs larger by factors $`\Theta(w/a)`$ in gates and $`\Theta(w)`$ in movement. The width depends on the prescribed order. For example, the cap $`w=a^2`$ works at every fixed order. No one choice of the hard sequence is asserted to work for every growth law for $k$.

The [preceding example](https://github.com/amcnamara/research-complexity/blob/7bc7b7b47a8dc045ec0bbbc401a016506cd3ac33/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distances/distances.md) used two named indicator columns to identify any row, so a triple count could read an entry. Here a row has $a$ named binary digits and there is one zero column. The exact cost models, ordered cut observations and recovery tests are retained. The observer gets the specified cuts in their original order. Each implementation may select any fixed input permutation. The pivot labelling and the comparison maps stay hidden. Revealing them would change the observation.

I authored the preceding example. This is a retrospective extension. The assignment suggested local grouping and repetition. The recorded test fixed the observations before construction. The shared fact used in both models is the number of decisions compatible with one profile containing a cheap member. The gate proof charges circuit descriptions. The head proof charges reachable work symbols even after free preparation and accounts for the $`n!`$ layouts. There is no simulation assumption between those resources.

## Comparison with trades

Ghorbani, Kamali, Khosrovshahi and Krotov, [On the volumes and affine types of trades, v2, 11 January 2020, Lemma 4, p. 6](https://arxiv.org/pdf/1810.02296v2#page=6), [Electronic Journal of Combinatorics 27 (2020), P1.29](https://doi.org/10.37236/8367), recall the minimum volume and its equality case, citing their references 2 and 6. The relevant objects are $`[t]`$-trades, allowing different block sizes.

Encode a base row by the set of named columns where it is one. Equality of all inclusion counts through order $t$ is equivalent to equality of all pattern counts through that order. For the reverse direction use inclusion-exclusion on the required zero positions, keeping the required ones. Cancel common rows in two populations. The digit labels make each row unique and cancellation occurs only for the same address. If the tables differ, what remains is a nonempty trade of volume equal to the number of changed addresses. Thus Lemma 4 forces at least $`2^t`$ changed addresses. The parity face in the [specified first difference](marginals.md#a-specified-first-difference-for-the-separated-pair) attains this volume locally for $`t=k`$. The whole hard table can also change elsewhere.

**The sharp reconstruction endpoint follows from the published equality case.** At $`t=a`$ any nonempty trade here must have volume $`2^a=m`$, leaving every row on each side. Lemma 4 represents it by the formal product
```math
X_0\prod_{i=1}^{a+1}(X_i-Y_i),
```
where multiplication takes unions of disjoint sets and the sets in the expression are pairwise disjoint. In the two populations together, an element of the ground set is either constant or is determined by the choice from one of the $`a+1`$ factors, possibly with opposite polarity. Restrict to one population. There can be at most $`a+1`$ nonconstant columns up to complementation. We have $`a+w`$ such columns, giving a contradiction for $`w\ge2`$. The [edge and square argument](marginals.md#how-much-information-suffices-to-identify-the-table) gives a direct proof and the half-cube example attains the minimum volume at order $`a-1`$. Direct entry recovery with $`a+1`$ columns works even without the distinctness requirement.

The trade result constrains the number of differing rows. It supplies neither a large count of labelled alternatives with one repeated member nor implementation bounds for either member. Our counting argument groups by whatever profile is frequent enough. Uniform projections are unnecessary. Even knowing the entire table at reconstruction order leaves the task of pricing the optimum.

**Priority remains open.** I checked the shared program, historical and library indexes, semantic search, the academic graph and primary material on the web using named marginals, low-order reconstruction, contingency tables, trades and the preceding cut comparison. Both the [preprint identifier](https://arxiv.org/abs/1810.02296v2) and journal DOI led to the same three S2AG citing records and no indexed outgoing references. Crossref links were empty in both directions. S2AG CS v2 is dated 2026-11-10, with CS-to-CS edges from citing years 2020 onward and abstracts since 2018. The arXiv collection is release 316 with updates through 2026-12-25, Crossref-to-arXiv from July 2026. Historical vectors were stale. These searches give partial coverage, especially of older combinatorics. I used v2 for the lemma and did not establish equivalence of all editions. I claim no priority for the reconstruction endpoint, the elementary counting ingredients or their combination.

## Scope of the checks

[Lean](Profiles.lean) checked the following finite statements with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

* `card_pattern` counts all labelled subset and bit-pattern pairs in equation (2). Given an injectively presented finite family of admissible local arrays, `bucket`, `total_eq` and `many` give a common group, injectivity of the block assignments, equality of counts under every filter on the blocks and the cardinal inequality used in (3).
* `thin` and `thin_order` verify the order-preserving bijection from live ranks of a specified parity among $`2n`$ records to ranks among $n$ survivors by division by two.
* The six `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`, with `thin` using just the first and last. The degeneracy bound, growth estimates, observation reduction, cost proofs and reconstruction arguments are handwritten. There is no independent verdict.

[Exact enumeration](finite.py) exhausted the $`61{,}008`$ admissible ordered tables at $`a=3,w=2`$. It found $`31{,}009`$ profiles through order two and $`61{,}008`$ through order three. At $`k=2,3,4,5`$ the four-block examples matched all $`201`$, $`1{,}563`$, $`9{,}969`$ and $`55{,}251`$ coordinates per profile respectively, including a separate run with doubled rows and alternating column complements. The ordinary examples also matched within each block. In the reserved-block examples a specified order-$`k+1`$ count differed by one.

[Implementation replay](reader.py) compares the repeated lookup reader with a direct decision, charging each unit head move. The tests exercise all signed address pairs with both pivot values for a chosen tail, every proper prefix and single-bit corruption of one positive per size, extra suffixes and invalid addresses with matching copies. For all same-length words the script also compares two paid circuits against their respective direct decisions. The second circuit uses a varying table and exercises the final partial selector group. The field checks and gate primitives adapt the [prior replay](https://github.com/amcnamara/research-complexity/blob/7bc7b7b47a8dc045ec0bbbc401a016506cd3ac33/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distances/reader.py). These small tests choose their own dimensions. They check finite behavior and make no claim of sampled hardness or optimal gate counts.

| $m$ | $c$ | Reader tests | Same-length tests | Prepared cells | Max moves observed | Repeated gates | General gates |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 9 | 2,705 | 2,506 | 178 | 1,930 | 1,087 | 1,140 |
| 128 | 18 | 19,865 | 19,150 | 1,194 | 10,722 | 3,905 | 4,363 |

Replay from the checkout root with assertions enabled. I used Python 3.14.0.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals
python3 -B "$D/finite.py"
python3 -B "$D/reader.py"
F="$PWD/$D/Profiles.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
```

**Decision.** Retire the inference from these observations at every prescribed sublinear order in $a$. The first open scale for this comparison is $`k=\lfloor\delta a\rfloor`$ with a fixed $`0\lt\delta\lt1`$. At that scale even $`\binom wk\ge(w/k)^k`$ exceeds $`mw`$ eventually when $`w/a\to\infty`$, so charging one independent slot per count no longer proves the large group. The half-cube switch at $`a-1`$ gives ambiguity without a cost gap. A distinct successor would need to prove or obstruct a growing **cost** ratio at a fixed positive fraction. No inference to unrestricted complexity classes follows.
