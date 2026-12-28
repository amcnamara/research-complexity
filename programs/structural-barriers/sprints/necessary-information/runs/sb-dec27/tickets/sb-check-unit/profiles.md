# Checking the polynomial row count by a minimum cover

This is a **post-disclosure** test of the counting step in the [pinned rate argument](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/rate.md). The [pre-disclosure test](independent.md) used a path and the Ramsey recurrence. Here the question is whether the exceptional answer classes alone suffice, including ties and the possible absence of a row realizing all the default answers.

Let $S$ be a finite set of distinct Boolean functions on a finite question set $Q$. Suppose its complete binary test trees have depth at most $d$, and any identity submatrix after column flips has size at most $`M\ge1`$. Then

```math
|S|\le(2M)^d.
```

[Profiles.lean](Profiles.lean) proves this implication as `UnitProfiles.profile_bound`. Its predicate `reaches` allows questions to depend on earlier answers. Its predicate `StarBound` tests any set of columns $T$ with a chosen bit $`b(z)`$ at each question. A witness for $`z\in T`$ must agree with $b$ on precisely that one question of $T$. Witnesses for distinct questions are automatically distinct, since on one of those questions they disagree. These are exactly the rows of an identity after flips. A bit assignment on $T$ extends arbitrarily to $Q$.

**Induction.** At depth zero no question separates two rows. Otherwise put $`B=(2M)^{d-1}`$. For each question $z$, one answer class fails to reach depth $d$ since otherwise attaching both trees at $z$ reaches depth $`d+1`$. Choose that answer as $`b(z)`$. The induction hypothesis applies to its class $`S_z`$ since taking fewer rows cannot enlarge an identity. Thus $`|S_z|\le B`$.

**Cover test.** All rows in $S$ except possibly the function $`z\mapsto 1-b(z)`$ belong to at least one of these classes. Choose a minimum number of questions $T$ whose classes together with that single function cover $S$. Deleting any $`z\in T`$ uncovers a row. That row lies in $`S_z`$ and in no other selected class. It witnesses $z$ in `StarBound`. Hence $`|T|\le M`$, and

```math
|S|\le 1+\sum_{z\in T}|S_z|\le 1+MB\le 2MB.
```

This also handles empty $Q$, empty classes, tied choices and a missing default row. The minimum cover is used for counting only.

For the pinned application take $`d=8`$ and $`M=\lfloor 1/((3-\sqrt{2})(E-e))\rfloor`$ where $`0\le e\lt E=(3+\sqrt{2})/14`$. The depth and identity hypotheses come from the two communication tests. Neither test is assumed to reveal a question to the supplier. This file formalizes the implication from those hypotheses to the count. The connection to the protocol is a mathematical deduction.

Run `sh verify.sh` in this directory. The printed dependencies for `zero_depth`, `cover_bound` and `profile_bound` are `propext`, `Classical.choice` and `Quot.sound`. The build uses the same Lean and Mathlib versions as the [earlier tests](comparison.md).
