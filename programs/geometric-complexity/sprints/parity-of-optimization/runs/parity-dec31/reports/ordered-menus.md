# How much can earlier price choices tell us about later coefficients?

**Supervisor result for [signed reuse](../../../../../OBLIGATIONS.md).** Take the smaller [exact wall test](../tickets/po-sum-centers/result.md) at `3383abdb236b32a7d2bcea2534994f72bce66141`. Consider a sequence of disjoint groups of positions in the price perturbation. Suppose we are given the complete ordered prefix for free. How many possibilities for the sets of words using each comparison must still be distinguished?

For $`k=r^2`$ positions and $r$ groups of size $r$, suppose each prefix allows up to $K$ such sets, chosen afresh at each step. A collection of $M$ rules of this kind is allowed, and the full sequence may determine which rule to use. If $`\log_2 K=o(r)`$, then

```math
                    M\ge k^{(1/2-o(1))k}.
```

This holds even for different choices of witnesses on every sequence. **It does not charge a separate physical gate for a different rule.** The cubic example below already needs this much variation on selected approaches.

## Exact scope

Write $`c_x=(0,p(x))`$ for the singles and pair products of the indicator of $`x\subseteq[k]`$ with zero height, $e$ for the unit height vector, and $`H_x=e-c_x`$. The apex cone $X$ requires $`H_x\cdot w\ge0`$ for every $x$. Consider one shared graph of size $s$ on these prices and zero, using exact binary maxima and additions, counted once each under arbitrary fan-out, depth, repetitions and redesign. Every generic simple wall of the apex with a word must have a nonpoint face on at least one maximum, possibly bypassed. There is no output condition.

