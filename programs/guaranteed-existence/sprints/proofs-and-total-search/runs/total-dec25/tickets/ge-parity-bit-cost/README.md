# Separate pointer bits still require linear total cost

**Decision.** In the exact tagged relation, separate trees for the bits of a predecessor or successor cannot evade the linear bound once label length is charged. Write $`L=|W|`$ for the number of labels on $t$ sites. Each pointer **bit** may use $q$ rows and $a$ additional residuals. A single tree returning the entire answer at a reporting label may use $r$ rows and $`\ell`$ additional residuals. Each call has its own initial view. Put $`c=1/\log_2(4/3)`$. Then

```math
\log_2 L+q+a+r+\ell+1\ \ge\ \log_2 L+r+\ell+1\ \ge\ \frac{t}{1+c}.
```

The final constant is about 0.2933. The bound holds even if the graph can select its pointer names arbitrarily on each input. The [previous table comparison](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets) at `4f31bc47216ac094fa61529db4e689c61ef7fbdd` has three labels and constant pointers when $`q=a=\ell=0`$ and $`r=t`$. Hence the minimum charged sum has order $`\Theta(t)`$. That comparison allows a fixed table of $`3t\,2^N`$ bits for $N$ input bits and gives no efficient computation guarantee.

**Why the label count matters.** At least one nonroot label must report on every input. Consider each nonroot decoder as a fixed function on all inputs, without conditioning on that label being selected. Over uniform inputs, even an adaptive decoder has small probability of success with few observations. Thus a small family cannot cover all inputs. The [proof](proof.md) counts candidates just before their residuals become determined. It includes answers never queried and charges a shared initial tag only once. At 1,024 sites and $`2^{20}`$ labels, with 128 decoder row probes, [the finite inequality](controls.md) requires at least 249 additional residuals at the decoder.

**Effect of the transfer.** Concatenating the bit trees can lose a factor of the name length. [The receiving test](transfer.md) records where SYNTH's replay argument applies and why that loss can matter for bounded-width formulas. On this relation the terminal decoders alone already need a large covering family. [The prediction](prediction.md) preceded inspection of the SYNTH proof.

**Individual input probes.** If the decoder may also take $d$ individual input bits, the [mixed bound](raw.md) gives, for $`t\ge384`$,

```math
\log_2(L-1)+\ell+2+\frac25r+\frac{256}{5}\frac{d}{t}\ \ge\ \frac{39}{160}t.
```

In particular $`d=\Omega(t^2)`$ when the other three charges $`\log_2 L,r,\ell`$ are sublinear, even with the target vector free. A bit of a pointer name and an individual bit of the original input have different roles.

## Interface and certificate costs

