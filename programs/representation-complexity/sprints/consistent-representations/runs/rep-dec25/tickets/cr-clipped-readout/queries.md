# What the end of a finite product can read

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## An order-sharp comparison on the actual endpoints

Use [the original conditioned rotation slots](cuts.md#the-prescribed-table) without changing their order, words, precision or laws. Map each gate label locally to a transformation of a state set of size $`2^k`$. Use either arbitrary permutations, or linear maps of $`\mathbb F_2^k`$ (invertibility optional). The transformation can depend on the slot. Compose chronologically, obtaining a single map $F$. An observer who knows the design may ask for $`F(v)`$ at up to $r$ states of its choice. Choices can depend on earlier answers. The observer has **no other access to the input** and returns a score in $`[0,1]`$. Private or shared coins independent of the input are allowed, including for the design. All costs are worst case. Take integers $`k,r\ge1`$.

For gap at least $`0.30`$ in the two means, the following quantities must be $`\Omega(b)`$. In each row a sufficiently large constant times $b$ also suffices, with deterministic local maps, fixed nonadaptive states, and a zero-one answer correct on the entire endpoint promise for large $N$.

| Local maps | Quantity controlling success |
| --- | --- |
| Binary linear | $`k\min(k,r)`$ |
| Permutations | $`k\min(2^k,r)`$ |

The lower bounds hold even for arbitrary real polynomials of degree at most $r$ in the entries of the zero-one transition matrix of $F$, with just the resulting score bounded in $`[0,1]`$ on the input tables. No bound is imposed on polynomial coefficients or intermediate values. For arbitrary functions on $`2^k`$ states the permutation row also holds by the same argument. All constants may depend on the fixed slot count.

Thus with **one** query either model requires and admits $`k=\Theta(b)`$. With arbitrary access to the final binary matrix one needs and can use $`k=\Theta(\sqrt b)`$, since $k$ basis images determine it. With arbitrary access to a final permutation the threshold is $`k2^k`$ of order $b$. These are different tests of memory and access. In particular the binary threshold at unlimited access does not give a small scalar representation for the score.

## Two charges

Write $`P_F(w,v)={\bf1}_{F(v)=w}`$. A deterministic adaptive transcript is specified by its replies, since the queries are then known successively. Its indicator is a product of at most $r$ entries of $`P_F`$. Summing the transcript indicators weighted by terminal scores gives a polynomial of degree at most $r$. This is the elementary decision-tree polynomial method. Random coins can be fixed for the lower bound, or the uniform gap bounds can be averaged over them.

The full set of entries of any degree-$`s`$ monomial in $`P_F`$ is represented by the corresponding one entry of the simultaneous action of $F$ on $s$ states. More explicitly,

```math
             \prod_{j=1}^s P_F(w_j,v_j)
               = P_{F^{\times s}}\big((w_j)_{j=1}^s,(v_j)_{j=1}^s\big).
```

Extend a monomial of lower degree to degree $r$ by summing over the output of an extra fixed input state as often as needed, since each column sums to one. Thus the **whole polynomial** is one linear functional of the transition matrix on $r$-tuples. These lifted matrices compose in order. At any two cuts the middle product is a matrix of size $`2^{kr}`$, and the value with fixed ends is linear in it. Its middle versus ends rank is at most $`2^{2kr}`$. By [the three-block estimate](cuts.md#conditioning-and-harmonic-estimate) the absolute gap is at most $`Ch 2^{kr}`$. Hence $`kr\ge\log_2(1/h)-O(1)=\Omega(b)`$. This argument also tolerates an approximation to the final score with small two-law mean absolute error and bounded independent-input second moment.

Independently, the entire local map is a [separate summary](recovery.md#a-necessary-condition-before-the-final-readout). It has at most $`2^{k^2}`$ possible values in the binary model and at most $`2^{k2^k}`$ for general transformations. Equations (1)–(2) there, or [the direct bound](colors.md#direct-bound-averaged-over-messages), force $`k^2=\Omega(b)`$ or $`k2^k=\Omega(b)`$ respectively. Randomized designs cannot improve the uniform bound on attainable gaps below those scales. Combining the two charges gives the table.

## Explicit products for the upper bounds

It suffices to recover the concatenated gate labels, of total length at most $`C_T b`$ bits for a fixed constant. Each slot knows its own positions. A reader of the labels can multiply the decoded matrices and compare the resulting vector to $x$ and $y$. The error from rounding is at most $`(1+5\cdot 2^{-b})^{T+1}-1=o(h)`$, so the nearer endpoint is always correct eventually. Define the answer by the same rule throughout with an arbitrary tie convention. Its square and clipped square coincide.

For binary maps use $`t=\min(r,\lfloor k/2\rfloor)`$ and a decomposition into $t$ input and $`k-t`$ payload bits. The rectangular block of size $`(k-t)\times t`$ has at least $`k\min(k,r)/6`$ entries for $`k\ge2`$. Allocate disjoint positions in it to the slot labels and let $`B_i`$ contain only the bits assigned to that slot. Use the invertible map

```math
                    (v,w)\longmapsto(v,w+B_i v).
```

The product adds the blocks. The $t$ input basis vectors with zero payload reveal every column of their sum, as required.

For permutations put $`d=T+1`$ and $`n=2^k`$. If $`r\lt d`$, the sufficient budget implies $`k\ge C_T b`$ on choosing the constant large enough. One state starting at zero accumulates all the labels by slotwise translations on separate bit positions. If $`r\ge d`$, assign disjoint blocks of $`a=\lfloor n/d\rfloor`$ states to the slots. Each acts as a permutation within its own block, fixing every other state. Put

```math
                 s=\min(\lfloor r/d\rfloor,\lfloor a/2\rfloor).
```

In one block the ordered images of $s$ specified states admit at least $`(a/2)^s`$ possibilities. Each tuple of distinct images extends to a permutation. For large $k$ this gives at least $`c_d k\min(r,n)`$ bits **per slot** in logarithmic capacity, since $`s\ge c_d'\min(r,n)`$ and $`\log_2(a/2)\ge k/2`$. Large $k$ is automatic under the sufficient budget. Encode the local labels by distinct tuples. The $`ds\le r`$ fixed queries recover them, since the other slots leave this block unchanged. This proves sufficiency.

## The precise unresolved interval

For the binary maps let $A$ be a single real linear functional of $`P_F`$. Such an amplitude has chronological width at most $`2^{2k}`$, by propagating the entire matrix using the local transitions. A single pair of boundary vectors suffices at width $`2^k`$ for the signed walk in [the proposed transfer](walk.md#a-sufficient-test-on-the-actual-two-endpoints). The ticket permits $`k=O(\ell)=o(b)`$. At that size a bounded linear **score** has vanishing gap, whereas unrestricted reading of the same type of product already permits exact distinction. Applying $`H(a)=\min(1,a^2)`$ to one real linear amplitude is a third model. The bound on polynomial scores forces degree $`\Omega(b/k)`$ for any bounded successful replacement of its clip. The table does not assert that the clip itself has such a replacement.

This separates the possible binary routes. Having enough space to carry all the local rotations in a product is compatible with every local recovery test. Actual access to that stored information through just one clipped amplitude is the remaining question. The known [large gap on a changed law](walk.md) does not implement that access on the prescribed endpoints.

## Checks

[queries.py](queries.py) with `python3.13 -B` checks the two storage constructions on 512 binary words and 1,728 permutation words. A two-query adaptive rule on three states agrees exactly with its degree-two transcript polynomial on 19,683 inputs. The program also reports a numerical rank for that small split.

[Queries.lean](Queries.lean) checks composition of transition entries, the monomial lift, block addition and capacity arithmetic. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, gives only `propext`, `Classical.choice` and `Quot.sound` or subsets. The polynomial simulation, asymptotic costs, encoding and earlier harmonic bounds remain hand proofs.
