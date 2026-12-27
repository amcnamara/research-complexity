# How tight is the interval?

The $`d-1`$ varying positions in [(5)](interval.md#the-surviving-input) are possible for **every** pair of anchors in that argument. This is a width example. The target itself is easy.

Take $`d\ge3`$, $`m=2^d`$, $`a=\lfloor(m-1-d)/2\rfloor`$, $`b=m-1-d-a`$, so both budgets are at least two. Take $`n=\max(1,d-3)`$ and $f$ the AND of its $n$ inputs. Use $X,Y,Z$ for $`f(x),f(y),f(z)`$ in the three-copy statement. In the full array take $X$ to be the OR of the row answers outside row two, $Y$ the AND within row two excluding column two, and $Z$ the answer at row two column two. Let $y,z$ be the words at row two columns one and two. Both versions have answer $`X\lor(Y\land Z)`$.

On the left use these three core labels,

```math
X\lor Z,\quad Y\land Z,\quad X ,
```

then $`a+1`$ constant ones, $b$ constant zeros and $`d-3`$ mixed labels $`z_i\lor(X\land y_i)`$. This uses exactly $m$ positions. Take the dual bank on the right. Each proof test accepts a set when it contains two of the three core labels or when it exceeds its own budget. Every pair of short opposite proofs intersects on the core. The majority of the core labels equals the answer, so the two coverages follow, including after restriction. All gates cost polynomial in $`m+r^2n`$ by direct positive evaluation, with prefix cardinality tables for the two oversize tests. The source for $f$ can be positive.

After the restriction to (3), at **any** false $w$ the first word $`P(w,0,0)`$ has just the $`a+1`$ fixed ones. At **any** true $u$ the second word $`P(w,u,1)`$ adds two core positions and all $`d-3`$ mixed positions. Its complement has $`b+1`$ positions. Both tests fail on the chosen inputs. For the remaining $z$, the first two core positions both read $`f(z)`$ and the mixed labels read its first $`d-3`$ raw bits. All $`d-1`$ positions actually switch, and at least $`2^{d-3}`$ patterns occur. This does not bound the minimum number of terms needed in (6).

## Finite checks

Run [check.py](check.py) with Python from the ticket directory. It checks the following claims without any search for a better circuit.

1. Enumerate all 7,778 monotone truth tables of arities one through five by pairing ordered cofactors. Of these, 7,669 meet the hypothesis of [(8)](outer.md). All 86,406 distinct choices of the three groups generated there, counted separately per table, satisfy (9).
2. On three independent words, use every nonconstant increasing bit of three raw positions for $f$. Enumerate ordered triples of positive functions on the three **answers** whose majority gives (3) or three-input majority, excluding any triple with a coordinate equal to that target. There are 180 and 828 triples respectively. Use the three outputs as core labels. Add three constant ones, two constant zeros and the mixed raw label $`(x_1\land y_1)\lor z_1`$. Here $`m=9`$, $`a=b=2`$, $`d=4`$. In the right dual bank replace the extra label by zero. Check all 512 inputs per instance, for 1,658,880 and 7,630,848 input checks, including 622,080 and 2,861,568 strict inclusions in (1).
3. Check the two proof predicates on every label set, including global short intersection. Try oversize acceptance on neither side, the left only or both. For (3) test both early exits and all pairs of failures. For majority test the paired errors of (10). Across the last branches compare (6) with the true answer at 299,520 and 1,175,040 surviving inputs respectively. This covers widths one through three in aggregate.
4. For (11), take every nonconstant increasing $f$ through four bits. Use the three answer bits themselves as majority core, the same padding, and the extra bit $`[x\cap y\ne\varnothing]`$ with an exact right dual. In addition to the core rule, accept when the extra label and every constant label belonging to the given side are present. This requires more than two labels. On each false and true pair the two tests in (10) both equal $`[w\cap u\ne\varnothing]`$. Of 189 examples, 28 have no single exact test of either kind. Resolve ties with each side preferred in turn. In 75 runs both kinds of tests enter the nested circuit, the maximum length is four, and all 5,636 output comparisons pass.
5. For the width example check the remaining images for all $z$ at deficits three through twelve, after using the anchored values of $X,Y$. The general assertion is by the direct calculation above.
