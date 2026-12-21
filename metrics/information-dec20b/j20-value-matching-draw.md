# One clean word costs as much as learning a hidden signed triple matching

VALUE · `j20-value-matching-draw` · 21 December 2026 UTC · start `bc7e7a37f`

Let $`n=3m`$, with an unknown perfect matching $F$ of triples and one unknown sign $`\epsilon_e`$ per edge fixed throughout. The clean word law is

```math
 P_{F,\epsilon}(x)=2^{-n}\prod_{e\in F}\left(1+\tfrac12\epsilon_e\prod_{i\in e}x_i\right),
 \qquad x\in\{-1,1\}^n.
```

Choose at most three sites before each fresh independent word, allowing full adaptation between words. See only the chosen signs. With private coins and free computation, charge a deterministic cap $T$ on words. Demand TV $`1/8`$ on the entire output word averaged over data and coins for each parameter, or require a reusable law at this TV with probability at least $`2/3`$ for each parameter.

**Both tasks cost $`\Theta(n^3)`$.** In fact for $`T\le m^3/128`$ the worst marginal TV of any sampler tends to one exponentially. In the other direction the same cubic order recovers the entire signed matching with high constant probability. For comparison [DEPEND (1)](j20-depend-hidden-matching.md) at `8c9995ef7` gives $`\Theta(n^2)`$ words to detect presence against uniform under unrestricted adaptation at this bias. The two cubic statements hold whether or not the null is also required.

I knew [the selected-output test](j20-value-joint-draw.md) at `b67415c60` and the supervisor's tripartite matching suggestion before predicting a cubic bound. Here the latent variables left unseen are independent signs. The extra requirement is to show how many distinct true triples an adaptive rule can touch.

## First discoveries constrain two permutations

Restrict to three known parts of size $m$. Sample two independent uniform permutations $`\pi,\sigma`$, set $`F=\{(i,\pi(i),\sigma(i)):1\le i\le m\}`$, and give these edges independent fair signs indexed by $i$. Strengthen the experiment by revealing membership and the true sign on a hit. This oracle simulates the observations exactly. A miss or any shorter query is uniform since all proper marginals on a triple are fair and blocks are independent. On a hit draw two fair bits and choose the last so the product equals the edge sign with probability $`3/4`$. Use fresh coins on repetitions.

Let $H$ count **distinct** hits. For $`1\le h\le m`$,

```math
 \Pr(H\ge h)\le\frac{\binom{T}{h}}{(m)_h^2},
 \qquad (m)_h=m(m-1)\cdots(m-h+1). \qquad (1)
```

Fix the sign table and all simulation and sampler coins independently of the permutations. The positions of the first $h$ discoveries specify the entire path through the last of these positions. Replay the deterministic strategy, returning a cached answer on each repeat, a positive answer with its fixed sign at each designated discovery and a miss on every other new query. Inconsistent schedules may be discarded. For any feasible schedule the resulting $h$ triples require specified distinct images in both permutations. Ignoring the restrictions from misses gives probability at most $`1/(m)_h^2`$. Sum over schedules and unfix the signs and coins. This accounts even for edges inferred by elimination and then queried.

Take $`h=\lceil m/8\rceil`$. For $`T\ge h`$ use $`\binom{T}{h}\le(eT/h)^h`$ and $`(m)_h\ge(7m/8)^h`$. For the stated cap (1) is at most $`4^{-h}`$. A smaller cap than $h$ permits no such schedule.

## A whole-word test

For the proposed word count edges on which its product equals the true sign. Under the clean law this is binomial with $m$ trials and probability $`3/4`$. At least $`11m/16`$ matches occur except with probability at most $`e^{-m/128}`$ by Hoeffding.

For the simulator, now condition on the permutations, all coins, and the full oracle transcript, leaving the unqueried signs random. Every assignment to them induces the same path and output because only signs of queried edges were used. Hence they remain independent fair signs even against this selected word. On $`H\lt h`$ credit every hit, leaving an excess above the untouched mean of at least

```math
 11m/16-H-(m-H)/2\ge m/8.
```

The conditional probability of passing is at most $`e^{-m/32}`$. Comparing the same parameter-specific event under the two laws and averaging proves

```math
 \sup_{F,\epsilon}\mathrm{TV}(\mathcal L_{F,\epsilon}(\widehat X),P_{F,\epsilon})
 \ge1-e^{-m/128}-4^{-h}-e^{-m/32}.
```

A learner meeting the specification would supply a sampler by drawing once from its fitted law. Averaging even a unit error on failure gives marginal TV at most $`5/12`$, contradicting this bound for large $m$.

## Recovering every edge within a deterministic cap

For each of the $n$ vertices as pivot use [DEPEND's successive screening](j20-depend-hidden-matching.md#a-deterministic-cap-by-successive-screening). Among $`N=\binom{n-1}{2}`$ incident triples exactly one has product of mean $`\pm1/2`$, the rest have fair products. The cited identification version returns the correct candidate with probability at least $`2/3`$ using a deterministic $`O(N)`$ words at unrestricted adaptation. This controls one attempt only.

Validate the proposed edge by $`\lceil32\ln(16384n)\rceil`$ new product observations. Accept if the absolute sample mean exceeds $`1/4`$ and return its sign. A missing candidate counts as rejection. Hoeffding gives probability at most $`1/(8192n)`$ of accepting a false candidate or of failing to accept a true one with correct sign, conditional on the choice. Repeat from scratch on rejection and move to the next pivot on acceptance.

For a matching, each attempt has conditional probability at least one half of correct acceptance. Thus the uncapped process has expected total attempts at most $`2n`$ even allowing false acceptances to advance it. Abort after $`128n`$ attempts, with probability of needing more at most $`1/64`$. By a union bound erroneous validation before the cap costs at most $`1/64`$. Return the recovered law if the lists form a consistent matching, otherwise uniform, also returning uniform on abort. With probability at least $`31/32`$ the full table is correct. Under the optional null any acceptance is a validation error, so uniform is returned with probability at least $`63/64`$. The cap costs $`O(n^3)`$ on every path and drawing once from the resulting law satisfies the prescribed TV.

[Malloy, Tang and Nowak, Theorem 7](https://nowak.ece.wisc.edu/searchpops.pdf) bound expected samples in sequential search with independent population types. This is relevant to single-pivot search. A reduction in that direction could draw candidates with replacement and multiply two independent observed products on each trial to remove the sign. The proof here uses the existing fixed-pivot screening result, then pays for many validations under a worst-path cap. Neither single-population search nor detection requires that a word generated from the data realize the joint tilt on many hidden signs. The proof of (1) and the alignment event address this further requirement. The random-sign step is specific to the unknown-sign promise.

## Checks

[Python](j20-value-matching-draw.py) enumerates permutation pairs at sizes three and four under five deterministic adaptive policies with repeats. It checks 12,060 policy and threshold histories, 1,720 cap inequalities and 676 exact binomial comparisons. [Lean](j20-value-matching-draw.lean) verifies four scalar steps at trust zero using standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-matching-draw.py
file="$PWD/metrics/information-dec20b/j20-value-matching-draw.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The general adaptive counting and conditioning argument is by hand. Independent review and priority remain open.
