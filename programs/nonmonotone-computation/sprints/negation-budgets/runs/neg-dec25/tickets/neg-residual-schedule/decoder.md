# Even a paid positive combination cannot restore the Hall tests

Keep [the board, test layers and parameters](panels.md). Put $`\delta=10^{-8}`$. Give a positive decoder free access to all original board bits and constants, with at most $`n^{\delta k}`$ binary AND and OR gates and at most $`n^{\delta k}`$ additional input bits of the following kind.

* Each additional bit is a **total increasing function** of the raw board. It may have an arbitrary exact Boolean circuit of size at most $`n^{\gamma k}`$ with $`2^q-1\le T/4`$ for its NOT count $q$.
* These caps are per function. They do not restrict the total number of NOTs across different functions. Their implementations can share wires, or one can duplicate them. A decoder can use any input many times.

**Claim.** No such decoder separates all permutations from the one-shape negatives for large $n$ with $`k\to\infty`$, $`k\le n^{1/16}`$. This also rules out a finite input-independent law of such decoders with success $`2/3`$ at every test point under the same per-draw caps. Here each additional bit in each draw must still be a total increasing function. The output is unrestricted away from the two layers, subject to the implementation. This gives a different extension from [the single-circuit statement](panels.md) where draws can be nonmonotone but the accuracy guarantee covers the whole cube.

In particular the decoder may use a table of different selected intervals, raw wires, positive guards, comparisons between counts and all their positive combinations. The lower bound permits choosing different input maps for every entry as long as the **composed** additional bit has the indicated implementation. It does not count a large positive preprocessing circuit as one free wire.

## Labels on additional inputs

Use the [reviewed closure rules](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#2-close-one-family-per-gate) at side $n$ and width $k$ for all decoder nodes. A family represents a permutation if it contains a partial matching of that permutation. For ordinary nodes use the zero convention of [the panel proof](panels.md#keeping-the-full-size-for-closure). For an additional bit $f$ start with all partial matchings $J$ of size at most $`k/8`$ satisfying

```math
\Pr[f(\pi)=1\mid J\subseteq\pi]\le n^{-2k}.
```

Insert supersets up to size $k$ and close as usual. Each generating record contributes unconditional positive error at most $`n^{-2k}`$. There are at most $`n^{k/3}`$ generators eventually by counting lists of at most $`k/8`$ cells. For $`G\le n^{2\delta k}`$ total decoder nodes including sources, the output representation probability under the uniform permutation is at most

```math
\Pr_\pi[\text{decoder rejects }\pi]+
G(n^{-7k}+n^{k/3-2k}).                                            \qquad (13)
```

This charges each additional bit once and needs no measure bound on its internal gates.

## What happens at a negative

For random uniform shores of sizes $`k,k-1`$, build the [reviewed trees](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#adaptive-paths-by-fixing-positions-first) at all decoder nodes, including the additional inputs. Use attempted-size cutoff $`l=\lceil 10^{-6} k\rceil`$, with $`D=2(l-1)\lt 2\cdot10^{-6} k`$. The proof of (5) in [the panel argument](panels.md#drawing-deficient-rows-from-a-smaller-set) with the full two shores gives total failure probability at most $`2G n^{-l/5}=o(1)`$, since $`18k^4/\sqrt n\le n^{-1/5}`$ eventually. This uses only closed labels.

For any one additional bit $f$, the probability that its value is zero on the negative and its successful tree has a nonmembership leaf is smaller than $`n^{-10^{-6}k}`$ eventually. Otherwise some **fixed** leaf record $P$ of size at most $D$ witnesses this event on a family of mass at least

```math
n^{-10^{-6}k-3D}\ge n^{-\gamma k},
```

using at most $`n^{3D}`$ possible records. Every member contains $P$ inside $`U\times V`$. Conditioning on this containment can only raise the mass of the family. Apply [the conditional zero claim (8)](spread.md) to this family. It gives a generator $J$ extending $P$ inside the shores of at least one member. At that member, the leaf recording $P$ asserted that **no** extension there belongs to the label. This contradicts the initial membership of $J$.

A union bound over the additional inputs shows that on all but $`o(1)`$ of the shores every zero additional input has only membership leaves. The ordinary steering argument now applies to each binary gate and raw input. It follows that on these shores rejection forces only membership leaves at the output.

## Compare the two distributions

If the decoder is exact, (13) makes its output label empty, since $`G(n^{-7k}+n^{k/3-2k})\lt n^{-k}`$ and any member alone would represent at least $`n^{-k}`$. This contradicts the last paragraph.

For any one draw, take a uniform matching on the sampled shores covering the smaller shore, then extend uniformly. Its unconditional law is uniform over permutations. On good shores with rejection, the chance of reaching a membership leaf at the output is at least $`1-D/(k-2D)`$ by the [dummy-column estimate](panels.md#the-comparison). Combine with (13) to get

```math
\Pr_H[\text{decoder rejects }H]-\Pr_\pi[\text{decoder rejects }\pi]
\le D/(k-2D)+o(1)\lt 1/3 .
```

All error bounds are uniform in the draw. A pointwise successful law requires a mean difference of at least $`1/3`$, impossible.

The individual zero labels use monotonicity of the computed additional functions, not a restriction on the syntax of their circuits beyond the gate and NOT budgets. Sequentially feeding such functions into another nonpositive circuit can increase the NOT count in its input cone. This proof requires the bound on the **entire** function supplied to the final positive decoder.
