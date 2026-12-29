# Counting the names that a failed verification path must cover

Use [the fixed-colour dimension and budgets](thresholds.md) and put $`M=2^a`$. At **any** read budget $`p=\lfloor r/\ell\rfloor\lt d`$, the following bound applies to adaptive choices of every position and label.

```math
2^{q+p}\lfloor L^2/3\rfloor\ \ge\ M^2 .
```

In particular $`q\ge2(a-\log_2 L)-p+\log_2 3`$. At the earlier last-bit budget $`r=\ell d-1`$, the integer bound gives $`q\ge d+1`$ and strengthens to $`d+3`$ when $L$ is a power of two. For $L=1$ no number of calls suffices. The estimate improves the previous adaptive coefficient $0.7202$ to one. It does not by itself attain the fixed-position coefficient two.

## Latent triple

Simulate the printed reads by direct digit probes. For each of the $`M^3`$ ordered triples of role words, follow the deterministic tree giving the true raw digits and the **majority of the three values** on each label. Always answer negatively on attempts, including final candidates. A tag distinguishes equal raw words in different roles. Stop at the budgets or the first halt. If a tree is undefined off legal histories, truncate there. This charges at most $q+p$ binary branchings. The proposed attempts on each path are fixed, because all their answers are negative.

A path assigned to a latent triple must try at least **two** of that triple's three full names. If none were tried, the triple itself would realize failure. If just one was tried, change that role to any untried word consistent with the digit reads. This is possible because the digit fiber has at least $`2^{a-p}\gt L`$ members. Every label had at least two witnesses in the latent triple, hence still has one. Its entire majority rule on full-vertex functions, including repeats and unqueried questions, is a legal rule on the new input. All partial suffixes can be completed to the requisite parities. The new input therefore realizes every failure along that path. In particular the history used in this contradiction could never leave the legal domain prematurely. The latent triple is a counting device. The actual rule on a witnessing print need not be its majority.

At a leaf write $`u,v,w`$ for the distinct attempts in the respective roles of the chosen colour. Then $`u+v+w\le L`$. The number of latent triples meeting the two-hit condition is at most

```math
M(uv+uw+vw)-2uvw\le M\lfloor L^2/3\rfloor,
```

by counting the three possible pairs, correcting the triple overlap, and using the sum of squared differences of $`u,v,w`$. There are at most $`2^{q+p}`$ leaves. Dividing the resulting inequality by $M$ proves the claim.

One can retain the actual direct read profile. If a path reads $`p_i`$ distinct private digits in role $i$, replace the first expression by

```math
M(uv\,2^{-p_3}+uw\,2^{-p_2}+vw\,2^{-p_1})-2uvw .
```

For the clocks any fewer than $n$ distinct digit positions are independent under a fixed parity, as required here. This refinement discounts only the role outside a captured pair.

## An adaptive bound when the division of reads is limited

Suppose every path can complete at most $`h_i\lt d`$ suffixes in role $i$. The three caps are fixed before the input. Which positions are inspected, their order, repeated partial reads, all setup and testing, and all label functions may still depend on preceding answers. Then

```math
q\ge3d-2-\sum_{i=1}^3 h_i .
```

Maintain one independent pool of possible words per role. Give each role $`d-1-h_i`$ fresh labels to answer by a majority on that pool. For a direct digit read keep its majority half and return that value. Repeated labels keep the earlier answer. If the combined fresh-label capacity suffices, each pool has shrunk by at most $`d-1`$ factors of two and has more than $L$ possible words. Choose an untested one in each, and complete the physical addresses. Every recorded label still has its assigned witness. This contradicts success.

In particular a fixed division of $p=d-1$ reads gives $`q\ge2d-1`$, even for adaptively selected positions within each role. More generally if the sum of the three worst-case counts is at most $`p+o(d)`$, the leading lower bound is still two. Any improvement by a fixed fraction would have to change the division of the budget across histories by a linear amount.

## Verification

[Slices.lean](Slices.lean) proves three steps. `missedSlice` gives an untried tuple of a single colour when both slices have enough words per role. `spare` proves the majority value is witnessed outside any specified role. `restore` constructs a triple in the same digit fibers missing the entire list and supporting the very same total majority rule when at most one role was hit. Its list lemma is from [the earlier tree proof](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/Witness.lean). Lean 4.19.0 reports only `propext` for `spare`, and `propext`, `Classical.choice` and `Quot.sound` for the other two. The graph, digit-fiber counts, transcript replay, leaf count and role-cap argument are hand deductions.

From the repository root run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Slices.lean")
python3 -B -Werror "$d/check.py"
```

[check.py](check.py) checks 6,048 direct fibers of the parity slice, the direct threshold for every distribution of the final $d$ digits and every list size below the role size through dimension eight, and 298 lists in the two-hit count. These are author checks only.

The majority response has precedents in [Chung, Graham and Leighton, 2001, p. 23](https://fanchung.ucsd.edu/ron/papers/01_06_guessing_long.pdf#page=23). Here a charge for each directly observed digit and restoration of one role after those observations are needed.
