# Mean ambiguity survives a growing number of blocks

**Yes.** Under the stated projection cap and within-block moment symmetry, every pair of private position lists whose union always contains a known disagreement has linear mean total length. For any directional rectangle cover,

```math
L\mu_*=\Omega(N^2).
```

This uses the given row law to measure the mean. It also holds if the public column set omits a sufficiently small **constant** fraction, for example $`1/(1024C)`$, instead of an exponentially small fraction. The result is a candidate for the reuse obligation. No independent verdict is claimed.

## Model and cost

Take $`K=\lfloor\delta N\rfloor`$ and $`h=\lfloor\eta N\rfloor`$ for fixed $`0\lt\delta,\eta\lt1`$. A row law $`\nu`$ on sign words gives each pattern on $`j\le K`$ sites probability at most $`C2^{-j}`$ for a fixed $`C\ge1`$. Its sign moments through order $K$ are invariant under every permutation within each of $`o(N)`$ blocks. Alice's allowed inputs are all supported words. Bob gets an independent uniform word with $h$ uniformly located stars, conditioned on belonging to the public set $B$. A label is a coordinate and the sign on the row. That sign must be absent on the column. A star offers both signs.

The cover must be correct on every pair. $L$ is its rectangle count and $`\mu_*`$ is the expected number of **different** labels among the matching rectangles, with each label counted at most once even across overlapping copies. The two private lists in the stronger criterion may use arbitrary local computation on the respective inputs. Their union must contain a known disagreement but need not identify any particular matching copy.

## Proof guide

1. [Erasure coupling](channel.md). Erase first at a lower independent rate, then spend part of the remaining budget changing the coupling of the visible counts within each block. The first stage controls high sign degree. In the second stage, pairs of typical counts can be re-paired freely because the expected count of each known sign drops by a linear amount. On atypical pairs, connected support gives an exponential bound on the normalized matrix entries by the method of types.
2. [Trimming estimate](transfer.md). The count channel contracts centered functions exponentially in block length. For small collections of blocks apply the projection cap to a random union of whole blocks. For large collections multiply the contractions. This keeps the auxiliary output density bounded in two-norm on the symmetric submeasure, even with a growing number of blocks. Move the square of the projected error back to the actual row law by the moment identities. Every product remaining after small constant losses still has constant signed mass. Every directional rectangle has exponentially small signed mass.
3. [Lists, covers and actual wires](lists.md). Short lists on both retained sides would give too small a partition by sending just those lists and their symbols. Thus a constant fraction of inputs on at least one side must have lists of linear length. Marking the cheaper side separately within each label converts the list bound to the cover bound. For a monotone binary circuit, use one rectangle for each input wire common to separately chosen proofs. With $g$ gates the conclusion is $`g\mu_{\rm wire}=\Omega(N^2)`$ for distinct labels counted after intersecting the wire sets. Intersecting the sets of source vertices instead can add matches.
4. [Failure of the direct norm bound](contrast.md). In a growing-block example satisfying the same cap, a polynomial of the surviving signs on **each** mask has squared-norm ratio at least $`\exp(\Omega(\sqrt N))`$ at any fixed positive linear degree cutoff. Even a vanishing column loss can destroy a constant signed margin for the flat kernel. A middle slice on half the positions prevents any pairwise-uniform law on the support. This obstructs a method and is consistent with the new lower bound.

## Dependence on the number of blocks

The proof gives a little more room than the stated asymptotic hypothesis. For fixed $`\delta,\eta`$, it works whenever the number of blocks is at most $`\rho N`$ for a sufficiently small constant $`\rho\gt0`$. Fix the erasure rates, $`\tau,n_*,a_0`$ as in [the transfer proof](transfer.md) first. Take $`\rho n_*\lt\delta/8`$ and

```math
\rho\ln(1+1/\rho)
\lt\min\left(\delta^2/16,\ a_0\delta/4,\ -\tau\ln(1-p)/2\right).
```

Indeed $`Q=\prod_j(n_j+1)`$ has log at most $`N\rho\ln(1+1/\rho)`$, and the small blocks still occupy at most $`K/4`$ positions for large $N$. This makes each of $`M Q e^{-K^2/(4N)}`$, $`Qe^{-a_0K/2}`$ and $`Q(1-p)^{d+1}`$ exponentially small with $M$ as in (9). These are all the losses involving $Q$. No claim is made for an arbitrary linear number of singleton blocks.

## Receiving decision and scope

The supervisor suggested spending erasure slack on the trimming problem and testing whether even subexponential signed mass could be retained. The working choice was to change the auxiliary erasures and compare the projected failure probability. The argument achieves constant mass. It keeps the original input distribution for all stated costs.

SYNTH's [bounded-block result](https://github.com/amcnamara/research-complexity/blob/2cae18dc100fa240dd64a5212165c7b6a0f8dcab/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-comparison/physical.md) supplies the comparison, and its [orbit bounds](https://github.com/amcnamara/research-complexity/blob/7816419be568dc73e3548180d1a8a353ef882147/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-comparison/comparison.md) are used in the proof. The earlier [label-to-list conversion](https://github.com/amcnamara/research-complexity/blob/3f43759cd3e9d1570f22db493886a18b62ac1db9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion/labels.md) needs no change. The new step here is the retained-product estimate for growing blocks, together with the test separating it from a constant surviving norm.

The first missing implication for the cap alone is a replacement for the use of block symmetry in the squared-error comparison. Existence of a different witness with good projections need not bound the original expected ambiguity. An unrestricted conclusion on graph size would additionally require control of overlap for the graph under study. The result imposes costs on sharing and does not exclude all polynomial circuits.

See [checks and attribution](checks.md) for formal coverage, exact finite tests, source comparisons and their limits.
