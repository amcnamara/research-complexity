# How much can a joint question about several blocks save?

Use the [cycle family](cycles.md) and the [joint promise](rule.md). Let $n\ge3$. The alphabet has $n$ symbols, the first informative size. Each question may see both tags and **any** subset of data positions, provided at most $n$ blocks are completely visible. The chosen positions and function may change on every call. Thus support size below $`n(n+1)`$ always qualifies. With $r\le n$ there is no support restriction.

With $p$ such questions, $b$ individual probes of the original printed input, $v$ membership checks and final list length $`\ell\ge1`$, the exact condition is

```math
v+\ell\ \ge\ C_n\bigl(\max(0,r-b-p)\bigr).
```

Here $`C_n`$ is the skirting number defined [with the cover argument](cycles.md#exact-list-and-membership-costs). In particular, with $r\le n$ and $p+b\ge1$ the right hand side equals $`1+\max(0,r-b-p)`$ by the [short cover formula](evidence.md#covering-comparison). The result is for deterministic zero-error decoding with no bound on local computation. The same numerical condition holds for $n=2$ even with arbitrary support by the [volume argument](cycles.md#arbitrary-functions-at-the-first-informative-alphabet), since $`C_2(u)=2^u`$.

## Keeping a slice

Write $`D=\{0,\ldots,n-1\}`$. Suppose some index digits have fixed values and all others are free. A **slice** fixes one further digit and leaves the others free. For one question we can pick a reply legal on the entire remaining product after fixing **at most one** digit.

To prove this, use only $B$ labels. For partially visible blocks use their common views from the [projection proof](cycles.md#why-the-thresholds-are-sharp). For fully visible blocks with known digit use any legal word. If no other fully visible block remains, one reply already works. Otherwise let $u$ be the number of fully visible blocks with free digits, so $`1\le u\le n`$. Restrict each such block to a single-failure word indexed by $`d_j`$. This gives a colouring $`F:D^u\to D`$. On index $z$ the available restricted replies are

```math
R_z=\{F(d): d\in D^u,\ \forall j,\ d_j\ne z_j\}.
```

The fixed and partial blocks permit these replies for all choices of the other free digits. For each colour $a$ define $`I_a=\{z:a\notin R_z\}`$. If some $`I_a`$ misses a value on some coordinate, fixing that coordinate to the missed value works. For a contradiction suppose every $`I_a`$ projects onto $D$ on every coordinate.

Choose one row $`x^a\in I_a`$ for each $a$. Some column must contain all $n$ distinct symbols. Otherwise choose a missing symbol per column as $d$. Now $F(d)$ is legal on every chosen row, contradicting its exclusion on the row named by $F(d)$.

* For $u\lt n$, start with one row. In each column use a different remaining class to repeat the first row's value there, possible by surjectivity. Fill unused classes arbitrarily. This leaves no column with all symbols.
* For $u=n$, two rows from different classes can agree in at most one column. If they agree twice, the other $n-2$ classes can each force a repetition in one of the remaining columns.
* Still at $u=n$, fix a class $b$, column $j$ and value $v$. Choose a row $x$ from a different class with $`x_j=v`$. For any column $`l\ne j`$, assign the remaining $n-2$ classes other than those of $x$ and $b$ bijectively to the columns outside $`\{j,l\}`$. In each such class choose a row matching $x$ on its assigned column. For **every** row of class $b$ with value $v$ at $j$, the full selection must now contain all symbols at $l$. Its entry there is forced by the other $n-1$ rows. Repeating for every $l$ proves uniqueness of the row of class $b$ taking value $v$ at $j$.
* Hence every class has exactly $n$ rows, and each column in that class is a permutation. A given row meets another class once in each column. The $n$ meetings use different rows by the two-row bound, so **each pair from different classes agrees exactly once**. Take rows from two classes, and from a third take a row differing at their agreement column. The three pairwise agreements occur in three distinct columns. Use the remaining $n-3$ classes to repeat a first-row value in each remaining column. No column contains every symbol, a contradiction.

This proves the assertion for $n\ge3$. The argument at equality uses three different classes.

## Adaptive consequences and sharpness

Maintain a product as above, initially all indices. For a new question keep a slice as just proved, for a repeat give the recorded reply, and for a printed probe fix its one affected digit if needed. Reject membership tests, saving the tested candidates. As in the [negative-check argument](rule.md#exact-finite-decoding-cost), candidates and final list hit the remaining product. For every index not already hit, the entire transcript is legal. At least $`\max(0,r-b-p)`$ digits are still free, giving the required cover. For sufficiency the single-block failure questions already qualify. Together with the probes they settle one block each, leaving the stated cover cost.

For $`r=n+1`$, read the first failed comparison of each block. Some value occurs at least twice. Return the least such value. On any slice fixing just one index digit, the reply $a$ can be defeated by filling **every other** digit with $a$. A legal label can then fail comparison $a$ on at most one block. Thus no reply works on a whole slice. This also works with extra blocks by ignoring them. At $n=2$ even two blocks defeat the slice conclusion by taking the parity of the two failure indices, since the unique failed comparison on each block is determined by its required one.

The repeated-failure test is a polynomial-size circuit and has the [printed realization](printed.md). It refutes extension of the slice lemma to larger supports. Whether a larger support improves the exact list optimum for $`n\ge3,\ r\gt n`$ remains open here. The [exact singleton bound](cycles.md#arbitrary-functions-at-the-first-informative-alphabet) holds for all supports.
