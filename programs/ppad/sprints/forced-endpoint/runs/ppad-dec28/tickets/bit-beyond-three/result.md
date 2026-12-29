# Can the earlier settings force more than three gates per digit?

**Decision for circuit.** The unrestricted $`(3+\delta)N`$ question remains open. Two concrete obstructions survive arbitrary physical sharing and redesign. The earlier control settings admit a single circuit with $`3N+o(N)`$ gates and an explicit sequence removing three per digit down to one survivor. Adding simultaneous products forces a larger cost for one proposed intermediate representation. On the very inputs used to force that cost, another circuit discards the information demanded by the representation.

Use the [full one-based convention](pack.md) at locality two, with $m$ vertex bits, $`\ell=\lceil\log_2(m+1)\rceil`$ and $`N=2m(6+2\ell)`$. The mutual graph of $S,P$ has an edge from $x$ to $y$ exactly when $`S(x)=y`$ and $`P(y)=x`$. Require $`P(0)=P(S(0))=0\ne S(0)`$. Return the first coordinate of the endpoint other than zero on the unique domain, or the shared colour on the [common-colour domain](../../../../../../CONTROL.md). Charge one per physical binary gate, with all tables, constants, free signs and fan-out. The circuits are deterministic, nonuniform and exact on the indicated promises. Mixed and invalid answers are free. All widths below are sufficiently large.

## What is simultaneous

Write $`M=N-o(N)`$ for the number of free low digits in the earlier layout and $`D=2^r`$ for its aligned block size. In each comparison one circuit sees all the control words in its row, with every data digit free. The controls are read from the actual printed records.

| One required family | Claim about physical gates | Evidence |
| --- | --- | --- |
| Original signed triples, lists through length five, successor tests and switched conjunctions on the common layout, plus the sparse controls defined there | At most $`3(M-1)+o(N)`$, with one shared construction also covering requests for entire names on a growing number of selected rows | [Incidence circuit](pack.md) and [routing extension](routing.md) |
| All original signed triples and projections together with products on any collection of up to $D$ full name fields | At most $`3M+o(N)`$ with a nonlinear readout of sublinear width. At least $`4M-o(N)`$ if every digit first passes through its own binary mask with a control-only operand and a sublinear affine readout must then suffice | [Matched tests](products.md) and [cut proof](cut.md) |
| Full unique promise | The same conditional readout bound applies. The earlier unrestricted [candidate](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/projection.md) gives $`3M-13`$ | Both test families are necessary. Neither upper circuit is asserted to cover the full domain. |
| Full common-colour promise | Both lower bounds transfer by restriction to unique inputs | No further cost for additional endpoints is established. |

The second upper circuit need only decode up to three selected positions in its sparse mode. Four cells already give a collision. The first upper circuit handles longer lists and a different collection of full-name tests. I have no joint upper bound on the union of the two entire rows.

## Where a strict gain first fails

**Counting deletions.** In the first circuit a masked digit contributes to both endpoint parities of a graph edge. Every allowed small set of edges is a forest, so the decoder can recover all its bits. One common mask is derived by comparing block records. In the extension, cyclic shifts distribute all the digits of a selected name among different copies of the graph. Gate reuse includes the decoding controls. Setting any nondistinguished bit to zero removes its actual masking gate and its two actual XOR contributions. This works in every order, preserving the old projections and triple settings on the remaining bits. The initial bit can survive to the end. Even omitting that initialization leaves $`M-o(N)`$ steps.

A claim of extra net savings by re-minimizing each successive circuit would have to telescope. The starting optimum on these controls is already at most $`3M+o(N)`$. In fact the constructed upper bounds for every suffix are within $`o(N)`$ of the minima if one uses the [earlier projection argument](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/projection.md). The explicit three-gate steps concern the exhibited circuit. I do not assume any consecutive minima differ by exactly three. Neither the upper construction nor its obstruction relies on the correctness of the earlier lower bound.

