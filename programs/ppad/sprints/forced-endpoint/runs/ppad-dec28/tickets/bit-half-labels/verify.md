# Half-radius labels allow one linear list

**Yes.** With unrestricted width and arbitrary reuse of old print literals, either direction can be fixed in advance as the one making $O(m)$ physical reads. This is a structural candidate with a hand proof and partial Lean verification. I wrote the preceding locality arguments and suggested this boundary case. Before comparison I predicted that a large address bank might select complementary labels, with a detached wrong endpoint after the first exit as the main risk. This is follow-up work without independent review credit.

## Scope and result

Use [the exact mutuality convention](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd` and [the ordered full binary print of the parent](../bit-unbalanced-lists/verify.md) at `8020155ca5ca998af272fd492cabc8151c5e5a0e`. Each target bit is a constant or a signed old print literal. Width and the positions of the $m$ readable bits are fixed by length. Each row has at most two real names. Ignored and repeated real names count. Each target vertex coordinate is used at most three times jointly. All results are deterministic and exact on each print.

Let $L$ be the full old print length and $`B=2^L`$. Here are the simultaneous counts for [the eight-stage construction](half.md).

| Fixed small list | Forward reads | Backward reads |
|---|---|---|
| Forward | $7m+79$ | $7m+64+7B$ |
| Backward | $7m+72+7B$ | $7m+71$ |

Both lists have $`M=\Theta(2^L+m)`$ output rows. Each old print bit occurs seven times in the small list and $7B$ times in the other. The full reserved target length is $`4M\lceil\log_2(M+1)\rceil+12M`$ plus framing, hence $`\Theta(L2^L)`$ here. **Path length is separate.** The old path in the parent has two steps. The new zero path has at most seven and the other surviving paths have one. This gives no polynomial-width projection, efficient reduction in $L$, joint linear bound or consequence for arbitrary colour separators.

* [Clock and banks](device.md), (1)–(2), at `326d9ed8fcf53ad49efc698ba48a0c105723711b`. At a fixed length the removal tables give constants for every possible old print index. XOR in the name fields routes the marker to just the actual address. One reciprocal latch test rules out a forbidden step and forces all scratch bits to zero otherwise. The copy cycles and both clock boundaries exclude all other mutual pairs on the full cube.
* [Schedule and labels](half.md), (3)–(4), at `e39b3b4c8475f33d082332fbe53594a8b3450f2d`. Every nonzero endpoint of either orientation matches the first bit of an old answer and is within $`\lfloor(m-1)/2\rfloor`$ errors, hence within $`\lfloor m/2\rfloor`$. Every old answer also has a representative. On the two-edge domain there is only one nonzero new endpoint. The construction extends to all source-valid prints including mixed colours. Merely cutting the first unwanted edge can leave a bad detached sink.
* [Oriented version](oriented.md), (5)–(6). This stronger variant matches sources to sources and sinks to sinks in both directions, allowing many-to-one matches. The zero path has at most four steps. The extra label trees cost linear reads with larger constants, counted there. The mixed example has a blue old zero-path sink and a red new zero-path sink. The claimed match on mixed prints concerns the full endpoint sets.

## Boundary of the claim

Under the ordinary truth entry at zero and distinct readable coordinates the order of the smaller list is tight. Apply [the earlier direct charge](../bit-approximate-labels/physical.md), (4), at `5ed01174db6581d1e13e566054be1268a13ae82b` with $`r=\lfloor m/2\rfloor`$. On the same blue input the forward list needs at least $`D=(m-7-r)_+`$ names and the backward list at least $`\lceil D/3\rceil`$. In brief, the old sink has $m-7$ independent two-bit parity outputs. On the corresponding coordinates of $F(0)$ each zero entry is a constant or one signed address bit. Within any outstanding set of rows some row owns a bit unseen by all their entries. Remove it and reserve the bit, then assign in reverse order for disagreement everywhere. A target sink $y$ differs from $F(0)$ in at least $D$ places. Its predecessor $G(y)$ must supply those changed forward rows, at most three per one. Each one costs a backward read since $G(0)=0$.

For every **fixed** error fraction strictly below one half the [parent first-exit and covering argument](../bit-unbalanced-lists/verify.md) instead forces $`\Omega(m\log(m+1))`$ reads in each list. At half radius the two constant tails per colour suffice and the construction implements the choice on a valid graph. No conclusion for all fractions approaching one half from below or any joint compression premise is needed.

## Comparisons and coverage

* [The parent bank control](../bit-unbalanced-lists/controls.md) at the parent revision already implements a single lookup without a valid source. [Directed guards](../bit-occurrence/proof.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc` and [the earlier compiler](../bit-linear-uses/compiler.md) at `88c2a2a5a876348c1a8fd3105b7e2ec99d3f5c34` already use reciprocal contradictions and copy cycles. Here the active address itself supplies the predicate for a one-sided test, with the other addresses forced to zero. This permits arbitrary edge deletions with two small-list reads apiece.
* [Lee, December 16, 2026, Lemma 3.1 and Remark 3.2, p. 9](https://zenodo.org/records/25293698/files/Main.pdf#page=9) use a symmetric three-bit register to eliminate forbidden predicates. [Theorem 4.1(1b), p. 10](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a binary-local reduction with exact encoding and decoding. [Liao, Sotiraki and Zampetakis, v1, Definitions 3.5 and 3.7 and Theorems 3.6 and 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) distinguish permissive and exact search. Those statements do not give these directional counts for full literal projections under the joint cap. The radius calculation is elementary. Compare [Boruchovsky, Etzion and Roth, v2, equation (2)](https://arxiv.org/pdf/2405.00258v2#page=2) for the covering bound.
* I searched the shared program, history, papers and public sources for literal projections, lookup addresses, first exits, labels and physical reads. Offline searches included titles and citation directions under `arXiv:2612.13413`, `10.48550/arXiv.2612.13413`, `10.5281/zenodo.25293698`, `arXiv:2405.00258`, `10.1109/TIT.2025.3528303` and `10.1109/ISIT63088.2025.11195442`. The index reports S2AG CS v2 dated 2026-11-10, citing years from 2020, abstracts from 2018, arXiv release 316 through 2026-12-25 and Crossref to arXiv from July 2026. December citation coverage was incomplete. I used indexed primary pages `page:77bb434b5b663ac9c9f7a725:9` and `:10` for Lee because the live PDF was unavailable. Priority is unresolved.

## Reproduction and limits

From the checkout root with the pinned Lean 4.19.0 toolchain run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-half-labels
for proof in "$ticket"/*.lean
do
  (cd lean && ~/.elan/bin/lean "../$proof") || exit 1
done
for testfile in "$ticket"/*.py
do
  python3 -B "$testfile" || exit 1
done
```

[Clock.lean](Clock.lean), [Bank.lean](Bank.lean), [Labels.lean](Labels.lean) and [Oriented.lean](Oriented.lean) passed with at most `propext`, `Quot.sound` and `Classical.choice` in the reported axioms. They check the reciprocal cycle, prefix time, markers, XOR address and latch, rounding and both schedules, including the interval identity. Physical allocation, the recursive label construction, total costs and the full assembly are hand arguments.

[rows.py](rows.py) passed 1,920 copy-link cases, all 128 deletion masks in both layouts and all 16 group masks in both layouts for $m=1,2,5,100$. It checks packed fields, literal changes, read counts, the joint cap, canonical pairs and both compositions. These fixtures use **reduced** address lengths seven and four. They do not enumerate full exponential prints or all target words. [orientation.py](orientation.py) passed all 229 oriented group patterns allowed by balance, the additional row checks and three old controls. The full-cube exclusion of spurious pairs relies on the proof.
