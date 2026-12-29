# Comparison and verification record

## Exposure and first prediction

The starting revision was [the sprint brief](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/SPRINT.md) at `ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214`, with [sharing](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/OBLIGATIONS.md) as the decision. I authored the earlier COMM work through [the three-message result](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/decision.md). I knew the cheap sampling on both control families, the batch upper bound and the limits of transferring a literal interval to efficient gates. I had considered varying a seed over time without resolving whether it would force a costly reply.

Before new comparisons I predicted that $`\Omega(m\sqrt{\log m})`$ would still hold with superlinear feedback. The proposed test was to hide new state inside each of about $`\sqrt{\log m}`$ blocks, retain one block with high entropy conditional on the prefix after the first message, and challenge the construction by advance sampling and reverse recovery. The decisive change was to realize **independent targets for many surviving marker blocks at once**. This lets the entire reply be restricted while some block still admits almost all data choices. This work supplies no independent review credit.

## Earlier results and scope of the change

* The [old restriction](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/rounds.md) gives a cube-root exponent for three arbitrary fields. Its ordinary equality family and the [private matching family](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/ordered.md) both admit that smaller order with the successor first. In the latter case the successor discloses the order and sampled exits. The predecessor can return finer samples of its full letters before the last interval is sent. Here a predecessor output on a sampled row depends on the successor's undisclosed marker. The [new argument](game.md) tests arbitrary first and second messages, even if they disclose different information from those samples.
* [Grigni and Sipser, sections 4–6](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=6) and [Loff and Mukhopadhyay, STACS 2019, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) concern restrictions and a switch among equality tests. The [earlier parity restriction](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) already exploits diagonal agreement for the bit. In this proof the last collision uses an entire projection from one reply class. It permits no queries to a decoder outside the promise.
* [Miltersen, Nisan, Safra and Wigderson, section 1.3 and Lemmas 13–14](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=4) and [Sen and Venkatesh, section 1.3.2, Result 2](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf#page=4) remove a short first message in indexed games, allowing a prefix at the other player and some error. A first field here can be much longer than the number of blocks. The proof preserves exactness by retaining a dense block and then compiling independent tests into explicit names.
* [Nisan and Wigderson, section 2.2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NOAM/ROUNDS/SICOMP/FINAL/final.pdf#page=4) distinguish starting directions on pointer inputs. The [Göös–Rubinstein EOL template and Theorem 2](https://ieee-focs.org/FOCS-2018-Papers/pdfs/59f397.pdf#page=3) use local proposals specified jointly by protocols and ask for a vertex. The present split gives each holder all records of one map. Only the first bit of the unique nonzero endpoint is required. The price is measured against the two prints.
* [Manurangsi and Raghavendra, ICALP 2017, Lemma 26](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.78/LIPIcs.ICALP.2017.78.pdf#page=11) bound higher-order total correlation after conditioning in a dense constraint system. [Jain, Koehler and Mossel, v2, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1808.07226v2#page=7) give the binary version and discuss general random variables. The [array proof](array.md) uses this principle with four independent indices sampled with replacement. It also preserves high individual entropy and compares the first two moments of the number of realizing pairs. The connection with [covering arrays](https://math.nist.gov/coveringarrays/coveringarray.html) is the requirement to see every pattern. Here samples must come from a prescribed family and the patterns are supplied by pairs of column positions of the stack, with the same balanced prefix.
* The [local conditioning discussion](https://github.com/amcnamara/research-complexity/blob/05252c41b9b07bfdf50a3a1074e1e41c69ad06ff/metrics/information-dec20/i20-synth-depend.md#L85) led to [Coja-Oghlan and Hahn-Klimroth, v2, Theorem 1.12](https://arxiv.org/pdf/1905.13619v2#page=6) on approximate extremality and [Anari, Gao and Rubinstein, v1, Lemma 10](https://arxiv.org/pdf/2408.09442v1#page=7) on a sum of squared total variation errors with a conditioning lag. Those guarantees concern different statistics. The required pair count is proved directly here.

**Priority is open.** Shared lexical and semantic searches covered private order, three messages, shared gates, prefix parity, asymmetric round elimination, pinning, entropy profiles, correlation rounding and XOR coverage. The cumulative history reported staleness and some vectors were stale. Citation and reference checks included the [round elimination conference](https://doi.org/10.1145/225058.225093) and [journal](https://doi.org/10.1006/jcss.1998.1577) records, [predecessor search](https://arxiv.org/abs/cs/0309033) and its [journal record](https://doi.org/10.1016/j.jcss.2007.06.016), [STACS](https://doi.org/10.4230/LIPIcs.STACS.2019.50), the [dense CSP preprint](https://arxiv.org/abs/1607.02986) and [conference](https://doi.org/10.4230/LIPIcs.ICALP.2017.78), the [mean-field preprint](https://arxiv.org/abs/1808.07226) and [conference](https://doi.org/10.1145/3313276.3316299), [pinning](https://arxiv.org/abs/1905.13619), and [parallel sampling](https://arxiv.org/abs/2408.09442) and its [conference](https://doi.org/10.1145/3618260.3649744). See also the [earlier communication comparison](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/checks.md#comparisons-and-coverage).

These were bounded samples of available links. The local academic sources report S2AG CS v2 dated 10 November 2026, citing papers from 2020 and abstracts from 2018, arXiv 316 through 25 December 2026 and Crossref matches through July 2026. Both round-elimination journal identifiers failed to resolve locally and several reference lists were empty. A broad title search exhausted its temporary database allowance. I used the exact identifiers and primary texts for those comparisons. No inference from a search miss is needed for the proof.

## Formal coverage

The replay used Lean 4.19.0 at trust zero with warnings treated as errors. Mathlib was `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All printed axiom reports were contained in `propext`, `Classical.choice` and `Quot.sound`. Both guard checks used no axioms.

| Source | Verified step | Remaining premises or hand arguments |
| --- | --- | --- |
| [Coverage.lean](Coverage.lean) | Truncated overlap, centered moment bound, simultaneous success | High entropy, conditioning, coordinate replacement, target counts and asymptotics |
| [Guard.lean](Guard.lean) | Complete equivalences for payload and cap auxiliary bits, including both ends | Clock, masks, slot composition and global edge list |
| [Game.lean](Game.lean) | Pruning loss and its formula, distinguishability of retained words and the product bound on a reply class | Existence of the dense block and marker samples, print lifts and interpretation of the prefix predicate |
| [Cut.lean](Cut.lean) | Recovery of open predecessor values, all successor gates and the output from the relevant open successor values | Summary decoders satisfy the equal-view hypotheses by their specified information. Capacity, physical size and integral path arguments are by hand. |

The imported [prefix separation lemmas](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/Order.lean) and [circuit causality theorem](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/Causality.lean) were rebuilt. The Python dependencies are the [print utilities](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/printed.py), [clock and serializer](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/check.py) and [their import](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.py). All agree with the pinned versions. The end-to-end theorem is a hand proof with these checked parts.

## Finite tests

* [arraycheck.py](arraycheck.py) computes exact rational moments including overlaps and uses floating-point entropy only for a telescope check. Of 256 pairs of unrestricted binary arrays on four columns, 144 cover every target. For the even binary and permuted quaternary examples the counts are zero out of 64 and zero out of 576. With a balanced prefix, two of four tuples work. The minimum overlap on 12,100 discrete tests is $`1/8`$.
* [wiring.py](wiring.py) round-trips the printed records. It exhausts the clock, verifies the control dependencies and exhausts all independent auxiliary slots for 512 pairs with $p=n=2$, finding 500 unique and 12 mixed with all four test patterns represented. The larger check takes $p=4$ and $n=128$, two common rows and two samples with two active rows each. All 256 tuples of target words give the prescribed predecessor predictions on both samples. Across 8,192 data choices this gives 6,656 unique. The larger check factors the comparisons by the target table. It evaluates canonical transitions for each tuple and sample at one data word, and for every successor print at the last tuple.
* [projection.py](projection.py) tries all 65,535 nonempty sets of two-letter words on four symbols, obtaining 6,125 nonempty prunings and 275,760 checked pairs. In the tuple test 65,310 of 65,535 reply classes are nonproducts. There are 688,500 lifted pair checks. The two-word failure of unpruned injection is preserved.

## Replay

Use the repository root and the matching built Mathlib checkout in `../math`. The commands produce temporary import objects outside the checkout.

```sh
set -e -o pipefail
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback"
export PATH="$HOME/.elan/bin:$PATH"
tmp=$(mktemp -d)
trap 'for f in "$tmp/Order.olean" "$tmp/Causality.olean"; do if test -f "$f"; then unlink "$f"; fi; done; rmdir "$tmp"' EXIT
(
  cd lean
  lean --version
  prev="$work/../bit-three-messages"
  lean -j 2 -t 0 -DwarningAsError=true --root="$prev" -o "$tmp/Causality.olean" "$prev/Causality.lean"
  for name in Guard Cut; do
    LEAN_PATH="$tmp" lean -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/$name.lean"
  done
)
(
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$tmp:$(env -u LEAN_PATH lake env printenv LEAN_PATH |
    tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  prev="$work/../bit-two-message-cut"
  lean -j 2 -t 0 -DwarningAsError=true --root="$prev" -o "$tmp/Order.olean" "$prev/Order.lean"
  for name in Coverage Game; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/$name.lean"
  done
)
for name in arraycheck wiring projection; do python3 -B "$work/$name.py"; done
node graph/github_math.cjs "$work"/*.md
```
