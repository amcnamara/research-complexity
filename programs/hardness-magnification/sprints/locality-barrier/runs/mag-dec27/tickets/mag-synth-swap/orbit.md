# An exact swap failure within one parity class

**SYNTH · adverse control.** One can have the [common stages and sparse variation](https://github.com/amcnamara/research-complexity/blob/ab8f267c84d8c46ecd346661878a7f9a7fd8f512/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/two-pass.md#a-common-sequence-of-backgrounds) of the proposed two-bit replacement without its rigidity, even when the hidden set has **no adjacent addresses**. A nonempty support fails at **every** positive stage, including all stages of minimum paid size exactly $`s=n^2`$. A change on two first ends of equal weight leaves the minimum size exactly unchanged. One can require the change to preserve the first parity record.

This rules out inferring the needed change of decision just from symmetry of a saturated witness in two address bits, even with common backgrounds and a polynomial path. It is a counterexample to that inference. It leaves open constructing a family with a stronger property.

**Correction to the initial version.** The rows below include the unequal-bit tests needed for the singleton support. The fixed row on $`11`$ requires $`c=0`$. The earlier rows did not match the stated support. [The path check](controls.py) tests the full construction.

## The local permutation

Use five distinguished address bits $`a,b,c,d,e`$. Write $r$ for the rest. Pair $`01`$ and $`10`$ on the first two bits, with $`01`$ called first. Fix one context $`r_*`$ and prescribe the following values there, with zero in the unlisted cases.

| $`abc`$ | Value |
|---|---|
| $`011`$ | $`d\land\neg e`$ |
| $`101`$ | $`d\land\neg e`$ |
| $`110`$ | $`e\land\neg d`$ |

The table is symmetric under swapping $`a,b`$. Now permute the input wires by $`\pi=(b\ c)(d\ e)`$. In the rows $`101,110`$ the changes of row and selected input cancel. The row $`011`$ changes from $`d\land\neg e`$ to $`e\land\neg d`$. Thus the full set of changes in this slice is

```math
 (01110,r_*),\qquad (01101,r_*). \qquad (1)
```

Both are first ends, both have weight $`3+|r_*|`$, and one loses a one while the other gains it. The two second ends are undisturbed. Permuting raw inputs in a minimum circuit costs no gates. Applying the inverse gives equality of the minima. This works for arbitrary sharing, across all depths, and with paid constants and negations.

## A common family including the bad support

Take $`h=\lceil (41/20)\log_2 n\rceil`$. In $r$ reserve three further bits $`w,y,u`$ and $h$ bits $`x_i`$. On $`w=0`$ the pool requires $`y=u=0`$ and every $`x_i=1`$. Choose $`r_*`$ with these values. Let $U$ be either address parity class and choose the parity of $`r_*`$ so (1) lies in $U$. The pool consists of contexts $`(c,d,e,r)`$ obeying the requirements for which both mixed addresses lie in $U$. Its size is $`\Theta(N/n^{41/20})`$ by the free remaining bits. It includes both contexts in (1).

For each support $S$ of up to $`1000n`$ pool contexts define a table on $`w=0`$ as follows.

* At $`01`$ and $`10`$ use the indicator of $S$.
* At $`11`$ use the fixed indicator $`[r=r_*]\land\neg c\land e\land\neg d`$.
* At $`00`$ use zero.

The distinguished support $`S_*`$ consists of the single context $`(1,1,0,r_*)`$. For this support on $`r=r_*`$ we obtain precisely the three rows above. Everywhere else on $`w=0`$ the table is zero. The change in (1) replaces the local first support by $`\{(1,0,1,r_*)\}`$, leaving its second copy untouched.

On $`w=1`$ use a common sequence independent of all five bits. Start from $y$ and apply [the input substitutions](majority.md#common-backgrounds-and-exact-costs) with $w$ as the selector and $u$ as scratch input. They preserve the protected points and cannot move other points into the support. In particular they preserve $`[r=r_*]`$ on $`w=0`$, including during the addition of a term. At each stage the background on $`w=1`$ is invariant under $`\pi`$.

The initial cost for every $S$ is $`O(n^2/\log n)`$ by shared chunk equality tests, including the fixed point test, selector and paid negations. As in [the counting argument](majority.md#common-backgrounds-and-exact-costs), order a subfamily of middle-layer terms whose endpoint on $`w=1`$ alone costs more than $s$. At most one gate at a time is added to an optimum for the **whole table**. This is a common sequence of fewer than $`n^3`$ stages, and every support has an exact crossing. At each stage the tables vary only at the two ends of selected pairs. Each table is symmetric under swapping $`a,b`$.

For $`S_*`$, at **every** stage $`\pi`$ gives precisely (1) as differences on the entire table, since the rest is invariant. So the two decision labels agree whenever the original was positive, including at all crossings. In fact both tables have exactly the same minimum cost at every stage. No assumed price for an XOR or majority subcircuit is involved.

## Checking the observation requirements

For an explicit first partition put the four addresses in (1) and their two partners in one part. Pack the remainder arbitrarily in parts of size at most $`B=\Theta(n^4\log n)`$. The support $`S_*`$ is even for the first record. The unilateral change is also even for that record. One can even put each pool pair in a common first part by packing intact pairs, then all unmatched positions separately. This makes every allowed support even. For the second partition pack first ends and second ends separately, with first ends red. Both partitions have $`O(N/B)`$ parts. Values outside $U$ are identical throughout each stage.

This is a failure of the proposed *inner* separation. It asserts neither that all second readers collide nor that any such decision protocol exists. A variant with $`11`$ always one or always zero does not have the displayed local pattern. See [the separate exact majority test](majority.md) for a constant extreme choice.
