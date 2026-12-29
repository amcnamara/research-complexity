# Merged violations and the price of a forced bit

**MASS · candidate for independent review.** The [two mergers](compare.md) give different answers on exactly the reviewed input bits. Under alternating row colours, the [two signed tests](promise.md) show that minimum real absolute coefficient mass is $`2^{\Theta(n)}`$ even for **unlabelled** literal cubes summing to the bit only on pure inputs. The same order suffices for a Boolean completion and for a full legal identity. Colouring just one padded comparison red instead gives scalar mass two and labelled mass four, with both pure sides nonempty.

Here is a transfer to the [forced endpoint bit](../../../../../../CONTROL.md). On the alternating pure image the same exponential order holds. On a larger explicit family even approximation to any fixed error below one half costs $`2^{\Theta(N)}`$ in total printed length $N$. This larger family has locality two, fixed truth tables and exactly one other endpoint. Its bit is parity of visible wiring bits. Thus the representation lower bound is compatible with a linear-size circuit on the family.

## What is charged

For a set of promised descriptions of one length, use any finite linear combination of indicators of partial assignments to the **printed bits**, including input names, tables and format bits. Allow both literal polarities, the empty conjunction, arbitrary width, support and real precision. Charge the sum of absolute coefficients, with no variables beyond the input. Require pointwise absolute error at most $`\eta`$ on the specified descriptions. Elsewhere the real sum is free. In particular a lower bound applies to every Boolean completion at zero error. This is a scalar representation of one output. A legal two-colour identity implies such a representation by keeping the red part.

If each printed bit is a constant or one source literal, a printed cube pulls back to zero or one source cube. Repetitions and conflicts can only decrease mass. Conversely, when every observed source bit appears as a literal at a known printed position, any cube on just those bits can be read back at unit cost. Neither operation expands a cube into a list. This is the cost condition on the map.

## The parity to encode

For the alternating colouring, take just the first link. Add the input-minus-output differences of its red switches and the wire-minus-target differences of its red comparisons modulo two. This sum vanishes on pure blue. On pure red it equals the sum over **all** first-link constraints, since all blue constraints hold. The latter is one because the initial population is odd and the target population even.

There are an even number of switch rows, starting with red, followed by a red comparison row. Every row-output wire occurs once in the red sum, including the last row. The initial word contributes one and both copies of each target activity cancel. For the lifted pairs of the first-link wires, listed as $`x_1,\ldots,x_L`$, this gives

```math
b=1\oplus\bigoplus_{i=1}^L x_i,\qquad
L=2\cdot512(2\log_2 M-1)M .
\qquad (2)
```

This is required only on pure inputs. Outside them we may choose this parity. For the padded-comparison control, simply use the XOR of the two bits of its specified pair.

## A table projection

First take any $`\ell\ge1`$ parameters $`a_i`$, one per position. Use cells $`(p_i,z_i)`$ for $`1\le i\le\ell`$, placing $`z_\ell`$ first in the vertex. Use sentinel values $`p_0=1,z_0=0,p_{\ell+1}=0`$. Each pair below gives two output coordinates.

```math
S_i=(p_{i-1},\ p_{i-1}\land(z_{i-1}\oplus a_i)),\qquad
P_i=(p_i\land p_{i+1},\ z_i\land p_{i+1}).
```

A stage of length $k$ has its first $k$ cells active, with progress one and running XOR values. The rest are all zero. A tail $u$ of any mutual edge satisfies $`P(S(u))=u`$. This forces its last cell to zero. A zero progress bit forces the whole corresponding cell to zero, and a one forces the preceding progress bit to one and the displayed XOR update at that cell. Thus $u$ is a stage of length less than $`\ell`$. Conversely each such stage maps to the next and the predecessor returns it. These are all the mutual edges. Zero has predecessor zero and a nonzero successor returning to zero under $P$. The only other endpoint is the last stage, coloured by the XOR. This includes length one. Tables contain only constants and literals in the parameters, each of which can be recovered by reading a known table entry. [Prefix.lean](Prefix.lean) proves the source conditions, edge characterization and final value.

## A wiring projection at the same locality

The table version pays for many fixed input names. We can make a constant fraction of the printed bits independent parameters. Fix $`d,h\ge1`$, let $`U=2^d`$, and take $h$ independent $d$-bit addresses $`a_j\in\{0,\ldots,U-1\}`$, indexed from zero. Put $`c(i)`$ equal to the parity of the $d$-bit name of $i$. The number of cells $T$ and vertex length $m$ are

