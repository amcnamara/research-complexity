# A regional predicate and arbitrary outside positive literals in the same clause

**HOST · family · candidate bound at unrestricted clause width.** Use [the original anchor strip and both promises](reserve.md#target-and-model). A polynomial OR cannot suffice if every clause can combine

* an **arbitrary predicate on one region**, of unbounded internal complexity, and
* **any number of positive literals anywhere**, in this very clause.

This is an obstruction for wide clauses with dense interactions and arbitrary overlapping measurements within a region. The term can additionally impose a separate signed CNF on the whole input. There is also room for negative literals **within** the clauses above. We give a precise restriction on their locations and a necessary condition when that restriction is removed. The [previous test with both signs](raw.md) charged for identifying which raw functions to enforce. Here the regional predicates can select arbitrarily many different conjunctions.

## Group the positions before the draw

Take $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$, and $`L,k,c`$ as before. For each term use its own groups forming a partition, fixed independently of the input, with

```math
 b_0=\left\lfloor\frac{mc}{4096k}\right\rfloor,\qquad
 |H|\le b_0,\qquad \#\{H\}\le 2^{14}k/c .
```

The prescribed regions of [the actual source](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) can be grouped in any order by adding them until the group reaches half the cap and starting again. Each region has size $`o(b_0)`$, so the cap and number bound hold eventually. The lower bound even allows the predicate to read the whole group.

Fix one polynomial description exponent $`A\ge1`$. In a term assign the clauses in question to their respective groups $H$. Write such a clause as

```math
 f(X_H)\ \lor\bigvee_{i\in P} x_i\ \lor\bigvee_{i\in N}\neg x_i ,
 \qquad P,N\subseteq [m]\setminus H .
```

All inside literals may be absorbed into $f$. Let $`N_H`$ be the union of the outside negative positions of **all** clauses assigned to $H$. All terms, these clauses and their literal occurrences are charged under the polynomial description bound, granting arbitrary local computations. Call an assigned group light if $`|N_H|\le b_0`$. This includes groups with no assigned clauses. There is no restriction on positive positions. Also permit a separate ordinary signed CNF of arbitrary width, [the parity conditions](parity.md), and [the clauses with short lists of regional vector targets](lists.md) on the prescribed regions, charged as there.

**Claim.** A cover with all groups light is impossible. More generally on a common required winner every accepting term must have $`\Omega(k/c)`$ distinct groups with $`|N_H|\gt b_0`$. So even if negative literals are allowed in the assigned clauses, only $`o(\log m)`$ exceptional groups per term cannot suffice. The union defining $`N_H`$ includes positions even of clauses that have a true inside predicate on the winner. The argument needs them when considering other inside words.

The group bound is a condition on an actual assigned decomposition. It also applies to any equivalent simplification satisfying the same hypotheses. We do not charge any expansion over activation patterns as actual gates. Purely signed clauses may always go into the separate signed CNF.

## A short path for each activated exterior

Use the [draw with a thinned reserve](raw.md#a-small-live-reserve-inside-the-larger-pool), with the same $`S,C,B,M,M_0,K,W,C',X,R`$ and $`\theta=k\sqrt{\lambda}/m`$. In particular $`X=B\cup C'\cup K`$, $`R=M_0\setminus(B\cup C)`$, and changing any nonempty subset of the pivotal ones in $K$ to as many reserve positions gives a loser if at most $a$ are changed. The success event for the winner has probability at least $`2^{-o(L)}`$. We bound errors before requiring it.

Every group meets the image $S$ in at most $`c/8`$ positions except on an event of probability $`2^{-\Omega(c)}`$. For one group use the interpolation bound at $`d=\lceil c/8\rceil`$,

```math
 \binom{b_0}d(k/m)^d\le (8\mathrm e/4096)^d .
```

Sum over all groups in all terms. The same estimate applies to every light $`N_H`$.

For a given $H$, set the inside bits to $`X_H`$ and discard all assigned clauses with true inside predicate. The remaining outside literals form one signed CNF. Fix all positions of $C$ to their values from $`C'`$. Leave live the exterior positions

```math
 (S\cup M_0)\setminus(H\cup C)
```

and fix the other outside positions from $B$. We assert that simultaneously for all groups and terms the resulting CNF has a decision tree of depth less than $`r=\lceil 8c/\nu\rceil`$, except with probability $`2^{-\Omega(c)}`$ in addition to the image exceptions. This is where the **dependence of activation on the image** must be paid for.

Fix $C$ with its order, a guess for $`|K|`$, and the background inside $H$. Try each $`D\subseteq H\setminus C`$ of size at most $`c/8`$ for $`K\cap H`$. This fixes the activated conjunction for the guess. We require $`D\subseteq S`$ but do not condition on this event. For a specified $j$-set $J$ outside $`H\cup C`$ with $`j+|D|\le c`$, the joint probability of the image requirement and all $J$ live is at most

```math
 (k/m)^{|D|} q^j,\qquad q=k/m+\theta .
```

Use interpolation on $D$ and the subset of $J$ supplied by $S$, summing over that subset. The remaining background is independent of these requirements. Therefore [the signed switching estimate](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#finite-estimate) applies to this guessed formula with the extra factor $`(k/m)^{|D|}`$ multiplying the entire error. Indeed, every inclusion estimate in truncation or decoding takes this factor, as does the total mass bound for the background exceptions. This reasoning is before testing the guess against the pivot rule or imposing the exact background size.

In that estimate take both sign limits equal to $`\lceil1024c\rceil`$, live-count cutoff $r$ and desired depth $r$. Then $`|D|+2r\le c`$ eventually. The chance of seeing too many live positions on any marked clause costs at most $`\binom{2\lceil1024c\rceil}{r}q^r=2^{-\Omega(r\lambda)}`$ per clause before the extra factor. The probability of non-satisfaction on fixed positions for a dropped clause costs at most $`2(1-1/64)^{1024c-r}`$ since the bias and its complement are at least $`1/64`$. The per-query factor is $`O(cq)=O(1/\sqrt\lambda)`$, giving at most $`2\cdot 2^{-r\nu/3}`$ for the path sum. These bounds pay for the guesses since

```math
 \sum_{D\subseteq H}(k/m)^{|D|}\le\exp(c/4096).
```

They also pay for $`n^A`$ terms with polynomially many clauses and groups, and for all size guesses, since $`L=o(c)`$. This proves the simultaneous assertion. We have only switched the actual activated parts on the outside of their respective groups.

## Find groups that can be changed cheaply

Take an accepting term. For each group $H$ keep the queried positions on one accepting path of its activated exterior. Include also the path for the separate raw signed CNF from [the raw calculation](raw.md#raw-clauses-become-short-trees), with fewer than $`\lfloor c/4096\rfloor`$ queries. The sum of path lengths is at most

```math
 (2^{14} k/c) r+c=O(k/\nu).
```

For each group $U$ count the queries in $U$, with multiplicity. The path of $U$ itself has none there. Put $`\eta=2^{-21}`$. Groups with fewer than $`\eta c`$ pivots together have at most $`k/128`$ pivots. Those with more than $`c/\sqrt{\nu}`$ queries together have $`O(k/\sqrt{\nu})`$ pivots, by charging each query once and using the $`c/8`$ cap on pivots per group. Since $`|K|\gt k/16`$, there are $`\Omega(k/c)`$ groups with both

```math
 \eta c\le t=|K\cap U|\le c/8,\qquad
 \text{queries in } U\le c/\sqrt{\nu}.
 \qquad (1)
```

We show that none of these groups can be light in a correct cover.

## Test new inside words on one smaller exterior

For a light $U$ in (1), write $`T=K\cap U`$, $`J=R\cup T`$. Replace $T$ by any $t$-set $`Z\subseteq J\cap U`$, imposing the following inside filters.

1. For all groups other than $U$ the activating inside words are unchanged. Require path agreement on every queried position in $`J\cap U`$ from their paths and from the separate signed CNF. This preserves those paths. As in [the restricted path record](raw.md#only-record-path-queries-in-the-enlargement), guessing the positions and answers in the enlargement suffices. Since $`|J|\le3k\sqrt{\lambda}`$ except on the stated small tail there, the total number of records for up to $`\lfloor c/\sqrt{\nu}\rfloor`$ such queries is $`2^{O(c\sqrt{\nu})}=2^{o(c\nu)}`$.
2. For the additional parity and regional vector conditions take the [inside filters](lists.md#application-with-the-other-clauses) there. These require $`2^{o(c)}`$ possibilities and preserve those parts. They include any extra single-region conditions. Use the original region partition for these conditions and recall that $U$ is a union of its regions.
3. For $U$ itself the activating word may change. Let $`D_0=K\cap N_U`$. Let $`D_1`$ be the positions of $K$ on the actual activated exterior path for $U$, excluding $`D_0`$. They are disjoint from each other and from $T$. We have $`|D_0|\le c/8`$, $`|D_1|\le r`$. Guess the two sets. In every clause assigned to $U$, evaluate the new inside word with $Z$ together with the **smaller exterior**
```math
 ((B\cup C')\setminus U)\cup D_0\cup D_1 .
```
Require all these clauses to pass on this assembled word.

For the correct guesses the true $T$ passes every filter. For step 3, replacing the original exterior by the smaller one leaves the activated tree on its accepting path, as all queried positive pivots are retained and only unqueried pivots can have been removed. The assignments outside the live set and on $C$ were respected. All other assigned clauses already passed on the inside.

Conversely, for **every** new $Z$ passing step 3, restoring the original exterior can only add ones at positions with no negative occurrence among these clauses. Thus each clause still passes. No short tree is required for the exterior activated by this new inside word. In particular there is no selection of a separate tree for every one of the candidate replacements.

## Count the exterior guesses together with the hidden inside set

Fix $`B,C`$, a size guess, the term and group, $`t,J`$, and the specified records and guesses. If a filter passes some column, take its first passing column. For correct records the true column passes. It must be the only one, since another would be a losing replacement still passing the term. Indeed $`t\le c\le a`$, the replacement is contained in the enlarged minimality pool $`P\cup K`$ and omits a pivot.

The attempted column specifies $T$ and hence the old thinned reserve $`R=J\setminus T`$. Charge the factor $`\theta^{-t}`$ in the reserve mass as in [the thinned-reserve count](raw.md#only-record-path-queries-in-the-enlargement). Before conditioning on anything about the large pool we need $`T\cup D_0\cup D_1\subseteq S`$. The total size is at most $`c/4+r\le c`$ eventually. Thus interpolation pays for all three sets, including the sparse exterior guesses. With $`\rho=k/m`$, summing over $`D_0,D_1`$ costs at most

```math
 (1+\rho)^{b_0}\sum_{j=0}^{r}\binom mj\rho^j
 \le\exp(c/4096)(r+1)(\mathrm e k/r)^r
 =2^{O(c)} .
```

Here $`\log_2(k/r)=O(\nu)`$ and $`r=O(c/\nu)`$. In this sum the candidate column can depend on each pair of guesses. Invalid or overlapping guesses are ignored. After summing the masses of $J$, the other factor is

```math
 (\rho/\theta)^t=\lambda^{-t/2}\le 2^{-\eta c\nu/2}.
```

This pays for all path records, filters, exterior guesses, terms, groups and numerical parameters. Together with the earlier exceptions we have a failure probability of $`2^{-\omega(L)}`$, even conditioning on the prescribed winner. This proves the claim.

### With further unrestricted mixed clauses

The same calculation gives a necessary condition if more mixed clauses of arbitrary one-region predicates are appended within price $`n^A`$. For any accepting term and **each** light group in (1), use all the passing columns of filters 1 to 3 instead of the first. The further clauses still factor across $U$. Apply [the simultaneous field bound](flags.md#one-list-for-all-fields) with

```math
 D_*=\left\lfloor\frac{\eta c\nu}{128 A L}\right\rfloor,\qquad
 N_*=\left\lfloor 2^{\eta c\nu/32}\right\rfloor .
```

As in [the raw argument](raw.md#only-record-path-queries-in-the-enlargement), this lists at most $`2^{(1/16+o(1))\eta c\nu}`$ possible columns with a small support, absorbed by the exponent $`\eta c\nu/2`$. Thus for any degree at most $`D_*`$ test over any field on the failure flags of the further clauses, nonzero at no violations, at least $`N_*`$ losing replacements preserving **all earlier conditions** give nonzero values. The true column and filter guesses used here apply simultaneously for every polynomial. The surviving losers may depend on the polynomial.

## Scope and checks

The new obstruction allows **one arbitrary inside predicate per clause** and arbitrarily many outside positive literals, even when every predicate depends on a whole region and all groups interact. If the outside negative positions range over too large a set, $`D_0`$ can cost too much interpolation. Omitting it could make a new inside word appear to pass by relying on a false-to-true change of an outside negative literal. For an arbitrary second regional predicate in place of the raw outside literals, there is also no short exterior tree established here. This is the remaining distinction from the unrestricted mixed question.

[Outside.lean](Outside.lean) proves the clause implication and the smaller exterior certificate, and checks the query charge used to discard expensive groups. Its three reports used only `propext`. Run `python3 -B outside.py` here. The [script](outside.py) checks 31,030 certificates, including 16,132 strict reductions and 124,120 implications on alternative inside words. Omitting protection of the negative positions gave 2,507 false passes. It checks 66 joint inclusion inequalities on a uniform-set surrogate. The switching argument, interpolation and all asymptotics remain hand proofs. No independent review or priority claim.
