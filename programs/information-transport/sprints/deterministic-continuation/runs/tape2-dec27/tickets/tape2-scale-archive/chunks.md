# The price of the error locations

There is a useful interpolation between isolated edits and whole corrupted chunks. Let $b$ be a power of two between one and $Q$ in the [same field model](local.md#convention-and-source). Use the successive aligned blocks of $b$ bits. Allow **arbitrary contents** in at most $`\lceil33Z/b\rceil`$ such blocks of a planting. We can intersect this class with distance at most $33Z$ in letters throughout. Let

```math
 K_b=Z(1+n/b).
```

The worst-case price from arrival to lossless local recovery on genuine negatives is $`\Omega(BK_b)`$ under the linear read cap. This lower bound allows even the original $O(Zn)$ observation width. It applies with assumptions only on the restricted class. The [published construction](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#statement) gives matching upper prices at $b=1,Q$. Its batch estimates also give $`O(BK_b)`$ at intermediate widths computable from $n$ in polynomial time. Arbitrary pre-cut preparation remains charged separately.

## Lower bound

Take $`J=\lfloor24Z/b\rfloor`$ consecutive windows of blocks with endpoints $`\lfloor i(B/b)/J\rfloor`$ in block units. In each window choose one block uniformly and XOR it with an independent uniform **nonzero** $b$-bit string. All choices are independent of the uniform planting seed and of one another. Given the seed, they are recoverable from the resulting suffix because every chosen block changes. Put $`D=J(n+b)`$. Then $`23K_b\le D\le24K_b`$ eventually. The negative log of the largest probability conditional on the seed is at least

```math
 J\left(\log_2\lfloor B/(bJ)\rfloor+\log_2(2^b-1)\right)
 \ge 3D/4 .
```

Indeed the first term per window is at least $`(4/5)n`$ eventually, by $`\mu\lt1/8`$, and the second is at least $b-1$. A radius $`m=n^2`$ in letters adds at most $m$ bad blocks. Both $`J+m\le33Z/b`$ and $`bJ+m\le33Z`$ hold since $`Z/Q`$ dominates $n^2$. The union bound (2) is now at most $`2^{8Z+o(Z)-3D/4}\le 2^{-D/3}`$.

Apply the [localization proof](local.md#localization-lemma) unchanged. It used the conditional probability only in (2). Its short-record calculation fixes the entire XOR pattern and varies the independent seed. The alternative with many identical arrivals forces the same very long trajectory. Otherwise repeat [the two-boundary description](transport.md#two-boundaries-chosen-for-this-run) with budget $`cBD`$. Every window has at least $`b\lfloor B/(bJ)\rfloor\ge B/(2J)`$ letters. The advances from the interval around the observed head meet at most $`J/4+O(1)\le J/3`$ windows. Send the changed block index and its XOR mask, using $n+b$ bits for each. This costs at most $D/3$ bits. With late crossing cost at most $D/32$ bits, the log count is less than $D/2$ as in (6). This proves the stated lower bound, with constants uniform in $b$ for the fixed machine and cap.

## Checking the upper price against the existing construction

Use the [archive bound](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#statement) with its block length set to $b$, its exception allowance to $`r=\lceil33Z/b\rceil`$, and physical batch width

```math
 W=Q^2\,2^{\lceil\log_2\max(1,n/b)\rceil}=\Theta(K_b).
```

Here $`b\mid Q`$, $`Q^2\mid W`$, $`W\mid B`$, $`r(b+n)=O(W)`$, and $`W^7\mathrm{poly}_\mu(n)=o(B)`$ at large lengths. These are the width conditions used by that proof. In detail, its disjoint pairs now exclude entire $b$-bit blocks. Each pair still costs $O(b+n)$ cells. The old and proposed holes are unions of $O(r)$ ordinary intervals, so the same dyadic tests and the same slow-entry estimate apply. In a conflict-free batch the $`W/Q`$ rows of transfers do not depend on the chosen block size. The [published one-switch movement calculation](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#one-switch-of-width) uses $`W/Q^2`$ small batches per wide batch. The same fixed packing factor $p$ with $`6/p\le A`$ gives the required read cap. The completed wide scratch contains the record on every genuine NO here. Positioning the head at its left end takes at most $O(W)$ additional moves. The subsequent decision can be arbitrarily costly.

Thus $b=1$ has scale $BZn$, whereas $b=Q$ has scale $BZ$. A block width of order $n$ already reduces the worst-case archive price to order $BZ$. This is a substitution in the earlier analysis, with no need for a second upper implementation.

## A different operation with no negatives

If changing a chunk means complementing **every** bit of that chunk, a list of at most $`\lceil33Z/Q\rceil`$ chunk indices suffices. Their high-address equality tests and disjunction take $`O((1+Z/Q)n)=o(S)`$ gates. XOR the resulting bit into the planted value before imposing the zero-half guard, at constant further cost. The [planting budget](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) has that slack. Every such word is YES. The lower bound for corrupted chunks uses their freely chosen contents, and a list of whole-chunk complements could not witness it.
