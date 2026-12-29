# What changes with a cap of two ports?

[Separator quantifiers](extensions.md) · [Finite adversary](Replies.lean) · [Two-port layout premise](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md)

The [singleton placement](data.md#test-two-knowing-the-exact-count) needs three ports in one box. There is a different test under the published **candidate** two-port layout. It gives the same failure of separation when the number of boxes may grow. This is conditional on the cited geometric construction, with no claim of independent verification of it.

Use the same generic oracle $`A=B\oplus G`$ and paid oracle gates as in the [collapse argument](extensions.md#a-stronger-conclusion-from-an-earlier-collapse). Count the exterior port. In each row below, every total language with a polynomial-time map landing inside the promise on all inputs is in $`\mathrm P^A`$. Yet no total $`\mathrm{AWPP}^A`$ separator exists. The rightmost column gives the charges of the hard examples for answer $b$. Require the displayed exact count, and for the supplied rows one arbitrary positive full face.

| Box side | Radius | Supplied | $F$ | $d$ |
|---|---|---|---:|---|
| $36$ | $0$ | None | $1$ | $b$ |
| Succinct | $0$ | Positive | $5$ | $`3b-1`$ |
| $36$ | $`t-1`$ | Positive | $5$ | $`3b-1`$ |

The upper bound for total preimages uses only the sorted list and the collapse. For the lower bound use the [single path adversary](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/small.md#how-a-forced-path-separates-the-two-witness-regimes) in a different order of quantifiers.

## Make a fresh block defeat a separator

Let $`V=2^n`$ for $`n\ge2`$. Use disjoint blocks in $G$, one per width, encoding a predecessor and successor word for each $n$-bit vertex. For example use prefix $01$, then $`1^n0`$, vertex, direction bit and a fixed-width bit position. Complete unused positions by zero. Legal blocks are simple nonempty paths from zero with self defaults on missing incidences and loops elsewhere. Let $b$ be the high bit of the last vertex. The board print for each row below depends on $n$ and the chosen row only.

Start from any finite condition and take a fresh block. Hold other answers fixed, filling undefined ones outside the block with zeros for the computation. Even giving a deterministic machine both complete neighbors per query, after $q$ queries with $`q+1\lt V/2`$ it can be forced wrong.

* Maintain a simple path beginning at zero. Its current last vertex has never been queried. When it is queried, append a fresh vertex before replying. Off-path vertices queried earlier remain isolated. All previous replies persist.
* At most $`q+1`$ vertices are on the path or reserved as isolates. After the computation append one unused vertex whose high bit opposes the decision. Give it no outgoing edge. This choice changes no earlier reply. Complete the path block and fix the other oracle answers on the transcript.

[Replies.lean](Replies.lean) proves this statement for every full-depth deterministic query tree, with arbitrary branching on the two neighbor words. Pad shorter branches by ignored probes. The inductive path starts with self defaults and sets both pointers of each new edge. The only mutable entry in the reserved set is its unqueried tip. Two disjoint pools of vertices of prescribed bit, each larger than $`q+1`$, suffice. The theorem permits queries outside the intended range with fixed default replies.

For a clocked polynomial-time machine $q$ is polynomial in $n$ on the prints below. The condition forcing a wrong answer on some fully specified legal block with the entire computation fixed is dense as just shown. It is arithmetically definable relative to $B$ by finite simulation. Genericity therefore gives a promised error for every deterministic machine and each row. The [Fenner–Fortnow–Kurtz–Li collapse](https://lance.fortnow.com/papers/files/obt.pdf#page=33) extends this to total AWPP separators.

The quantifier change matters. A separation for a tally language can put a legal path at **every** width. Here the unspecified blocks need not be paths. Each proposed separator fails at some promised width. The map taking $`1^n`$ to the corresponding print is under no requirement to produce a promised board at all other widths. This avoids asserting a hard total preimage in a world where all of them are easy.

## Produce the prints without discovering the end

1. **Constant side, no supplied face.** Use the [refinement](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md#routing-before-refinement) directly on the proposal circuits, with $`t=3(2V+2)`$, $`S=36`$ and $`R=0`$. The only nonzero endpoint on a legal block is a sink. It gives a single positive face in half $b$. Every occupied box has one port. An empty through box can have two.
2. **Long side, supplied face.** The auxiliary representation required by the [joint promise](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#an-exact-classification) is available **here**. A word is active exactly when it is the nonzero sink, with its high bit as tag. Check by the two proposals and reciprocity. This is a unique word on every legal block. Use $`S=36\cdot2^n`$ and the same $t$, $`R=0`$. In the spare last row insert the single active seam pair with this tag and one fixed interior diagonal pair in the left box. Supply the positive **upper** face of the diagonal. The seam adds $`2b-1`$ to right charge and its negative on the left. The diagonal adds zero. Both new boxes are charged with one port each. The old positive face in half $b$ agrees with that half's new charge. Thus $`F=1+2+2=5`$ and $`d=b+(2b-1)`$. Even the port count in the supplied box is known. The layout's long-side implementation needs no perimeter scan. It gives no way to obtain the auxiliary representation from an arbitrary graph.
3. **Constant side, supplied face.** Use [two forward copies and one reversal](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#what-changes-when-a-face-must-be-supplied), joining the reversed zero to the second forward zero. Retain labels from the original names and use the refined layout on the padded $4V$ names. There are two sinks in half $b$ and one nonzero source in the opposite half. Now $`t=3(8V+2)`$, $`S=36`$ and $`d=3b-1`$. In the unused last row put one interior diagonal pair at offsets $`(16,16),(17,17)`$ of the first right box. Its positive upper face can be supplied. This adds two faces and no ports. The neutral box has a charged right box within $`R=t-1`$. No sign agreement changes.

Each neighbor word requires $n$ queries with $`O(n)`$ printed pins each. The layout evaluates constantly many incidences per site, with only fixed divisors, shifts and linear arithmetic on $`O(n)`$ bits. It can substitute these circuits directly. Thus $`O(n^2\log(n+2))`$ printed bits suffice per row, including all pins, ordinary gates, wire indices, geometry and any address. The machine can inspect the entire print and query the oracle adaptively. No fixed-locality translation of oracle gates is used.

The last two rows use either a long side or a large radius. If $`S(R+1)`$ is polynomial and a face is supplied, the clipped perimeter gives a polynomial-time separator even with oracle gates. The first row also has a derivation without the two-port cap from the [external colouring premise](placement.md#which-promise-is-preserved). The [three-port obstruction](extensions.md) requires neither layout and keeps $`t=2`$.

The path query statement is the only formal claim here. For Lean 4.19.0 the reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned mathlib checkout](data.md#encoding-and-coverage).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-attribution
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Replies.lean")
```
