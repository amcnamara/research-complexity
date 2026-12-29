# Two nested scales suffice for the rank tests

**PRIOR · compare · candidate, unreviewed.** Yes. For each fixed mask and mark, losing a whole center with probability $`\Theta(n2^{-s})`$ is compatible with **linear total versions**. This is the failure scale on every mask in the assigned promise, for every admissible incoming coarse sequence. An unusable center may lose all its leaves together. Count that loss once at the center level.

## Rank and probability results

Use $n$ columns, height at most $`Cn`$, true prefix spans $`W_i`$ of dimensions $`\rho_i`$, enlarged by the mark and incoming column. The common event $`G_R`$ requires onto through $`\max(0,\rho_i-R)`$ on each smaller space and injective through $`\rho_i+R`$ on each enlarged space. For the central promise $`n=2M`$, $`M=16P`$, $`h=g`$. Keep [all three global conditions, both mask constraints and both signs](transfer.md#the-fixed-problem-and-the-two-signs).

* [Exact transition](rank.md). Conditional on any sequence satisfying $`G_R`$, mix first on blocks of $`4R`$, then between their midpoints. At any $`1\le r\le R`$ a pair enlarged by $`\delta\le2`$ dimensions fails its $`G_r`$ test with probability at most $`(1+2^\delta)((1+2^{-R})2^{-r}+2^{-R})`$. The proof transports counts of nonzero relations and kernel vectors. The bound is sharp to first order for a single unextended space, even at equal scales.
* [Simultaneous chain](chain.md). For $`S=sz`$, $`s,z=n^{1/3+o(1)}`$ and final rank $`d=\Theta(n)`$, the chance of **any** smaller-space failure over all prefixes after the change from $S$ to $s$ is $`(1+o(1))d2^{-s}`$. Distinct witnesses inside one common block supply the matching lower bound. Adding the required enlarged spaces keeps the order $`\Theta(n2^{-s})`$. The upper estimates also work without a lower bound on $d$.
* [Two conditional levels](events.md). One random coarse sequence passes $`G_S`$ except with probability at most $`5(n+1)2^{-S}`$. At each surviving center, fresh leaf mixings at bandwidth $`8s`$, local lists and separating maps meet the fine conditions except with probability $`n^{-10}`$ per leaf. Even the optional families of ordered changes at both scales can satisfy their intermediate rank and label tests between all surviving leaves. This uses the center coordinates in a fine observation.
* [Deletion and fixing](deletion.md). With $`p_z=\Theta(z)`$ centers and $`p_s=\Theta(s)`$ leaves per center, discard first on center and local failures, then on additional failed sender paths after exposing all endpoints. Permit fewer than $k$ lost centers and fewer than $s$ lost leaves at each retained center. At $`k=z`$ the trial-certificate failure probability on the specified masks is

```math
                    2^{-S+z\log_2 n+O(z)} .
```

Thus $`O(n/S)`$ independent trials suffice for one choice of all constants with fewer than a sixteenth of the trials bad for **every** mask and mark. The survivor set can depend on the mask and mark in the proof. There are no input flags for it. With [constant redundancy](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/decoder.md) this is $`O(n)`$ leaves including amplification. The earlier [product decoder](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) gives $`n^{1+o(1)}`$. Allowing only constantly many unusable centers instead costs $`n^{4/3+o(1)}`$ versions for this particular certificate and exponential-error union bound. This is a restriction on that proof method, without a circuit lower bound.

## A matching worst-case count

[The deterministic threshold calculation](deterministic.md) uses the subsequently published [GUARD obstruction](https://github.com/amcnamara/research-complexity/blob/c3052d710fe46371bd665f554adde865e85bacf7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-outer-family/obstruction.md#simultaneous-choice-after-seeing-the-maps). Allow fewer than $k$ discarded centers, fewer than $a$ local leaf failures per retained center and fewer than $a$ additional sender losses. For $`1\le k\le z`$ and $`1\le a\le\lceil s/2\rceil`$ the optimal worst-case count for the stated certificate, including the $`G_{32u}`$ fine test with $`u=\lceil\log_2(n+2)\rceil`$, is

```math
           F=\Theta\left(\frac{n}{k\min(s,au)}\right).
```

The lower bound holds even for arbitrary fixed lists chosen together for the matrix. When $`a\ge\lceil s/u\rceil`$ the result needs no fine slack test. In particular the linear version count at $`k=z`$ in that range is optimal for constant redundancy and these rank tests. This lower statement charges version occurrences and says nothing about a circuit that answers correctly despite a failed certificate.

## Consequence and next decision

[The physical accounting](transfer.md#the-missing-lemma) isolates the missing lemma. Establish simultaneous replies about the same requested vector across centers, using a record of length $`O(s+S/s+n/S)`$ and amortized renewal costs per leaf at most $`ns^2`$ at period $s$ and $`nsS`$ at period $S$, before a uniform $`2^{Bg+o(\log n)}`$ factor. Here $B$ is a fixed constant. This includes reliability under discarded intermediates. Rank and label separation alone do not supply the right sides or the requested values. Independent coarse changes can read a window of length order $S$.

With those charges and the stated positive scan invariant the total would be $`n^{10/3}2^{Bg+o(\log n)}`$. At $`B=1`$ this would save $`1/6`$ in degree over the stronger [existing candidate](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/uniform.md) at equal width. No such gate improvement is established here. The [published local renewal](transfer.md#fit-to-the-published-local-renewal) fits the surviving populations here. The next test is whether a single coarse renewal can pay the $`nsS`$ charge for **all names** together and preserve the subrecord guarantee in erroneous slots.

At the literal $`P^8`$ both full closures already have one decision with $`\ell-\log_2 g+O(1)`$ NOTs for every growing $`16\le g\le\ell=\log_2 P`$. The [price comparison](transfer.md#scaling-at-fixed-polynomial-degrees) includes the complete supplier in each of the $`O(D^2)`$ calls with $`D=1+\lfloor P/g\rfloor`$, and the separate direct transfer. The direct upper endpoint $`\ell-\log_2\ell+O(1)`$ holds at every degree above $`15/4`$ by checked sharing and above $`7/2`$ by the cited candidates. The new gate premise would suffice above $`10/3`$. The three lower premises and the graph are unchanged. [Prior work and search coverage](sources.md) are separate from the validity claim.

## Replay and coverage

From the repository root, use Lean 4.19.0 with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nested-ranks
for file in profiles flags deletions
do
    python3 -B "$d/$file.py"
done
node graph/github_math.cjs "$d"/*.md
(
    export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
    cd lean
    for file in Slacks Witness Discard Thresholds
    do
        "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
    done
)
```

The finite controls check 1,704 one-block moment pairs, 1,145 joint tests on two-stage rank profiles, 36 adverse grid controls, exact flag counts through block length 144, endpoint-dependent deletion probabilities, 1,280 local flag cases and 2,560 two-level replies. These are finite comparisons, independent of the asymptotic deductions.

The Lean checks cover rank-count inequalities and interpolation, the union lower bound from the first two moments, conditioning across deletion passes, threshold loss, rounding and the cost comparison from the stated terminal obstruction. Of the twelve reported declarations, `half_threshold` and `scale` use `propext` and `Quot.sound`. The other ten additionally use `Classical.choice`. The group actions, witness probabilities, asymptotic estimates, circuit hypotheses and physical transfers are written arguments. None of these tests constitutes independent review.
