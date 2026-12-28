# One restriction for all prefix descriptions

I checked (7)–(10) in the [assigned proof](https://github.com/amcnamara/research-complexity/blob/24b928064313c9f8e30e5e94afe55a916f64afd0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md#reducing-the-first-tests-while-preserving-flexible-groups). Here $H$ denotes **depth** as in the question, $`b=H-1`$ denotes the number of stages, $`\ell=\log_2 P`$ and all logs are binary unless marked otherwise. The groups initially have separate variables, even between the ordinary permissions of a single copy. A parameter can label many ports. Repeated labels are a single variable throughout.

## Failure mode and simultaneous switching

An unbounded OR can read every copy. Choosing a small ordinary support for each query would assume a conclusion we need to prove. Using a restriction tailored to each branch could also lose different blocks on every branch. Instead consider the positive descriptions for **every** prefix together, after the common substitution into physical ports. This preserves height, and there are at most $`P^{D_0}`$ gates in total for a fixed $`D_0\ge\max(1,D)`$. Direct wires, constants and empty gates cause no difficulty. Put $`W=\lceil(D_0+10)\ell\rceil`$.

At each stage and in each group give the remaining variables weights proportional to

```math
 \theta^{\#*}2^{-|\#1-\#0|},\qquad
 \theta=1/Q,\quad Q=64\text{ initially and }64W\text{ thereafter}.
```

Only the assignments new to the stage enter these counts. Conditional on the previous stages, take the product over groups. Replacing a star by either bit multiplies the weight by at least $`Q/2`$. This holds sequentially in the same group too. In particular the estimate survives arbitrary imbalance among the already fixed bits of this stage. A hard constraint of exact balance could give the modified restriction mass zero.

For a width $u$ DNF, fix orders on terms and literals, remove contradictions and deduplicate literals. Complement a CNF first. Query all free variables of the first term still possible, stopping at term boundaries when a term is true or all are false. If the tree reaches depth $W$, take a fixed first such path through the end of its last queried term. Its length satisfies $`W\le r\le W+u-1`$. Fill each queried star by its satisfying value in the term that queried it. Per query record its position **within the original term**, its end-of-term indicator and its actual path answer. There are at most $`(4u)^r`$ records.

To test decodability, suppose a later fill also satisfies some earlier term. Before each queried term, all its predecessors had a fixed falsifier from the input restriction or from a previous answer. At the first step those falsifiers still hold. The first queried term is fully satisfied in the image because all its free literals were filled at once. Its recorded positions give the variables. Restore the **path values** there, remembering the variables. Now the same argument applies to the next step. Only at the end undo every change to stars. Thus a collision between distinct starting restrictions is impossible. This checks a point that fails for a decoder which restores stars as it goes.

At fixed length sum the image weights for each record separately. Normalization cancels. The probability of the bad tree is at most

```math
 \sum_{r=W}^{W+u-1}(8u/Q)^r\le 2\cdot8^{-W}.
```

Use $`u=1`$ at the bottom, including arbitrary fan-in AND by complementation. Subsequently use $`u=W`$. A child already reduced gives a DNF of accepting paths or a CNF excluding rejecting paths. Use the former for an OR parent and the latter for AND. Leaves or lower trees still qualify after further restrictions. The bound counts one bad event per **description gate**, regardless of the length of its path expansion. Summing conditional first-failure bounds over heights and all descriptions costs at most $`2bP^{D_0}8^{-W}=o(1)`$. At height $H$ leave the last DNF or CNF unqueried. A shallower output already has such a representation. The literals may be signed.

## Survival by a different estimate

The normalization in (9) works. Under the unpenalized product law, the chance of a star is $`\theta/(2+\theta)\ge\theta/3`$. Conditional on the star set, a central layer of the fair fixed bits has probability at least $`1/(N+1)`$ for $N$ positions, and penalty at least one half. This gives the stated denominator. The usual half-mean tail and the maximum penalty on the excessive imbalance event give (9).

As a separate check I derived bounds without the factor $`2(N+1)`$. Fix all coordinates except one at this stage. Relative to the mass of the star the two fills have weights $`Q/2,Q/2`$ when the others balance and $`2Q,Q/2`$ in some order otherwise. Hence the conditional star probability is at least $`1/(1+5Q/2)\ge1/(3Q)`$. This holds whatever the statuses of the other coordinates.

Write $S$ for the star count and put $`d=3Q`$. Charge one per star and two per fixed bit, **multiplying** the charges. Averaging the last factor given all the other coordinates bounds it by $`2-1/d`$. The other factors are unchanged. Iterating gives

```math
 \mathbb E\,2^{N-S}\le(2-1/d)^N,\qquad
 \Pr[S\le t]\le 2^t(1-1/(2d))^N.
```

Take $`t=\lfloor N/(6Q)\rfloor`$. Since $`\ln 2\lt3/4`$, the bound is at most $`\exp(-N/(24Q))`$.

In [Survival.lean](Survival.lean), multiply weights by $`(2Q)^N`$ to get natural numbers. Rotate each coordinate through the three symbols. The permutation leaves the other charges unchanged. Each orbit has masses $`a,b',c`$ with star first and $`2(b'+c)\le5Qa`$. The theorem `scaled_site` checks the local weighted inequality. Theorems `moment` and `lower_tail` sum over permutations and prove the finite integral inequalities from the local ratio, stability and product bound on the bad set. Instantiation of these hypotheses for the law and the exponential estimate are the hand steps above.

Conditional on a star set, for the remaining $m$ bits a layer at $r$ ones weighs $`\binom mr2^{-|2r-m|}`$. A central layer gives at least half the maximal binomial coefficient. At each positive imbalance magnitude there are at most two layers. For integer $`a\ge0`$, summing the geometric series for magnitudes above $a$ gives conditional probability at most $`4\cdot2^{-a}`$. This bound is uniform in the star set.

## Paying for all groups

Use the next odd size at least $`C_2 W^{b-1} a`$, with $`a=\lceil C_1\log\ell\rceil`$ for ordinary groups and $`a=\lceil C_1\ell\rceil`$ for bypasses. Rounding only increases the sufficient size. With at least $`N/(6Q)`$ sites surviving each stage, the last count is at least $`C_2 a/384^b`$. Every required input $`N/Q`$ at an intermediate stage is at least six times this lower bound. Thus $`C_2=384^b(b+4)`$ suffices for the last count to exceed $`ba`$ and for every exponential to be at most $`2^{-a}`$. The total absolute imbalance is at most $`ba`$ by the triangle inequality on success. Both majority values are available by tying all stars to that bit. Under the independent estimate above the probability of any failure for a group is at most $`5b\,2^{-a}`$. For instance $`C_1=10`$ suffices eventually for $`\ell^{-5}`$ and $`P^{-4}`$, respectively. For (9) one can instead take $`C_1`$ larger depending on $H$.

Sample every stage even on switching failure. Among $`M\le P`$ copies all bypasses succeed except with probability at most $`P^{-3}`$. With $`O(\ell)`$ ordinary groups per copy, the expected number of damaged copies is $`O(M\ell^{-4})`$. Markov bounds the probability of losing more than half. A union bound with switching leaves a common successful restriction. There is no conditional claim about group survival after conditioning on successful simplification.

Bypass every damaged copy, and complete its other groups arbitrarily. Otherwise a single forced infeasible system could make the conjunction constantly zero. Set all intact bypasses low and tie each surviving ordinary group to its own logical input. Width cannot grow under identification or constant substitution.

## The reached prefix

Begin on the product of the positive sets including the all-ones choice. Earlier NOT outputs are the complements of the fixed input bits. At a nonconstant next test select a true term for a DNF or a false clause for a CNF at **one** positive completion. Fix all the blocks it touches to that completion. A signed certificate still costs at most $W$ blocks and it persists. If constant on current positives, spend no blocks. Induction preserves that entire positive subproduct. This charges at most $`jW`$ blocks, once along the reached path. No changes are made to the physical circuit. Behavior on negatives outside this prefix is handled by [the guard](accounting.md).

[weighted.py](weighted.py) checks the restriction inequalities with exact integers for $`Q=64,128,576`$ through nine positions. It checks 250,959 sites, 162 cumulative star probabilities against the corresponding binomial bounds and 657 conditional imbalance estimates. On four sites with two group partitions it checks all distinct ordered pairs and the triples in one order of the 32 signed terms of width one or two, with $`W=2`$. Across 5,952 families there are 84,772 bad restrictions counted with their families and 258,856 witness paths including 26,112 overshoots. Collision search uses **every** qualifying path without the decoder. The program also tests a disabled copy with and without a bypass and a signed certificate for a positive function with an earlier test that changes on negatives. These finite tests are independent of the asymptotic argument.
