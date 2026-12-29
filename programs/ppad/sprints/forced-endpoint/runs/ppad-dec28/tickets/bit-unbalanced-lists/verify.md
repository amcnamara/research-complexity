# Neither list can have only linear use

**Candidate theorem, unconditional in the stated model.** Neither the successor nor the predecessor list can make only $O(m)$ genuine reads on every input. In fact **both** need $`\Omega(m\log(m+1))`$ genuine reads on the **same** input, even with unrestricted target width and no bound on the length of the new path. This holds for one percent error and for every fixed fraction below one half. No tensor lower bound or fixed-reservation premise is used.

This addresses [local](../../../../../../OBLIGATIONS.md) and the structural restriction on representation. I wrote [the parent result](../bit-approximate-labels/verify.md) at `5ed01174db6581d1e13e566054be1268a13ae82b` and proposed the question. My initial prediction before comparisons was a separate obstruction in both directions. I expected to prune a signed sum using the smaller image. The [address bank test](controls.md) shows why simply counting the opposite rows that ever meet a useful coordinate fails. The proof controls the first time an outside row affects the source path instead. This is original follow-up work with prior exposure, without independent review credit.

## Quantifiers and resources

Use the [source and mutuality conditions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. The old graph is a two-edge path from zero and isolates. Both printed maps in each instance have locality at most two. Every target print bit, including each bit of every argument name, is a constant or a fixed old literal. Use ordered binary fields, constant-size arity headers or a unique null name and the usual truth entry at zero. Count each real argument even when ignored or repeated. Each target vertex coordinate occurs at most three times across the two lists on a print. Repetition of old print literals is unrestricted.

Keep a valid zero source and $m$ specified readable coordinates. Every nonzero target endpoint, including detached sources and sinks, must have the exact old sink colour and at most $`\lfloor\delta m\rfloor`$ wrong readable bits. Different answers may have different errors. In the proof the accuracy requirement is used only at the sink of the zero path. This weaker necessary test is sufficient to rule out the proposed linear list.

For each fixed $`0\le\delta\lt 1/2`$ let $`W=m\log_2(m+1)`$. There are constants $`c,d\gt 0`$ such that on the [explicit blue cube](directions.md) of independent uniform old query bits, for every sufficiently large $m$ and every projection satisfying the hypotheses,

```math
                \Pr\{\min(R_F,R_G)\le cW\}\le 2\exp(-dW).
```

Here $`R_F,R_G`$ count genuine argument positions on the particular print. The cube has $`\Theta_\delta(W)`$ independent bits. The exceptional fraction refers to that cube. No distributional assertion is made about other legal prints. Each list has at most $2M$ genuine arguments and $`R_F+R_G\le3M`$, giving $`M=\Omega(W)`$ as well. The fully reserved description costs $`4M\lceil\log_2(M+1)\rceil+12M`$ bits plus framing, hence $`\Omega(m\log^2(m+1))`$ bits in this format. This charges physical occurrences separately from width and from the number of old literal copies.

**Length alone.** The new trajectory may be arbitrarily long. No implementation of it is needed. The old trajectory has exactly two edges. All hard instances are blue, so colour alone can be represented by a constant print. The result gives no obstruction to an unrestricted separator allowed to return just the colour.

## Proof and checks

1. [Support and address family](directions.md), (2)–(3). Suppose a direction has only $J$ possibly genuine argument positions on a large subcube. For the predecessor, its zero value gives immediate image support. For the successor, force the first successor to disagree with the old answer on many positions while retaining fair single-bit marginals. It must then have an outgoing edge. The cap on predecessor reads bounds the weight of this first successor by $3J$, giving a common support of order $m+J$ including the labels.
2. [Freezing both restricted actions](freeze.md), (1). After paying for the headers and truth entries of only the retained rows, weight remaining name variables by their incidence and randomly fix a few. Decide every surviving useful address pattern. Both proposals restricted to the retained coordinates are fixed under all further choices. The outside rows can still vary.
3. [First departure](exit.md). With one image supported in $h$ retained positions, the zero path follows the common projected sequence up to the last possible step. Its first failed embedded transition comes from the fixed reverse test or the first occurrence of a pattern on at most two retained coordinates. There are at most $`4(1+h^2)`$ candidate terminal labels. No charge scales with the number of outside rows.
4. [Covering](directions.md), (4), and [simultaneous reads](density.md), (5)–(6). If $J$ is too small the remaining free parities require exponentially many labels. Thus even after a small fraction of arbitrary pins each list has many possible fields. Exposing a bounded number of bits to realize a fresh field at each stage makes a small actual count exponentially unlikely. A union bound suffices for both lists.
5. [Distance-three controls](controls.md). One block realizes the direct distance charge with three forward and one backward read and all labels correct. Two parallel blocks preserve the distinguished path but also create detached components. With 699 readable bits all sinks pass while two sources fail. At 700 bits both types pass. These are individual fixed prints.

The parent [physical bounds](../bit-approximate-labels/physical.md) gave only linear counts separately. The parent's [unconditional joint argument](../bit-approximate-labels/live.md) and [conditional stronger joint argument](../bit-approximate-labels/projection.md) concern the sum. The new proof imports the elementary marking estimate, proved again here, and gives separate logarithmic factors. It neither assumes nor verifies the parent's compression candidate. It does not establish a separate $`\omega(W)`$ bound.

## Attribution

* [Liao, Sotiraki and Zampetakis, v1, Definitions 3.5 and 3.7, Theorems 3.6 and 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) distinguish permissive and exact End-of-Line at constant locality. [Lee, December 16, 2026, Theorem 4.1(1b), p. 10](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a binary-locality comparison with exact solution encoding and decoding. Those statements do not price each target list of a full literal projection under the joint occurrence cap.
* [Rivest, *Learning Decision Lists*, 1987, p. 234](https://people.csail.mit.edu/rivest/pubs/Riv87b.pdf#page=6) uses the least true test in an ordered list. Here the sequence of projected words is fixed while the subset of enabled patterns varies. The new step is the reduction of mutual paths with one supported image to first occurrences in that sequence.
* The covering inequality is elementary. Compare [Boruchovsky, Etzion and Roth, *On Nearly Perfect Covering Codes*, v2, equation (2)](https://arxiv.org/pdf/2405.00258v2#page=2). No external theorem is required for (4) or (5).

I searched the shared program, history, focused papers and public indexes by physical reads, asymmetric lists, address restrictions, first exits, ordered predicates and endpoint labels. I also checked titles and both citation directions in the offline academic graph under `arXiv:2612.13413`, `10.48550/arXiv.2612.13413`, `10.5281/zenodo.25293698`, `10.1023/A:1022607331053`, `arXiv:2405.00258`, `10.1109/TIT.2025.3528303` and `10.1109/ISIT63088.2025.11195442`. The snapshot reports S2AG CS v2 dated 2026-11-10, citing years from 2020, abstracts from 2018, arXiv release 316 through 2026-12-25 and Crossref to arXiv from July 2026. Local citation coverage for the December preprints was incomplete. I checked Lee using the indexed primary pages, in particular `page:77bb434b5b663ac9c9f7a725:10`, since the live PDF was unavailable. No priority conclusion follows.

## Reproduction

From the checkout root with Elan and the pinned Lean 4.19.0 toolchain, run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unbalanced-lists
for proof in "$ticket"/*.lean
do
  (cd lean && ~/.elan/bin/lean "../$proof") || exit 1
done
for testfile in "$ticket"/*.py
do
  python3 -B "$testfile" || exit 1
done
```

[Exit.lean](Exit.lean), [Distance.lean](Distance.lean) and [Density.lean](Density.lean) passed. Their `#print axioms` reports contain at most `propext`, `Quot.sound` and `Classical.choice`. The formal scope is the trajectory and candidate list, incidence and sample counts, and the integer moment and tail inequality. The restriction estimates, distribution construction, interpretation of ordered fields and Hamming covering deduction are hand proofs. [Exit controls](exits.py) and [label and exposure controls](controls.py) passed. The checks exercise finite fixtures only.

**Next decision.** At error fraction one half, can one fixed direction make only $O(m)$ genuine reads if the other list and width are unrestricted? Two complementary words suffice for a radius of half the word length, rounded up. A continuation would need to constrain how the enabled failure predicates choose the label or realize that choice as a valid projection with all detached labels checked. No such conclusion is claimed here.
