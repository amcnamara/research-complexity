# Which choices must work together?

Keep the binary work tape and timed rules of [the sampled experiment](paths.md). Use the same parameters $N$ and $`h=\lceil\log_2 M\rceil`$ throughout. Count bits in a common preparation once, and count private bits or individual guesses per history. Selection, where allowed, takes place outside the machine. The table pays for all steps on the selected paths, including reading any preparation or recording any choices.

For $`2\le M`$, $`h\le N^{1-\epsilon}`$ with fixed $`0\lt\epsilon\lt1`$, these are the orders attainable in strongly subquadratic time, with the lower bounds applying to every fixed power saving and the constructions achieving some fixed power saving. All constructions accept every word.

| Choice and success requirement for each fixed catalogue | Necessary and sufficient bits | Upper time |
| --- | --- | --- |
| A common start or common stream succeeds with probability at least $`0.99`$ | $`\Theta(h+\log N)`$ shared | $`O(N(1+h+\log N))`$ |
| One independent draw per word, joint success at least $`0.99`$ | $`\Theta(h)`$ per word | $`O(N(1+h+\log N))`$ |
| Separate guesses selected together knowing the catalogue, existence of a successful tuple | $`\Theta(\min\{h,\log N\})`$ per word | $`O(N(1+h)(1+\log N)^3)`$ |
| One predetermined path per word for all catalogues, or closure covering all paths | Impossible at this time | $`O(N^2/(1+\log N))`$ with no bits at the slower scale |

For example take $`h=\lfloor N^{1/3}\rfloor`$. Coordinated guesses can use logarithmically many bits per word, while independent draws need order $h$. When $M$ is fixed and at least two, a constant number of private bits per word suffices, while a common preparation needs order $`\log N`$ bits. For $`M=\Theta(N^\alpha)`$ with fixed $`\alpha\gt0`$ all three bit counts are logarithmic. A singleton needs no choices for this positive test.

## One public seed

Here public randomness means a single common preparation indexed by the seed, independent of $Y$, or the same stream of bits supplied in order to all paths. There are no additional private choices. In particular visibility of already sampled independent labels would not turn them into this experiment.

Use the field branch of [the private construction](paths.md) and give all paths one common $u$, with

```math
b_{\mathrm{pub}}=2h+\lceil\log_2 D\rceil+6,\qquad
D=\lceil N/(1+h+\lceil\log_2(N+1)\rceil)\rceil.
```

Take the field width large enough for this choice as in that proof. Each distinct pair now collides with probability at most $`(m-1)2^{-b_{\mathrm{pub}}}`$, since there is just **one** point. A union bound gives at most $`1/128`$ total failure probability. Equal choice bits across all histories are permitted. The scan argument used distinct **records**. One can supply the seed in the common header and copy it, or draw it in paid initial steps with the same stream. In either case the replay has that very seed. Some fixed seed also works for each catalogue if selection can consult it.

For the converse use the [public menu obstruction](../tape-window-local/menu.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`. Here are the quantitative probability and the adjustment for a common stream. Write

```math
n=N-h,\qquad B=\sqrt{T(1+\lceil\log_2 N\rceil)},\qquad
g=\left\lfloor\frac{n}{16CB}\right\rfloor,\qquad
A=\lfloor M/2\rfloor g.
```

Take $`B\le n/(32C)`$ with $C$ sufficiently large. For any $g$ seeds, find a pair under a specified prefix of $h$ bits that defeats every seed in the group. Use [the balanced records](necessity.md), counting just suffix advances for the part indices and the two projections. Keep all steps and a coin count in every port. The bound on the record size remains $`CB`$. This includes public streams with an adaptive draw schedule, because the hybrid keeps the same stream at every copied choice. For a fixed initial tape its contents are common for that seed. The large vector class on the suffix cube has size at least $`2^{15n/16}`$, and the union of the forbidden fibres for one word has size at most $`2g\,2^{3n/4}`$. The pair's hybrid keeps that prefix and differs from both words. The same proof works for smaller nonempty groups.

For a distribution on $R$ seeds group the $`\min\{A,R\}`$ heaviest seeds in groups of at most $g$. Give each group a distinct prefix and include just its two words there. Fill to $M$ words on unused prefixes, feasible since $`2^h\ge M`$. Now every grouped seed fails on this **one** catalogue. Its failure probability is at least $`\min\{1,A/R\}`$. Thus $`R\ge100A`$ for the stated success guarantee. With $b$ public fair bits this requires

```math
b\ge h+\log_2(n/B)-O(1).
```

Even an unrestricted selector of one public seed per catalogue requires $`R\gt A`$. In the stated sparse range and with any fixed power saving on time this gives the first row. The lower bound counts support size, allowing long common tapes indexed by short seeds.

## Whose guesses?

[Independent draws](necessity.md) can produce a repeat with substantial probability on a single adverse catalogue. A [selector of individual guesses](selection.md) may exploit a matching tailored to that catalogue. These quantifiers give the second and third rows. In both experiments only the chosen paths are supplied. The conclusions concern recorded choices as well as the input word.

In contrast, prescribe **any** one accepting path per word before knowing $Y$. This even permits an arbitrary function of the complete word, with no charge to find the path. Apply the one-index case of [the balanced proof](necessity.md) to that assignment. The recorded steps now determine the choices of a legitimate nondeterministic replay. They need not come from a single fixed stream because the choices themselves are part of the assembled history. The proof still forces an absent hybrid. This rules out a universal assignment, including a single lucky sample for the entire cube serving every catalogue.

Finally, if success must cover every tuple of accepting paths, one may simply fix the all-zero stream on each word. The same counterexample works even if **all** accepting histories of the catalogue words are offered simultaneously, since the assembly may use just those two paths and the new word is absent. This argument assumes a fixed table and common start for all catalogues at these parameters with an accepting path on every word, as required here. No lower bound against a machine built for one designated language follows. [The deterministic time match](../tape-window-local/blank.md) applies at the slower scale.
