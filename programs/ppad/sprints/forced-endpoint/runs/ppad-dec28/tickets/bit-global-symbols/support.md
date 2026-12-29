# The first possible support for a saving

Fix $n\ge3$ and residual length $k\gt n$. Consider the [adaptive game](adaptive.md#the-finite-game-at-any-length) at $r=k+p$. The support bound here is on the number of **fully visible blocks per question**. Both tags and partial views of any other blocks are allowed. There is no side access. The [earlier slice result](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/slices.md) rules out savings if the support is at most $n$ on every call.

**Decision at the next support size.** Suppose a saving with at most $n+1$ complete blocks per question is possible. Minimize $p$ among such improvements at this $k$. Then one may take the first question to be one of the following, using first failed comparisons as digits.

* Return the least symbol occurring at least twice among $n+1$ digits.
* Use one digit as an address in $`D=\{0,\ldots,n-1\}`$. Return the data digit in the addressed position among the other $n$ digits.

These rules describe **legal reply sets** after restriction to the canonical questions. They need not agree pointwise with the original function on each witness. The first rule already furnished a counterexample to the intact-slice argument. The second also has no intact slice. Neither gives a known improvement in cost.

In particular define

```math
\beta_n=1-2(1-1/n)^n.
```

Any saving at this support using at most $m$ candidates and tests combined requires

```math
M_n(m)\ge n\beta_n\, n^k,
```

where $`M_n(m)`$ is the [dimension-free capacity](persistence.md). Here minimize the depth among savings using budget at most $m$. The multiplier exceeds one, since $`1-2/e\gt1/4`$ suffices for $n\ge4$ and $`3\beta_3=11/9`$. At $n=4,k=7$ this raises the [previous lower bound](four.md) to $`\min(C_4(7),22)`$ for all budgets with this support. In particular any improvement there using 21 candidates would need **at least six** fully visible blocks in some question.

## Removing a position when possible

Use the [canonical tree reduction](adaptive.md). For partially viewed blocks give their [common views](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md#why-the-thresholds-are-sharp). The tag pair of type $B$ works throughout. These views extend to a witness for each input compatible with the fully viewed block digits, independently per question. One may do this after removing actual repetitions and moving tested candidates onto the negative continuations. Distinct original questions may restrict to the same function. The restricted game allows unrelated legal answers at these nodes. Every such path was legal at the distinct original questions, and a tree working under this convention also works with consistent repetitions. Thus the bound on completely visible blocks becomes a bound on the number of arguments in a digit function. Enlarging the visible set to exactly $n+1$ if needed costs nothing in this model.

At the root write $J$ for these $n+1$ positions. For reply $a$ define its missing indices

```math
H_a=\{x\in D^J:a\notin F(B_x)\}.
```

The remaining positions are unrestricted. The sets $H_a$ have two properties.

1. Every choice of one row in each $H_a$ has a full column. Otherwise a witness formed of columnwise missing digits would give an available reply on all the selected rows.
2. In each $H_a$, two points of a line force the entire line. Indeed any witness avoiding a third point avoids one of the first two.

Suppose $H_a$ has no complete line parallel to some $i$. Then at most one index digit on each such line forbids $a$. Pass to child $a$ and fix the future witness digit at $i$ to zero. Project all candidates off $i$. For every smaller index there is an extension with digit different from zero admitting $a$, since $n\ge3$. That same extension works for the entire continuation. A projected failure would give a failure of the original tree. Thus a tree at $r-1,p-1$ succeeds with the same budget and support bound, contradicting the minimal choice of depth. This argument also applies to a root independent of one of the padded positions if any $H_a$ lacks a line.

So every $H_a$ contains a full line in every direction. In particular no reply can be absent everywhere, since one could then duplicate a row of a different class and preclude a full column.

## Classifying the missing indices

Choose one line per class $a$ and direction $j$, with fixed entries $`L_{aj}(i)`$ at $`i\ne j`$. Use the first two facts in [the line argument](lines.md#the-line-argument). For a bijection $`a\mapsto j_a`$ onto directions other than $i$, the entries $`L_{a j_a}(i)`$ form a permutation. Also, if $`x\in H_a`$ differs from $`L_{a j_a}(i)`$ at $i$, **all** rows of that class agreeing with $x$ at $i$ agree at $`j_a`$.

For each $i$ the array of these entries has one of two forms.

1. For each reply $a$ the entry is independent of $`j\ne i`$. The resulting digits indexed by replies are a permutation.
2. For each direction $`j\ne i`$ the entry is independent of $a$. The resulting digits indexed by directions are a permutation.

Indeed if some reply varies, fix any $`j\ne i`$ and another direction with a different entry for this reply. Swapping their assignments with any other reply in a bijection forces the old entry at $j$ to pass to that other reply, since both assignments give permutations. This gives the second form. If no reply varies the first form holds.

In the first form, if $`x\in H_a`$ differs from its assigned digit at $i$, the entire row $x$ is on the chosen $i$-line of that class. For each $`j\ne i`$ assign $j$ to $a$ and compare with the $i$-line point sharing $`x_i`$. The agreement fact above forces equality at $j$.

At most one position has the second form. Otherwise take two such positions $i,j$, a third direction $l$ and any reply $a$. Take a row $x$ on its $l$-line. Assign $j$ to $a$ in a bijection avoiding $i$. The entry $`x_i`$ differs from the entry for direction $j$ by the second form. Compare $x$ with the $i$-line point sharing $`x_i`$. They must agree at $j$ although the two directions $l,i$ have different entries there. This is impossible.

Relabel each position of the first form so that its digit for class $a$ is $a$. A relabelling is the same permutation on indices, candidates and witnesses and preserves avoidance. We have now exhausted the possibilities.

* If all positions have the first form, $H_a$ is precisely the set of rows differing from the constant $a$ in at most one position. The lines give inclusion and the agreement fact gives equality.
* Otherwise relabel the exceptional position as an address with digit $j$ for direction $j$. Then $H_a$ consists of every row whose data entries outside the addressed position are all $a$. The address line and the $n$ data lines give inclusion. The same agreement fact excludes any additional row.

## Realizing both possibilities

In the first case an avoiding word with repeated digit $a$ needs at least two positions of the index different from $a$. This suffices even for the least-repeated-symbol rule. Put $a$ everywhere it is possible, then put distinct other digits on the at most $n-1$ remaining positions. In the second case the address of the witness must differ from that of the index. A return of $a$ is possible exactly when some data entry outside the index address differs from $a$. This proves that the two questions have exactly the required reply regions.

For **one** question this gives a smaller exact comparison at every residual length $k\gt n$. For each of the two sets $H_0$ above, take the minimum number of ordinary boxes in $k+1$ positions covering

```math
(D^J\setminus H_0)\times D^{k-n}.
```

The optimum with support at most $n+1$ is the minimum of those two numbers and $`C_n(k)`$. Indeed a possible strict improvement forces one of the forms, and for either form the same number of boxes works for each reply by relabelling. For multiple calls the continuation has to succeed on that same restricted domain, still using the remaining witnessed questions. A success on one such domain extends to the other replies by relabelling, using the corresponding question first.

## The stronger count

On the domain for reply zero, count witness words $w$ for which **every** index of $B_w$ belongs to that domain. In the first case this requires at least two zero digits among the $n+1$ positions. In the second case it requires at least two zero data digits, or a unique zero data digit at the witness address. In each case the number excluded on these positions is $`2n(n-1)^n`$. For the first, count zero or one occurrences. For the second, exclude no zero data digits and one zero at an unaddressed position. Thus the fraction retained is $`\beta_n`$.

For each retained $w$, on all indices of $B_w$ use reply zero first and answer every subsequent question using $w$. The initial witness is allowed to depend on the index. Removing repeated questions was essential for this step. At most $`n^{p-1}`$ lists must now handle $`\beta_n n^{k+p}`$ whole boxes, proving the stated bound. The argument does not assume the first reply can be made using this same $w$.

## Why the multiplier cannot be uniform over larger supports

For any question $F$ on $u$ digits, let $`A_a=F^{-1}(a)`$. Its available index set is $`N(A_a)`$ and the set of witness words handled in their entirety by that domain is $`X(A_a)`$. These sets of words cover the product since $`A_a\subseteq X(A_a)`$. Thus the largest has fraction at least $1/n$. Moreover $`N(X(A_a))=N(A_a)`$ by definition, so $`X(X(A_a))=X(A_a)`$. For $n\ge4$, if every missing set contains lines in every direction, the largest fraction is at least $`1/n+n^{-u}`$. Otherwise these closed sets would partition the product into equal parts. By the [closed partition argument](persistence.md#why-equality-cannot-save-a-candidate-when-witnesses-can-change) the partition would read one coordinate. Its missing sets have no lines in that direction.

There is no fixed gain over $1/n$ from the line requirement alone as $u$ grows. Take one leading position and $`T=u-1\ge n`$ tail positions. If the leading digit occurs in the tail, return it. Otherwise return a most frequent tail digit, breaking ties by the least digit. Set $`b=\lceil T/(n-1)\rceil\ge2`$. In the second case the selected digit occurs at least $b$ times since the tail omits the leading digit.

For any reply $a$, all indices with tail constant $a$ forbid it regardless of the leading index digit. Also every index with leading digit $a$ and fewer than $b$ tail entries different from $a$ forbids it. Together these supply a full missing line in each direction. On the other hand, a witness word with leading digit different from $a$ and fewer than $b$ occurrences of $a$ in its tail cannot belong to $`X(A_a)`$. Choose a compatible index with leading digit $a$ and with $a$ wherever possible in the tail. It is one of the forbidden indices just described.

Thus for each $a$, with $Z$ binomial of parameters $T,1/n$,

```math
\frac{|X(A_a)|}{n^u}\le \frac1n+\Pr(Z\ge b)
\le\frac1n+\left((1-1/n+e^\theta/n)e^{-\theta/(n-1)}\right)^T
```

for any $`\theta\gt0`$, by bounding the exponential moment. The bracket is one at zero with negative derivative, so for fixed $n$ a small positive $`\theta`$ gives exponential decay. The maximum fraction tends to $1/n$ even though no projection onto all but one position is full for any reply. This concerns the count of whole boxes in the available domains. It supplies neither short lists covering those domains nor a saving.

## Checks

Run `python3 -B support.py` here. [The check](support.py) evaluates the two canonical questions on avoiding digits for $n=3,4,5$. The respective counts of words with the entire box in the zero-reply domain are $33,376,5385$. It also checks that the [four-symbol table](four.py) through 21 candidates gives at most $`20192\lt24064=4\beta_4\,4^7`$ under strict shortfall.

[Lines.lean](Lines.lean) checks `modes`, `lies_on` and `one_direction` from the same placement, full-column and line assumptions as in [the one-call proof](lines.md#checks-and-scope). Lean 4.19.0 with `--trust=0` reports `propext`, `Classical.choice` and `Quot.sound`. The support reduction, classification from these facts, converse and counting are hand arguments. This necessary bound uses the support restriction. It does not extend by counting alone to questions on larger sets of blocks.