```math
T=U+1+2h,\qquad m=3T.
```

Write cell $i$ as $`(p_i,z_i,t_i)`$ for $`0\le i\lt T`$. Put $`z_{T-1}`$ in the first position. Give $`z_0,\ldots,z_{U-1}`$ the consecutive coordinate names $`U,\ldots,2U-1`$, and allocate the other names in a fixed order. Use ordinary fixed-width binary names. The interval fits whether numbering starts at zero or one. The code in [checks.py](checks.py) uses zero-based names.

At each cell, let $`(p,z,t)`$ denote the preceding cell of the input, using $`(1,0,0)`$ at the left boundary. The successor's output cell is given by this table.

| Index $i$ | Successor cell |
|---|---|
| $`0\le i\lt U`$ | $`(p,p\land c(i),0)`$ |
| $i=U$ | $`(p,0,0)`$ |
| $`i=U+1+2j`$ | $`(p,z,p\land z_{a_j})`$ |
| $`i=U+2+2j`$ | $`(p,z\oplus t,0)`$ |

The last two rows range over $`0\le j\lt h`$. For $P$, keep the input cell if $`p_{i+1}=1`$, and otherwise write the zero cell, using $`p_T=0`$. Each output bit reads at most two vertex coordinates. The only varying input names are $`U+a_j`$ in the third row. Each includes the $d$ low bits of one address verbatim and fixed high bits. All truth tables are fixed at each size. Choose any fixed order for the two inputs to each gate. The changing name always lies in the reserved interval, disjoint from all progress bits.

**All components.** Define a full word in index order, with all progress bits one. Its first $U$ data bits are $`c(i)`$, the next cell resets the data to zero, and each pair of subsequent cells copies the running sum and reads the selected earlier bit, then adds the two by XOR. A stage of length $k$ keeps the first $k$ cells of this word and zeros the rest.

As in the table version, $`u=P(S(u))`$ forces a proper prefix of ones in the progress bits, the last cell zero and every inactive cell zero. Indeed the next successor progress bit equals the current input progress bit except at the right boundary, and a kept cell's progress bit equals its predecessor's. On this prefix, the same equation forces the data cells in order, since every address read is strictly earlier. Conversely, applying $S$ to a proper stage produces exactly the next stage. The new cell can read every earlier cell it needs. Beyond it a zero preceding cell forces zero even when the addressed bit is one. Applying $P$ removes exactly the last active cell. Thus every other word is isolated. The all-zero stage meets all three source conditions and the full stage is the sole other endpoint. Its bit is

```math
\bigoplus_{j=0}^{h-1} c(a_j).
```

[Wiring.lean](Wiring.lean) proves the characterization of all mutual edges and the final running XOR for arbitrary initialized Boolean data and bounded addresses. Restrictions to the finite word are represented by zero padding. An address list can be extended by zeros past the last read.

## Two different domains on these same descriptions

**Pure image.** In (2) take $`d=\log_2 M`$, $`h=\lceil L/d\rceil`$. Complement the first input bit to absorb the one and pad with zeros to $`dh`$ bits. Print these as the low address bits. This is a deterministic polynomial-time literal projection, with $`m=\Theta(n)`$ and $`N=\Theta(n\log n)`$ including all names and tables. There is no agreement test in the map. Either pure side goes to its required colour. Mixed inputs may also map to promised descriptions, which imposes no requirement back on those inputs. Different completions of the unused coordinates cause no ambiguity by (2).

A scalar formula on this pure image pulls back at no increase of mass, so [the lower bound (1)](promise.md) applies. Conversely the partition there reads only first-link wires, all present in the printed bits. Its red leaves give the same upper bound on this image, including for a Boolean completion. The exact scalar minimum is therefore $`2^{\Theta(n)}`$. The two-bit control also transfers at cost two by using just those two free parameter bits. This map preserves the required colour. It makes no claim to recover a particular violated clause from the endpoint.

**All address choices.** Now let $`R=dh`$, $`J=2^{R-1}`$ and free all address bits. For $`0\le\eta\le1/2`$ the minimum approximate scalar mass on this family is exactly

```math
(1-2\eta)J+\eta .
\qquad (3)
```

On the $R$-cube give each odd point weight one and each even point weight $`-1+1/J`$. Singletons have absolute price at most one. A positive-dimensional subcube is balanced and has price its size divided by $`2^R`$, at most one. A printed cube pulls back to one of these tests or zero. An approximant has signed value at least $`J(1-\eta)-(J-1)\eta`$, proving the lower bound. The constant $`\eta`$ plus $`1-2\eta`$ times the sum of the odd singleton indicators in the address bits attains it.

