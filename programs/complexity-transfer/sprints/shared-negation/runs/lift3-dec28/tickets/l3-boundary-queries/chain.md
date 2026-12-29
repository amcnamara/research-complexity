# Exactly how long a comparable chain can be

Use the [full model and one-bit remaining decision](residual.md#promise-and-budget). The same physical circuit is evaluated on every input. There are $d\ge1$ query rows with two possible settings per row. Other rows may encode the pattern arbitrarily. With the same NOT word on the matches and no pure NOT on the query rows, at most $2d$ distinct query patterns can have ordered mixed records on the matches and on their common blanks without paying a sign fall. This bound is attained on every fixed square of [the residual construction](residual.md), using one additional NOT and linear gate overhead. The communication requirement nevertheless remains linear.

## What the two comparisons force

Fix a topological order of physical NOTs and write $T$ for their actual inputs as a binary integer, first bit most significant. As in [the matched test](../l3-scalar-decoder/erasure.md#observations-and-their-price), a pure signal has variable ancestors in exactly one row, a mixed signal in at least two. The record $H$ contains the outputs of **all mixed binary gates with a pure input**, at arbitrary depth. No outputs are appended.

Write $P_i=(A_i,B_i)$ for matches with required answer one. The $d$ rows in $B$ supply distinct binary patterns, using fixed row settings for each bit. For $i\ne j$ require answer zero on every $X_{ij}=(A_i,B_j)$. Take $E_i=(A_i,B_{\ast})$ where each row of the common blank $B_{\ast}$ is contained in both its choices. The original empty-row test is included. Suppose the records $H(P_i)$ are componentwise nondecreasing in the listed order, and so are $H(E_i)$. Assume no pure NOT with ancestors in a query row. Initially we make no assumption on the words of the matches.

**The first loss.** If $T(X_{ij})\le T(P_i)$, there is a first mixed binary gate falling from one on $P_i$ to zero on $X_{ij}$ before or at the first differing NOT producer, or by the answer on a tie. Earlier NOT outputs agree. A pure producer cannot give the first differing NOT digit since the changed rows have no pure NOT. A pure or constant answer would agree with one of the matches. Thus a first drop exists, and one of its inputs is a pure wire $v$ of one changed query row, high at $i$ and low at $j$. The other input $y$ cannot have fallen if mixed. This uses all raw uses including bypasses in the original physical DAG.

For comparison, put the changed rows on the **retained** side instead, relative to the earlier match. Suppose $i\lt j$ and there is no pure NOT at the changed retained rows. If $T(X_{ji})\le T(P_i)$ then

```math
                        T(E_j)\lt T(X_{ji}).                         \qquad (1)
```

Indeed apply the first-loss argument to $P_i$ and $X_{ji}$ with the sides swapped. An AND cannot fall, since its pure retained input would be low at $P_j$ despite the matched order. At an OR the retained high on $P_i$ remains high on $E_i$. Thus the gate is high on $E_j$ by the blank order. The same gate is low on $X_{ji}\ge E_j$. The NOT word is monotone by its first differing digit, and equality would freeze all NOTs and forbid this loss. This proves (1). If the blank and cross are required negative, (1) compares two negatives. It cannot be charged as an ordered sign fall. A single shared NOT can realize (1) simultaneously at all sites.

## Two witnesses to each step

Now suppose all $T(P_i)=w$ and all $T(X_{ij})\le w$. On the matches **every** mixed signal is nondecreasing by induction from $H$ and the constant NOT outputs. For each adjacent step $i$ to $i+1$ mark a flip of one query bit in each of the following two ways. A flip is counted in its row's list of changes in the whole ordered sequence.

**Forward.** Apply the first loss to $X_{i,i+1}$. An AND would have to stay high at the next match, impossible since $v$ turns off. At an OR the other input $y$ is zero at the cross and at $i$. It cannot be pure from $B$, since the gate must be high at $i+1$. If mixed, it is zero through $i$. If pure from $A$, it is also zero through $i$. Indeed the blank value of $v$ is zero by purity, monotonicity and its zero at $i+1$. The blank gate is zero at $i$, hence on all earlier blanks by their order, and blanking leaves this $y$ unchanged. A constant input gives the same conclusion. The OR on the matches therefore equals $v$ through $i$. Its values are nondecreasing there. Since the two settings of that row give opposite values of $v$, this step is a **first or second** flip of the row.

**Reverse.** Apply the first loss to $X_{i+1,i}$. At an AND the pure wire $v$ stays high from $i+1$ onwards by the matched ordering of the gate. This is a last flip. At an OR the gate is zero at $i$. For mixed $y$, use its zero at $i+1$ and monotonicity on matches. For pure $y$ from $B$ its value at $i$ is its crossed value. For pure $y$ from $A$ use the zero on the blank at $i+1$ and the earlier blank order as above. Thus the OR is zero through $i$, forcing $v$ zero throughout this prefix. This is a first flip. Every step therefore has a **first or last** flip, possibly at a different row than the forward witness.

Collect the first and second times of each row in one array of $2d$ slots. In another use the first and last, putting zero in the second slot for a row changing just once and padding all unused slots by zero. Each array covers every step. If there were $2d$ steps, both arrays would be permutations of the step indices. The second array dominates the first entrywise, so equality of sums forces equality in every slot. Every row would have changed exactly twice and the final pattern would equal the first. This contradicts distinctness. Thus the number of matches is at most $2d$.

If the common match word is a terminal word of [the restriction argument](cuts.md#the-stronger-alternative-on-one-common-restriction), the condition on the crosses holds automatically whenever they are below that terminal input. Otherwise exceeding the bound at a common word forces a positive-to-higher-negative comparison. On nested stages with all crosses below the previous retained match, keep a current match for the next stage. Count at most one certified interval per such stage unless further disjointness is proved. For disjoint query sets, at most $k$ stages can be exceptional through pure NOTs. With several match words and no paid pair the same proof on each equal-word subsequence gives the weaker $`2d\,2^k`$ bound.

## A correct redesign on any fixed failed square

Fix the installation and a failed permission setting in [the square proof](residual.md#full-signs-and-the-regional-checks). Use the terminal rows at one end of the $d$ paths as $A$ choices and at the other ends as the $B$ queries. We distinguish two blank tests.

* Literally emptying even one query row is negative in the full promise and fails its singleton free-boundary test, so that word is outside $Z$.
* Removing the active choice and keeping the zero star also forces rejection. The path and zero responses in the square proof still apply, so this blank remains in $Z$. A coherent word would need $t=1$, impossible there. The affine inconsistency gives a covering table.

Write $W$ for the union of all square words, including both choices at each variable terminal. Let $V'$ be the OR of all raw ports outside $W$. Let $S$ require all ports of the fixed support, including the zero stars at the variable terminals, with just the two active choices per terminal omitted. Let $A'$ require at least one of these two active choices at **every** terminal. Compute

```math
 F=S\land A',\qquad N=\neg F,\qquad
 R=(V'\lor N)\land(V'\lor A'),\qquad Y_a=R\land a
```

for every raw port $a$. Let $C$ be any full separator or any separator on the residual promise. With the test $D$ below the new answer is

```math
                      (R\land C(Y))\lor(F\land D).                     \qquad (2)
```

When $F=1$ the test $D$ accepts exactly when both ends of each path have a common active choice. Thus $F\land D$ implies a coherent word even with arbitrary extra ports. When $R=1$ the old circuit sees the original input. Suppose a positive has $R=0$. It is below $W$, so the first piece cannot succeed at unit one. The active bit $t=1$ is necessary. Every terminal has an active choice and these agree along paths, giving $A'=1$. Hence $F=1$ by the routing formula, and $D=1$. This proves (2) on the corresponding full domain, without assumptions on the other answers. The new NOT acts on many rows. The old circuit is retained once, including all internal feedback and raw bypasses.

## An ordered test with linear gate count

Index edges by $1,\ldots,d$. The $2d$ distinct matched patterns, in order, are

```math
 1^j0^{d-j}\quad(0\le j\lt d),\qquad 0^j1^{d-j}\quad(0\le j\lt d).      \qquad (3)
```

They are exactly the strings with at most one change between consecutive **positions** in a string. Each pattern contributes the product of the $2d$ corresponding terminal literals. The tail value at a pattern means $N$ OR the products from that pattern onward. Compute the tails in reverse order. The following implementation specifies the order of the binary gates.

**Later half.** For the pattern with $j$ leading zeros, first form $B_j$ requiring both final-position one literals and all zero literals at positions through $j$. Start with the final two literals, then append the two literals at each new position in increasing order, **query first**, sharing the products. The first product turns on at the first pattern of the later half. Each appended position turns on when that position returns to zero and stays on thereafter. On a pair of common blanks, any varying retained literal here is preceded by its blanked query literal. Hence the partial products agree.

**Earlier half.** Once the entire later tail $T_{\ast}$ is ready, use $B_j$ equal to the product of the one literals through $j$, each ORed **first** with $T_{\ast}$. Accumulate in increasing order of $j$. These values are nondecreasing on (3), since each such one literal rises in the earlier half and $T_{\ast}$ covers the later half. Empty products are one.

**Shared recursion within either half.** In the later half let $Q_j$ require the remaining one literals, at positions $j+1$ through $d-1$. In the earlier half let it require the remaining zero literals, at positions $j+1$ through $d$. In decreasing order of $j$, with $T$ denoting the already computed tail of strictly later patterns, compute

```math
                Q'_j=T\lor Q_j,\qquad T_{\rm new}=Q'_j\land(T\lor B_j).
```

For $Q'_j$ only append the newly needed literals, each ORed with $T$ before ANDing with the previous $Q'$. This is valid because the just-added pattern in $T$ already implies the old unmasked $Q$, or belongs to the older tail. Equivalently, adjoining its product to the mask in the preceding $Q'$ has no effect. At the start of a half use one before incorporating its first required literals. Masking the earlier $B_j$ by $T_{\ast}$ is harmless because $T$ contains $T_{\ast}$. The recurrence gives exactly the specified tails on arbitrary terminal permissions.

On the matches, each newly needed zero literal in the earlier half is one through the current pattern. Each newly needed one literal in the later half is nondecreasing through the current pattern. The tail is high at all later patterns. Thus every mixed intermediate gate is ordered. On a blank, $N=1$ masks the recursion. The unmasked products in the later half agree as just shown.

**Other patterns.** Let $T_0$ be the final tail. OR every active literal with $T_0$ before using it in a second test. By a positive recurrence retain feasibility at each successive position according to the last bit and the number of changes so far, capped at two. Use the product of the two masked literals for the current bit. Take products with each eligible previous state and OR by new state, starting from a single empty state. Return $D$ as $T_0$ OR the final states with two changes. If $T_0=0$ this tests precisely the missing patterns. All masked inputs are one throughout (3) and on blanks. The on-chain terms matter, since omitting a unique matched term from the tail makes the alternative recurrence reject its match.

The tail products and masks cost at most $20d$ binary gates. The six-state recurrence costs at most $32d+2$ including masks and readout. Allowing $80d+10$ for this test and the active and routing controls suffices. The two support reductions and the actual input substitution use at most $3P$ further gates. Including readout, a conservative total bound for (2) is $s+4P+100d+20$ with $k+1$ NOTs. Thus the transformation fits at $P^8$ given that additive slack. At saturation it gives the overhead bound only. A source with $2^k=o(P)$ would retain that property. The two supplied full decisions fit outright at $O(P^6)$ with a fixed saving.

On every match and cross, $F=1,R=0$. On each common blank, $F=0,R=0$. Thus the old circuit sees exactly the same all-zero input on every run. The support reductions agree within each pair if the active ORs are taken within rows before combining. The only new digit of the actual NOT word is one on the matches and crosses and zero on the blanks. Consequently no charged fall occurs. The construction works on paired blanks of just the differing coordinates or of all query coordinates. Costs are joint even when several changes share an edge. It fits the communication lower bound because it reads the differing terminal literals directly.

[Chain.lean](Chain.lean) checks the two-array counting lemma and the blank OR implications. [chain.py](chain.py) checks 4,473,920 projected inputs with both exterior controls, 1,839 ordered pairs and 3,615 common blank pairs. It also enumerates step sequences meeting both witness conditions through four bits. The physical realization, exposure of the first gate and application to the residual promise are hand proofs.
