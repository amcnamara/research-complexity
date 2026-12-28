# Fixing all pair tests before asking for a reply

Supervisor · 28 December 2026 · [decision](../../../../../OBLIGATIONS.md) · conditional hand argument

**A separate Boolean test at each position suffices in one round** on a subinterval of the parameters of [DECIDE's word experiment](https://github.com/amcnamara/research-complexity/blob/15624545e3cc5cad8fed4061cdc3e41e57635cd7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/clock.md). The returning bit of a clean residual cell is an OR of conjunctions of two distinct positive labels. Pay the extra address of the two-round version and a deterministic preprocessing cost $`2^{O(N^\kappa\log N)}`$. The preprocessing needs no source probabilities. This improves the round count under that charge. The number of distinct table descriptions may grow. The conclusion is conditional on the simultaneous gap procedure and the stated ingredient bounds, all still subject to review.

## Inputs and cost model

Use $`N=2^n`$ labels with an unknown support $S$ of size at most $`d=\lfloor N^\kappa\rfloor`$. At each of $`W=8N`$ positions ask up to $`m=2^{\lceil\sigma n\rceil}`$ questions. Up to $`E\le A W^{1-\gamma}`$ unknown positions can have arbitrary answers in every cell for a fixed finite $A$. The same positions cover every table tested. Require the exact support, with no free intermediate labels.

Retain the [singleton tests, equation (4), and the residual pools, equation (6)](https://github.com/amcnamara/research-complexity/blob/15624545e3cc5cad8fed4061cdc3e41e57635cd7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/protocol.md). For each of $h$ indexed maps let $`Y_g`$ be the labels of $S$ sharing a bucket with a different member of $S$. Singleton signatures use half the cells. For each bit, ask both sides of a bucket and repeat at more than $`2E`$ distinct positions. A bucket with two different members lights both sides of some bit. The singleton answers recover $`S\setminus Y_g`$ for every $g$. Thus a still hidden member belongs to every $`Y_g`$.

The other half gives $`w=qR`$ trials, indexed by a point of a field of prime order $q$ and a sweep among $R$ sweeps. In one trial each label belongs to exactly one pool. The base-$q$ digits of a label are coefficients of its polynomial of degree below $D$, where $`q^D\ge N`$. Pools group equal values at the trial point. Two distinct labels share at most $`DR`$ pools over all trials. With $`M=m/2`$ residual tables, put $`b=\lceil q/M\rceil`$ and $`R=\lfloor W/(qb)\rfloor`$. Bucket $y$ in trial $t$ uses position $`tb+\lfloor y/M\rfloor`$ and column $`y\bmod M`$, counting from zero. Each label votes at $w$ different positions. Assume $`w\ge8E`$.

Use the following two bounds, uniformly over supports. The first follows from the [map construction, (20)–(21)](https://github.com/amcnamara/research-complexity/blob/15624545e3cc5cad8fed4061cdc3e41e57635cd7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md). The second is the extra slack for this argument.

```math
32 D\sum_g |Y_g|\le hq,\qquad d\log_2 N=o(w).
```

## Choosing all maps

Choose one map $`g_t`$ per trial, shared across its buckets. For pool $P$ its Boolean question is whether $`P\cap Y_{g_t}`$ is nonempty. Equivalently, some member of $S$ in the pool has a different partner in $S$ in the same map bucket. The partner can be outside the pool.

Consider every constraint $`i=(S,x)`$ with $`x\notin S`$. Let $`A_{it}`$ be the set of maps that make the pool of $x$ positive at trial $t$, and put $`p_{it}=|A_{it}|/h`$. Sum first by map, then by the possible member sharing a pool with $x$. The agreement bound gives

```math
\sum_t p_{it}\le\frac{DR}{h}\sum_g |Y_g|\le\frac{w}{32}.
```

Initially choose maps independently and uniformly across trials. If $`B_i`$ counts positives on the trials of $x$ before any errors, linearity across constraints and independence within one constraint give

```math
\mathbb E\sum_i2^{B_i}
 =\sum_i\prod_t(1+p_{it})
 \le N(d+1)N^d\exp(w/32)
 \lt 2^{w/4}
```

eventually. The last step uses the second bound above and $`1/32\lt(\log 2)/4`$ with natural logarithm.

Fix maps in trial order. After a prefix, each constraint contributes two to the power of its hits so far times the product over its remaining trials. Choose the least map minimizing the sum after this step. The average over maps gives the previous sum, since a hit doubles a summand. Hence the chosen sum never increases. After the last trial every outsider has fewer than $`w/4`$ clean positives. Even adding $E$ arbitrary votes leaves a strict negative majority. Every still hidden member forces all $w$ positives and keeps a strict positive majority. Union of the positive majorities with the singleton labels recovers $S$.

All possible supports enter this calculation before any replies. Generate them in increasing size and lexicographic order. For each candidate map recompute the sum by streaming over the constraints. Products, hit counts, accumulated sums and the common denominator $`h^w`$ require polynomially many bits in $N$. There are polynomially many trials, candidates and incidence operations per constraint under the parameters below. The displayed deterministic cost follows, with polynomial space for this preprocessing. The minimizer depends only on the public parameters. A single best map for the actual unknown support is never requested.

## A nonempty range at literal cost

Use [DECIDE's parameter choices](https://github.com/amcnamara/research-complexity/blob/15624545e3cc5cad8fed4061cdc3e41e57635cd7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md) with

```math
 \frac{12}{25}\lt\gamma\lt\frac12,\quad
 \sigma=\frac18,\quad L=24,\quad a=\frac3{125},\quad u=\frac{13}{25},
 \quad \kappa=\frac{2813}{5000},\quad v=\frac{2811}{5000}.
```

Here $`h=2^{\lceil an\rceil}`$, $`q=\Theta(N^v)`$ and $`D=\lceil 1/v\rceil`$. In (15)–(16) we have $`\kappa+\kappa/L-a\lt v\lt(1+\sigma)/2`$. In particular $`q^2=o(MW)`$ and $`w\ge MW/(4q)`$ eventually. The margin $`1+\sigma-v-\kappa=1/5000`$ pays the simultaneous search. The gain over the [fixed disjunction exponent](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md) is $`\kappa-(1+\sigma)/2=1/10000`$ at the same number of cells per position.

For the [literal procedure, (22)–(29)](https://github.com/amcnamara/research-complexity/blob/15624545e3cc5cad8fed4061cdc3e41e57635cd7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/clock.md) take $`\eta=1/2`$, $`\xi=1/8`$, $`\beta=1/32`$. The label at length $`N+x`$ is high for word fraction at least two thirds, low for fraction at most one third, using the inclusive deadline $`2^{\lfloor(1+\xi)\log_2(N+x+1)\rfloor}`$ and literal source length at most $`\beta n`$. Assume the stated deterministic simultaneous promise procedure with deadline exponent $`1+\eta`$ for its short tables. The input length for position $z$ is $`W+z`$. For each residual query include the map index in the table and ignore the word's map field. Even raw source bits fit the cited loader since $`\sigma+\beta+a\lt2\eta/5`$. The mapping from position and column to a tested table is fixed before the first reply. It uses at most $`m/2+(m/2)h`$ possible table descriptions per source, with at most $`mW`$ actual calls. A common exception set across the eligible tables is essential to the accounting.

Use the same seed for both label tests. By (25), outside probability $`1/12`$ all amplified labels agree with the exact support, so each specified Boolean question has word fraction at most $`1/12`$ or at least $`11/12`$ according to its answer. This is a union over labels. No branch needs to inspect the list of possible supports. Map selection happened in the outer procedure. The fixed-map branch time is bounded by (28) and the total outer time including all calls and the new search is $`2^{O(N)}`$. The construction supplies neither the assumed procedure nor a lower bound on arbitrary computation. The smaller description count of the word-indexed experiment remains a separate advantage.

## Checks and limits

[PairSchedule.lean](PairSchedule.lean) checks the one-step choice after clearing denominators and the final outsider majority from the fourth power of the sum. [pair_schedule.py](pair_schedule.py) verifies the parameter slack and exact choices. In a small experiment with eight maps all maps join one common pair, and each joins one separate additional pair. Each constant choice fails the residual majority for some support. The fixed sequence uses each map 24 times and succeeds for all 988 supports of size at most three on 18 labels, including 17 with a hidden member. It checks 15,046 residual votes against worst-direction changes and a second array of 65 varying constraints. This finite case uses the initial product inequality directly. It tests the selection and majority steps independently of the asymptotic field construction.

Run from the checkout root with the prebuilt Mathlib packages.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$d/pair_schedule.py"
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j2 --stdin) < "$d/PairSchedule.lean"
```

The selection uses the ordinary method of conditional expectations. The external map credit in the parent is to Guruswami, Umans and Vadhan, Theorem 3.3 and Remark 3.4. The placement, amplification, literal table and scheduling deductions require their own checks. Priority and independent review remain open.
