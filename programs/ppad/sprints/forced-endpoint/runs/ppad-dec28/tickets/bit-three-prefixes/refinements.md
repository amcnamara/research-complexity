# Reducing routing gates and scalar copies

Use $n=m-1$, $w=\lceil\log_2(m+1)\rceil$ and the joint and scalar prices in [the comparison](three.md#prices). These are two separate refinements. The first gets arbitrarily close to the sharp adaptive joint copy count with quasi-linear additive gates. The second uses only **one** of the mixed columns and checks at most two words.

## Shared renaming in batches

For any $1\le h\le n-1$,

```math
F\le(n-1+h)A+
 O_K\left(mw\left\lceil\frac{n-1}{h}\right\rceil+mw^3\right).
```

In particular $h=\lceil(n-1)/w^2\rceil$ gives $n-1+o(n)$ joint copies and $O_K(mw^3)$ other gates. The [exact construction](three.md#an-adaptive-star) uses $n-1$ copies with a larger additive term. The comparison counts copies allocated in one fixed DAG, including all padding.

### One shared family with two reserved coordinates

After putting a chosen pivot or placeholder into physical slot two, many partners must separately move to slot three, fixing slots one and two. The following simultaneous family costs **$`O_K(mw)`$** gates, even for all partners. Only the two low binary bits and one high bit need special treatment.

Put $P_0=2^{\lfloor\log_2(m+1)\rfloor-2}$. Use the block $D$ of codes $4j+3$ for $0\le j\lt P_0$. They are all valid. Group possible partners in $[3,m]$ according to

```math
i=4(tP_0+j)+r,\qquad
0\le j\lt P_0,\quad t\in\{0,1\},\quad 0\le r<4 .
```

This covers the range since $`4P_0\le m+1<8P_0`$. For each of these at most eight classes make **one** preliminary copy of the name wires. For every valid partner in the class exchange its code with $4j+3$, leaving unpaired codes alone. For $D$ itself take the identity. The other classes are disjoint from $D$. Each exchange family fixes $0,1,2$. Testing a name for class membership, or for membership in the matched part of $D$, takes $O(w)$ gates by checking the high part, residue and bounds on the possible partner. Exchanging changes only the high and residue fields. The cost is per name for the whole class.

Now for a requested partner with index $j$, on $D$ alone XOR its $j$ into the middle field of the preliminary name. This permutes $D$ and sends the chosen code to three. Across **all** choices of $j$, for each middle bit produce just the bit and its XOR with the common membership flag for $D$. The desired option is selected by fixed wiring. Sum over the $O_K(m)$ names and the constant number of classes. The output rows move by fixed rewiring in both steps. Thus the price includes all occurrences of a name, arities, table arguments and padding even when the input uses all $K$ slots. The whole family is downstream of a single choice of pivot.

### Which batch to revisit

Divide physical partners $3,\ldots,m$ into consecutive batches of length $h$, with a possibly shorter last batch. For each batch use one shared pivot swap with slot two, then the family above. Use a copy per actual partner. Initially the placeholder is slot two. Until a varying coordinate is found, the replies are against that same placeholder. Detect variation from the two marginals of each support. If slot two varies, take it immediately. Otherwise take the first varying partner in the first batch exhibiting one. Retain this choice for all subsequent batches. The chosen coordinate precedes every later partner, so those partner slots do not move in the swap.

If the pivot was slot two, all required pairs have already been seen. If it was a partner, earlier batches and slot two were constant and later batches used the correct pivot. Only its **own batch** may be missing conditional information. Record that batch's starting offset. The circuit reserves just **one final bank of $h$ copies**. On the original printout swap the final pivot to slot two, then cyclically rotate positions $3,\ldots,m$ to bring the recorded batch to the front. The old pivot position now contains the original slot two. Ignore the corresponding reply, as the pivot's own bits are known. Ignore any wraparound partners used for padding. With the same shared family query the first $h$ partner slots against the pivot and restore the replies to their original order. On the branch without a retry, feed the bank any valid default permutation and ignore the outputs. Red rows must exhibit variation somewhere. Use a default pivot and offset for arbitrary replies on blue rows.

For the rotation, remap each affected name by subtracting an offset modulo $m-2$ on its zero-based partner index, with one conditional correction. This is $O(w)$ gates per name. Route the $O_K(w)$-bit rows by conditional cyclic shifts by successive powers of two, costing $O_K(mw^2)$ once. Route answer records back by the inverse shifts. The choice of first variation by prefix flags, storing offsets and indices, ignoring invalid lanes and choosing the final side cost at most $O(mw^2)$ extra. There is one $O_K(mw)$ variable pivot swap and shared family per batch and one for the final bank. Pay the original $B=O_K(mw^3)$ verification. This proves the displayed bound without inferring any relative pricing of the four separate scalar optima.

## A shorter comparison using only prefix 101

Set $M=A_{01}$ and $\lambda=\lceil\log_2 n\rceil$. Then

```math
F\le \big(2(n-1)+2\lambda\big)M+O_K(nN)+2B.
```

There is also a version with $2(n-1)$ copies and at most $2n$ verifications. Both have linear order in copies, matching the [support lower bound](observations.md#the-number-of-adaptive-probes) up to a constant factor. The copy lower bound is exact for the joint support, and the scalar leading constant remains open.

For analysis write $X_i$ for the subset of the three answer indices having bit one at position $i$. One mixed reply $E(i,j)$ means $X_j\setminus X_i$ is nonempty. Keep a chain of positions ordered by inclusion of their subsets, starting with the first position. With least and greatest positions $l,u$ of the chain, take a new position $j$ and ask

```math
E(l,j),\qquad E(j,u).
```

If the first reply is zero, prepend $j$. Otherwise if the second reply is zero, append $j$. These are inclusions in the required directions, including ties. If both replies are one, $X_j$ is nonempty and proper. Declare $p=j$ the pivot and stop extending the chain.

**When a pivot is found**, use one candidate for each pivot bit $b$. Its bit at the pivot is $b$. At every other coordinate $i$ use

```math
y^0_i=E(p,i),\qquad y^1_i=1-E(i,p).
```

These are respectively the OR on the zero side and the AND on the one side. One side is a singleton, so one candidate is exact. Use two mixed probes for each position after $p$. For the positions before $p$ both bit sequences are nondecreasing along the saved chain, by inclusion. With chain length $k\le n-1$, each cut among $k+1$ possible positions is found by at most $\lambda$ additional probes by binary search. Here each comparison directly asks for **one bit** of the sequence under examination. Fill both earlier segments by the cuts.

**If no pivot was found**, the full chain cannot consist of equal subsets. That would give at most two distinct words. Find the first position after the least whose subset strictly contains the least subset, by testing $E(l,i)$ along the chain, excluding $l$. This monotone search needs at most $\lambda$ probes. There is an index in the difference of these two subsets. Its word is zero before the jump and one from there onward. Thus this branch already identifies a true word.

In both cases a fixed pair of calls per new position suffices for the forward scan. The final two binary searches share their allocated call slots between the two branches. For the list version simply try every cut for each side of the pivot, or all actual jump locations on the no-pivot branch. There are at most $2n$ proposals. The proposed words depend only on the mixed replies.

**Gate accounting.** Keep the chain as at most $n$ indices in $O(w)$ bits each. Prepending by a conditional shift, appending at a known stage and freezing after the first pivot cost $O(nw)$ gates per stage. Maintain the extremes or select them by multiplexing. The $O(\log n)$ final calls can pick a chain entry for each comparison at $O(nw)$ gates, and every ordered pair is routed into physical slots as in [the general comparison](three.md#gates-and-completions). For arbitrary indices swap the first to slot two and update the second under that swap before moving it to slot three. Use dummy distinct indices for unused searches. All address arithmetic, answer flags, target selections and threshold bits fit in $O_K(nN)$. For clarity, to restore the chain order to original positions, use the recorded prepend or append decisions and the freeze point in reverse. One conditional shift or indexed read per insertion costs $O(n)$ gates for one bit per chain entry. For the many-cut version **compute ranks once**. Each inserted coordinate knows the number of earlier prepends and whether it was appended. Its final zero-based rank is the total number of prepends minus its inclusive prepend count if prepended, and the total number of prepends plus the number of earlier non-prepends if appended, counting the initial coordinate as appended. Ignore all frozen steps. Use $O(n^2w)$ gates for all comparisons to all cuts. Each candidate is verified on the original row. This charges the larger verification budget separately. The off-red argument is unchanged.
