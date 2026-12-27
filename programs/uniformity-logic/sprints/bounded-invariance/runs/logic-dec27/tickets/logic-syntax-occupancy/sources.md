# Comparisons for the placement question

The claims here concern one-way finite control, three named
heads, binary input and **two simultaneous worst-case charges**
on all runs. One charge bounds the span at every cut. The
other counts every instruction asking whether a fixed pair
coincide. A long path must use one immutable input. A lower
bound on the shortest possible path is a further condition.

## External statements and their scope

* Wang, Inoue, Ito and Okazaki,
  [On the Sensing Function of One-Way Simple Multihead Finite Automata](https://globals.ieice.org/en_transactions/information/10.1587/e81-d_11_1308/_p)
  (1998), publisher abstract. This is the closest terminology
  for bounding uses of sensing. Their bound concerns accepting
  computations in the simple-head model. The constant bound gives
  a semilinearity result. I did not obtain the full text, so
  the precise instruction charge in that paper remains unchecked.
* Ibarra and Tran,
  [On synchronized multi-tape and multi-head automata](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata),
  section 7.1, Theorems 14 and 16. Deciding existence of a finite
  synchronization bound is already undecidable for a one-way
  two-head deterministic finite automaton. Supplying the bound
  changes the decision problem. The given-bound result includes
  one-way multihead nondeterministic pushdown automata. Neither
  theorem gives a tradeoff between an all-input logarithmic
  ceiling and charges for requests.
* Holzer, Kutrib and Malcher,
  [Multi-Head Finite Automata](https://arxiv.org/pdf/0906.3051#page=9),
  page 101, Theorem 22 and the preceding definition, reporting
  [Ibarra and Ravikumar](https://doi.org/10.1016/j.tcs.2006.01.030).
  Only one distinguished head can tell ordinary letters apart in
  the partially blind model there. [The projection argument](projection.md)
  permits two symbol readers between requests, a varying ignored
  name and separate use of the symbols in requesting states.
  The original publisher text of the 2006 paper was inaccessible.
* Chung, Diaconis and Graham,
  [Universal cycles for combinatorial structures](https://fanchung.ucsd.edu/wp/universalcycle.pdf#page=4),
  PDF pages 4–5. The directed edge traversal method used in
  [the tours](tour.md) is classical. Dalfó, Fiol, Pavlíková and
  Širáň, [Spectra and eigenspaces of arbitrary lifts of graphs](https://arxiv.org/pdf/1903.10776#page=3),
  section 2.1, give the permutation construction over arcs in
  the undirected setting, with inverse assignments on reverse
  arcs. Here the graph is directed. The work needed for the
  machine is an offset permutation realized by one-way moves with
  no position test, connectivity under actual binary shifts,
  distinct intermediate records, and the [exit with growth](repeated.md).
  No novelty is claimed for Euler circuits or lifting by permutations.
* Amarilli, David, Francis, Marsault, Monet and Strozecki,
  [Gray Codes With Constant Delay and Constant Auxiliary Space](https://arxiv.org/pdf/2602.11791v3#page=17),
  October 2026 revision, section 4, Theorem 4.1. Their finite
  queue controller cannot enumerate every word exactly once
  and halt at all sizes, even without a delay bound. The proof
  eliminates states using forced computations on extensions of
  an old queue. They also give positive tape and deque results
  under different access rules. Our machine may choose an
  alternative by a fresh leader bit and has an interior reader.
  The [branching obstruction](branches.md) requires many possible
  first-request displacements to beat the logarithm. It makes no
  requirement to enumerate the words or halt after a tour.

## Search limits

I searched the shared program records and the academic index
for sensing, partially blind heads, finite synchronization,
middle placements and universal cycles, including semantic
search for sensing heads, synchronization and de Bruijn graphs.
The semantic search reported stale vectors for some sources,
including local results. The parent records recovered were the
[single-pair example](../logic-syntax-onepair/evidence.md) and
[budget comparison](../logic-syntax-probes/evidence.md).
The cited 2026 Gray code result was a citing lead of the
universal-cycles paper.

The local snapshots report arXiv 316 through 2026-12-25,
S2AG CS v2 of 2026-11-10 with CS-to-CS citing edges from 2020
and abstracts from 2018, and July 2026 Crossref-to-arXiv links.
I checked both directions with `scholar cite` under the
available aliases. The following are local S2AG counts, with
duplicates across aliases counted just once.

| Records queried | Citing | References |
| --- | ---: | ---: |
| Wang et al., title match | 0 | 0 |
| Ibarra and Tran, journal and proceedings DOI | 1 and 0 | 0 and 0 |
| Ibarra and Ravikumar, journal DOI | 0 | 0 |
| Holzer et al., preprint and proceedings DOI | 7 | 0 |
| Chung et al., journal DOI | 52 | 0 |
| Dalfó et al., preprint and journal DOI | unresolved | unresolved |
| Amarilli et al., preprint and proceedings DOI | 1 | 24 |

These counts do not measure total citations. The Crossref
lookup also reported a citing link each for the survey and
the Gray code preprint. The journal version of the lift paper
did not resolve in the local index. The arXiv version supplied
the definition. Bibliographies outside the graph, older
citing work and exact convention matches remain coverage gaps.
**Independent priority is open.**
