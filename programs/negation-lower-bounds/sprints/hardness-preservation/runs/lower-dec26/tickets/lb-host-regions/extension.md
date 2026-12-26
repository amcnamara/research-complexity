# Negative occurrences anywhere for short outside tests

**HOST · family · candidate bound.** A clause may use an arbitrary predicate on an entire region and a signed test on up to

```math
 u=o\left(\frac{\log_2 m}{(\log_2\log_2 m)^2}\right)
```

**arbitrary further positions**. The set of further positions can differ in every clause. Both signs are allowed everywhere, with no bound on the union of the sets. There is still no polynomial cover on [the strip and promises](reserve.md#target-and-model). For instance this excludes every fixed number of unrestricted signed literals in the same clause as an arbitrary regional predicate. In fact the short test may depend arbitrarily on the inside word as well.

More precisely, use [the groups and conventions](outside.md#group-the-positions-before-the-draw), including the additional separate signed CNF, parity constraints and clauses of regional vector equations there. The term may have two kinds of assigned clauses in each group $H$.

* **Long.** A group predicate or any list of outside literals. Count only these clauses in the definition of $`N_H`$.
* **Short.** An arbitrary Boolean constraint on the group together with at most $u$ other bits. Here $`u\ge1`$ is an integer satisfying the displayed bound. These further bits do not count toward $`N_H`$.

As before, the description has one polynomial exponent, granting arbitrary internal Boolean functions in the lower bound. The short constraint can express any disjunction of regional tests involving at most $u$ positions in total outside its main group. We may expand it as at most $`2^u`$ clauses, one per assignment to the further positions. The outside literals forbid that assignment and the inside predicate is the constraint evaluated there. This expansion is just for analysis and preserves the polynomial price since $`u=o(L)`$.

**Conclusion.** In every correct cover, at one required winner every accepting term has $`\Omega(k/c)`$ groups with $`|N_H|\gt b_0`$, where $`b_0=\lfloor mc/(4096k)\rfloor`$. In particular the cover fails with short constraints alone, even combined with long clauses with arbitrary positive outside literals. We prove this using the expectation threshold for increasing families. The actual activated functions need not be increasing.

## A bound for a fixed conjunction and a random background

Let $g$ be any signed CNF of width at most $u$, with any number of clauses. Draw a binary word $Y$ of independent bits with probabilities of either value at least $`1/64`$. Constant coordinates may instead be fixed in advance and removed. On a passing word define an increasing family $`\mathcal H_Y`$ on its variable positions. A set belongs to it if **some subset** of the set can be turned to ones to make $g$ false. Ignore positions already one. Each minimal member has size at most $u$. Indeed one false clause suffices, and the additions outside that clause can be dropped.

For $`0\lt \pi\lt 1`$ with $`u\pi=o(1)`$, except with probability $`\exp(-\Omega(1/(u\pi)))`$ over $Y$, either $`g(Y)=0`$ or

```math
 \Pr_{D\sim\mathrm{Bern}(\pi)}[D\in\mathcal H_Y]\lt 1/2 .
 \qquad (1)
```

Here a Bernoulli set includes each position independently. To see this, independently for each position choose one of $`b=\lfloor 1/(4096u\pi)\rfloor`$ colors with probability $`\pi`$ each, leaving the position uncolored with the remaining probability. The color classes are disjoint and each has exactly the indicated marginal law. For a passing $Y$ failing (1), the expected number of classes containing an addition making $g$ false is at least $`b/2`$. With probability at least $`1/3`$ the count is at least $`b/4`$, using the upper bound $b$. A decision tree for $g$ with all colored positions live, on input $Y$, must query at least one position of each such class. Otherwise a change within that class would reach the same leaf.

The live union has independent density $`b\pi`$ and is independent of $Y$. The [biased switching decoder](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#decoding-without-seeing-the-live-set) applies at depth $`\lceil b/4\rceil`$ with no truncation and with per-query cost at most $`512ub\pi\le1/8`$. Use the ordinal among all $u$ possible literal positions and the worst of the two forcing prices. The probability of reaching the depth is bounded by the geometric tail, proving (1). This argument bounds the probability that a **given background** admits many different dangerous masks without charging for naming its hazards.

Write $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$, $`\rho=k/m`$. Set

```math
 H_*=\sqrt{\lambda/(u\nu^2)},\qquad
 \pi=C_0 H_*\rho\ln(2u)
```

for a sufficiently large absolute constant $`C_0`$. Then $`H_*\to\infty`$, $`u\pi=o(1)`$, and

```math
 u\pi\,c\nu=O\left(H_*u\nu^2/\lambda\right)=o(1).
```

For each $Y$ satisfying (1), there is a collection $`\mathcal B_Y`$ of nonempty sets of size at most $u$ such that

```math
 \forall D\in\mathcal H_Y\quad\exists B'\in\mathcal B_Y,\quad B'\subseteq D,
 \qquad
 \sum_{B'\in\mathcal B_Y}(H_*\rho)^{|B'|}\le1/2 .
 \qquad (2)
```

For the empty family take the empty collection. Otherwise apply [Park and Pham, arXiv v2, Theorem 1.1 and (1)–(2)](https://arxiv.org/pdf/2203.17207v2#page=1). The median threshold is above $`\pi`$. The maximum size of a minimal member, with a floor of two, is at most $`\max(2,u)`$. The theorem puts the expectation threshold above $`H_*\rho`$ for our choice of $`C_0`$. Its definition gives (2), dropping any sets not contained in some minimal member. In particular the sets retained consist only of positions still zero. They need not themselves be hazards. Fix the first such collection in a fixed order. The cover theorem here concerns an auxiliary family, with no claim of novelty for it.

## Simultaneous availability on all trial words

Use the [same draw and activated exterior trees](outside.md#a-short-path-for-each-activated-exterior) for **both** long and short clauses together. Keep the outside path length bound $`r=\lceil8c/\nu\rceil`$. In choosing groups to change, replace the query cutoff in [the averaging step](outside.md#find-groups-that-can-be-changed-cheaply) by

```math
 r'=\lceil 2^{26}c/\nu\rceil.
```

Indeed the path sum is at most $`2^{18}k/\nu`$ eventually, so groups over the cutoff contain at most $`k/2048`$ pivots by the $`c/8`$ bound per group. Thus $`\Omega(k/c)`$ groups $U$ have $`\eta c\le t=|K\cap U|\le c/8`$ for $`\eta=2^{-21}`$ and at most $`r'`$ incoming queries. We may also require

```math
 |J\cap U|\le 3c\sqrt{\lambda},\qquad
 J=R\cup T,\quad T=K\cap U .
```

The reserve within any group has mean at most $`b_0\theta\le c\sqrt{\lambda}/4096`$ given the background and padding, before imposing the success conditions. A binomial upper tail and union bound suffice since $`\theta=k\sqrt{\lambda}/m`$.

For each group $U$ and trial inside column $`Z\subseteq J\cap U`$ of size $t$, consider the exterior conjunction $`g_Z`$ of the activated **short** clauses sourced in $U$. Use the trial inside word $`((B\cup C')\cap U)\cup Z`$ with notation from [the draw](raw.md#a-small-live-reserve-inside-the-larger-pool). Try an exterior of the form

```math
 ((B\cup C')\setminus U)\cup D,\qquad
 D\subseteq S\setminus (U\cup C),\quad |D|\le c/2 .
 \qquad (3)
```

For every such choice passing $`g_Z`$, (2) holds for additions outside $`U\cup C\cup D`$, simultaneously except with probability $`2^{-\omega(c\nu)}`$ before conditioning, within the size bounds. Here are the independence and counting details.

Fix the order of $C$, a guess for $`|K|`$, the inside background and the thinned mask on $U$. Guess the true $T$ within $U$ and the added $D$ outside. They must both lie in $S$. For fixed guesses, $`J\cap U`$ and the list of $Z$ are known. There are $`2^{O(c\nu)}`$ such columns since $`|J\cap U|\le3c\sqrt{\lambda}`$ and $`t\ge\eta c`$. The conjunction and the substituted constants on $`C,D`$ are fixed, and the remaining exterior background bits are independent with the original bias. We have imposed no requirements on the exterior mask or on the pivot selection. Use (1) on those bits. The probability of the required image inclusions is at most $`\rho^{t+|D|}`$ independently, since $`t+|D|\le c`$. The sum of those weights over the two guesses is at most

```math
 (1+\rho)^{b_0}\sum_{j\le c/2}\binom mj\rho^j
 \le 2^{O(c\nu)} .
```

The other choices of terms, groups and sizes cost $`2^{O(L+\log m)}`$. Thus $`\exp(-\Omega(1/(u\pi)))`$ pays for the full list. We can make this estimate before restricting to the actual rule for $K$. For the guessing procedure below, if (2) cannot be achieved on some proposed word, return no children there.

## Correct a false pass by guessing some new pivots

Fix a candidate accepting term and one of the above groups $U$ with $`|N_U|\le b_0`$. Use [the path and local filters](outside.md#test-new-inside-words-on-one-smaller-exterior) for all conditions outside the clauses assigned to $U$. The position records cost $`2^{O(c)}`$ since there are at most $`r'`$ queries in $`J\cap U`$, and $`\log_2(3c\sqrt{\lambda}/r')=O(\nu)`$. The parity and vector filters cost $`2^{o(c)}`$.

Guess $`D_0=K\cap N_U`$ and $`D_1`$ the exterior pivots of $U$'s path not in $`D_0`$, as before. We need only $`|D_0|\le c/8`$, $`|D_1|\le r`$. Start at $`D=D_0\cup D_1`$. Along correct guesses, keep $`D\subseteq K\setminus U`$. On **every** such extension of the starting guess the true inside column $T$ passes the clauses assigned to $U$, since the actual activated path on that column is still respected.

Build a tree from the known data and guesses. It does not receive $S$ or $K$.

* Stop with a size exception if the number of newly guessed positions after the starting guess has reached $`\lfloor c/4\rfloor`$.
* Otherwise take the first column $Z$ passing the filters and every clause assigned to $U$ at exterior (3). If none, end this branch. If found, record this column as an output **and** continue branching.
* Compute (2) for the short conjunction $`g_Z`$ at this exterior. For each set in the collection add all its positions to $D$ in one child. Use only the variable positions not in $`U,C,D`$. There are no repeated positions on a path. The short clause width ensures the overshoot is at most $u$, so $`|D|\le c/8+r+\lfloor c/4\rfloor+u\le c/2`$ eventually.

With correct guesses, if this first column is not $T$, its assembled word at the **actual** exterior is a required loser. It satisfies all earlier filters and thus every condition except possibly a clause assigned to $U$. The long clauses of $U$ remain true because every negative position of theirs matches the actual value, and restoring the exterior only adds ones. Consequently a short clause must fail. The unguessed actual pivots outside $U$ therefore belong to the increasing family of bad extensions, since restoring **all** of them suffices. By (2) at least one child consists wholly of new actual pivots. Thus continuing along some path of correct guesses either outputs $T$ or reaches the size exception. Restoration of a different short clause on adding further ones causes no problem. The family is defined by existence of a bad **subset** of the additions.

## Pay for the tree before revealing the image

Fix $`B,C,|K|`$, the enlargement $J$, the term, group, $t$, the records and the starting guess. These determine the tree completely. Give a node with $d$ new positions after the starting guess mass $`(H_*\rho)^d`$. The sum over children is at most half its mass. Hence the total node mass is at most two. Using the smaller mass $`\rho^d`$, the total is still at most two, and the total over size exceptions is at most $`2H_*^{-\lfloor c/4\rfloor}`$.

Count as in [the outside calculation](outside.md#count-the-exterior-guesses-together-with-the-hidden-inside-set). Each output specifies just one proposed $T$ and hence the old reserve $`J\setminus T`$. Each size exception may instead require all $`\binom{|J\cap U|}t`$ guesses. Interpolation applies jointly since $`t+|D|\le c`$, and the guessed exterior sets are disjoint from $T$ and from one another along the path. Before summing the masses of $J$, the old reserve costs $`\theta^{-t}`$. Sum over the starting guesses with their factors $`\rho^{|D_0|+|D_1|}`$ at cost $`2^{O(c)}`$ as before. Including records, sizes and terms, the total probability is at most

```math
 2^{O(c)}\lambda^{-t/2}
 \left(2+2 H_*^{-\lfloor c/4\rfloor}
             \binom{\lfloor3c\sqrt{\lambda}\rfloor}t\right)
 =2^{-\omega(c)} ,
```

where one may take the maximum over eligible $t$. Indeed $`t\ge\eta c`$ and the binomial times $`\lambda^{-t/2}`$ is at most $`(3\mathrm e/\eta)^t`$. This cancellation is why we used the size of the enlargement **in the group**. Both error terms beat $`2^{O(c)}`$. Combining with the earlier draw and switching estimates proves the claim.

## Checks and limitation

The [preceding finite test](outside.py) gives concrete false passes if one just deletes unknown exterior ones and ignores negative signs. Here each false pass leads to further guesses or is covered by a probability exception. [Extension.lean](Extension.lean) checks the tree mass bound with cleared denominators, the path-hit implication and the existence of a compatible child from a cover. Its three reports used at most `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B extension.py` here. The [script](extension.py) checks 270 trees, 615 branching steps including 123 where more than one position was needed, 316 budget exits and 137 recoveries. It checks 15,872 disjoint-mask examples. These controls use small explicit covers. The threshold theorem is external, and the switching, estimates and application to the seed remain hand proofs. No independent verdict or priority claim.

The short signed case permits completely dense use of negative positions across clauses. The proof uses $`u\pi\,c\nu=o(1)`$ to pay simultaneously for the candidate inside words and partial exterior guesses. For a second unrestricted regional predicate the width cost can exceed this range. Even an ordinary long signed disjunction can exceed it. There is no assertion here for the full arbitrary mixed model.

## Larger signed tests without the separate parity and vector systems

For the basic mixed question, omitting the two separate systems of parity constraints and short lists of vector equalities gives a larger range

```math
 u=o\left(\frac{k}{L\nu^2}\right)
   =o\left(\frac{(\log_2 m)^{3/2}}{(\log_2\log_2 m)^2}\right).
```

One may still include separate signed CNFs of arbitrary width and arbitrary regional conjuncts, and the assigned long clauses. In particular the obstruction now allows one arbitrary regional predicate and any Boolean test on $`\lfloor(\log_2 m)^{4/3}\rfloor`$ outside positions per clause. The union of the outside positions may be the whole input. The cap on negative occurrences concerns only the assigned long clauses.

Here are the changes. Replace the interpolation budget throughout [the outside proof](outside.md) and this proof by

```math
 c_0=\lceil 2^{32}(A+1)L\rceil\le c
```

eventually, with $`A\ge1`$ enlarged first if needed for the expanded short clauses. The polynomial image itself and the two promises stay unchanged. Use the cap $`\lfloor mc_0/(4096k)\rfloor`$ and at most $`2^{14}k/c_0`$ groups. Indeed $`k/c_0=\Theta_A(\lambda^{3/2})`$, so the original region cap is still negligible compared to this new cap. The conclusion is now that $`\Omega(k/c_0)`$ groups need more than this new cap of outside negative positions for their long clauses.

Keep the large mask, the thinned mask and their biases unchanged. The group inclusion tails and the activated switching estimates per term before the polynomial union are each at most $`2^{-c_0/2}`$ eventually. To check constants, the image tail is at most $`(8\mathrm e/4096)^{c_0/8}`$, the switching sum is at most $`2\cdot 2^{-8c_0/3}`$ before the inside guesses costing at most $`\exp(c_0/4096)`$, and dropped clauses cost at most $`2(1-1/64)^{1024c_0-\lceil8c_0/\nu\rceil}`$ each. The marked live-set term is $`2^{-\Omega(c_0\lambda/\nu)}`$. Even a factor $`n^{3A}`$ times a polynomial in $m$ is harmless. The separate raw CNF can use this same switching calculation with no inside guess and no preassigned $C$ bits, using live density bound $`2k/m+\theta`$. Its path length $`\lceil8c_0/\nu\rceil`$ fits the path sum. Alternatively the separate raw CNF estimate with $`c_0`$ works directly. The success conditioning still costs $`2^{o(L)}`$.

Finally use $`H_*=\sqrt{k/(uL\nu^2)}`$ and the same $`\pi=C_0H_*\rho\ln(2u)`$. Then $`u\pi c_0\nu=o(1)`$ since $`\ln(2u)=O(\nu)`$ and $`c_0=O_A(L)`$. The simultaneous trial estimate goes through at cost $`2^{O(c_0\nu)}`$. In the last sum $`r=\lceil8c_0/\nu\rceil`$ satisfies $`\log_2(k/r)=O(\nu)`$ as before, so the starting guesses still cost $`2^{O(c_0)}`$. The same holds for records, term names, and group and size choices. Local conjuncts are enforced directly. Both resulting error terms beat this cost. This proves the stated larger range. The smaller budget is not used to bound the menu size of growing-width parity or vector systems.
