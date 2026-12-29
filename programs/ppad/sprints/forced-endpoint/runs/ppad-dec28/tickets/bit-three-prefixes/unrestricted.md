# What arbitrary colour separators can share

**Candidate for unrestricted Boolean circuits on the explicit print.** For every fixed $K\ge2$, the following polynomial-size hypotheses are equivalent, with no assumptions about factorization through a prefix tree.

1. Colour on same-colour exact-three prints has polynomial circuits.
2. On **all** source-valid prints with exactly three answers, even of mixed colours, one polynomial-size joint circuit can output a single eligible vertex per row.
3. On constant-red exact-three prints, the minimum deletion statistic for prefixes of **one chosen word** is polynomial for even one positive polynomially bounded group parameter, inside just $101$.

Statement 3 allows arbitrary joint gate reuse, and every smaller group after a deletion can use an entirely different DAG and select a different word on every row. In the forward implication of 1 to 2, every call is to a separator whose answer on a mixed row is free. No consistency across the calls is required. A linear number of parallel copies at linear vertex width suffices, with polynomial additional gates. This proof concerns sizes of finite Boolean DAGs. It uses no oracle or computational hardness premise in its conclusion.

**Distinguish existence.** The [original question](three.md) asks about existential prefix bits. These give a stronger interface than agreement bits. The result above concerns choice. The [explicit separation](existence.md) gives zero choice cost and linear existential cost on the same subfamily, and characterizes the full polynomial existential price by a unique-witness hypothesis. The distinction matters even for arbitrary redesign.

## Quantitative statement

