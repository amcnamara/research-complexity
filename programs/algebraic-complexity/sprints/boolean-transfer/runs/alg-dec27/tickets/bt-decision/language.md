# Two decision languages on the same grid

**Result for the language obligation.** Existence of a compatible labeling is $`\mathrm{NP}`$-complete. The bit returned by the state sum over $`\mathbb F_2`$ is $`\oplus\mathrm P`$-complete. The same count-preserving reduction gives both statements with at most three enabled entries per table. The parity bit has *some* $`\mathrm{NP}`$ verifier exactly if $`\oplus\mathrm P\subseteq\mathrm{NP}`$. Whether this containment holds is left open. The natural verifier already fails with two entries per table.

## Input, witness and value

Use the [grid definition, lines 65–77](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/intro.tex#L65-L77) in OpenAI's November 24, 2026 preprint. Only the definition is used here. Take an ordinary square grid with $n$ rows and $n$ columns, $`n\ge2`$, and name the $n$ labels by $`0,\ldots,n-1`$. Number vertices in row order, edges by their lexicographically ordered pairs of increasing endpoints and incident edges by this same order. At each vertex $v$ list one input bit per incident label tuple, in lexicographic order. Concatenate the tables. Every bit string of length

```math
N=N(n)=4n^2+4(n-2)n^3+(n-2)^2n^4
```

is legal. Reject all other lengths. The length is strictly increasing, so the side is recoverable in polynomial time without advice or a header.

A witness gives one fixed-width binary label for each edge, in order. Its length is $`2n(n-1)\lceil\log_2 n\rceil`$. Reject unused codes, wrong lengths and any zero selected entry. The verifier looks up one row per vertex by reading at most four labels. Even a fresh scan of the entire input for each lookup takes polynomial time. If a verifier model requires a fixed polynomial number of guessed bits in $N$, require the remaining bits to be zero. Thus each labeling has just one code.

Write $`W(X)`$ for the accepted labelings, $`K(X)=|W(X)|`$ and $`E(v)`$ for the incident edges. The formal polynomial is

```math
Z(X)=\sum_{a\in\{0,\ldots,n-1\}^{E}}\prod_{v\in V}X_{v,a|_{E(v)}}.
```

Its monomials are distinct since a changed edge changes the row at both endpoints. On Boolean tables each contributes exactly the acceptance indicator of its labeling. With $S$ the existence bit and $B$ the field bit,

```math
S(X)=[K(X)\gt0],\qquad B(X)=Z(X)\bmod 2=K(X)\bmod 2.
```

This proves membership of $S$ in $`\mathrm{NP}`$ and of $B$ in $`\oplus\mathrm P`$ by the verifier definition of parity acceptance. Only positive even counts give different bits.

## A legal obstruction and the exact promise boundary

Fix all labels except the first edge to zero through the tables. At both ends of that edge allow precisely the rows using a label from $`D\subseteq\{0,1\}`$ there and zero elsewhere. Every other vertex allows only its all-zero tuple. The count is $`|D|`$. On the binary square, packing entry zero in the least significant bit, the four inputs are

| $D$ | Input in hex | $K$ | $B$ | $S$ |
|---|---|---:|---:|---:|
| $`\emptyset`$ | `1100` | 0 | 0 | 0 |
| $`\{0\}`$ | `1111` | 1 | 1 | 1 |
| $`\{1\}`$ | `1144` | 1 | 1 | 1 |
| $`\{0,1\}`$ | `1155` | 2 | 0 | 1 |

Renaming the witnesses preserves the count. Giving each witness a fixed multiplicity or a binary weight forces both multiplicities to be odd on the singleton tests, hence fails on the pair. Even an arbitrary decoder of this one weighted bit must distinguish each singleton from the empty case.

**Deletion theorem.** On any domain closed under switching enabled entries off independently, $`B=S`$ everywhere if and only if every table collection admits at most one labeling. In fact, given several labelings, fix one and choose another differing at the fewest vertices, measuring the distance between the selected rows. Keep only their rows at each vertex. A third surviving labeling would agree with the first at all common rows and at some differing vertex, since otherwise it would be the second. This contradicts minimal positive distance. Hence the smaller mask has exactly two witnesses.

This argument works for any injective map from witnesses to lists of one row per site. It also applies to every family of submasks of a fixed table collection. Without deletion closure the exact condition is zero or odd multiplicity. Three labels on one edge give agreement without uniqueness. The promise of at most one global labeling makes the verifier unambiguous on that promise. It supplies no test for recognizing the promise. Requiring at most one row *locally* is checkable and makes existence just a check for nonempty tables and matching names at the two ends of each edge. Encoding one chosen labeling as one-hot tables would require finding or supplying it first.

## Two rows versus three

Here a cap counts the enabled entries in each dense table. To make total languages with a cap, reject inputs violating it before checking a witness.

**At most two.** An empty table forces zero. Give each two-row table one choice bit. On each incident edge the name sent by a table is constant or an injective function of that bit. Matching two constants succeeds or fails. Matching a constant to an injective map pins the bit or fails. Two injective maps have zero, one or two common labels. These cases respectively fail, pin both bits, or force equality or complementation. Thus the constraints reduce to pins and signed equalities. In a consistent component all bits are fixed by one initial choice, with exactly two choices if unpinned and one otherwise. Contradictory cycles or pins give zero. Distinct solutions give distinct labelings because local rows are distinct. So the count is zero or $`2^c`$ for $c$ unpinned components, and both bits are in $`\mathrm P`$ on this restriction. The disagreement already starts at $`c=1`$.

**At most three.** Take any deterministic polynomial-time verifier, fix its instance and expose the witness bits as inputs of its Boolean circuit. A polynomial-size circuit is uniformly printable by unrolling the polynomial time bound, storing the tape symbols, head and state at each step. Use AND, NOT, constants, copies and a final pin to one. Count the inputs and wires in its size $s$. Split fan-out by binary copies. Give each declared witness bit its own free source even when unused, in which case run it to a free sink. A free source or sink allows either value on its one wire. Inactive grid edges always have the one prescribed value zero.

Here are planar pieces on binary wires. Each relation uses at most three allowed rows. A copy has the two all-equal rows. Each of the following three constraints is an ordinary integer equation on bits with three allowed rows.

```math
a=p+q,\qquad b=p+r,\qquad c=q+r.
```

Join the three nodes by the private triangle of edges $`p,q,r`$. Its external triples are exactly the even-parity triples. All zeros force all private bits zero, and two ones select just the edge shared by those two nodes. Thus $`c=a\oplus b`$ and $`p=ab`$, with one filling for either input pair. For AND, tap $p$ with a copy on the outer side of its edge and terminate $c$ at a free sink. For XOR, retain $c$ and omit the tap. Both pieces have their three ports on the outer face.

A crossing with cyclic ports $`a,b,d,e`$ uses three XOR pieces enforcing $`c=a\oplus b`$, $`d=b\oplus c`$ and $`e=a\oplus c`$. Put the copy of $c$ at the center and the pieces in the sectors between the first two ports, the middle two and the last and first. Split $a$ and $b$ at their respective ports. This realizes $`(a,b,d,e)=(a,b,a,b)`$ with one internal assignment. This is the [archived crossing](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/planar-contextual-exact-one.md#crossing-two-wires-without-enlarging-the-gram-rank) in even-parity coordinates.

For explicit size accounting, put the devices in disjoint boxes in one strip, with one exit column per port. Give each wire its own row below the strip and route down, across and up. Distinct columns and distinct rows leave only binary crossings away from bends. Use the crossing above, and equality along bends and ordinary segments. Each fixed planar piece fits a constant-size grid patch. Indeed draw the finitely many internal nodes with disjoint small disks and the remaining arcs in disjoint narrow corridors. On a sufficiently fine fixed mesh use different compass directions in cyclic order at each node of degree at most three, and run disjoint grid paths through the corridors. Ports can be placed in their given boundary order. Scale all cells by one common constant. This takes side $`n=O(s+1)`$ after square padding. Unused vertices allow just the all-zero tuple. Forbid every other alphabet symbol. Writing even the dense $`O((s+1)^6)`$ bits takes polynomial time.

Every accepting witness now extends uniquely, including padding and crossing interiors. Conversely, contracting the equality paths and the unique crossings recovers the original circuit equations and its output pin. There are no independent unused wire labels. This proves the two completeness statements by polynomial many-one maps, with identical integer counts and no promise. In particular a different existential verifier for $B$ would put every parity-verifier language in $`\mathrm{NP}`$. A verifier for $S$ already exists. A claim about a circuit for $S$ still has to connect that circuit to the hard formal polynomial.

## Evidence and boundaries

[Hunt, Marathe, Radhakrishnan and Stearns, Theorems 3.2 and 3.8 and Corollary 3.11](https://arxiv.org/pdf/cs/9809017#page=10) ([SIAM J. Comput., 1998](https://doi.org/10.1137/S0097539793304601)) give the planar parsimonious precedent. [Biamonte, Morton and Turner, pp. 4–5](https://arxiv.org/pdf/1405.7375v2#page=5) ([published version](https://doi.org/10.1007/s10955-015-1276-z)) use COPY tensors and summation for Boolean assignments. The argument here spells out the cap, square layout, padding and bit model. It needs no arithmetic lower bound and claims no priority for planar counting.

[Finite checks](controls.py) enumerate all 65,536 binary-square masks. There are 12,505 positive even counts. They also check the submask criterion, the two-row count form and every boundary assignment of both the triangle and the crossing. [Lean](Masks.lean) proves `StateSumMask.isolate_two` and `StateSumMask.agreement_iff` for a finite injective row map, assuming deletion closure in the latter theorem. The application to edge labels and the circuit layout are hand proofs. Both declarations report only `propext`, `Classical.choice` and `Quot.sound`. From the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the local math checkout, replay with

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-decision
python3 -B -Werror "$d/controls.py"
file="$PWD/$d/Masks.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
)
```
