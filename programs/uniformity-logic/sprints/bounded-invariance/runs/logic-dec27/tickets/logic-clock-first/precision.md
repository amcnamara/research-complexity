# When an early positive query can be repaired by changing time

CLOCK · [inspection conventions](inspection.md) · candidate

Suppose a weak compilation is given. At a finite first accepting time $t$, let $q$ be the **least** $n$ with $`F(n)\ge a`$, where $a$ is the first word length. Then $`0\le q\le t`$. No algorithm for $q$ is implied. The inclusive requirement is exactly $q=t$ on each nonempty source, in addition to emptiness equivalence.

Here is a quantitative refinement of the question. Let $h$ be any fixed nonnegative integer function computable in polynomial time with unary input and output. No monotonicity is required. Put

```math
 L(t)=\lceil\log_2(t+2)\rceil,\quad b(j)=\min(j,h(j)),\quad g(x)=\max_{1\le j\le x} b(j).
```

Write $`W_h`$ for existence of a weak compiler satisfying at each finite $t$

```math
 0\le t-q\le\left\lfloor\frac{t+1}{2^{b(L(t))}}\right\rfloor. \qquad (1)
```

This measures error in the **source bound**, independently of how sharply the compiler increases its unary output. Zero precision is just $W$. Full precision $`h(j)=j`$ gives $B$, since $`t+1\lt 2^{L(t)}`$.

**Sufficient condition.** If $`g(x)=\Omega(x)`$, then $`W_h\Rightarrow B`$, ordinarily and at every common charged oracle. This needs no computable degree bound on the unary program. It even permits $h$ to be zero away from powers of two, provided $`h(2^i)=2^i`$. We prove the statement by giving a new fixed blank machine and reusing its compiled verifier.

## Assigning times

Choose an effective integer $`C\ge8`$ large enough as below. For each original time $u$ choose the first $j$ for which $`b(j)\ge4L(u)+C`$. The running maximum condition gives $`j=O(L(u)+C)`$. The search needs no constant from that bound. For this choice set

```math
 r=\lfloor b(j)/2\rfloor,\qquad
 \Delta=2^{j-1-r},\qquad
 S(u)+1=2^{j-1}+(u+1)\Delta.
```

Then $`u+1\lt 2^r`$, so $`L(S(u))=j`$. The chosen $j$ is nondecreasing in $u$. Earlier times assigned this same $j$ have the same $`\Delta`$ and are at least $`\Delta`$ earlier on the new clock. For an earlier time with smaller $j$ its encoded numeral is below $`2^{j-1}`$, giving at least the same spacing. Thus for every $`v\lt u`$,

```math
 S(v)+\Delta\le S(u),\qquad
 \frac{S(u)+1}{2^{b(j)}}\lt 2^{j-b(j)}\le\Delta .
```

Apply $`W_h`$ to the machine realizing the times $`S(u)`$ below. If $t$ is the first original hit, the new first hit is $`S(t)`$. Its translated positive threshold lies strictly above every $`S(v)`$ for $`v\lt t`$ and at most $`S(t)`$. Therefore the one map $`n\mapsto F(S(n))`$ preserves every inclusive answer, also for $`t=0`$. Empty sources stay empty. The map is strictly increasing. Computing the integer $j$ by successive unary evaluations, writing $`1^{S(n)}`$ and running the given unary program including its output cost polynomial time per fixed description because $`j=O_M(L(n))`$.

## Realizing the times on blank tapes

Use the [residue timer](../logic-clock-sparse/return.md#fitting-exactly-the-desired-number-of-ticks) at `b6bd08867afb3cbeffed825704259571133157b7`. A finite build chooses $`d\ge2`$ and $`0\le e\lt14`$. The total duration is $`s=14d+7+e`$ with $`7d+3`$ timed ticks in the drain and restore, followed by the $e$ stays. These choices give all times from 35 uniquely. No acceptance occurs during setup or on an infinite build. A copy of $d$ in binary and the finite residue are available at the start of the timed phase.

From this data compute $`s+1`$ and its bit length $j$. Test that the lower $`j-1`$ bits give a positive multiple of the indicated $`\Delta`$, recover $`u+1`$ by shifting, and check the rule for the first qualifying $j$ by scanning all indices through $j$. If $`b(j)\lt2`$ reject before forming the shift. Test the entire numeral. Simulate $M$ for exactly $u$ steps on fresh tapes, requiring a legal accepting stop at that time. Respect earlier forced halts. A zero-step accept is tested directly. Latch success and issue it only on the final timer transition. Invalid guesses or timeouts reject. The simulator uses genuine oracle actions, with at most one per tick, when present. No packing or parallel batch of query writes is needed.

For valid candidates conversion and checking cost a fixed polynomial in $`j+1`$ and $`C+1`$. Simulate each joint step directly with a binary step counter at polynomial cost in $`j+1`$ per step. This yields a majorant $`K(j+1)^{d_0}(u+1)`$ for suitable fixed constants, where the exponent is denoted $`d_0`$ and $`C\le j`$ on valid candidates. To make the constants independent of the eventual $C$, feed its binary representation as a fixed prefix written at the start of the timed phase and use a fixed checking procedure. The procedure for $h$ and one bound on it can be fixed once for this theorem. We have $`u+1\le 2^{j/4}`$, whereas $`7d+3\ge(s-14)/2`$ and $`s\ge2^{j-1}-1`$. Choose $C$ effectively so all $`j\ge C`$ give $`s\ge35`$ and strict simulation slack. For instance after bounding the polynomial by $`2^{j/4}`$ by the ratio of consecutive values, the product is at most $`2^{j/2}`$. This ensures every required time is attained and incorrect guesses add none. The first choice of $j$ uses no bound on the compiled caller.

## Checks

[Spacing.lean](Spacing.lean) proves numeral length, spacing across equal and different chosen lengths, the strict integer error bound, and the inclusive equivalence for all $n,t$ under an ordered consistent choice of slots and (1). Its rounding lemma checks the retained-bit bound used in the opposite direction. With Lean 4.19.0 from `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` followed by the path prefixed by `../`. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The construction on actual tapes and its budget are hand arguments.

Run `python3 -B spacing.py` from this directory. The [finite replay](spacing.py) checked 4,352 slots including indices adjacent to powers of two and intermittent precision, 53,277 rounded numerals, and 5,030 threshold tests including 466 premature positives. These tests cover the integer encodings. They omit the universal simulator. For $`t=10`$ with two requested bits, retaining just the first two bits of binary eleven gives eight, losing three when only two are allowed. Keeping one guard bit gives ten, losing one.
