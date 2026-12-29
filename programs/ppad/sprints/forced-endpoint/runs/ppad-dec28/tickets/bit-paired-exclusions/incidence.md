# Large conflict families meet almost every print

Use [the layered sample](layers.md) with $`P=\tau(a+12)`$. A literal specifies a slot and the absolute background label to put there. The position of a literal is the output coordinate of its record. A requirement is a literal, or a pair of literals on two distinct slots. A hit realizes the whole requirement. Remove any pair asking for the same label in different slots of one record. This is impossible on the entire domain.

We need the following two assertions for arbitrary fixed families, including ones specified after seeing the list. In either case the fraction of prints with **no** hit is $`o(m^{-a-5})`$, uniformly in the family.

| Family | Size | Additional condition |
|---|---|---|
| Unary | at least $`m z^{200}`$ | none |
| Binary | at least $`m^2 z^{600}`$ | each literal occurs at most $`m z^{200}`$ times |

All requirements are counted without repetition. We also need an [upper-tail estimate](#upper-bound-on-unary-load) for arbitrary unary families. The powers are deliberately loose to keep the required independence bounded by a constant.

## Removing exceptional incidences

Write $b_0=1$ for unary and $b_0=2$ for binary. View each literal as an arrow from its position to its desired label, remembering its full slot address. Remove requirements involving any element of $H$ as a position or label. Remove those containing a self arrow, and pairs forming a two-cycle. A fixed position or label occurs in at most $12m$ literals. There are at most $6m$ self arrows and $`O(m^2)`$ two-cycles including slot choices. Thus at least half the requirements remain in either regime using $`p=O(z^2)`$ and the binary degree condition.

Let $N$ denote the remaining number and put $`\mu=N/m^{b_0}`$. Among these requirements the largest fraction involving any particular position or label, in either role, satisfies

```math
q\le O(1/\mu)\quad(b_0=1),\qquad
q\le O(z^{200}/\mu)\quad(b_0=2).
```

A remaining pair can share a position, share a target, form a directed two-link path, or consist of unrelated arrows. All must be considered. The shared-target case uses two different records.

## Where the labels should lie

For each requirement prescribe one occurrence of each **distinct** desired label among all usable entries of all catalogs. In the absence of a path prescribe catalog $T$ for every desired label. For a path $`c\to j\to d'`$, prescribe catalog $T$ for $j$ and $T-1$ for $d'$. Require every position that is not itself a target to be outside all catalogs. Require the entries for distinct targets to be disjoint. Call the requirement placed if all these conditions hold. Thus output positions that are not targets have level $T+1$. The intermediate position of a path has level $T$. Every needed occurrence can be selected by the corresponding record, including two prescribed slots in one record.

For each requirement build a lower bound on the indicator of placement. Sum over assignments of distinct entry indices to its one or two target labels in the prescribed catalogs. An index includes its catalog number. For an assignment take the product of the required membership indicators and multiply it by one minus the total violation count. Compute that count in two steps.

* For every involved label or position, count every other usable entry containing it, excluding only its designated occurrence if it has one.
* Count one further violation if the two assigned entries intersect, when there are two.

If a valid assignment exists it is unique. Every invalid summand is nonpositive or zero. Thus the sum $X$ over requirements and assignments is a lower bound on the number placed. It is a signed sum of terms involving at most three distinct entry indices. Each unsigned term is bounded by one and **requires each index in it to contain some specified involved label**.

For a specified eligible label, the probability of inclusion in one usable entry before catalog filtering is $`(1-o(1))z/m`$. Given nonzero multiplier and inclusion, the multiplier is still uniform nonzero and the flat is the label plus the scaled index subspace. The chance of an ineligible point is at most $`(z-1)(n+1+p)/(m-1)=o(1)`$. This is the [single-entry estimate](../bit-name-exclusions/exclusions.md#mass-outside-the-middle-layer) at `08640bbcb545680505fe123c19ff1e2015314e63`. Given the assigned memberships, the expected violation count from all unassigned entries is $`O(z\sum_i r_i/m)=o(1)`$. Another specified point belongs to an assigned flat with conditional probability $O(z/m)$, and two independently assigned flats through different points meet with probability $`O(z^2/m)`$ by testing points of the first against the second. Conditioning on usability changes these last bounds by bounded factors.

The smaller of the two candidate catalog sizes is $`m/z^{14}`$. Summing the contributions therefore gives

```math
\mathbb E X\ge cNz^{-26}
```

for an absolute constant $c\gt0$. This calculation precedes the catalog checks.

## A centered moment for placement

We give the counting detail because high multiplicities at shared positions or inside a random flat would invalidate independent thinning of the requirements. Take the centered moment of order $2P$ of $X$. In each factor center its individual signed summand. This computation uses at most $6P$ entries so their joint law is independent, even when many entries come from one catalog.

Group factors by the pattern of equalities among their entry indices, treating each factor as using at most three distinct indices. The number of patterns and local choices of roles or violation types is bounded in terms of $P,d$ only. Connect factors when they share an index. A singleton component has mean zero by independence. In the remaining patterns, order each component from a root outward, so that each nonroot touches an earlier index. At least $P$ factors are nonroots.

For completeness here is a bound on the sum of absolute expectations for each such pattern, **after** singleton cancellation. Use independent random data for its distinct abstract entry indices. For fixed catalog types the distribution does not depend on the concrete indices. Summing over their assignments costs at most $`(2m)^f`$ if $f$ distinct indices are used, since $`\sum_i r_i\le2m`$. The types can also be fixed at bounded cost. Ignore inconsistent assignments, or enlarge each sum by allowing all requirements with the indicated roles.

At a factor introducing $l$ new indices, condition on all earlier data. For the absolute centered summand use the unsigned term plus its unconditional expectation.

* The new indices each cost at most $z/m$ for a fixed requirement. For a root, summation over requirements gives at most $`2N(z/m)^l`$.
* At a nonroot, pick one old index in that factor. The actual term requires one of the involved labels to be in that already fixed entry, of size at most $z$. Thus at most $zqN$ requirements contribute. In the unconditional expectation part at least one extra factor $z/m$ is paid. The bound is $`N(z/m)^l z(q+1/m)`$.

These conditional bounds may be multiplied by eliminating the last factor first. The requirement choices for that factor are summed inside its bound. Earlier factors do not use any of the new indices. This procedure uses no independent-label assumption within a flat. Since $`f\le6P`$, we obtain

```math
\mathbb E|X-\mathbb E X|^{2P}\le
C_{P,d} N^{2P} z^{6P}\big(z(q+1/m)\big)^P .
```

Consequently the chance that fewer than $`Nz^{-30}`$ requirements are placed is at most $`O_{P,d}((z^{59}(q+1/m))^P)=o(m^{-a-5})`$. We used $`z^P=\Theta_{a,d}(m^{a+12})`$. Conditioning on the three catalog checks keeps the asserted order.

## Realizing placed requirements

Fix a retained catalog tuple with at least this many placements. Use the actual record selectors but first take independent uniform index bits. Count hits $Y$ on placed requirements only. Each placement has probability at least $`c'/m^{b_0}`$ by the [partner counts](layers.md#choosing-a-record) and uniform indices. Even a shared target gets this bound, since the two records use independent selectors and indices. Thus

```math
\mathbb E Y\ge c'\mu z^{-30}.
```

Every prescribed literal in a placement has probability at most $`z^{16}/m`$ and every prescribed pair at most $`z^{32}/m^2`$ for large $m$. Indeed the entries are unique, only the top two catalogs are used, the smallest has $`m/z^{14}`$ entries, and the same-record joint count uses disjoint triples.

Repeat the centered moment argument with record indices in place of entry indices. At most $4P$ record variables are involved. Use equality patterns among the one or two records per requirement, again deleting singleton components. Define $D=1$ in the unary case and $`D=z^{200}`$ in the binary case. For a root the sum of conditional absolute centered terms over all possible requirements is at most $`2z^{32}\mu`$. For a nonroot the two contributions below give $`O_P(z^{32}D)`$ together.

* In the actual term, each old record has just three realized literals. If all records are old, only $`O_P(1)`$ choices can hit. Otherwise each of the $`O_P(1)`$ old literal choices has at most $mD$ partners in a new record. Each has probability at most $`z^{16}/m`$.
* For the subtracted expectation, a specified old record meets at most $3m$ unary requirements or $`3m^2D`$ binary requirements. Use the individual probability upper bounds.

For a fixed pattern, summing the final requirement first as above is valid. Previously chosen concrete record indices are retained, and each new record may be summed over all indices outside them. There is no need to multiply by another count of concrete record indices, already included in the requirement choices. There are at most $P$ roots, and $D\le\mu$ eventually. The moment is therefore at most

```math
C_P z^{64P}\mu^P D^P .
```

Division by $`(\mathbb E Y)^{2P}`$ costs in total $`O_P((z^{124}D/\mu)^P)=o(m^{-a-5})`$.

Finally use the actual inner sample. For fixed outer data a product of $2P$ centered indicators uses at most $4Ph$ name index bits and has absolute value at most one. The centerings are the comparison means with the catalog fixed. The additive change to the moment is at most

```math
(36m^4)^{2P}2^{4Ph}\beta_*=o(m^{-a-5})
```

by summing the bias over assignments of those bits. The comparison mean is larger than one. At $Y=0$ the centered power equals that mean to the power $2P$. Combining the bounds proves both avoidance assertions.

## Upper bound on unary load

For any fixed set of $m\nu$ literals, apart from a fraction $`o(m^{-a-5})`$ of the list, the number realized is at most

```math
z^{30}(1+\nu). \qquad (1)
```

This includes literals involving anchors and self arrows. Levels zero and one contribute at most $`6(p+s_1)=O(z^{17})`$. For the other levels let $`b_{cy}\le6`$ count the selected slots at position $c$ demanding name $y$. The sum over all $c,y$ is $m\nu$.

For a fixed output layer $i\ge2$ and label $y$, sum $`b_{cy}`$ over the positions in catalog $i$, with multiplicity over its usable entries. Each entry contributes at most $6z$ and the total expectation is at most $`(s_i/m)\sum_c b_{cy}`$. Except with probability $`O_P(z^{-2P})`$ the sum is at most

```math
2(s_i/m)\sum_c b_{cy}+z^3 .
```

Use the [bounded moment estimate](../bit-name-exclusions/exclusions.md#moment-estimate) with scale the larger of its mean and $z^3$. For $i=T+1$ use all positions and put $`s_{T+1}=m`$. Take the union bound over labels and layers. For a given $i$ now expose **only** its output catalog, without any filtering or conditioning on other layers. Write $V_y$ for these sums, using the all-position version for the last level. On the stated good event,

```math
\max_y V_y\le6s_i,\qquad
\sum_y V_y\le 2s_i\nu+m z^3 .
```

The preceding input catalog $i-1$ is independent. The sum of $V_y$ over all labels in its usable entries with multiplicity has expectation at most $`s_{i-1}(2s_i\nu/m+z^3)`$ and contributions bounded by $`6zs_i`$ per entry. Except with probability $`O_P(z^{-2P})`$ the sum is at most twice that expectation bound plus $`z^3 s_i`$. These two-catalog estimates hold jointly by a union bound, also after discarding failing tuples.

Since $`s_i/s_{i-1}\le z^8`$, the upper slot probability $`10/(r_{i-1}z)`$ per entry bounds the mean realized count from these layers under uniform indices by $`O_d(z^{11}(1+\nu))`$. Using the actual least levels can only remove terms from the nonnegative count. Apply the moment estimate once more to the record contributions bounded by three, then the same inner bias comparison as above with at most $6Ph$ index bits, absolute product bound $`3^{2P}`$ and at most $`(2m)^{2P}`$ products. This gives (1), absorbing the few low levels and constants into its slack.