The [exact model](proof.md#exact-encoding) uses independent binary rows. Each has $`m=2+6(t-1)`$ bits, giving $`N=tm`$. Label one is always a proper source with no predecessor. It cannot be returned as a defective root. Decode every other proper source and every proper sink on the same input. A decoder may return any valid tag. Neither the sign of imbalance nor the pointer logs are given. Computation and nonuniform data are unrestricted and fixed before seeing the input. All calls are deterministic and exact.

* With $`h=\lceil\log_2(L+1)\rceil`$, the explicit line has $`(2L-1)h`$ name bits including null codes. A bit tree is indexed by a label, direction and position. One can encode these in $`\lceil\log_2 L\rceil+1+\lceil\log_2 h\rceil`$ bits. There are $L$ fixed tags of $`3t`$ bits each. Every decoded answer has $`3t`$ bits. The logarithm of the name-array length is $`\log_2 L+O(\log\log(2L))`$.
* Each call receives $`2t`$ initial bits. Requesting a block row costs $`\lceil\log_2 t\rceil`$ address bits for $`m-2`$ reply bits, which with the initial view recover that row's target. A residual costs $`3t`$ address bits for $`2t`$ reply bits. A raw probe uses $`\lceil\log_2 N\rceil`$ address bits for one reply bit. Two control bits distinguish row, residual, raw probe and stop. All adaptive choices are determined within the call, including on unused branches. Count repetitions in the budgets.
* Per name bit the reply capacity is $`2t(1+a)+(m-2)q`$. In the original interface the decoder capacity is $`2t(1+\ell)+(m-2)r`$. Add $d$ if also paying for raw probes, and an additional $`2t`$ if explicitly providing the full target. Supplying the target is a strengthening for the mixed lower bound.
* Evaluating up to four complete pointers and one decoder at a nonroot label uses up to $`4h`$ bit outputs and one answer. Even if all initial replies are delivered separately, only three distinct initial tags are needed. Reuse those replies in an analysis of signed paths. In the original interface at most

```math
J=2t(3+4ha+\ell)+(m-2)(4hq+r)
```

reply bits branch on the joint path. The integer sum of nonroot imbalances is one. Each nonzero leaf gives one signed conjunction of at most $J$ observation literals, with both polarities allowed. It certifies its answer on every consistent completion. Distinct conjunctions, total absolute mass and largest coefficient after collection are bounded by $`M=(L-1)2^J`$. A coefficient needs at most $`2+\lceil\log_2(M+1)\rceil`$ bits. Given the explicit trees, unrolling costs $M$ times polynomial overhead in their size and the input and path lengths. A label, sign and padded reply string specify an occurrence. A residual bit may depend on $`1+3(t-1)`$ original bits. This observation degree has no automatic raw literal interpretation.

The existence predicate uses binary arithmetic, the directed balance uses signed integers and the [probability proof](proof.md#covering-all-inputs) uses a cover inequality. No positivity of the signed coefficients is assumed. No extension variables or dynamic inferences are needed. The lower bound avoids paying for unrolling and uses the label count as its explicit size parameter.

## Verification

From the repository root set `MATHLIB` to a built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with sibling dependency builds.

```sh
i=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-bit-cost
python3 -B "$i/check.py"
bash "$i/verify.sh"
node graph/github_math.cjs "$i"/*.md
node --test graph/test_markdown_math.cjs
```

The [replay](verify.sh) extracts 18 dependencies from the pinned mobile result at `eb4a39e6bbd1deb9cebe4b6dffb1bc2cf4c52cfd` and builds them with 13 new modules. The clean Lean 4.19.0 check passed. It uses `--trust=0` and treats warnings as errors. Printed axioms were confined to `propext`, `Classical.choice` and `Quot.sound`.

| Files | Scope checked |
|---|---|
| [Fresh](Fresh.lean), [Coset](Coset.lean), [Decoder](Decoder.lean) | Conditional probability, new coset union and induction on a single tree, with (4) written recursively |
| [Recenter](Recenter.lean), [Cover](Cover.lean) | Reindexing the initial residual on the same inputs, the separate count of distinct initial tags using the uniform upper bound per tag, and the final bound of (5) |
| [Names](Names.lean), [Price](Price.lean) | Actual three-bit rule, arbitrary pointer functions, mutual edges and real logarithmic inequalities (1) and (2) in `NameBits.numeric` and `NameBits.bit_cost` |
| [Neighborhood](Neighborhood.lean), [RawNodes](RawNodes.lean), [Mixed](Mixed.lean) | Hamming distance, number of spoiled rows, raw pair probes, and charging first appearances at arbitrary adaptive nodes |
| [MixedCover](MixedCover.lean), [Volume](Volume.lean), [RawPrice](RawPrice.lean) | Mixed cover (7) with the actual ball cardinality, its exponential bound, and (6) in `NameBits.raw_price` |

The original decoder is represented relative to its label's tag, so a paid observation of a direction gives the residual difference and an output direction specifies the answer relative to that tag. Lean permits unused diagonal coefficients in queried rows and zeros their arguments for residuals. A decoder can ignore this extra information. The root assumption is imbalance minus one. In the mixed theorem $W$ indexes the covering family of nonroot labels and $n$ counts **all** residuals including the initial one, so $`n=\ell+1`$. A raw query can receive both coefficient bits of one column of a block row. The target is free there. The embeddings into these stronger models, the exact probability for a specified initial support, rank compression, the information ledger and the transfer comparison are hand arguments. The [finite checks](controls.md) are separate.

## A further check on the transfer

The separate [SYNTH width comparison](../ge-synth-pointer-bits/width.md#general-upper-and-lower-tests) at `ad22606d54e6ab33601a9e61b3446b3e5fbfcdf2`, equation (6) there, counts the union of outputs over all decoder leaves. It also reports a width-three separation on a different clause family. The leaf count directly transfers to our relation **if only binary probes are available and no initial residual is free**. On the restriction $`B=0`$, all $`2^t`$ supports of the nonzero words of an answer are forced by different targets. A fixed answer covers only its own support. With binary depth $g$ this gives $`(L-1)2^g\ge2^t`$. With the free initial residual, that observation alone distinguishes all the targets on this restriction. Counting binary leaves no longer bounds the number of outputs by the same expression. Our main estimate instead uses the full input space and measures success before selecting a reporting label. I use only the leaf count from the width comparison, with no independent verdict on its separation.

## Prior comparisons and next decision

The [transfer record](transfer.md#why-the-bounded-width-comparison-differs) compares [Göös et al., v3](https://arxiv.org/pdf/2205.02168v3#page=13) ([JACM](https://doi.org/10.1145/3663758)) with the two interpretations of a pointer. [Sun, Woodruff, Yang and Zhang, v2, 7 November 2019, §1](https://arxiv.org/pdf/1906.05736v2#page=2) ([journal](https://doi.org/10.1145/3470566)) study adaptive matrix-vector products. In a call with initial view $`R(w)`$, $`R(z)=R(w)+B(z+w)`$ and $`Bu=R(w+u)+R(w)`$, so each extra residual corresponds to one right product. A block row reveals two coordinate left products with known diagonal entries. Arbitrary left products are outside the model. The fixed tag must satisfy all sites on the same input, with the decoder permitted to return any such tag. Neither literature comparison supplies a proof premise.

On 26 December 2026 UTC I searched the shared local, program, public and Lean indexes with available semantic matches and checked primary papers under decision trees, End-of-Line, adaptive matrix-vector queries, bit probes and total search. Reference and citation queries covered arXiv 2205.02168 and 1906.05736, the two linked journal identifiers and conference identifiers 10.1109/FOCS54457.2022.00111, 10.4230/LIPIcs.ITCS.2023.30 and 10.4230/LIPIcs.ICALP.2019.94. The partial index reported S2AG CS of 10 November 2026, Crossref to arXiv of July 2026 and arXiv metadata through 25 December. Some vectors were stale. The matrix reference lists were empty and its ICALP identifier had no local match. **Priority and independent verification are open.**

**Remaining implication.** The result concerns this specified decoding interface and label charge. The argument requires the complete answer at a leaf of one tree. Giving each of the $`3t`$ answer bits a separate tree would remove that premise. A distinct next decision is whether any linear obstruction survives that change, starting with few labels and no additional residuals. The current bound implies no unrestricted proof simulation, communication bound or ordinary class separation.