On a full common normal chamber $T$ meeting the interior of $X$, let $`R_i(T)`$ be the chosen minus opposite slope at physical maximum $i$, with coherent choices even at open ties. On $T$ its reading is the absolute difference of its input values. By [the cone argument](../tickets/po-sum-centers/moves.md#exact-load-accounting), for all words there are identities

```math
                H_x=\sum_i\mu_i(x)R_i(T),\qquad \mu_i(x)\ge0.                 \qquad (1)
```

Indeed every such chamber lies in $X$, since an interior crossing would miss an open wall patch. Its defining inequalities come from the rows $`R_i(T)`$. Apply polyhedral cone duality. The count will only need (1) and the leading signs below.

Take an ordered partition $`(A_1,\ldots,A_r)`$ of $`[k]`$ into groups of size $r$. For each nonempty group $A$ use the price $`w_A`$ with apex one, singles one on $A$, pairs $-2$ within $A$, and other entries zero. Then

```math
                    H_x\cdot w_A=(1-|A\cap x|)^2.
```

Use $`\sum_{j=1}^r t^{j-1}w_{A_j}`$ for positive $t$ tending to zero. These prices are in $X$. Choose one closed chamber as above containing such prices along a sequence tending to the indicated limit. Such a choice exists by finiteness and approximation from the interior. The first nonzero reading $`R_i(T)\cdot w_{A_j}`$ of any row is positive. We allow arbitrary simultaneous witnesses (1) on the chosen chamber, separately for every ordered partition.

## The rules being counted

At a prefix of length $j-1$, let $U$ be the union of the preceding groups and $D$ the set containing just the least element of each of them. For each payload $`a\subseteq[k]`$ test the word

```math
                         x(a)=D\cup(a\setminus U).
```

The map depends only on the prefix. For the current step a comparison supplies the set of payloads $`\{a:\mu_i(x(a))\gt0\}`$. We need only those comparisons whose **first** nonzero reading is at step $j$.

One rule assigns at most $K$ arbitrary subsets of the payload space to each prefix. It covers an ordered partition if for some one choice of chamber and witnesses above, at every step the supplying sets for that step occur on the list assigned to the preceding prefix. The assignment of physical gates to list positions is free and may depend on the future. Repetitions are allowed. A comparison whose set is empty can simply be omitted. Lists on different prefixes share no constraint. One may equivalently prescribe sets of words first and pull them back along $`x(a)`$ when this gives the desired sets.

## Counting all the continuations

Fix one rule and an incoming prefix. Let $F$ be the family of possible next groups $b$ among partitions covered by this rule. For each $b$ choose a single continuation and its witnesses. The earlier gaps of $`x(a)`$ vanish for every $a$. Therefore no comparison with a positive coefficient for this word can have its first nonzero reading earlier than $j$. Otherwise at the earliest such step its positive term cannot be canceled in (1). Consequently

```math
    |a\cap b|\ne1
     \quad\Longleftrightarrow\quad
    a\text{ belongs to at least one of the sets used at step }j
      \text{ for the chosen continuation of }b .                             \qquad (2)
```

This uses $`x(a)\cap b=a\cap b`$. Later readings of earlier rows may have either sign. They have zero coefficient for the tested word. The lists are shared even if the graph chambers, actual coefficients and choices of suppliers differ between continuations.

For each list position use a rectangle with that payload set on one side and the next groups using it on the other. Equation (2) gives an exact cover by at most $K$ rectangles. Apply the [earlier shattering argument](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md#proof). If $F$ realizes every pattern on some $d$ positions, use payloads there and one next group per pattern. The $`3^d`$ disjoint pairs require rectangles avoiding singleton intersections, each covering at most $`2^d`$ disjoint pairs by the Kaibel–Weltge count proved in the [earlier Lean file](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean). Thus $`3^d\le K2^d`$. The Sauer–Shelah bound gives

```math
           |F|\le V(k,K)=\sum_{\substack{0\le d\le k\\3^d\le K2^d}}\binom{k}{d}.
```

At **every** prefix of one rule there are at most this many continuations by one step. The bound applies recursively because the next list is fixed once that prefix is given. Count the leaves for each rule and sum over rules, allowing overlaps. This proves

```math
           \frac{k!}{(r!)^r}\ \le\ M\,V(k,K)^r .                               \qquad (3)
```

For $`K\ge1`$ let $`d_0=\lfloor\log_{3/2}K\rfloor`$. Then $`V(k,K)\le(k+1)^{d_0}`$ by sorted lists with blank padding. The logarithm of the left side of (3) is $`\tfrac12 k\log k-O(k)`$ by the elementary factorial estimates. This gives the stated growth. As a finite check, with $`r=32,K=k=1024`$ the least integer allowed by (3) has 1,116 binary digits.

## What would suffice, and why counting alone fails

A sufficient new step would be the following. After a justified polynomial-cost redesign, every supplied size $s$ graph passing **all** walls admits the simultaneous choices above with $`M\le k^{k/4}`$ and $`K\le2^{(1+\log_2(s+2))^a}`$ for some absolute $`a\ge1`$. Equation (3) then forces $`d_0=\Omega(r)`$, hence $`\log_2(s+2)=\Omega(k^{1/(2a)})`$. Restriction to fewer bits by negative singles on unwanted bits preserves the wall test: expose the apex and words with the other bits zero, take the winning subgraph at that price and set unused increments to zero. Each prescribed simple wall keeps its nonzero direction since that edge already has zero discarded coordinates. Thus the square lengths would suffice. This would transfer by the [section bounds](../tickets/po-sum-centers/sections.md#quantitative-statement) and [signed face necessity](shared-face.md) in their stated models.

The [published cubic control](../tickets/po-sum-centers/levels.md) meets (1) on selected chambers for **every** ordered partition. In its equation (5) the only suppliers at the successive levels are raw comparisons at the least indices. Their coefficients are exactly $`(1-|A_j\cap x|)^2`$. Its other rows have zero reading on the groups. The graph already exhibits the forced variation while missing every generic wall of a word of weight at least two. Hence any proposed bound on $M$ must use more than selected chambers. In particular the number of possible rules is not a gate count. An example precluding the proposed simultaneous choice in every allowed redesign of a full witness would defeat this step. No such result is asserted.

## Reproduction and status

The individual shattering estimate and earliest positive term argument are prior results. Here they are used at each node with arbitrary dependence on the prefix. [Lean](OrderedMenus.lean) imports the two pinned proofs. It verifies the one-step conversion given the leading readings, the branching estimate and the finite leaf bound for overlapping trees. For the one-step lemma keep just the rows with nonempty sets starting at this step. Other rows give zero in the readings through this step. To use a common index type one can pad with zero rows whose coefficients equal the indicator of any listed set, adding a blank list entry only to an empty list when # How much can earlier price choices tell us about later coefficients?

**Supervisor result for [signed reuse](../../../../../OBLIGATIONS.md).** Take the smaller [exact wall test](../tickets/po-sum-centers/result.md) at `3383abdb236b32a7d2bcea2534994f72bce66141`. Consider a sequence of disjoint groups of positions in the price perturbation. Suppose we are given the complete ordered prefix for free. How many possibilities for the sets of words using each comparison must still be distinguished?

For $`k=r^2`$ positions and $r$ groups of size $r$, suppose each prefix allows up to $K$ such sets, chosen afresh at each step. A collection of $M$ rules of this kind is allowed, and the full sequence may determine which rule to use. If $`\log_2 K=o(r)`$, then

```math
                    M\ge k^{(1/2-o(1))k}.
```

This holds even for different choices of witnesses on every sequence. **It does not charge a separate physical gate for a different rule.** The cubic example below already needs this much variation on selected approaches.

## Exact scope

Write $`c_x=(0,p(x))`$ for the singles and pair products of the indicator of $`x\subseteq[k]`$ with zero height, $e$ for the unit height vector, and $`H_x=e-c_x`$. The apex cone $X$ requires $`H_x\cdot w\ge0`$ for every $x$. Consider one shared graph of size $s$ on these prices and zero, using exact binary maxima and additions, counted once each under arbitrary fan-out, depth, repetitions and redesign. Every generic simple wall of the apex with a word must have a nonpoint face on at least one maximum, possibly bypassed. There is no output condition.

On a full common normal chamber $T$ meeting the interior of $X$, let $`R_i(T)`$ be the chosen minus opposite slope at physical maximum $i$, with coherent choices even at open ties. On $T$ its reading is the absolute difference of its input values. By [the cone argument](../tickets/po-sum-centers/moves.md#exact-load-accounting), for all words there are identities

```math
                H_x=\sum_i\mu_i(x)R_i(T),\qquad \mu_i(x)\ge0.                 \qquad (1)
```

Indeed every such chamber lies in $X$, since an interior crossing would miss an open wall patch. Its defining inequalities come from the rows $`R_i(T)`$. Apply polyhedral cone duality. The count will only need (1) and the leading signs below.

Take an ordered partition $`(A_1,\ldots,A_r)`$ of $`[k]`$ into groups of size $r$. For each nonempty group $A$ use the price $`w_A`$ with apex one, singles one on $A$, pairs $-2$ within $A$, and other entries zero. Then

```math
                    H_x\cdot w_A=(1-|A\cap x|)^2.
```

Use $`\sum_{j=1}^r t^{j-1}w_{A_j}`$ for positive $t$ tending to zero. These prices are in $X$. Choose one closed chamber as above containing such prices along a sequence tending to the indicated limit. Such a choice exists by finiteness and approximation from the interior. The first nonzero reading $`R_i(T)\cdot w_{A_j}`$ of any row is positive. We allow arbitrary simultaneous witnesses (1) on the chosen chamber, separately for every ordered partition.

## The rules being counted

At a prefix of length $j-1$, let $U$ be the union of the preceding groups and $D$ the set containing just the least element of each of them. For each payload $`a\subseteq[k]`$ test the word

```math
                         x(a)=D\cup(a\setminus U).
```

The map depends only on the prefix. For the current step a comparison supplies the set of payloads $`\{a:\mu_i(x(a))\gt0\}`$. We need only those comparisons whose **first** nonzero reading is at step $j$.

One rule assigns at most $K$ arbitrary subsets of the payload space to each prefix. It covers an ordered partition if for some one choice of chamber and witnesses above, at every step the supplying sets for that step occur on the list assigned to the preceding prefix. The assignment of physical gates to list positions is free and may depend on the future. Repetitions are allowed. A comparison whose set is empty can simply be omitted. Lists on different prefixes share no constraint. One may equivalently prescribe sets of words first and pull them back along $`x(a)`$ when this gives the desired sets.

## Counting all the continuations

Fix one rule and an incoming prefix. Let $F$ be the family of possible next groups $b$ among partitions covered by this rule. For each $b$ choose a single continuation and its witnesses. The earlier gaps of $`x(a)`$ vanish for every $a$. Therefore no comparison with a positive coefficient for this word can have its first nonzero reading earlier than $j$. Otherwise at the earliest such step its positive term cannot be canceled in (1). Consequently

```math
    |a\cap b|\ne1
     \quad\Longleftrightarrow\quad
    a\text{ belongs to at least one of the sets used at step }j
      \text{ for the chosen continuation of }b .                             \qquad (2)
```

This uses $`x(a)\cap b=a\cap b`$. Later readings of earlier rows may have either sign. They have zero coefficient for the tested word. The lists are shared even if the graph chambers, actual coefficients and choices of suppliers differ between continuations.

For each list position use a rectangle with that payload set on one side and the next groups using it on the other. Equation (2) gives an exact cover by at most $K$ rectangles. Apply the [earlier shattering argument](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md#proof). If $F$ realizes every pattern on some $d$ positions, use payloads there and one next group per pattern. The $`3^d`$ disjoint pairs require rectangles avoiding singleton intersections, each covering at most $`2^d`$ disjoint pairs by the Kaibel–Weltge count proved in the [earlier Lean file](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean). Thus $`3^d\le K2^d`$. The Sauer–Shelah bound gives

```math
           |F|\le V(k,K)=\sum_{\substack{0\le d\le k\\3^d\le K2^d}}\binom{k}{d}.
```

At **every** prefix of one rule there are at most this many continuations by one step. The bound applies recursively because the next list is fixed once that prefix is given. Count the leaves for each rule and sum over rules, allowing overlaps. This proves

```math
           \frac{k!}{(r!)^r}\ \le\ M\,V(k,K)^r .                               \qquad (3)
```

For $`K\ge1`$ let $`d_0=\lfloor\log_{3/2}K\rfloor`$. Then $`V(k,K)\le(k+1)^{d_0}`$ by sorted lists with blank padding. The logarithm of the left side of (3) is $`\tfrac12 k\log k-O(k)`$ by the elementary factorial estimates. This gives the stated growth. As a finite check, with $`r=32,K=k=1024`$ the least integer allowed by (3) has 1,116 binary digits.

## What would suffice, and why counting alone fails

A sufficient new step would be the following. After a justified polynomial-cost redesign, every supplied size $s$ graph passing **all** walls admits the simultaneous choices above with $`M\le k^{k/4}`$ and $`K\le2^{(1+\log_2(s+2))^a}`$ for some absolute $`a\ge1`$. Equation (3) then forces $`d_0=\Omega(r)`$, hence $`\log_2(s+2)=\Omega(k^{1/(2a)})`$. Restriction to fewer bits by negative singles on unwanted bits preserves the wall test: expose the apex and words with the other bits zero, take the winning subgraph at that price and set unused increments to zero. Each prescribed simple wall keeps its nonzero direction since that edge already has zero discarded coordinates. Thus the square lengths would suffice. This would transfer by the [section bounds](../tickets/po-sum-centers/sections.md#quantitative-statement) and [signed face necessity](shared-face.md) in their stated models.

The [published cubic control](../tickets/po-sum-centers/levels.md) meets (1) on selected chambers for **every** ordered partition. In its equation (5) the only suppliers at the successive levels are raw comparisons at the least indices. Their coefficients are exactly $`(1-|A_j\cap x|)^2`$. Its other rows have zero reading on the groups. The graph already exhibits the forced variation while missing every generic wall of a word of weight at least two. Hence any proposed bound on $M$ must use more than selected chambers. In particular the number of possible rules is not a gate count. An example precluding the proposed simultaneous choice in every allowed redesign of a full witness would defeat this step. No such result is asserted.

## Reproduction and status

The individual shattering estimate and earliest positive term argument are prior results. Here they are used at each node with arbitrary dependence on the prefix. [Lean](OrderedMenus.lean) imports the two pinned proofs. It verifies the one-step conversion given the leading readings, the branching estimate and the finite leaf bound for overlapping trees. For the one-step lemma keep just the rows with nonempty sets starting at this step. Other rows give zero in the readings through this step. To use a common index type one can pad with zero rows whose coefficients equal the indicator of any listed set, adding a blank list entry only to an empty list K\ge1`$. The geometric hypotheses, passage to ordered partitions, counting of partitions, asymptotics and physical interpretation are written arguments. [Exact replay](ordered_menus.py) covers 32,640 two-set choices, 116 small ordered partitions, 20,032 payload tests and a prefix-dependent example. Priority and independent review are open. No unrestricted growth or class conclusion is established.

```sh
c=3383abdb236b32a7d2bcea2534994f72bce66141
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
p=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer
t="$(mktemp -d)"
git show "$c:$p/Buckets.lean" > "$t/Buckets.lean"
git show "$c:programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/Levels.lean" > "$t/Levels.lean"
python3 -B "$r/ordered_menus.py"
node graph/github_math.cjs "$r/ordered-menus.md"
(
  cd lean
  export LEAN_PATH="$t:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Buckets Levels
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" -o "$t/$f.olean" "$t/$f.lean" || exit 1
  done
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/OrderedMenus.lean"
)
```