**Extracting the selected digits.** The second comparison has a new all-width product test on the same low pins. For an affine interface, a collision changing a tested pin could be translated to the all-ones input, contradicting the product answer. Hence on one control setting the interface recovers any chosen set of at most $D$ pins. The key count in [the cut argument](cut.md#counting-a-set-and-the-owners-of-its-exits-together) selects at the same time the inputs that already need the apparent exits of a set of branches. It yields the following bound with $s$ interface bits, counting only gates up to that point. Here $u$ counts the binary gate inputs supplied directly by control-only producers in the data-reachable part.

```math
G\ge 3M-4s+u-o(M).
```

The interior can contain arbitrary shared nonlinear gates. When $`s=o(M)`$ and $`u\ge M`$ the gain is linear. The competing construction uses just as many initial masks but passes row ORs and column XORs onward. On products, any nonzero failure flags suffice for rejection. Ambiguity between two failing inputs is harmless. Thus a conversion that would always impose the masked affine interface, or simultaneous recovery there, with only $`o(N)`$ added cost fails even after complete redesign on this joint family.

**What is missing for unrestricted circuits.** One would need an operation using other required inputs that forces simultaneous information through a small interface and enough control contacts, or a way to charge nonlinear aggregation directly even after it loses the selected values. A first test for a successor is whether the product controls can be combined with further answers that distinguish the four-cell collision without spending additional data or relying on the specific OR and XOR placement. A necessity claim must also defeat alternative placements. No superpolynomial bound or change to the standing of the circuit obligation follows.

## Exposure, related work and scope of the comparison

I authored [the earlier candidate](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/result.md) and had read the [switched settings](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md), the elimination arguments and related affine comparisons. Before new comparisons I predicted that the triple settings would permit a long three-gate sequence via several uses of the same input, with dense additional controls as the competing possibility. The particular graph implementation and the enlarged cut came afterwards. This work is a candidate obstruction and restricted lower bound. It supplies no independent review.

* [Paul, Theorems 1 and 3](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=7) and [Blum, Theorem 3.1](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=4) concern addressed Boolean functions and gate elimination. The number of uses in a local deletion alone gives no additional amortized price on the new shared implementation. The earlier [gate attribution record](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/sources.md) also notes the flat left by a fixed projection. Indeed setting a control word to a projection and fixing that digit still leaves an affine constant cube of dimension $`M-1`$ in every completion. Adding the products on other control words preserves that cube, so the small-dimension hypothesis in [Mishra and Santhanam, TR26-260 revision 1, Theorem 4.1](https://eccc.weizmann.ac.il/report/2026/260/revision/1/download/#page=21) fails directly on this print.
* The graph parities are a standard cycle-code construction. See [Zémor, `2](https://who.paris.inria.fr/Jean-Pierre.Tillich/publications_COCQ/surface.pdf#page=3) and [Koetter et al., `II](https://arxiv.org/pdf/cs/0502033#page=2) on incidence and cycles. Here the circuit also has to compute the mask, access printed words and pay for decoding and routing. The cut proof uses the [irregular Moore estimate of Alon, Hoory and Linial, Theorem 1](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=2), with the [entropy proof of Babu and Radhakrishnan](https://arxiv.org/pdf/1011.1058). The needed estimate is derived in the record.
* Compare [Chung, `I](https://fanchung.ucsd.edu/mypaps/fanpap/fc31concentrators.pdf#page=1) on distinct destinations in a concentrator. [Lev and Valiant, 1983, abstract](https://doi.org/10.1016/0304-3975%2883%2990105-6) give a four-times-size node result for superconcentrators of indegree two. Here only sets through size $D$ need access, the destinations are unspecified, the interface width may be much smaller than the input count, and the control ports enter the physical gate budget explicitly. I have not checked their full proof for further one-sided consequences.

I searched the program and local semantic indexes for masks, shared circuits, elimination, incidence codes and concentrators. Local vectors were stale. I used the offline academic graph and public primary records for these terms and variants of addressing and multiplexing. The snapshot includes S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and Crossref to arXiv from July 2026. Bidirectional searches for the [cycle-code preprint](https://arxiv.org/abs/cs/0502033), [entropy proof](https://arxiv.org/abs/1011.1058), [irregular Moore paper](https://doi.org/10.1007/s003730200002) and Lev–Valiant gave respectively 4, 9, 62 and 0 incoming S2AG records, with empty outgoing sets on those seeds. Crossref gave 20 incoming records on the entropy seed. I could not establish complete coverage of older editions or recent manuscripts, or rule out an earlier comparable bound. Priority remains open.

## Verification

Use the repository root, the earlier pinned Python sources, Lean 4.19.0 and the stated mathlib revision.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three
for file in incidence routing products cuts; do
    python3 -B -Werror "$d/$file.py"
done
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for file in Incidence Recovery; do
    "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/$file.lean"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Incidence.lean](Incidence.lean) checks the cut formula, erasure, counts and affine singleton implication. Its reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. [Recovery.lean](Recovery.lean) checks the three-cell reasoning, four-cell collision, guard equation and budget implications with at most `propext` and `Quot.sound`.
* [incidence.py](incidence.py) checks 4,169 earlier printed settings and 1,984 gate deletions in addition to the graph patterns. [routing.py](routing.py) checks 219 column sets and 504 row selections. [products.py](products.py) checks 9,472 small and 608 larger printed cases, and 4,993 sparse assignments. [cuts.py](cuts.py) checks the graph accounting and 13,557 enlarged cuts.
* The all-width wiring, source and endpoint proofs, forest existence, graph extraction, entropy estimate, composition and asymptotic accounting are hand arguments. No finite replay establishes a lower bound for arbitrary separators.
