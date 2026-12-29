# Extra labels, comparisons and replay

**Obligation.** [Structure](../../../../../../OBLIGATIONS.md). [Padding](padding.md) gives the requested all-order lower bound with full printing costs. [Copies](copies.md) tests repeated aliases and two notions of inverse. [Tree rank](rank.md) strengthens the lower bound to signed representations. [Flags](flags.md) separates exact rejection from correctness restricted to consistent encodings. These are candidate deductions with partial formal and finite checks.

## Exposure and decisions

I authored the [preceding overlapping-layer proof](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md) and the earlier [phase simplification](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy/comparison.md), and had seen the [WIDTH examples](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md). The initial checkpoint recorded this exposure. I predicted that bounding the union of the decoder reads would preserve the obstruction, even if a single coordinate were copied across many separated cuts. The competing explanation was that arbitrarily many helper positions would force too many block boundaries to recover a superpolynomial width estimate. I also predicted a tree rank extension using contraction on unused coordinates and checks of re-encoding.

The product argument could have lost a factor proportional to the padded length divided by the old length if it had cut after a fixed number of **positions**. The new argument instead cuts after a fixed number of decoder names. It never shortens the actual scan. The rank argument separately shows why projecting unused coordinates is safe for that observable. My later prediction that deleting even uniquely determined address copies could enlarge deterministic width in a fixed induced order passed the test in [Copies](copies.md#why-erasing-helpers-could-cost-exponentially-more-in-the-induced-order). The completion by centered error flags was predicted before testing the image-only rule. The absolute-error rank inequality is a direct corollary.

All observations are exact unless a relaxation is specified. The graph choices and table descriptions may be known before choosing the order, permutation and any tensor entries. No computational resource limit is imposed on these choices by the lower bound. The separately costed transformations are deterministic and uniform given their stated tables. Only the graph existence argument uses randomness.

## Replay and coverage

Run at the repository root.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels
python3 -B "$p/checks.py"
for f in Reads Shear Flags
do
  (cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/$f.lean")
done
for f in padding copies rank flags checks
do
  node graph/github_math.cjs "$p/$f.md"
done
node --test graph/test_markdown_math.cjs
```

[checks.py](checks.py) needs only Python's standard library. Label indices start at zero and colour is the low bit of the full word. For three labels per shore use the alternating cycle with two disjoint extra chords, eight edges and eleven nonzero answers. The graph at six labels per shore is used only to test coverage of small label patterns. Neither graph is evidence for an asymptotic girth threshold.

* The duplicate test checks every prefix **set** on the nine old and fourteen enlarged bits. For a prefix mask $I$, compute residuals as suffix sets, adding rejection if a prefix is absent. To optimize, take the greater of this cut count and the minimum optimum at $`I\setminus\{j\}`$ over $`j\in I`$, starting at the empty mask. Both optimal widths were eight. In the 450-position order with 442 occurrences of bit one, width was eleven. Repeating all eight bits of the full cube gave width 256 when the two copies of the register were successive, and three when corresponding bits were adjacent. Removing three uniquely forced address bits gave 256 residuals on a data-first cut from a width-nine scan.
* On the fourteen-bit examples, invert the complete table and use single-coordinate differences to compute all essential read sets. Check every word for source, colour, both transported fixed sets and the exact answer predicate. The independent and successive-difference maps give identical conjugates on the entire cube. In the nonlinear test first copy data bit one into the five helpers by XOR, XOR the first new helper into that original bit, then use the AND of the first new helper and bit two to toggle all later data bits. For every prefix set compare the matrix rank over the binary field with that after deleting all unmarked positions on both sides.

| Change with five fresh bits | Forward cap | Whole inverse cap | Conjugate cap | Marked positions |
|---|---:|---:|---:|---:|
| Independent copies | 2 | 2 | 1 | 8 |
| Successive differences | 3 | 6 | 1 | 8 |
| Nonlinear | 4 | 3 | 3 | 9 |

* A separate test erases a data bit on a local joint violation and appends a copy of one other bit. The encoding fails injectivity off the layers, yet truncation recovers all words on either layer. Splicing incompatible pieces can preserve the decoded old answer and fail image membership. The two-update realization checked all 131,072 register pairs after factoring out the untouched colour. At six labels per shore all 40 three-label projections of allowed assignments covered every one of their eight patterns.
* On the nine-bit graph the flag scan agreed on all 512 consistent encodings. The test checks every single flag flip for exclusion from the genuine image and explicitly checks a false positive at the internal successor. The count of 522,231 false positives is obtained from the formula in [Flags](flags.md), without enumerating the 27-bit cube.

[Reads.lean](Reads.lean) and [Flags.lean](Flags.lean) have their precise coverage and axiom reports in the corresponding proofs. [Shear.lean](Shear.lean) checks two-sided inversion on the whole registers, action on recoverable words, zero preservation and exact image membership for good words. All five printed theorems there use `propext` and `Quot.sound` on Lean 4.19.0. No Lean claim covers the asymptotic proof, and this is not an independent check of the parent.

## Prior work and limits

* [Darwiche and Marquis, JAIR 2002, Definition 5.6 and Table 7](https://arxiv.org/pdf/1106.1819v1#page=13) distinguish forgetting sets of variables from single-variable forgetting for ordered diagrams. [Capelli and Mengel, STACS 2019, Section 3, Lemma 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.18/LIPIcs.STACS.2019.18.pdf#page=4) give the subset construction with width at most $`2^w`$ after existential projection of a complete OBDD of width $w$. I also checked [the full version, v1, July 2018, Lemma 1](https://arxiv.org/pdf/1807.04263v1#page=5). That exponential upper bound alone would lose too much for the proposed reduction. Our proof preserves the original width exponent by using the block cover before any projection.
* [Bennett, IBM Journal of Research and Development 1973, Table 2](https://www.dna.caltech.edu/courses/cs191/paperscs191/bennett1973.pdf#page=6) already uses recoverability from output to erase a retained input in a reversible computation. The two-register construction here prices simultaneous named-coordinate dependencies and uses recovery only on selected inputs.
* [Earlier padding](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-blind-padding/result.md) treats copies of input **description** bits and crossing statistics. Here each fixed description is held constant and the duplicated inputs are vertex bits. [Earlier extensions](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extensions/result.md) compare consistent substitutions against charging wrong gates for signed mass, and [source normalization](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/width.md) uses centered trace bits. The present control keeps the identical involution and graph while changing which vertex labels a scan must classify correctly.

I searched the shared academic index for knowledge compilation, auxiliary OBDD variables, projections, encoding locality and reversible computation. I used semantic searches in the public and program collections, scoped program history and tracked Git history on overlap, decoders, copy variables and padding. I inspected the pinned parent proofs directly. The academic sources included the Semantic Scholar CS v2 snapshot of 10 November 2026, arXiv release 316 with updates through 25 December 2026 and July 2026 Crossref to arXiv links. I queried both reference directions for arXiv 1106.1819 and 1807.04263, their journal or conference identifiers [JAIR](https://doi.org/10.1613/jair.989) and [STACS](https://doi.org/10.4230/LIPIcs.STACS.2019.18), and [Bennett's DOI](https://doi.org/10.1147/rd.176.0525). The conference and preprint citation lists differed. Several reference lists were empty. Coverage of older work, aliases and recent corrections is incomplete. Some semantic sources reported stale vectors. I used versioned texts and web copies for the statements above. No priority conclusion follows.

The first unsupported transfer is an implication forcing a separator of descriptions to represent the exact allowed labels. All answers in the family are blue. A further quantitative question is whether a similar bound holds if one requires small false rejection under the uniform answer law and allows false positives in proportion to the number of answers. The individual-error rank argument does not establish that claim.
