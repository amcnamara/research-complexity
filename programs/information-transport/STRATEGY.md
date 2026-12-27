# Charge the physical operation

## Keep four quantities separate

| Quantity | Minimal witness | What can be reused? |
|---|---|---|
| Prefix memory | Two extendible prefixes with different sets of accepting suffixes | The same stored block can witness many cuts |
| Work-tape motion | A head crossing a specified tape boundary in a run | An unchanged cell may serve many input positions |
| Computation | Transition costs between represented states | A free lookup table can hide essentially the whole update |
| Output | A decision required by the task | A machine may postpone all observable work until the end |

First label each interval by input positions, work cells, entry and exit configurations and the time spent. When charging several events, either exhibit one run paying all of them or give a distributional inequality with the correct quantifiers. Different hard inputs at different boundaries do not yield a sum on one input.

## Priority order

Apply the [nondeterministic test](LITERATURE.md) first. A path argument valid unchanged for a machine that can guess the whole circuit must confront the cost of verifying that guess. Identify one indispensable use of deterministic agreement on common prefixes. Test it again with the same prefix and two different completions.

1. Reconstruct the strongest splicing competitor. What stops it from charging more than the entropy available from a local piece of a YES table? Is that limit a lemma, a choice of source or a limitation of a proposed proof?
2. Try a lower bound for changing the representation between adjacent intervals. Permit arbitrary coding, duplication, head position, temporary states and delayed decisions. Compare with an unlimited nonuniform trie on the same residuals. A successful argument must distinguish a physical transition from the name of its destination.
3. Import online or external-memory bounds only with a reduction that checks one final bit. Test a schedule with all requests known in advance and a schedule on which old state is repeatedly useful.
4. Compare all gains at very small fixed exponents. Report an exact ceiling even when the stronger lower bound fails.

The [published circuit comparison](../hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md) uses a special quadratic threshold and isolated messages. Use it to test forced recovery only after matching the threshold, constant accounting and absence of mixed access. A circuit gate is not a tape move.
