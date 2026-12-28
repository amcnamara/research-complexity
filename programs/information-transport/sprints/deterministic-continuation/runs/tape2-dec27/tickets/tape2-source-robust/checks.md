# SOURCE handback · robust partial replay

**Candidate.** For the [fixed horizon readers](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/horizon.md), every genuine negative within $33Z$ suffix bits forces at least

```math
\frac{Q}{5280\,sP}=\Theta_\mu\!\left(Q(\log n)^{1/4}n^{-3/4}\right)
```

disagreements on some reader outside original seed mass $`2^{-\Omega_\mu(q^2/\log q)}`$. This grows faster than every fixed power of $n$. The $132$ descriptions, width and time quantifiers, and subsequence of even exponents are unchanged. The count uses one error per mismatched departure tile at an advance and one per boundary with a different filtered marker list. The reporting cost from blank remains $`o_\mu(BQ/n^{1/4})`$ per reader on every target word.

## What changes for the source obligation

* [Gate and schedule tests](rows.md) first rule out all changes confined to $Q/s$ rows and the protected description. The first gap is free to disagree. If routing changes, an entire later row moves to a different site. Otherwise failed checks at distinct sites require distinct bad positions or boundaries.
* [The proof of (2)](distance.md) uses the margin in the parent rank bound for all small selected sets. It bounds the rows meeting any small copy by the number of failed sites times $37P$. A fixed zero copy can send fewer than $V/2$ changed rows exclusively to large copies in all assignments. The incidence count absorbs these remaining rows.
* [Terminal and exceptional tests](terminal.md) give the same exponent for the seed mass on which the estimate fails. Even on good seeds a genuine NO can preserve **every** advance cell. With width $D$ it can do so with at most $`O_\mu(gQ/s)`$ distinct mismatched boundaries per reader.

For [source](../../../../../../OBLIGATIONS.md) this excludes an escape by allowing polynomially many individual errors per reader on one common pair. One can still lose the guarantee by omitting a terminal group as a unit. The two exact verdicts differ, and the subsequent decision cost is charged separately. The general problem of forcing a long actual decision remains open. A next test is whether the factor $`O(gP)`$ between the bounds on the smallest possible maximum discrepancy can be reduced, in particular for changes confined to the last group. First review the use of all selected edges in (3), and the transfer from fixed physical zones when the descriptions differ.

## Comparisons

[Sipser and Spielman, 1996, Lemma 15, pp. 1715–1716](https://www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf#page=6) use edge variables and vertex constraints to give a minimum distance lower bound for an expander code. Here the relevant incidence estimate concerns arbitrary small selected sets under the ordered lifts. We must pay separately for failed sites, allow pairs differing in their routing descriptions, and account for many overlapping assignments of the same input rows.

[Ben-Sasson and Sudan, v1, Definitions 2.1–2.2](https://arxiv.org/pdf/cs/0408066v1#page=3) measure expected relative distance of a tested local view to acceptance ([published identifier](https://doi.org/10.1002/rsa.20120)). [Athamnah et al., v2, Theorem 1.1](https://arxiv.org/pdf/2612.13557v2#page=5) give a sufficient condition for strong robustness under interleaving, including hypotheses on the base test, local distance and spectral expansion. Our metric is a deterministic count of mismatches of two runs. An entire crossing list has unit weight at its boundary and the two records are compared for every allowed common partition. No random local tester or stronger local distance hypothesis is assumed.

The shared program and semantic paper searches included partial replay, rotated copies and robust expander codes. Academic graph searches covered expander codes, local testability and circuit synthesis. The offline sources were partial S2AG CS v2 dated 2026-11-10, arXiv 316 with updates through 2026-12-25, and Crossref to arXiv from 2026-07. Citation and reference lookups included both identifiers of Ben-Sasson and Sudan, the recent interleaving preprint and the [Sipser and Spielman identifier](https://doi.org/10.1109/18.556667). The latter had no local identifier match. The author PDF supplied the statement. Citation coverage is incomplete, including missing older references. Published-edition differences were not exhaustively checked. Priority is open.

## Verification

[Robust.lean](Robust.lean) proves the injective charge for failed observations, the density inequality from the aggregate rank budget, the summed small-copy bound, the rotation bound on the escaping subset, the union and fiber count, absorption and the final estimate. Its premises include the map spread and cap, support and degree counts, rank budget and gate inequality. It does not formalize the generator, probability, circuit synthesis, machine or marker implementation. The seven printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The result uses the parent candidate and awaits independent review.

[audit.py](audit.py) uses two copies of the complete three-by-three graph with two row moments over the four-element field and an additional raw parity. It tries all $262144$ row supports with a fixed nonzero symbol difference per traversal. Of these, $34725$ satisfy the small example's cap of one large copy per assignment, including $15260$ with at least one row escaping all small copies. The remaining supports explicitly fail that premise. The test checks the scaled counting inequalities and a failure example using only the zero map. A separate enumeration checks all $233$ partitions into lengths one and two on a twelve-cell strip, $7456$ pairs of window offsets and $932$ pairs of marker configurations. It counts a boundary only once despite $17$ changed entries there. Another control realizes $65536$ miniature patch tables and checks the length and gate estimates at seven larger sizes. These are finite tests of the arguments, with no simulation of the full target machines.

Use the sibling Lean 4.19.0 environment with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the [parent's verification scope](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/checks.md#reproduction). Run the following from the checkout root.

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d="$r/tickets/tape2-source-robust"
t="$r/tickets/tape2-source-horizon"
git diff --exit-code feb235d6c85664cdad2c4fa453a76c74fa545413 -- "$t"
python3 -B "$d/audit.py"
python3 -B "$t/audit.py"
for f in "$PWD/$d/Robust.lean" "$PWD/$t/Centers.lean" "$PWD/$t/Counts.lean" \
         "$PWD/$r/tickets/tape2-source-balance/Rows.lean" \
         "$PWD/$r/tickets/tape2-source-coupled/Sparse.lean" \
         "$PWD/$r/tickets/tape2-source-preparation/Cross.lean"
do
  (cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
