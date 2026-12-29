# When can a specified witness be the sole terminal?

[Price comparison](terminal.md) · [Membership obstruction](marks.md) · [Sharing obligation](../../../../../../OBLIGATIONS.md)

The base comparison and its checks are pinned at `9b82955c5a17fccee60a45299bb6c1ed2c8c55a1`. This continuation distinguishes a specified witness, an answer with additional fields and a label alone.

**Decision.** For each fixed locality, polynomial minimum deletion on easy-colour subfamilies with one terminal is equivalent to polynomial colour size on the full one-terminal promise. For $`K\ge2`$ the equivalent witness hypothesis prices all polynomial-time labels of unique witnesses **whose rejected names admit an efficient pairing**. Here is a criterion for importing a *specified* verifier, so the freedom to choose the witness presentation is explicit.

## The two directions of representation

Fix a polynomial-time predicate $V(x,w)$ with exactly one accepting $w$ for every promised $x$. Use fixed polynomial witness width at each input length, with canonical padding if needed. No assumption is made outside the promise. Fix a polynomial-time bit $L(x,w)$. A realization prints in deterministic polynomial time a legal [one-terminal graph](terminal.md#domains-and-prices) with exactly one eligible endpoint $z$, red, whose second physical bit equals $L(x,w)$. Allow arbitrary path length, isolates and cycles. All transformations below have polynomial resource bounds everywhere and correctness requirements only on promised inputs.

A **two-way** realization also has polynomial-time maps taking $x,w$ to $z$ and $x,z$ to $w$ on those answers. For each fixed $`K\ge2`$ it exists if and only if the following condition holds.

> For some polynomial name length, pad $w$ to $`c(w)=1w0\cdots0`$. Among all names of that length reject everything except the canonical padding of the accepting word. There are polynomial-time maps in both directions giving a bijection of **all rejected names** with the nonzero names.

This includes incorrect padding and the all-zero name on the rejected side. The maps may read $x$. The special name $c(w)$ is nonzero even when $w$ itself is all zeros.

**Sufficiency.** Extend the bijection by sending the accepted name to zero and defining the reverse map at zero to be zero. The [pairing construction](terminal.md#which-unique-witnesses-suffice) gives the source, sole sink $c(w)$ and the required constant-colour image. At the circuit stage the added label bit is a polynomial-time function of $x,w$. In the [two-input compilation](../bit-agreement/two.md#colour-costs-and-publication-scope) the original bits are projected out of the shifted hub, and given the original answer the full hub is computed by evaluating the known trace. Thus both maps on answers are polynomial-time. Counting the verifier, pairing, label and padding logic in the circuit width plus gate count $r$, the final width is $O(r)$ and the printed length is $`O_K(r\log(r+1))`$.

**Necessity.** Given such a graph, use the incidence pairing from [the price comparison](terminal.md#which-unique-witnesses-suffice). Encode every vertex $v$ as $`e(v)=0v0\cdots0`$ in a common width large enough for both formats. This width can be chosen polynomially from the running-time bound of the printer. The incidence bijection pairs every name in the image except $e(z)$ to all slots there except zero. Pair all names outside that image to themselves. Call the extended maps $f,g$ with $f(e(z))=0$ and $g(0)=0$.

Transpose $e(z)$ with $c(w)$ **on the input side only**. This transposition $`\tau`$ has a polynomial-size uniform description without advice containing either answer.

* On a name in the first format, recognize an eligible endpoint by the two mutuality tests and exclusion of the source. Only on success use the decoder to return the second format.
* On a name in the second format, check its padding and $V$. Only on success use the encoder to return the first format.
* Fix all other names.

The two exceptional names are distinct, neither is zero, and the two answer maps agree on them by uniqueness. Hence $`f\circ\tau`$ and $`\tau\circ g`$ give the required bijection with the desired hole. Every test uses the original $x$ and the supplied name. The proof needs both answer maps at this step.

**Decoding alone.** A realization requiring only the map from $z$ to $w$ exists if and only if one can append an auxiliary field $a$ of polynomial length to the verifier, with exactly one accepting pair $(w,a)$ on every promised input, projecting to the original accepting word, and obtain the preceding padded pairing for this extended verifier. Indeed, from the realization use $a$ to store the endpoint, canonically padded. Check $V$, the endpoint equations on $a$ and the equality of its decoded word to $w$. This extended verifier has a two-way realization by the very same graph. Conversely a two-way realization of the extension gives a decoder by projection. A realization of just the label need not expose the original $w$. The label-only question is covered by permitting any paired presentation for the same bit.

This identifies an exact extra condition. It does not assert that a pairing exists for every given unambiguous verifier, or that it fails in general without oracles. The [many-row obstruction](marks.md#one-oracle-against-nonuniform-descriptions) rules out deriving it solely through membership access, even if one may change the presentation, add unique auxiliary fields and choose polynomial advice.

## Exact external comparisons

The pairing has a standard predecessor. [Buss and Johnson, 6 July 2011 manuscript, pp. 8–9](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/NPSearch/NPSearch.pdf#page=8), [Annals of Pure and Applied Logic 163 (2012)](https://doi.org/10.1016/j.apal.2012.01.015), use the onto pigeonhole principle to define PPAD. Their two maps have a composition failure in one direction or, away from zero, in the other. On the normalized pairing used here, the forward composition fails exactly at the one accepted word and the other holds away from zero. The issue in this ticket is fixing that word to represent the given witness, keeping the root constant and charging every prefix circuit under redesign.

[Ghosh, Goldberg and Hollender, v1, 8 December 2026, Definitions 2.7–2.8](https://arxiv.org/pdf/2612.13114v1#page=8) define Unique-End-of-Line by uniqueness for this disjunction and define UPPAD through promise-preserving reductions. Their manuscript is an external preprint. In particular the [price hypothesis](terminal.md#two-inequalities-using-all-the-printed-bits) at $`K\ge2`$ can equivalently be phrased as polynomial nonuniform size for the **specified answer bit** of their circuit problem.

* From an exact one-terminal printout, use the normalized maps $f,g$ from [the pairing argument](terminal.md#which-unique-witnesses-suffice). The accepted word is exactly the old sink. Direct gate expansion of the two tables and the two incidence tests takes polynomial time and size in $N$. If self proposals at absent ports are desired, instead give the sink a self successor, detectable by its incident directions, without changing the answer. Taking coordinate one suffices.
* From their convention with a valid first edge, any exact nonzero endpoint satisfies their disjunction. The source path supplies one, hence by their promise it is the only one and is the requested word. In the bare syntactic convention with $`P(S(0))\ne0`$ the disjunction already accepts zero, so under uniqueness the bit is zero. This case is visible at the source. In the other case use the [label compilation](../bit-agreement/two.md) with the indicated projection as label and the polynomial printing costs above.

The search definitions are comparisons. No claim about the difficulty of any search class is an input to the proof.

[Göös et al., v3, Definition 4, p. 13](https://arxiv.org/pdf/2205.02168v3#page=13), [JACM 2024](https://doi.org/10.1145/3663758), charge the decision trees for instance bits and answer decoding in reductions between total search problems. The [membership test](marks.md) uses a promised array as input and counts a full verification transcript for one target answer. The single-oracle argument also allows shared advice and access to rows at other lengths. For the sorting count see [Batcher, 1968](https://doi.org/10.1145/1468075.1468121) and [the odd-even merge exposition, p. 11](https://www.cs.csi.cuny.edu/~yumei/csc770/parallel/sub9.pdf#page=11). The comparator argument is included in [the cost calculation](terminal.md#shared-gates-for-positions-and-lookups).

## Starting information, credit and search coverage

I wrote the [adjacent-depth argument](../bit-reconvergence/sharing.md) at `d717ca7da893cf804135af4d939a81f3362919b0` and [the optional-pair comparison](../bit-prefix-loss/loss.md) at `cd3362dfd8f3aa0e51d9c825aef004f4fd431cce`. I knew the detached-pair construction, exact-count certificate bound and earlier trace comparisons, and had seen a commit title on labelled endpoint tuples. Before comparisons I recorded a prediction that the converse should be equivalent to small circuits for the whole one-terminal colour after a constant-red embedding, and that probing the empty witness array should defeat an arbitrary membership-based realization. The rival was a rewiring along a long path. The price comparison simplified to a direct red-slice argument with no embedding. I recorded the product estimate and the four-proposal tightness prediction before formal and finite checks.

* The [conjugation discussion](../bit-conjugacy/conjugacy.md) at `63340d947d06dfd1431412b5d22b70798451631e` covers universal colour-preserving permutations. Here colour-changing permutations are also legal on the unique domain. The shared binary-name cost and the use of unrelated off-red completions are part of the circuit argument.
* The [two-local construction](../bit-agreement/two.md) is used at `b986bfa61e7b6d0555982b68efde59e1a41b0185` with [its review](../bit-check-two/review.md) at `aa590aa95730184a9e502180db0488ef9d6131aa`. The construction credits [Lee, 16 December 2026, v1.0.0, Theorem 4.1](https://zenodo.org/api/records/25293698/files/Main.pdf/content#page=10) for the earlier quadratic-width technique. The cited review is specific to the compiler. It gives no independent review of this ticket.
* The [three-to-one exchange proof](../bit-three-to-one/exchange.md) at `a3a4a167a4abfac26bf90cbc24b0ebb918763940` already uses a failed-source certificate, off-promise existence and the cost $p+4q+e$. Its [printed comparison](../bit-three-to-one/bits.md) was also available at the starting revision `63340d947d06dfd1431412b5d22b70798451631e`. The source here consists of singleton witness sets, with an empty-row control. The exact constants, attaining two-input graph, count over all jointly good tables and nonuniform oracle comparison concern this different source.

The programs and cumulative records were searched for unique endpoints, unambiguous verification, marked rows, pairings and direct products. I used semantic search over papers and local records, with a stale local index warning, and checked the relevant published files directly. Offline academic coverage was S2AG CS v2 of 10 November 2026, arXiv 316 with changes through 25 December, Crossref to arXiv of July 2026 and selected OpenAlex data through 26 December. Title and external searches included Unique-End-of-Line, total unique witnesses, the unique equilibrium preprint, PPAD and the onto pigeonhole principle, total search reductions, proof complexity and sorting networks. I sampled both references and citing records with `scholar cite --direction both` for `arXiv:2612.13114`, `arXiv:2205.02168`, conference `10.1109/FOCS54457.2022.00111` and journal `10.1145/3663758`, `10.1016/j.apal.2012.01.015`, `10.1145/1468075.1468121`, and the Zenodo concept and version identifiers `10.5281/zenodo.25293697` and `10.5281/zenodo.25293698`. Late preprint and Zenodo citation coverage is sparse, and some older entries lack indexed outgoing references. Additional editions and similar oracle counting arguments may be missing. Priority is open.

## Replay and remaining gap

[Padding.lean](Padding.lean) extends the pairing by identity, transports one side through an involution, and constructs that involution from two disjoint recognition tests and the promised encoding and decoding identities. It abstracts the tags, word padding and computation times. On Lean 4.19.0 `extend` and `transport` use `propext`, and `change` uses `propext`, `Classical.choice` and `Quot.sound`. The first module is built in a temporary directory for this check.

```sh
set -e
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sole-terminal"
(cd lean && python3 -B - "$T" <<'PY'
from pathlib import Path
import os, subprocess, sys, tempfile
t = Path(sys.argv[1])
lean = [Path.home()/".elan/bin/lean", "-j2", "--trust=0", "-DwarningAsError=true", f"--root={t}"]
with tempfile.TemporaryDirectory(dir=t) as o:
    subprocess.run([*lean, "-o", Path(o)/"Terminal.olean", t/"Terminal.lean"], check=True)
    subprocess.run([*lean, t/"Padding.lean"], check=True, env=dict(os.environ, LEAN_PATH=o))
PY
)
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/Product.lean")
python3 -B -Werror "$T/positions.py"
python3 -B -Werror "$T/marks.py"
node graph/github_math.cjs "$T/"*.md
node --test graph/test_markdown_math.cjs
```

See [the base checks](terminal.md#verification) and [the counting checks](marks.md#reproduction) for the other axiom reports and experimental coverage. These are candidate results. No unconditional superpolynomial gate lower bound follows. A further test for the witness comparison is whether having only a decoder can force pairing already on the padded *original* format. The proof uses an extra uniquely determined field in that direction. The membership argument obstructs the initial realization itself, so it does not resolve this narrower question.
