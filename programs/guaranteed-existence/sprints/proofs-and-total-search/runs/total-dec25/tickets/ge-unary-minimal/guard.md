# A minimally unsatisfiable formula with all three short proofs

**Candidate for the simulation obligation.** Both questions have affirmative answers under the [certificate ledger](../../../../../../STRATEGY.md). Start with the explicit [simultaneous family](../ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740`. For $`n\ge32`$ the construction below gives a deletion-minimal unsatisfiable CNF with $`N=\Theta(n^3)`$ variables, $`\Theta(n^3)`$ clauses, width at most ten and the following costs on that same formula.

| Proof | Width or degree | Cost |
| --- | --- | --- |
| Resolution | At most ten | $`O(n^3)`$ steps |
| Unary Sherali–Adams | At most 14 | $`O(n^3)`$ units including slack |
| Binary integer Nullstellensatz | At most 14 | $`O(n^3)`$ terms and $`O(n^4)`$ bits |
| Unary Nullstellensatz | Arbitrary | Minimum $`2^{\Theta(n)}`$ units |

All input clauses are necessary. Thus each sound refutation by the listed systems must use at least $`\Omega(n^3)`$ input sources. In particular the two formerly quadratic upper bounds now have the optimal order in number of lines or units, counting input uses. The construction and the three short proofs are computable in polynomial time. Input writing costs $`O(n^3\log n)`$ bits.

More precisely, for $`q=\lfloor2n/3\rfloor`$, every real identity with support $S$ and absolute weight sum $L$ still satisfies the simultaneous family's bound

```math
S\ge(4/3)^q\qquad\text{or}\qquad L\ge 2^{n-q}/3. \qquad (1)
```

Consequently even polynomial real support requires an exponentially large coefficient. For integers $`L\ge S`$, and expansion of the binary upper bound into units supplies the matching exponential upper bound. These conclusions use the candidate at the cited revision including its signed product test on all three components. The reduction here is independent of how that test works.

## Bare violations and the model

On any minimally unsatisfiable CNF each clause has an assignment violating just that clause. Evaluation there forces its coefficient in a bare identity to be one, after collection. Thus over the reals a bare identity exists exactly when the violations partition the cube. In that case it already has a unary proof with one unit per clause. This is precisely the unsatisfiable hitting condition of [Filmus et al., v2, Definitions 2.1 and 2.3](https://arxiv.org/pdf/2302.06241v2#page=12). A Hitting refutation may instead partition by refinements. Any such partition would be a unary proof, so (1) also lower bounds its size here.

Allow a term to multiply a violation by any conjunction of literals. The private assignment then fixes only the sum of coefficients of the refinements containing it. Below a constant number of extra literals suffices to recover the whole simultaneous gap. Work pointwise on all Boolean assignments with twins and no proof extensions. Drop conflicts, collapse repeated literals and merge equal cubes, keeping any eligible source. Degree includes the violation. Binary length pays for signed coefficients and all source and literal names. Unary mass counts absolute multiplicities. Allow a nonnegative sum $J$ of cubes on the right in the Sherali–Adams calculation.

## Two switches

Take any unsatisfiable list of $`m\ge2`$ nonempty clauses of width at most $w$, each on distinct variables. The list may contain repetitions. Write $`R_i`$ for the product of literals specifying the violation of clause $i$. Use new bits $a,b,h$ and $`g_i,y_i`$ for $`1\le i\le m`$. Use $`y_{m+1}=\bar y_1`$ as an abbreviation. Define

```math
D_i^+=y_i\bar y_{i+1},\quad D_i^-=\bar y_i y_{i+1},
\qquad s_i=(y_1-\bar y_1)(D_i^+-D_i^-).
```

The endpoints differ, so some jump occurs. On every word, including words with many jumps,

```math
\sum_i s_i=(2y_1-1)\sum_i(y_i-y_{i+1})=(2y_1-1)^2=1. \qquad (2)
```

Forbid the following cubes, one clause per cube. The symbols $e$ and $f$ each independently range over the two signs, with $`x^+=x`$ and $`x^-=\bar x`$ for bits.

| Name | Violation | Indices |
| --- | --- | --- |
| Both off | $`\bar a\bar b`$ | Once |
| Main | $`a g_i R_i`$ | Each $i$ |
| Test | $`a\bar b g_i\bar r`$ | Each literal $r$ of $`R_i`$ |
| Selection | $`a D_i^e\bar g_i`$ | Each $i,e$ |
| Equality requirement | $`b g_i^f h^{-f}`$ | Each $i,f$ |
| Selected disagreement requirement | $`\bar a b D_i^e g_i^f h^f`$ | Each $i,e,f$ |

This uses $2m+3$ new bits and $`1+9m+\sum_i |R_i|`$ clauses, of width at most $`\max(w+2,6)`$, where $`|R_i|`$ counts literals.

Consider the four values of $(a,b)$. At $00$ the first clause fails. At $10$ any jump forces its guard on and the tests then force the corresponding main violation. At $01$ equality to the center $h$ conflicts with a selected disagreement. At $11$ all guards equal the center and a jump forces it on, leaving the original contradiction.

**Private witnesses.** A unique jump of either orientation at any $i$ is realized by a constant prefix through $i$ and its complement thereafter. At $00$ only the first clause fails. At $10$ choose the unique jump at $i$. With all guards zero this isolates the selection clause. With just $`g_i=1`$ set the old bits to realize $`R_i`$ to isolate the main, or flip exactly the designated literal of that pattern to isolate its test. At $01$ use the chosen unique jump, take all guards equal to $h$ and set the common value to isolate either forbidden selected agreement. Flipping just $`g_i`$ instead isolates the required orientation of an equality failure. These witnesses cover every clause, including both signs on the last edge. They also show why equalities used in the $11$ proof are essential even if the input has many disjoint unsatisfiable subfamilies.

**Projection.** Set all new bits to one. Every non-main clause is satisfied identically. Each main violation becomes its old violation. A competing term with arbitrary additional tests becomes zero or one old refined violation. Thus support, absolute mass and degree cannot increase under restriction and merging, and integrality survives. This proves the transfer of (1) for every degree. In search terms, the all-ones filling is fixed before seeing the answer. Any returned violated clause on that filling names an old violation directly.

## The signed proof on every input

Write the old identity as $`\sum_t c_t W_t=1+J`$ with source $i(t)$ for each $`W_t`$. For Nullstellensatz use $J=0$. Form a single list by summing four expressions. Expand each $`s_i`$ into at most four signed cubes of width at most three by (2). No promise that any auxiliary equation holds is used.

1. Use $`\bar a\bar b`$ itself.
2. At $01$ use $`\bar a b\sum_i s_i`$ times the partition into the four values of $`(g_i,h)`$ inside each summand. The two unequal values extend equality failures. The two equal values extend the selected agreement violations.
3. At $10$ use $`a\bar b\sum_i s_i(\bar g_i+g_i)`$. The first part extends selection failures. Partition each second part into $`R_i`$ and the first mismatch with $`R_i`$ in a fixed order. This costs $`1+|R_i|`$ terms, each extending a main or a test.
4. At $11$ use the following expression, with $i=i(t)$ in the second sum.

```math
ab\left[
 \sum_i s_i(\bar g_i+g_i\bar h-\bar g_i h)
 +\sum_t c_t W_t(g_i+\bar g_i h-g_i\bar h)
\right]. \qquad (3)
```

In the first sum the parenthesis equals $`\bar h`$, with selection or equality failures as sources. In the second it equals $h$, with main or equality failures as sources. Hence (3) equals $`ab(\bar h+h(1+J))`$. Adding all branches yields exactly $1+abhJ$. The gated slack is still conical. If violation weights must be nonnegative in Sherali–Adams, move negative terms to the slack side, charging each unit once.

For old degree $d$ including any slack, the new degree is at most $`\max(7,w+6,d+4)`$. Each old left term costs at most three terms with the same absolute coefficient. Each slack term costs one. The other terms use $`O(m+\sum_i |R_i|)`$ units. These are also time bounds in list operations for bounded width and degree. One can keep binary coefficients unmerged or collect with at most a logarithmic increase in bit length per coefficient. For the cited input use $`w,d\le8`$, old binary coefficients of $O(n)$ bits and absolute mass $`O(n^3 2^n)`$ before collection. This gives the table. For formal twins, expand barred variables as complements with the corresponding complement-axiom multiples retained. Each consistent upper term of degree at most $D$ uses fewer than $`2^D`$ side occurrences and has no repeated variable. The resulting ordinary multilinear identity is formal by uniqueness. This charges a constant factor at the upper degree only. For unrestricted competing proofs the Boolean and complement axioms vanish on evaluation.

## Resolution

Work under a fixed switch pair, temporarily allowing weakening. At $10$, resolve each main with its tests to derive $`\bar g_i`$ and then forbid both jumps at every step by selection. At $01$, resolve the two selected agreement prohibitions for a fixed jump with the equality clauses. This excludes each value of $h$ conditional on that jump, then excludes the jump. At $11$, the selection and equality clauses imply $h$ conditional on each jump. Refuting the absence of all jumps now gives $h$, then every $`g_i`$, then the original clauses and their refutation. To exclude a jump-free word propagate $`y_1`$ and its opposite separately through the two implications on each adjacent pair. The last value is $`\bar y_1`$, giving both contrary units. Carry $h$ as a disjunct in the $11$ calculation. These chains have width at most three including that disjunct. At $00$ the empty clause is immediate.

Lift each restricted derivation by adding the two literals excluding its switch pair, then resolve the four conclusions. With initial refutation width $W$ and length $T$ this uses width at most $`\max(W+2,w+2,6)`$ and $`O(T+m+\sum_i |R_i|)`$ steps. Weakening can be removed by retaining subclauses and skipping a resolution if a pivot disappears. For the cited input $`W\le6`$ and $`T=O(n^2)`$.

## Checks and limits

[Guard.lean](Guard.lean) proves (2) for arbitrary lists, the two local Boolean decompositions, the weighted list correction and the final equality with slack. The printed dependencies are `propext` and `Quot.sound` for the selector and final equality, `propext` for the list correction and none for `offCenter` or `opposite`. [guard.py](guard.py) checks every private witness, the projection and each term's source. It compares multilinear expansions and enumerates all assignments in examples with two through five old clauses, up to 65,536 assignments, testing binary weights above $`2^{80}`$ and positive slack separately. A six-clause example includes a duplicated source and signed refinements. Run from this directory.

```sh
python3 -B guard.py
file="$PWD/Guard.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The general source checks, private assignments, Resolution derivation, costs and lower-bound transfer are hand arguments. No independent review of this construction is claimed. The [four-occurrence construction](../ge-unary-three/four.md) at `3196cb25c9e761a94437950b8a624065cbcce549` obtains exact regularity by adding clauses that have a common satisfying completion for either old value. Such clauses could be deleted here. The current construction instead uses shared switches of high occurrence. It addresses the [Göös et al. v3, §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10) comparison on deletion-minimal inputs. [Braulov, Filmus and Smal, v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) report a qualitative separation by personal communication. The present reduction needs the explicit resource bounds of the cited simultaneous family. Priority remains unresolved.