Use [the original print and prices](three.md#prices), including wires, names, truth tables and padding in $N$. Add a locality subscript and a width argument. Write $F_K(m)$ for the unrestricted colour optimum on $U$, and $W_K(m)$ for the least gate count of a single DAG producing all $m$ bits of one answer on **every** exact-three print, mixed included. No choice rule is fixed a priori. For every fixed $K\ge1$ and a sufficiently large integer $c_K$, put $M=c_Km$. Then

```math
F_K(m)\le W_K(m)
\le O(m)F_2(M)+N^{O_K(1)}.
\qquad (1)
```

The first inequality uses one output wire. In the second the printed queries have locality two and $O_K(N)$ bits each, and the polynomial term includes **all** preparation and output costs. The constant factor in front of $F_2$ is absolute apart from the factor $m$. A locality-two query can be printed at any larger fixed cap by padding. Thus a polynomial bound at one fixed $K\ge2$ in item 1 implies item 2 at every fixed locality. No converse from a unary-only hypothesis is asserted.

The [compiler and gate counts](printing.md) are part of the proof. Given the input print and any fixed Boolean label $L$ of the old vertex with $O(m)$ gates, it supplies a width-$`M`$ print of exactly three answers, in bijection with the old ones and with first bits $L(x)$. It need not preserve the actual internal paths. The **original** pair-prefix proof still uses just coordinate permutations of the unchanged graph. Here we explicitly allow new printouts as inputs to copies of an arbitrary separator.

The essential property of a call on $L$ is

```math
a_L\in\{L(x^1),L(x^2),L(x^3)\},
```

where $x^1,x^2,x^3$ are the unknown answers in any order. This follows from exactness on unanimous rows, since a mixed binary image already contains both possible replies. In particular the calls never promise to answer whether **some** label is one.

## Turning independent mixed replies into one word

Use the following fixed family of labels. The choices are constants of the nonuniform comparison, depending only on width. There is no random tape.

**Separate symbol triples.** Let $h$ be the least positive integer with $q=2^h\ge128\lceil m/h\rceil$. Write $k=\lceil m/h\rceil$ and $s=128k$. Minimality gives $q\le512k$ since $h\ge2$ and $\lceil m/(h-1)\rceil\le2k$. Thus $h=\Theta(\log(m+1))$, $k h=O(m)$ and $s\le q$. Work over an alphabet $Y$ of $q$ elements.

Fix $256h$ Boolean tables on $Y$ so that any two disjoint nonempty sets of at most three symbols have opposite constant images in at least one table. Indeed consider triples allowing repetitions. For a fixed disjoint pair a random table separates in either direction with probability at least $1/32$. There are at most $q^6$ ordered pairs and $`q^6\exp(-8h)<1`$. This is a standard separating family argument. It proves existence of fixed tables, all of whose entries are included in the label circuits.

**Positions.** Identify $Y$ with the field of order $q$ in a fixed binary basis. Pad the word to $kh$ bits and use its blocks as ascending coefficients of a polynomial $p_x$ of degree less than $k$. Use $s$ distinct fixed field elements $\alpha_i$. The symbol at $i$ is $p_x(\alpha_i)$. This is a binary linear map from $m$ bits to $h$ bits. It costs only $O(m)$ gates at a fixed $i$. Group input bits according to their column in this linear map. Aggregate each group by XOR at total cost $O(m)$, then combine the at most $q$ aggregates separately in the $h$ outputs for $O(qh)=O(m)$ gates. Each XOR costs a constant number of Boolean gates. A Boolean table on the resulting symbol costs $O(q)$ gates by a binary multiplexer tree. This avoids paying $mh$ gates in each label circuit.

For each position and each separating table use one labelled print and one separator copy. There are $256hs=O(m)$ of them. Let $T_i$ be the set of at most three true symbols there. A set of at most three symbols is **compatible** if the image under each table contains the received bit for that table. $T_i$ is compatible, even if each mixed reply chose a different answer. Take any compatible triple of symbols allowing repetitions, and let $B_i$ be its underlying set. A fixed priority choice among $q^3$ triples costs polynomially many gates, with arbitrary defaults on impossible replies.

If $B_i$ missed $T_i$, a separating table would require the same received bit to be two opposite constants. Thus $B_i$ meets $T_i$. Summing over positions gives one fixed true word $x$ with $p_x(\alpha_i)\in B_i$ in at least $t=\lceil s/3\rceil$ positions. In this step different positions can be accounted for by different words. [Agreement.lean](Agreement.lean) verifies exactly this passage from per-test legality to a single index attaining the bound.

**List bound and cost.** Use the standard polynomial reconstruction theorem of [Sudan, Theorem 5, p. 8](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=8). Its input consists of distinct **pairs**, permitting repeated first coordinates. Use the $P$ distinct pairs $(\alpha_i,b)$ for $b\in B_i$, so $s\le P\le3s=384k$. Use degree bound $k$ for convenience. The threshold in that manuscript is at most

```math
\left\lceil k\sqrt{2(P+1)/k}\right\rceil
\le28k\lt 42k\le t.
```

The deterministic option in [Section 2, note following step D, p. 6](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=6) permits polynomial dependence on the field size. Here $q=O(k)$. Hence this standard list operation has polynomial-size exact Boolean circuits, by unrolling the polynomial time bound, charging all bit operations. Variable list length can be handled by compacting distinct pairs and selecting the fixed-length instance for each possible $P$. No field computation or advice about the input rows is free.

For an explicit cap, if $a$ distinct degree-at-most-$k$ polynomials each have at least $t$ matches, retain exactly $t$ incident pairs per polynomial. The loads on the $P$ pairs sum to $at$, and their squared sum is at most $at+a(a-1)k$ because two different polynomials agree at at most $k$ evaluation points. By Cauchy–Schwarz, for $`a>0`$,

```math
a(t^2-Pk)\le P(t-k).
```

Using $42k\le t\le43k$ gives $a\le384\cdot42/(42^2-384)\lt 12$. Thus at most eleven candidates need checking. Keep the correctly padded coefficient words of degree less than $k$, including the zero polynomial if listed. One is an original answer. Reject the original source and test exclusive incidence on the original print, without a colour filter. The [lookup bound](three.md#gates-and-completions) including the two compositions is $O_K(m\log^3(m+1))$ per candidate. A priority multiplexer returns all bits from the **same** successful candidate. This proves (1). Neither a coherent separator across calls nor a known source-to-sink pairing was used.

**Why linear order in label calls is natural.** If the only observations are legal Boolean label replies and at most $L$ candidate tests, a depth-$`b`$ deterministic query tree can cover at most $2^b L$ pairwise disjoint hidden triples. Follow only negative responses to verification until a proposed hit, branching both ways at label calls. Each root-to-leaf path tests at most $L$ words including a final proposal, and a word can hit at most one member of the disjoint family. A successful transcript ending early at a test can be charged to any leaf extending its all-negative continuation with the same history up to that test, truncating at the stated budgets. By the [unary realization](observations.md#model-and-realization) one can take $\lfloor2^{m-1}/3\rfloor$ disjoint triples. Thus polynomial verification budgets require $b\ge m-O(\log m)$ in this limited observation model. The gate inequality (1) remains an upper bound only.

## Arbitrary redesign and actual deletion prices

For an arbitrary subset $D$ of the exact-three rows, let $J_D(T)$ be minimum size for the following joint outputs. On each row some **one** answer must have exactly the reported prefix indicators for all $u\in T$. The witness can vary by row. Only the requested bits must be output. When a single prefix is queried, both choices are legal on disagreement. Write $`D_K(m)=J_R(\{101\})`$ on constant-red rows. Let $Z_k^J(R)$ denote the maximum least deletion loss for $J_R$ in the [same two frontier conventions](three.md#a-consequence-for-shared-deletion-costs) restricted to descendants of $101$, including that node. The symbol $k$ here is a group parameter unrelated to the coding dimension.

The [marked print](printing.md#a-unanimous-physical-prefix) and deletion descent give

```math
\begin{aligned}
F_K(m)&\le D_2(M)+N^{O_K(1)},\\[0pt]
D_K(m)&\le O_K(km\log^3(m+1))+k(m-3)(1+Z_k^J(R)),\\[0pt]
J_D(T)&\le W_K(m)+O(m|T|).
\end{aligned}
\qquad (2)
```

For the first line the target has all answers red. Every answer begins with $101$ if the input colour is one, and none does if the colour is zero. For the last line reuse the very same selected word for all comparisons. The middle line needs care with free choices.

* Replace a demand by its two children. Any joint optimum for the resulting set supplies a suitable parent bit by one OR, witnessed by that **same** word. Hence the old minimum is at most the new one plus one. This step would not follow from separate promises allowing two inconsistent child answers.
* Whenever there are excess demands, remove a node of minimum deletion price. At that step the difference is precisely between two fresh unrestricted minima. Neither stored witnesses nor gates need survive deletion. Split one at a time, capping at $k$ after each split, or split the whole level first for the one-depth version. At most $k$ splits and $k$ paid removals per level suffice.
* At the leaves directly check each demanded vertex and assert only the first successful one, if any. When none succeeds, the all-zero vector is witnessed by an answer outside the group. This priority step matters because reporting two actual positive leaves would violate coherence. There are at most $k$ tests and a linear number of priority gates.

Restricting a group can only lower its price on the same rows. Each deletion is therefore at most the full price in the last line. With polynomial group size this proves 2 implies 3. A polynomial bound in 3 implies polynomial $D_K$ by descent, and hence polynomial $D_2$ by padding the locality cap. The first line proves 3 implies 1. The group parameter can be any fixed positive polynomially bounded function of the full print length. A polynomial bound for just one such function on $R$ suffices. Under item 1 the upper bound holds on **every** subfamily, whether or not the root happens to be easy there.

This is a necessary and sufficient condition on unrestricted size. It proves no superpolynomial lower bound. The chosen-word price gives a test for sharing because a proof of hard coherent deletion on the constant-red slice would rule out **any** small separator, including one that uses no prefix outputs at all.
