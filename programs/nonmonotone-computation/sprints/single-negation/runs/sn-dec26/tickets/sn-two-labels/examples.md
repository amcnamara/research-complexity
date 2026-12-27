# How large can a list have to be?

The [selection argument](proof.md#applying-the-family-test-to-an-actual-prime) allows arbitrary families. We can realize both exponential families at width four and quadratically many indispensable supports **per left prime** at a genuine missed product. In the latter example even the full assembled query needs every indicated list entry if it keeps the exact form (6)–(8). The output nevertheless has a short positive circuit.

## One missing label, then two

Write $N$ for the number of distinct supports in a family, and $`a_u`$ for the number containing label $u$. Under the one-missing-label promise the number of incomplete supports is $`\sum_{u\notin X}a_u`$. Hence completion is equivalent to

```math
\sum_{u\in X}a_u\ \ge\ 1+\sum_u a_u-N .
```

This verifies the proposed one-label threshold. Each coefficient has at most $`n+1`$ bits, since supports can be deduplicated. To implement the comparison positively, deal with trivial thresholds first. For positive threshold $T$ at most the total weight, pick $r$ with $`2^r`$ larger than the total, add the nonnegative constant $`2^r-T`$, and test for carry out of $r$ positions. At each binary position add in unary the input bits selected by the corresponding weight bits, one constant bit and the preceding unary carry. Use prefix threshold tables on at most $`2n+2`$ bits and take the even thresholds for the next carry. It stays at most $`n+1`$. This costs $`O(r(n+1)^2)`$ binary gates with $`r=O(n+1)`$. The degree-one list in [the proof](proof.md#extensions-and-the-first-missing-implication) gives another implementation.

At two missing labels take $`\mathcal F=\{\{1,2\},\{3,4\}\}`$. The missing counts sum to two on each of $`12,34,13,24`$, writing adjacent digits for a set. The first two words are true, the other two false. Even a weighted threshold on raw bits with arbitrary real coefficients fails. The sum of the first two incidence vectors equals the sum of the last two, contradicting strict separation of the two classes. The two-term positive DNF works.

For general fixed $k$, take all $k$-subsets. Each is the only contained member at its own word, so $`\binom nk`$ terms can be necessary in a subfamily. For arbitrary families with **growing** allowed deficit, even unrestricted positive circuit size has no uniform polynomial bound in $n$. Let $`t=\min(k,\lfloor n/2\rfloor)`$. Every subfamily of the $t$-sets satisfies the promise on every word, and the $`2^{\binom nt}`$ choices give distinct answers on the layer of weight $t$. At most

```math
(n+s+2)\big(2(n+s+2)^2\big)^s
```

circuits of size at most $s$ need be considered, padding by unused binary gates and specifying one output. For $k$ tending to infinity the base-two logarithm of the first count exceeds that of the second for any fixed polynomial $s$. This counts arbitrary family descriptions. It supplies no lower bound for families specified by small one-NOT sources.

## A source with a forced miss

Generalize the [four-position control](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.py) at the [lift-price revision](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-lift-price/result.md). Take $`b\ge1`$ copies of each of four positions on each side, with raw labels $`x_{j,h},y_{j,h}`$ for $`j\in[4],h\in[b]`$. A group signal $`X_j`$ or $`Y_j`$ is the OR of its copies. Use a main tag $s$, a separate probe tag $`p_u`$ for every one of the $`8b`$ copy labels $u$, and a common block $Z$ of $`2m`$ fresh bits, with $`m\ge0`$. There are $`n=16b+1+2m`$ inputs.

Let $`Z_X`$ require the entire block, $`Z_Y`$ at least $m$ of it. Use the prefix threshold recurrence, so right block proofs choose exactly $m$ different bits. For zero block size take ones. Let $`\mathcal A`$ be the six two-element subsets of the four groups. Write $`X_A=\bigwedge_{j\in A}X_j`$ and similarly on the right. Use

```math
L=Z_X\land\bigvee_{A\in\mathcal A}X_A,\qquad
R=Z_Y\land\bigvee_{A\in\mathcal A}Y_A,\qquad V=L\land R,
\qquad
D_0=(s\land V)\lor\bigvee_u(p_u\land L_u),
```

where $`L_u=L`$ for left copy labels and $`L_u=R`$ for right ones. Use the **same** child gates in every branch. Let $`C_u`$ be the set of copy labels on the side of $u$ except $u$ itself. With $`[\,\cdot\,]`$ denoting an indicator, use the guard

```math
G=\left(s\land\left[\sum_{j=1}^4 X_jY_j\ge2\right]\right)
  \lor\bigvee_u \left(p_u\land\left[\sum_{v\in C_u}v\ge2\right]\right).
```

Among proofs of $`D_0`$, a main proof passes exactly for two different group pairs $`A\ne B`$. A probe proof passes exactly when its chosen copies include $u$. Each proof has just its own tag. Let $`P_u`$ require the side's block condition, the copy $u$ itself and some copy in a different group on that side. The following positive circuit computes existence of an enabled accepted proof of $`D_0`$.

```math
F_+=\left(s Z_X\land\bigvee_{A,B\in\mathcal A,\ A\ne B}X_A Y_B\right)
    \lor\bigvee_u(p_u\land P_u).
```

Use juxtaposition for AND. The source is $`f=(\neg G\land D_0)\lor(G\land F_+)`$. If the guard is low then every enabled proof of $`D_0`$ passes. Thus on the entire cube $`f=F_+`$ is increasing. Give the guard and positive completion private binary gates separate from $`D_0`$. They may share with each other. In the high cofactor every proof through $`G\land F_+`$ is rejected, since it contains a proof of $G$. Its private nodes have empty tables. All omissions of one copy in the guard take linear total size using the prefix and suffix thresholds through two. The constant number of group pairs, the group ORs, probe work and two block conditions give total binary cost $`O(b+(m+1)^2)`$ including both private circuits. The single NOT is additional.

## The actual columns

At either child of $V$ each probe gives the column requiring its named copy. A main context, with the other child fixed, takes the union of the copy columns outside the other child's two groups. No other nonempty columns occur. The $`4b`$ copy columns are incomparable, so they are exactly the primes. The $`6b^2`$ distinct copy pairs give incomparable rows by their probe answers. Variations of the right block do not change a row. Thus all these rows are prime and both children must use columns at width $`w=4b`$.

The single main column at $V$ is prime. No product of two prime child columns fits. For any two named copies on opposite sides, select the same group pair containing both their group indices, adding any second index if they coincide. Choose copies as required. This pair is rejected. Accepted pairs exist, so the query misses.

The width is achievable with just this miss. Use rows inside the block circuits and group ORs. Block choices are indistinguishable to the guard, and group ORs have at most $b$ choices. The two-group ANDs take row children. Their columns and those of the ORs forming the six-way choices are restrictions of the side columns to the available pairs. Every nonempty such column is a union of restrictions of the copy columns, which are themselves available by the probes. There are at most $`4b`$ primes. Use columns there and for the block conjunctions at $L,R$, which each take a row child. Above the join, main and probe branches and their aggregation have a single path per internal gate to the root. Use columns, with row children for tags and the fixed one. All remaining gates pass. Replacing the supplied source by the exhibited positive completion removes the obstruction altogether.

## Two different extremes in the same construction

Each accepted pair adds exactly two distinct right labels because its left proof contains the whole common block. Fix the left prime for a copy in group $j$. Its family (6) consists of **all** right proofs whose group pair avoids $j$. If the pair contains $j$, a left proof through the named copy can match its groups. If it avoids $j$, no such match is possible. Thus the number of distinct right supports is

```math
3b^2\binom{2m}{m}. \qquad (9)
```

* With $`b=1`$ the width is four. Formula (9) grows exponentially in $m$ and superpolynomially in the source size. All these supports have the same cardinality. In this particular example the block can be ignored on inputs activating the left prime, so even the representative list may be larger than necessary.
* With $`m=0`$ each list has $`3b^2=\Theta(n^2)`$ entries. **Every one of the $`12b^3`$ incidences across the lists is indispensable in (7), even allowing (8).** For a named left copy in group $j$ and a listed right pair in groups $`a,c`$, turn on just that copy, one left copy in group $a$, and that right pair. Turn on the main tag only among tags. There is a unique enabled proof on each side. Only the two left copy primes are active. The prime in group $a$ excludes this right pair from its list. On the right, the only active primes are the two chosen copies, so even (8) can succeed only for this right pair. Deleting the indicated incidence therefore loses a true answer with every other entry present.

This is a sharp order bound on the **number of entries** in the specified representation. Repeated right tests can share a wire, and the output itself has the short factorization $`F_+`$.

## Comparing the two gaps

The [selected-column condition](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit) compares the maximum size of a **union of selected column positions** in a rejecting rectangle with a detection threshold for a single pair. In our construction each pair has four positions on the full list. A nonempty rejecting rectangle must have the same group pair on both sides throughout. Its union can have $`4b`$ positions, attained by enabling every copy of two matching groups on both sides and the whole block. Thus even for realizable rectangles the full-list gap at threshold four is $`4b-4`$, while the support difference stays two.

This comparison concerns the full list. Smaller projections can help. Select one left copy in group $j$ and two right copies in distinct groups outside $j$. Their three columns can never all occur in a rejecting union. Threshold three works, and the $`12b^3`$ such tests cover every accepted pair. Conversely, in the [earlier block example](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/examples.md) each side chooses $k$ copies in each of $t$ disjoint blocks on disjoint labels. Every accepted right proof adds $`kt`$ labels although the separate block tests have gap at most two. Neither proof needs the other parameter bounded in these examples.

## Reproducible checks

[slices.py](slices.py) computes the tables from actual inside and outside supports and checks the minimum number of misses at the stated width. It checks both (7) and (8) against explicit binary circuits for the guard, high branch and positive completion. The smallest case includes the entire private branch in its proof enumeration. For larger cases that branch is omitted from the enumeration since every one of its proofs is rejected. It is still built, priced and evaluated. The two smallest cases exhaust the cube. For each other case the script uses the all-zero and all-one words, twelve group patterns and 1,024 reproducible pseudorandom words. At zero block size the individual incidence checks exhaust all accepted pairs independently of the sampled words.

| Copies $b$ | Half-block $m$ | Binary gates | Width | Right supports per prime | Retained | Words |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 267 | 4 | 3 | 3 | 131,072 |
| 1 | 1 | 271 | 4 | 6 | 6 | 524,288 |
| 2 | 0 | 435 | 8 | 12 | 12 | 1,038 |
| 3 | 0 | 603 | 12 | 27 | 27 | 1,038 |
| 1 | 3 | 319 | 4 | 60 | 27 | 1,038 |
| 1 | 5 | 415 | 4 | 756 | 65 | 1,038 |
| 2 | 2 | 457 | 8 | 72 | 32 | 1,038 |

[circuits.py](circuits.py) independently computes the upward closures of accepted supports for the query and the high output, then compares both positive replacements on every word. It uses the [exterior controls](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/exterior.py) with an essential tag, redundant exterior and repeated join. These cover 131,072, 65,536 and 2,048 words respectively. Of 300 [templates](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/templates.py) per type with seed 261226, 84 separate, 160 identical and 167 nested child instances had the specified single miss. All 105,216 instance-word checks for each replacement passed. These controls can be completed by a private positive low branch as above. They test local composition, with no claim of a lower bound for other sources.