With a **free** constant as in the contemporaneous [completion comparison](https://github.com/amcnamara/research-complexity/blob/c1b1dcee1b9f29b9e7d34e4de234cc9865d12077/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/completion.md), (3) becomes $`(1-2\eta)J`$. Use weights $+1$ on odd points and $-1$ on even points, annihilating constants, and the same approximant. The pure-image lower bound also survives this change because the two normalized laws have the same total weight.

With either convention the parity calculation gives mass at least $J$ for the red part of any exact legal labelled identity at zero error. For instance take $h=U$. Then $`R=\Theta(m\log m)=\Theta(N)`$. For any fixed $`\eta\lt1/2`$ this yields a $`2^{\Omega(N)}`$ lower bound on the full locality-two promise at those lengths. The trivial partition into points gives $`2^{O(N)}`$. For any sufficiently large vertex length $m$ one can take the largest $U$ with $`9U+3\le m`$ among powers of two and set all spare output coordinates in both maps to zero. A mutual edge forces both ends zero on all spare coordinates. This preserves the result. The approximate lower bound here uses the explicit parity family. No approximation claim is needed for the signed repairs on the smaller pure image.

## Why this cannot establish a time lower bound by itself

On the packed family in (3) there is a uniform linear-size XOR circuit on the exposed wiring bits, or linear size over a complete bounded fan-in Boolean basis. It has a polynomial-time separator **on this family**, even when those inputs are surrounded by arbitrary irrelevant bits at fixed positions. Thus no general polynomial-cost expansion of correct family circuits into these cube sums is possible. A route using the full promise would have to exploit correct behaviour on additional descriptions in an essential way. For example, one would need to turn every full separator of time $`T(N)`$ into a scalar representation of mass at most $`(N+T(N))^{O(1)}`$ on a hard family, with a proof that handles every allowed completion and all sharing. Parity already defeats an argument using just the behaviour on our family. There is no unrestricted circuit or time lower bound here.

## Comparison and coverage

The baseline [single-label proof](compare.md) and its review are the mathematical inputs to the signed estimates. [Göös et al., JACM 2024, v3 Theorem 7](https://arxiv.org/pdf/2205.02168v3#page=21) price a query formulation of search via degree and log unary size. [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) give the exact endpoint convention and a completeness theorem at some fixed locality. That external preprint does not supply a promise-preserving literal map for this calculation. Compare the independent [two-trace construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) for general labelled circuits. Here the map needs only parity and the price calculation depends on the printed bit projection.

I checked the shared program index for the switched chain and signed cube tests, the historical semantic index for signed subcubes, focused paper vectors for interpolation and Hitting, and offline academic titles for signed Hitting, locality and the TFNP paper. The historical graph reported staleness. I sampled references and citing records under arXiv 2205.02168 and both venue identifiers 10.1145/3663758 and 10.1109/FOCS54457.2022.00111, and checked the available records for arXiv 2612.37676 and 2612.13413. The S2AG CS snapshot of 10 November 2026 restricts citing years to 2020 onward, Crossref to arXiv is from July 2026 and local arXiv metadata runs through 25 December 2026. Neither recent preprint resolved to an S2AG corpus ID. OpenAlex updates were partial. I inspected the cited primary versions. Other editions, personal communications and priority remain unresolved. These comparisons are contextual, with no external complexity theorem needed for the projections.

## Replay and review boundary

Run from the repository root with Python 3.12 or newer and the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms
python3 -B "$d/repairs.py"
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/compare.md" "$d/promise.md" "$d/result.md"
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Prefix Wiring Mass
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```

Lean 4.19.0 prints only `propext`, `Classical.choice` and `Quot.sound` or subsets for the named declarations. See [the signed estimates](promise.md) for the exact coverage of [Mass.lean](Mass.lean). The test script exhausts the table projection and all parity dual masks through six bits, both 15-bit wiring instances, and single-bit neighbours of every path stage in the indicated larger cases. The small two-row control has eight blue, 144 red and 872 mixed inputs. The analytic bounds, partition, printed lengths, placement of names and applications of these lemmas are hand proofs. The new results await independent review.

A distinct next test is to require a separator to agree on the full locality-two promise while permitting parity gates at unit cost. Determine which, if any, of the support estimates still constrain such a representation before attempting a circuit transfer.
