# Adverse advice bits and exact checks

## Which projections can be guaranteed?

For the unrestricted table product, some advice value of density at least $`2^{-r}`$ has full projections onto bounded sets after fixing $`O_d(r)`$ tables at three addresses. Indeed, if a pattern on at most $d$ tables is missing, the uniform product gives it mass at least $`8^{-d}`$. Among the other children choose one whose density goes up by a factor of at least $`1/(1-8^{-d})`$. Each step fixes at most $d$ tables. This argument gives **projections**. A parity fiber, for example, contains no subproduct with even one whole unrestricted table and all other tables fixed.

Such a restriction can force a violation outside the intended residual graph. The [extraction lemma](fiber.md) instead guarantees every bounded pattern compatible with a remote sole defect, and a full input that can move that defect. Both requirements have roles in [the proof](reduction.md).

* **Parity of all cells.** A one-cell edit always flips the advice. Even after revealing almost every table, both parity fibers still have every projection leaving one whole table free. Under the extraction law a remote nonflat triple outside the test and pins can be complemented. This preserves its nonflat status and the availability of both bits and reverses parity. The two completions need not be a one-cell edit apart.
* **One specified table is flat.** The fiber with a nonflat table excludes both flat values there. Pin that table with one of its readable bits. At three addresses, either bit can be supplied. Under the fixed-count law the remaining flat positions are sampled without replacement.
* **Some table is flat.** The no-flat fiber cannot witness any prescribed flat table. The other fiber contains all bounded projections when an untested table remains. The extraction law with $`b\ge1`$ is entirely in that second fiber. In contrast, advice testing whether **all** tables are flat is always false under the same law for $`b\lt n`$. Hypothetical flat words in the normalization need not themselves be live.

## One bit that defeats projection alone

Give a simple cubic source odd charge concentrated at a root $`v_0`$. Let $`A_{\rm bad}`$ be one exactly when some vertex has all three tables flat with the wrong sum. At three addresses a fixed star has this property with probability $`4/8^3=1/128`$. A greedy independent set of size at least $t/4$ gives that many disjoint stars, where $t$ is the vertex count. Thus

```math
\Pr[A_{\rm bad}=1]\ge 1-(127/128)^{t/4}.
```

This class realizes every tuple on $d$ tables if $`t\gt2d`$, simply by forcing an untouched star. Yet **every** member traps a defect at a particular vertex for every row, and the trapped name may depend on the whole table input. This already defeats choosing a fiber solely by uniform density and projection size. The other class excludes every all-flat wrong star. To retain unrestricted three-table projections in that class by pinning would require meeting every star, at least $t/2$ edges. Compatible projections suffice.

Here is a genuine map exhibiting the problem. Take a fresh source copy for each of the $`3^n`$ rows. Connect a ternary tree of depth $n$ to these copies by identifying each leaf with the corresponding $`v_0`$. Charge only the tree root. The result is simple, connected, of maximum degree four. Alice enables the path to her row and all edges of that copy. Decode copy vertices by source name and the internal tree vertices to $`v_0`$.

* At advice zero Bob has zero common entries. His differences on the tree are one, and on each copy edge the source cell at that copy's public address. Exactly the defects in the selected source copy occur.
* At advice one Bob chooses the first trapped vertex. Set every difference to zero. Use the indicator of a path from the charged tree root to that name in a fixed copy as the common entries. Exactly its far endpoint is defective, valid for every row.

This is a single unrestricted common function per edge defined in cases. Each difference uses at most one table and the shared bit. Arbitrary girth lower bounds can be imposed by subdivision with the same entries and selectors on every segment and zero internal charges. The host is intentionally expensive. This is an obstruction to a proof step.

Freezing the advice-one differences gives no variation at any edge under the local interpolation with zero replacement. There can be no fixed mask working on all hypothetical words with the original decoder. The resulting word is constant and has a defect because the charge is odd. Its name fails on some source word with a different sole defect. More generally no one input in that class supplies a good row for every decoded name. The [chosen distribution](fiber.md) avoids the whole class since each of its inputs allows different sole defects.

## Reproduction

Run the following from the repository root, with Python 3.10 or later.

```bash
python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-advice/mixture.py
python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-advice/trap.py
```

[mixture.py](mixture.py) projects all single-defect words on the Petersen graph. The tested set sizes are small enough for a unique large component, checked directly. The computation uses exact rational probabilities. It tests the finite law even at sizes below the asymptotic sufficient thresholds.

* All 1,941 edge sets of size at most four gave the same projected support for every allowed target in the large component. Of these, 145 imposed constraints. All 7,050 restrictions dropping one edge were onto with equal fiber sizes.
* Four refinement tests produced 41,812, 3,434, 1,752 and 145 joint outcomes. Forgetting the virtual bits recovered the parent laws, and all 313 positive-mass conditional laws agreed exactly with the prescribed child laws. The comparison retains the entire set of flat positions and values and the tested tables. The omitted nonflat tables are independent uniform triples under each law.
* With two flats among fifteen tables the initial density of a specified table being nonflat is $13/15$. Pinning it nonflat gives density one. In another test pin two nonflat tables at the charged star. Conditional on the third table being flat, its bit has means $1,0,0,1$ for the four possible virtual bit pairs in order. Without the virtual bits it is unbiased. Simply imposing a pattern after conditioning only on the table values could therefore change the law.
* The program checks all 24 single-cell parity changes in a triple and the six nonflat choices for complementing a remote table.

[trap.py](trap.py) builds the full reduction for the complete graph on four vertices. There are 3,280 host vertices and 5,466 edges. The ordinary branch has 46,656 possible row and selected-word pairs, and the forced branch uses four paths. Every resulting host defect set was checked. Over all 262,144 table inputs, 254,304 had no trapped star. The first trapped names in vertex order had counts 2,048, 1,984, 1,928 and 1,880. On the forced branch every one-table projection was complete. The check factors the pairs by which host word is actually used. The large-source density estimate and the general projection argument above are by hand.
