# Checks of the criterion and the overlapping triple

[Lower bound](converse.md) · [Protocol](construction.md) · [Exact replay](check.py) · [Lean inequalities](BlockCharge.lean)

## Small transforms

Enumerate ordered tuples of distinct nonzero columns and require their subset sums to give the entire binary cube. For each answer error $e$, the script tests all nonempty physical subsets for a change of loss. To find the largest disjoint family within a set of available coordinates, try each included block that changes loss, remove it and add one to the best value on the remainder. The empty family gives zero. Average this count with integer masses $`2^{g-|e|}`$ over denominator $`3^g`$.

Separately the script counts all single flips that preserve loss under the same masses and compares each fraction with (7). It evaluates the lower and upper coefficients in (8) and the stronger forecast obtained by adding all individual discounts, $`2(1-\sum_j\beta_j(1/3)/g)`$.

| Size | Invertible matrices | Upper below two | Bounds coincide | Lower rules out adding discounts |
|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 0 |
| 2 | 6 | 4 | 6 | 0 |
| 3 | 168 | 144 | 96 | 72 |
| 4 | 20,160 | 18,816 | 6,720 | 9,984 |

The last three columns are overlapping counts. These checks concern the formulas. They do not optimize the original protocols by enumeration. In the [frozen triple](prediction.md) the exact lower, upper and additive coefficients are $`14/9,46/27,38/27`$ respectively.

## A finite budget under the original contract

For $`(a,b,c)\mapsto(a,a\oplus b,b\oplus c)`$ measure $`(b,c)`$ first. In the notation of (9), $`u=(u_b,u_c)`$ represents their reconstruction errors relative to the estimates, and $v$ is the physical first-bit error. The table gives joint masses as integers under a common denominator in each column.

| $u$ | Masses for $`v=0,1`$ at $`p=1/3`$, over 27 | Masses at $`p=5/16`$, over 4,096 | Read first bit |
|---|---|---|---|
| `00` | 8, 2 | 1,331, 275 | yes |
| `01` | 4, 1 | 605, 125 | yes |
| `10` | 2, 2 | 275, 275 | no |
| `11` | 4, 4 | 605, 605 | no |

Take $`n=4096`$, $`m=3n`$, $`\eta=1/20`$. Use the second set of masses as exact counts, so no type rounding is needed. The tied rows leave 1,760 first bits unmeasured. Each omitted first bit is fair by translation. The expected number of errors in the comparison word on **each** answer type is $`5n/16`$.

The script evaluates the exact multinomial and binomial hit probabilities for the two lists. In each case it uses $`\lceil(3n+1)/z\rceil`$ entries at hit probability $z$ as in the construction. The first and second indices need 516 and 817 bits. Their sum of 1,333 fits the cap of 1,618. To check the floor by integers use $`R+1/20=103/60-\log_2 3`$ and the bit length of $`3^{60m}`$. This certifies the list sizes by the union bound. The script does not materialize those lists.

For this finite example choose vote threshold five and allow $`11N=115808`$ total reads for $`N=3n-1760=10528`$ selected bits. The error of each uncapped measurement is $`1/244`$. Imagine drawing the entire budget of independent correctness signs, even those unused on early completion. If unfinished at the cutoff, their sum is below $`5N`$ since every completed bit contributes at most five and the current vote gap is smaller. The sum has mean $`11N/2`$ and variance $`33N/4`$. Chebyshev gives timeout probability at most $`33/N`$. The cyclic shift is exactly uniform with twelve public fair bits, and the physical translation needs $m$ more. The pointwise error for this finite protocol is at most

```math
5/16+3/244+33/N=210599/642208\lt1/3 .
```

The constants here are chosen for a finite check. The asymptotic protocol uses (9) with its own slack and stopping threshold.

## Formal statements and replay

From the repository root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-groups
python3 -B "$ticket/check.py"
python3 -B "$ticket/formal.py"
```

The first uses only the Python standard library. The [Lean driver](formal.py) follows the [paired driver](https://github.com/amcnamara/research-complexity/blob/e8f125d1d0c22786460b53284892b51e3cc63e44/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-basis/formal.py) and checks project and built sibling `../math` toolchains and package revisions. The run used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with warnings as errors.

In namespace `GroupLoss`, `charge` proves the posterior estimate for any one permutation of errors with the specified likelihood bound and loss separation. `familyCharge` sums over an error-dependent choice of blocks, giving the conditional inequality used in (4). `packing` proves for a disjoint family and nonnegative log odds that for each $`r\gt0`$,

```math
|\mathcal F|(1+\ln r)
\le r\sum_{S\in\mathcal F}\exp(-L_S)+\sum_j\ell_j .
```

Average this last result with $`r=K/(A_g\gamma)`$ and apply (4) to obtain the cost bound of (5). All three `#print axioms` outputs listed only `propext`, `Classical.choice` and `Quot.sound`.

The posterior model, its identification with the permutation and likelihood hypotheses, the entropy and moment estimates, averaging, signed read calculation, construction and asymptotics are hand proofs. The checks are by the author. Independent review is pending.
