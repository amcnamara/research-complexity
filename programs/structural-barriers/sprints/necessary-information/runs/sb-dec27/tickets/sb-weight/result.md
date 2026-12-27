# Handback · the weight of an exact chain

**Candidate universal upper bound.** For finite alphabets with nonempty legal domain $`P(x,z)\land Q(y,z)`$, exact Boolean output and separate deterministic codes of lengths $`a\ge0`$ and $`b\ge1`$, let $w$ be the minimum total fractional rectangle weight of $P$ at unit coverage. Put $`k=\lceil\sqrt w\rceil`$. One private chain can use

```math
p=a+bk,\qquad q=a+38bk\le a+76b\sqrt w.
```

These are fixed lengths in bits. The reader sees only the observer's message and $z$. The public codebooks and local computation are free. See the [proof](proof.md) and [comparison with the lower bound, controls and prior work](comparison.md).

**Why it works.** Assign each question to its first legal representative in a public list. Every set of questions reaching $h$ blocks uses at least $h$ units of rectangle weight. A public test input can partition the suppliers by their separate labels. In each branch the questions that rule out all those labels disappear. Split when the resulting weight reduction pays for the branch identifiers. When no split pays, the same inequalities control how often the observer can face questions with very few good labels. For large $b$ the observer lists exceptions to a default answer rule. For small $b$ a public set of tables suffices. The proof of existence samples a threshold and a fallback label together for each block. Fixing the tables in advance gives exact deterministic messages.

**Decision on the [cover obligation](../../../../../../OBLIGATIONS.md).** The [earlier family](../sb-cover/proof.md) forces order $`b\sqrt w`$ for growing $b$ even at $a=0$. The [review of that family](../sb-check-cover/review.md) covers the lower example. The upper result here would match its scale. It retains the prescribed observation order. No general conclusion about changing the order, allowing error, or charging for computation follows.

## Evidence and review target

The hand proof at `d9d29c73ec2231f1949c6ab9392b6ed6eec24c52` has SHA-256 `2016d288949ef40666b5228eb6ae23047ccaeca1ba7898c1e5b59d86971d36af`. The proof uses no incidence classification or external coding theorem. Independent review and priority remain open.

| Evidence | Checked scope |
|---|---|
| [Charge.lean](Charge.lean) · `89287bb199a4dc74cb5bc867ffdd3a335aaa8ec3` | `WeightCharge.charge` counts arbitrary ordered witness pairs with each later question missed by all earlier representatives. Remaining weight plus the number of witnesses is bounded by the original weight. `retained` keeps every index incident to a surviving supplier under the split's common failure condition. |
| [Leaf.lean](Leaf.lean) · `a906b1644548b7b9c110a8b620f38d76114adc0c` | `WeightLeaf.mean` proves the first inequality of (3) for one selected question per block. Pick a minimum correct mass, adding a dummy question admitting all labels for empty blocks. `tail` proves the potential inequality behind (4) from the terminal inequalities for one part and singleton complements, a working label per block, normalized nonnegative masses and an antitone potential equal to one at zero. |
| [check.py](check.py) · `895420b5809f7d937b66d1bd9a3eb15fedf25267` | Finite calculations of the charge, terminal profile probabilities and actual messages for a factored promise. |

Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound` on all four declarations. The construction of the tree and ordered witnesses, leaf count, specialization of the potential, entropy and logarithm estimates, probability argument, profile count and bit accounting remain hand proofs.

## Adverse tests

* All 511 nonempty three-by-three relations, with a nonuniform fractional cover per relation, all supplier orders and subsets of active questions, gave 20,244 checks of the charge and retained incidences.
* For $`(b,k)=(1,4),(2,8)`$ take all ordered pairs of templates, each with one or two distinct nonempty correct-label sets with nonempty intersection. Repeat each template $`k/b`$ times. Of 25 and 9,025 profiles, respectively 17 and 5,429 were terminal. The script integrates the shared threshold exactly with rational arithmetic on each of these. A separate case at $`b=2,k=256`$ uses rational bounds on a real weight and gives a nonempty tail in (4) for $`h=1,2,3`$.
* For $`b=2,k=128`$ index labels from zero. In 64 blocks the correct sets are $`\{0,2\}`$ and $`\{1,2\}`$. In the remaining $`128^2-64`$ blocks the only question admits $`\{0,1\}`$. Sampling just one label per block from $`\pi`$ succeeds with probability below $`2^{-16320}`$, since label two is necessary on each exceptional block. The threshold construction succeeds with probability at least $`2^{-193}`$. This tests the difference between a label that works everywhere in a block and the correct mass for each question.
* For 16 coordinates each supporting the unequal pairs on four symbols, weight 48 suffices using rectangles with individual weights $`1/1000`$ and $`499/1000`$. It is optimal because each coordinate has 12 pairs, a rectangle covers at most four different symbol pairs there and it cannot serve two coordinates. Two separate first-code values and a gate in $Q$ exercise header forwarding and the observer promise. The replay checks 10,752 legal triples for each of $`b=1,3,6`$. The terminal cells respectively retain four, two and one coordinates.

## Replay

From the repository root with the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weight
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for source in Charge Leaf; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$source.lean" || exit 1
 done)
```

**Next decision for the supervisor.** Request a separate review of the universal statement at the proof revision above before treating the envelope as established. No change to the integer bound or the lower example is needed.
