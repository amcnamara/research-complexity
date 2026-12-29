# Evidence and limits for the parity decision

[Decision and reductions](result.md) · [Query proof](exchange.md) · [Printed access](printed.md) · [Geometry](layout.md)

## Status and first test

This is a candidate for [alternative](../../../../../../OBLIGATIONS.md). The handback is early on the strength of the two maps, the access obstruction and the counterexample with the same face addresses. The unconditional separator question remains open. No independent review of this handback is claimed.

Work began at `a72bd885742e10158e39bded149d72661afc0115`. I had worked on [the two-port reduction](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.md) and its geometry. I knew the signed correspondence in Section 4 of the paper cited below and had seen the title, opening sentence and a coverage excerpt of the internal three-to-one work. The prior exposure and first prediction were recorded before comparing proofs. This is a continuation and has no blind replication status.

* I expected that the invariant would be a graph and an independent description by one or three tagged words. Inserting isolated seam slots adds equal and opposite charges and preserves the exterior total. A supplied pair of cancelling faces survives any choice of slots. With the count supplied, sorting the entire tuple should give one word.
* The first adverse test was to replay names from one occupied slot on a three-slot instance. Changing slots independently while fixing the graph would let a verifier take its bit from the graph. Before studying the internal exchange proof I recorded the refinement of tying the positions to actual endpoints of controls, with one and three positions both in the promise. The successful construction uses the **sinks**, allowing the additional sources to cancel in one box. The test pays for every observation of this lower part.
* The exact comparison is [the earlier two-control exchange](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#proof). That argument uses control coverage obtained from target totality even though its main promise is exactly three answers. It already supplies the exchange technique and [the address method](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/bits.md). Here we exchange the missing row among three possibilities on one deletion, force a particular read via a one-record extension and include the label observations of a fixed supplied component. This precludes arbitrary two-name verification without an off-promise totality assumption. Our proof of the finite count uses cyclic starts and recovery of the encoding from a deletion slot.
* The [older adaptive verifier argument](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/branches/first-read-colors-for-adaptive-verifier-witnesses.md) uses accepting runs at consistent references. Its total reference availability cannot be assumed for a partial grid promise. The present replay uses only explicit valid controls and deletions. The unmarked table in the separate graph requirement argument is used only to pin a source test or an endpoint transcript that persists on a valid singleton.

## Primary comparisons

[Kontogiannis, Panageas, Pollatos and Yan, v3, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=27) give the broad signed correspondence. There a normalized directed instance yields fully coloured endpoint triangles, with zeros at barycenters and opposite index signs for the two endpoint types. That correspondence is prior. The present question adds box signs, a cap on actual perimeter crossings, a parity annotation, arbitrary cancelling faces and unanimous labels of **all** resulting graph answers. All charge identities used here follow by finite edge cancellation. No withdrawn analytic claim is used.

[Ghosh, Goldberg and Hollender, v1, open problem 1](https://arxiv.org/pdf/2612.13114v1#page=3) concerns unique versus general End-of-Line and the black-box question for search. Here the target may be any unambiguous verifier of a **bit**, with no obligation to return a graph endpoint. Conversely our lower bound assumes a map must supply the verification format. A general-purpose decision algorithm has no such intermediate obligation. [Göös et al., v3, Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) formalizes a decision-tree reduction with target-bit computation and answer decoding for total search. We charge the combined observations for one guessed name including setup and apply the specification only on the named promised families.

[Hemaspaandra, Juvekar, Nadjimzadah and Phillips, v5, introduction](https://arxiv.org/pdf/2109.14764v5#page=2) give the restricted counting terminology and credit prior work on allowed accepting-path counts. Their [Section 4](https://arxiv.org/pdf/2109.14764v5#page=11) treats containments via the distribution of permitted counts. The elementary conversion from one or two words to one or three by nonempty subsets is an instance of that familiar counting method. The signed graph and the complement verifier are additional requirements here.

[Beigel, 1989, author abstract](https://www.cis.temple.edu/~beigel/papers/ukp-structures.html) already separates consecutive bounded ambiguities relative to oracles. The extra restrictions here are identical public geometry data, a unique red witness, blue multiplicity restricted to one or three and a graph giving the same bit. [Carleton et al., v2, Theorem 3.1](https://arxiv.org/pdf/2606.20399v2#page=5) recall Watanabe's equivalence for equality of the constant bounded-ambiguity classes with polynomial time. In particular a total language in our parity class outside polynomial time would imply $`\mathrm{P}\ne\mathrm{UP}`$. An ambiguity separation relative to an oracle is compatible with that equivalence. The implication for total languages cannot simply be applied to promise verifiers with uncontrolled ambiguity off promise.

## Search coverage

I compared the program records, earlier geometric and exchange proofs, and local research history by operation, including missing-row exchange, bounded multiplicity, reference transcripts, ambiguity and unlisted ports. I used the local academic index and external primary searches for signed endpoints, unique End-of-Line, ambiguity hierarchies, restricted counting and query reductions. The local snapshots report arXiv 316 through 2026-12-25, S2AG CS v2 of 2026-11-10 with CS-to-CS citing years from 2020 and abstracts from 2018, Crossref to arXiv of July 2026 and selected updates.

I sampled both citation directions under the arXiv records `2609.23879`, `2612.13114`, `2606.20399`, `2205.02168` and `2109.14764`. I also queried the corresponding arXiv DOI forms for the first three, [JACM](https://doi.org/10.1145/3663758) and [FOCS](https://doi.org/10.1109/FOCS54457.2022.00111) for the decision tree work, [journal](https://doi.org/10.1145/3652851) and [MFCS](https://doi.org/10.4230/LIPIcs.MFCS.2022.57) for restricted counting, and [Structure in Complexity Theory](https://doi.org/10.1109/SCT.1989.41827) for Beigel. The Beigel citation sample led back to the linked-fates work. The recent papers had sparse or missing local edges and the MFCS identifier did not resolve locally. Primary comparisons use the versions linked above. I did not verify equivalence of all editions or inspect all citing papers. No priority conclusion follows from these searches.

## Replay and scope

From this ticket directory run

```sh
python3 -B layout.py
python3 -B addresses.py
python3 -B literal.py
python3 -B checks.py
```

* [Layout](layout.py) covers all $433$ distinct table layouts at $n=3,4,5$, with $1540$ crossings and $3229$ full faces. The tile routines use the published [ordinary fills](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and the [parent checks](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.py). The label procedure uses at most two table entries. The verification harness enumerates cells and compares port lists.
* [Addresses](addresses.py) checks both full arrays of central boxes at $S=324$ with nine common full addresses, four different full words and opposite decisions. [Literal](literal.py) checks all $64$ terminal replacements at the stated four sizes.
* [Counting and wiring](checks.py) tests all $92$ nonempty port sets of size at most three among eight indices. It checks $37428$ permutation, shift and swap trials at sizes three through six, using a particular choice of probe sets with $14729$ surviving trials. It checks the auxiliary graph answers and both tables at each exchange. It verifies $65$ possible light partial assignments for a small field and $6144$ paired lookups in a $524$-gate circuit with $171$ variable taps. These tests illustrate the proofs and are not a universal enumeration of verifiers.

From the repository's `lean` directory, use its pinned Lean `4.19.0` and the corresponding Mathlib environment. With the package libraries on `LEAN_PATH` run

```sh
lean --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/Exchange.lean
```

[The finite count](Exchange.lean) checks with `#print axioms PortParity.capacity` reporting `propext`, `Classical.choice` and `Quot.sound`. Its hypotheses are listed [here](exchange.md#formal-scope). Grid promises, graph transformations, circuit sizes, the implication from arbitrary adaptive runs to replay, and the oracle construction are hand arguments. The [earlier trace check](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) addresses the fixed-locality compiler only.

## Next decision

For ordinary printed inputs the first missing implication is a uniform polynomial-time reduction of the **joint** odd decision to a unique tagged circuit, or an obstruction that still applies after full access to every wire. Even reduction to the one-or-two decision would make progress. A distinct intermediate test is whether a polynomial-length exhaustive list of the occupied boxes, all promised to have odd port count, makes unique verification possible with few vertex queries. If any occupied box is known to have even count, its two ports already give the unique tuple. The address example refutes direct recovery from occupied-box data and parities in general. It includes an even box. The present exchange uses different occupied boxes in the red and blue controls, so it does not settle cheap verification with that extra information. Keep that question separate from any blind review.
