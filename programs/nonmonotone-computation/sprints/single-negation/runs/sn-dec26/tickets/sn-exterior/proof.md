# One identified pair suffices with an arbitrary exterior

**Candidate equivalence.** In the [sprint model](../../../../SPRINT.md#opening-independent-review), suppose every allowed source remains realizable after identifying any **one** pair of raw inputs by some one-NOT circuit with binary size and individual default rectangle covers bounded by $`p(B+w+1)`$. Then every allowed source has positive size

```math
S_0(f)\le C N^4+p(C N^4)^2,\qquad N=B+w+1. \qquad (1)
```

Here $C$ is absolute and one can take a nondecreasing polynomial majorant $`p\ge1`$. It suffices to assume the bound for a pair read once per member. Conversely a positive circuit works after any disjoint identifications by wiring, with zero guard and at most one all-one rectangle per matrix. This gives equivalence of the three universal assertions. It decides none of their truth values.

The step beyond the [two modes with a bare hole](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md) is to put the exterior **inside one child** of a new product. An exterior can itself need the very same missing answer many times. We keep track of proofs using that answer and use the same pair to fill all its marked occurrences. We then add contexts that restore the old prime columns. The source to which the hypothesis is applied has at most one miss in total.

## Model and the positive part

The nonuniform source computes one increasing bit exactly on the full cube. Write $`f(x)=H(x,\neg G(x))`$ with positive guard and continuation, allowing arbitrary shared gates. Count all $B$ binary AND and OR gates including the guard, and allow at most one unary NOT. Inputs, fan-out, wires and constants are free. Write $`A=H(x,0)`$ and $`D=H(x,1)`$. Always preserve the high cofactor's proof syntax. In particular keep a one where the NOT output was used. A positive circuit needs no reduction.

Identify words with sets of raw labels. A proof at a gate of $D$ chooses one tagged input at an OR and both ordered inputs at an AND. It ends at raw inputs or one. Zero has no proof. A proof with support $`s(p)`$ is enabled on any superset of that support. The default language accepts a complete proof exactly when $`G(s(p))=0`$. At each physical gate or leaf the rows are subproofs and the columns are single-hole output contexts. Choices at different occurrences are independent. A prime is an actual nonempty row or column that is no union of strictly smaller ones of its type. Identify duplicates. Each member is a union of contained primes by finite descent.

Fix a choice of rows or columns shared across all consumers with at most $`w\ge1`$ primes of the chosen type at each node. Rows require row children. At a column AND with two column children, a prime query passes if its accepted pairs are a union of products of prime child columns. Only failures of such queries count. With no miss [the table construction, (6)–(9)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) suffices.

Suppose the unique miss is at $`V=L\land R`$. Fix **any** representative with exterior support $T$. For proofs $p,q$ at $L,R$ put

```math
a=s(p)\cup s(q),\qquad K(p,q)=[G(T\cup a)=0],\qquad
m(x)=[\exists p,q:\ a\subseteq x,\ K(p,q)]. \qquad (2)
```

A prime query is a set of proofs, so membership in $K$ does not depend on the representative chosen. Compile the positive table circuit with a new input $b$ in place of this one bit. Call its root $`J(x,b)`$. Keep the disjunctions of the specified alternatives with their ordered conjunctions, even in the presence of constants. Wires for singletons and sharing repeated subcomputations are allowed. Use the following rules.

* A row bit marks a prime row. At a leaf use the leaf value for a nonempty prime. At an OR take a marked child representative with its tag, and at an AND a pair of marked child representatives. Contribute this alternative to each prime in a fixed decomposition of the resulting row.
* Reply to an actual context by OR of the marks whose representatives accept it, or by OR of the bits in a prime decomposition of its column, according to type. Use the empty context at the root.
* A column bit asks for an enabled proof in that prime. At a leaf use the leaf value. At an OR combine replies on the two extended contexts. At an AND with a row child, take a marked representative on that side and a reply on the other with this representative fixed, OR over representatives. With two column children take the union of the passing products or return $b$ for the missing bit.

The row invariant is equality of the union of marked rows with the union of enabled rows. It holds at leaves and is preserved by substitution in each actual context. At an AND first fix the right proof to substitute on the left, then fix the resulting actual representative to substitute on the right. Thus at $`b=m(x)`$ the column replies are exact as well. Computing the at most $`w^2`$ conjunctions per gate and collecting the alternatives, or using at most $`w^2`$ context replies of width $w$ and their combinations, costs at most $`W=B(w^2+w^3)`$ binary gates as in the cited construction. Each enabled accepted proof forces $f$ true on its support and hence on the input. Below the guard every enabled proof passes. Consequently

```math
f(x)=A(x)\lor J(x,m(x)),\qquad C_0(x)=A(x)\lor J(x,0)\le f(x). \qquad (3)
```

## Two facts about the compiled proofs

**Exact supports.** A proof of $J$ using the formal leaf $b$ yields a proof of $D$ with one or more occurrences of $V$ left open. Its labels outside the holes are exactly the raw labels of the compiled proof. Filling the holes with any members of $K$ always gives an accepted proof. Filling with arbitrary pairs still gives a syntactically valid proof.

To see this, induct on the rules above, including the alternatives of each reply.

1. A proof of a row mark gives an actual proof of the same raw support whose row contains the marked prime. There are no formal leaves below row gates. The leaf assertion is immediate. The chosen tag or pair of proofs composes to a row containing the one obtained from the representatives. Indeed extend each accepting parent context to a child context and replace the representatives one at a time. The conjunction uses precisely the union of the two supports.
2. For a column bit one obtains a proof with holes that belongs to its column under every permitted filling. At the exception use one hole. At an ordinary leaf use the leaf proof. A reply inherits the assertion for its context by inclusion of the chosen prime or by the row assertion. An OR restores the chosen tag. For a row child at an AND use the actual proof in step 1 in place of the fixed representative, after filling the opposite child. Row containment permits this in the resulting context. For two column children compose the two proofs using the selected product. No exterior labels of a fixed representative are inserted into the proof.
3. The empty-context reply gives the assertion at the output. Interpret any shared subcomputation separately at its occurrences. No simplification using Boolean absorption is needed.

**Completeness after disabling the bit.** An enabled accepted proof in which no occurrence of $V$ belongs to $K$ forces $`J(x,0)=1`$. Indeed, for each enabled subproof with this avoidance property, all prime columns containing it are true at zero. For a general context containing the proof some prime in its decomposition contains it. Row replies are exact independently of $b$. For columns argue upward. At the missing query the premise is impossible. At another query, leaves and ORs follow by restriction and a passing product supplies two containing child primes. With a row child, fix the actual opposite proof. Some active row representative works against it by equality of row unions. The opposite proof still has the avoidance property and answers that extended context by induction. This proves completeness without assuming that disabled bits compute exact tables in general.

An important consequence applies even to a pair unrelated to the particular proof enabling $D$. If $`a\subseteq d`$, then

```math
D(d)=1,\quad G(d)=0,\quad K(p,q)=0
\quad\Longrightarrow\quad C_0(d)=1. \qquad (4)
```

In any enabled proof of $D$ on $d$, replace **all** occurrences of $V$ by the same $`p\land q`$. Acyclicity makes them disjoint and introduces no new occurrence below them. This includes occurrences used through other columns. The result remains enabled, passes since the guard is low and avoids $K$ everywhere. Apply completeness.

## Moving the exterior to its own inputs

Compute a positive $E$ for proofs of $J$ using **at least one** formal leaf. At each gate keep the unrestricted bit at $`b=1`$ and a marked bit. At a formal leaf both bits are one. At all other leaves the marked bit is zero. At OR take the OR of marks. At AND combine unrestricted bits $`u,v`$ and their marks by

```math
(u^+\land v)\lor(u\land v^+).
```

This costs at most $`4W`$ including the unrestricted bits. By unfolding, every proof of $E$ comes from a proof with a mark, with identical raw support, and conversely every such proof has a lift. Retain the formal leaf as a one in both roles. Thus

```math
f(x)=C_0(x)\lor (E(x)\land m(x)). \qquad (5)
```

If $E$ has no proofs we are done. Otherwise use two independent copies $x,y$ of the original raw inputs. Put $`d=x\cup y`$ and define positive signals

```math
I(x,y)=L(x)R(x)E(y),\qquad
g_0(x,y)=G(d)\lor\big(G(T\cup x)\land C_0(d)\big). \qquad (6)
```

Here and below juxtaposition denotes AND. The constant set $T$ just forces wires high. Two properties do different jobs.

* **On proofs**, for every proof of $E$ of support $e$ and every pair of data proofs of combined support $a$,

```math
g_0(a,e)=1-K(p,q). \qquad (7)
```

Fill **every** open occurrence with that same pair. The resulting support is exactly $`a\cup e`$, since at least one hole was present. For a good pair both guard tests in (6) are zero by exact supports and (2). For a bad pair the second guard test $`G(T\cup a)`$ is one. If the first is zero apply (4) on the filled support. This proves (7) independently of which exterior proof is chosen.

* **On the full cube**, $`I(x,y)=1`$ implies $`D(d)=1`$ by the same filling with any enabled proofs. Hence

```math
I(x,y)\big(C_0(d)\lor\neg g_0(x,y)\big)=I(x,y) f(d). \qquad (8)
```

Indeed if $`G(d)=1`$ then $`C_0(d)=f(d)=A(d)`$. If $`G(d)=0`$ and $I$ is true, then $f(d)$ is true and either $`C_0(d)`$ holds or $`g_0`$ vanishes. In particular (7) alone would not justify a monotone extension to arbitrary words.

## Restoring the child columns

Use separate physical copies of the positive cones at $L$ and $R$, retaining all internal sharing within each. They read the same data $x$ even if the original gates coincided or one was a descendant of the other. Use a private copy of $`E(y)`$. Take two fresh raw flags $`\ell,r`$. With $`z=\neg g`$ the only NOT, form

```math
U=((L(x)E(y))\ell)z,\qquad W_*=R(x)r,\qquad
V_*=U W_*,\qquad M=\ell r I(x,y).
```

We add probe branches to supply actual columns that could otherwise disappear. The following list is fixed before building $g$.

1. For each copy of an old internal **column** node in the two cones, take one probe per old prime column there.
2. At $U$ take one probe per old prime column at $L$. At $`W_*`$ do the same for $R$.

A probe $i$ has its own fresh raw bit $`p_i`$, tapped gate $`Z_i`$, and a constant set $`T_i`$ of outside labels from any old representative of the specified prime. Write $`P_*=\bigvee_i p_i`$. Use

```math
\begin{aligned}
g&=\ell r\,g_0(x,y)\lor\bigvee_i\big(p_i G(T_i\cup x)\big),\\[0pt]
h&=V_*\lor\bigvee_i(p_i Z_i)\lor P_*\lor\big(g M C_0(d)\big).
\end{aligned} \qquad (9)
```

Build the final positive branch with private copies of $M$ and the required positive work, sharing $g$ as needed. No tap feeds the guard. Use OR trees to collect the alternatives. Keep the probe products in the syntax even though $`P_*`$ absorbs them. The model imposes no irredundancy constraint. They supply columns without imposing any output obligation when a probe is set.

With a probe on the answer is one. With probes off, either a flag is absent and the answer is zero, or (8) applies. Thus this one-NOT circuit computes a total increasing function, and

```math
h=P_*\lor M f(d),\qquad
f(x)=C_0(x)\lor h(x,x,1,1,\mathbf0). \qquad (10)
```

For the second identity use (5) and $`m\le LR`$. The displayed restriction is made **only after obtaining a positive circuit** for $h$.

### Verification on the high producer of (9)

The positive branch containing $g$ is always rejected on proof supports. Give its private nodes row tables with empty rows. Raw leaves and constants can always use rows of width at most one. In the remaining branches replace $z$ by one.

* A main proof supplies both flags and no probe bits. Its acceptance is exactly $K$ by (7), independent of the proof of $E$. A probe proof supplies one probe and at most one flag. Its acceptance is the specified old prime on the tapped data proof. This holds also for the two top taps because the guard term of the probe ignores $y$.
* Every context of a copied old internal gate induces an actual old column. A path to a direct or higher probe extends the chosen old representative by the path and its fixed siblings inside the copy. A path to the main product extends the old representative at $V$ by the opposite data proof and then the internal path. The flags, exterior computation and constant wire do not affect these answers. This works for all occurrences, including shared ones. Conversely every old prime column at a copied column node occurs by its own probe. The new column family there therefore has exactly the old primes. Indeed it is a subfamily containing all old primes, so every old decomposition remains available and no old prime splits. At old row nodes the new rows are inverse images under the map from new contexts to old ones. This preserves unions, so images under this operation of the old prime rows generate all new rows. The row count cannot rise.
* Use the old types inside both copies, except that leaves may always switch to rows. A passing old product still passes because the required primes at parent and both column children are present unchanged. Neither cone contains $V$.
* On the chain from $L$ to $U$, including $U$, every column is pulled back from an old column at $L$ by forgetting the attached proofs. Paths to the main product and to the top probes establish this assertion, and the latter realize every required prime. The forgetting map is onto because $E$ has a proof and the other attachments have proofs. The same holds from $R$ to $`W_*`$. Give the added chain nodes column tables of width at most $w$. The private $E$ cone uses rows of width at most one. In each context changing its internal proof changes only the exterior proof, which both main and top probe accept or reject independently of this choice. Each new chain AND thus has a row child, as does every probe product.
* The remaining collecting ORs and individual branch roots have at most one context each if built as trees above their inputs. Use columns there, except for the private rejected branch and the positive OR of probe bits, where rows suffice. In particular $`V_*`$ has one context and only OR ancestors. Its sole column is the only possible miss.

This proves width at most $w$ with one shared choice per gate. No step assumes that discarding arbitrary columns preserves product coverage.

### Cost

Ignore unreachable inputs. A connected output cone with $B$ binary gates and any number of unary gates has at most $`B+1`$ distinct leaves by counting edges. There are at most $`(2B+2)w`$ probes and at most $`n=2(B+1)+2+(2B+2)w`$ raw inputs in (9). Each probe costs $`O(B+1)`$ gates even with a separate guard copy and its branches. The two data copies cost at most $`2B`$. Each of the constantly many copies of $`C_0,E`$ costs $`O(B+W+1)`$. All other work including the two main guard tests and union wiring costs $`O(B+1)`$ apart from probe aggregation already charged. The binary cost is $`O(N^4)`$ and the input count $`O(N^2)`$. This is a size argument, with no efficiency assumption on finding representatives or prime decompositions.

## One pair and arbitrary replacement guards

For completeness here is the remaining reduction. Use the [one-pair selectors](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md#two-ways-to-supply-each-old-leaf) with the [edge labels from the independent historical review](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md#independent-check-with-edge-labels). In this section let $n$ be the actual number of raw inputs of (9), now called $X$. Write $`h(X)=H_*(X,\neg g(X))`$. If the guard never goes high, use the positive high cofactor directly.

Take a square grid of side $`s=6(n+1)`$. At each vertex give one fresh raw port to each assignment of bits to the incident edges. Let $P$ require at least one selected port per vertex. Let $Q$ require that some edge is reported both ways among all selected ports at its endpoints, including disagreement at one vertex. These positive tests cost $`O(s^2)`$ since degrees are at most four. Add an $n$-bit bank $a$ and the two fresh bits $u,v$ to be identified. Set

```math
M_a=\bigwedge_i a_i,\qquad b=PM_a u,\qquad c=Qv,\qquad
S=b\lor c,\qquad Y_i=X_i\lor(ca_i).
```

Use a separate copy of the guard on $Y$. In the continuation replace every raw input, constant and NOT output respectively by

```math
X_i^*=(bX_i)\lor(c(X_i\lor a_i)),\qquad
1^*=S,\qquad 0^*=0,\qquad z^*=S\land\neg g(Y).
```

This includes replacing ones in the marked computation. The continuation keeps its positive use of the old guard as part of its own syntax. The answer is $`S h(Y)`$ since with $S$ low all continuation leaves vanish, and with $S$ high they have the required values. This is increasing and costs $`O(N^4+s^2+n)=O(N^4)`$ binary gates including both copies and routing. Each of $u,v$ has one outgoing wire.

**Before identification.** Tag each high proof at a supply by the selector chosen there and collapse supplies to old leaves. A pure first-mode proof omits $v$ and supplies precisely its projected support through $X$. A pure second-mode proof supplies precisely its projected support through $`X\cup a`$ with $`c=1`$. A mixed proof has the bank full and $`c=1`$, so the guard rejects it. Both pure lifts of every proof exist. Thus acceptance requires one common mode and acceptance of the projection.

A context is bare if the path from its hole goes through ORs only. Every other context has a sibling with at least one supplied leaf, even a constant one. Such an exterior can be lifted entirely in either mode. A mixed exterior accepts nothing. For each mode an old row lifts to a row agreeing with it in bare or matching exteriors and empty elsewhere. This preserves unions. Old row nodes therefore need width at most $`2w`$.

For an old column $C$ write $`C^0,C^1`$ for the two sets of pure lifts. A non-bare representative realizes both separate columns, and a bare one realizes their union. A bare column contains every old column at its gate by positivity of the guard. Hence each prime contained in a column with a non-bare representative also has such a representative. Otherwise that prime would be the bare maximum, giving equality and a contradiction. Decompose columns of non-bare contexts by mode. For the bare maximum use both lifts of its prime decomposition, except that if it is itself prime with only bare representatives use its single combined lift. This generates all columns by at most $`2w`$ actual columns.

Every passing product lifts by using the same mode on both sides, taking both modes when the exterior is bare. Each factor is contained in a child column with a sibling, obtained by fixing a proof from the opposite nonempty factor. Hence separate lifts of the required child primes exist. Distribute any further prime decompositions. The only old possible miss at $`V_*`$ has **only bare representatives**, so at most its single combined column can fail.

Give the new supply and selector nodes rows. At a supply there are at most two behaviors by mode. Inside a selector any proof completing that selector forces its required port condition and, for the first selector, the full bank. Selector choices cannot affect the projected support, and in mixtures rejection is automatic. Inside $`X_i\lor a_i`$ either choice supplies the same index in the second mode. Thus these new nodes have at most two prime rows. Use rows at leaves. This preserves consistency and can only waive product tests at old parents. Guard-only nodes do not occur in the high producer. The source satisfies the promised **single** miss bound at width $`2w`$.

**After identification.** Feed $`u=v=t`$. The answer is

```math
t F,\qquad F=(PM_a\lor Q)\,h(X\cup Qa).
```

Apply the hypothesis once. Consider **any** resulting exact circuit with $`B'`$ binary gates and at most $`w'\ge1`$ rectangles per default matrix. Its own accepted proofs imply truth on their raw supports, hence already contain $t$. Replacing $t$ by one preserves their acceptance and every rejection persists by positivity of the new guard. Keep the proof syntax and restrict all uses. Thus the same covers work for $F$ at the same cost. A positive circuit uses a dummy zero guard.

We give the counting argument to specify the resource being extracted. It is the bank test of [the historical (21)–(23)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md#after-identifying-the-pairs), here grouping by exact inside marker sets.

1. If the replacement guard is low on any conflict with $`X=0`$ and the bank full, keep these ports. Varying the bank preserves low guard and the high cofactor computes $`h(a)`$. Otherwise every conflict with the full bank forces high guard.
2. For each bit assignment to all grid edges, select its unique port at each vertex and fill the bank. This is occupied and conflict-free. If the low cofactor agrees with $`h(X)`$ everywhere on any such restriction, it suffices. Otherwise for each assignment it misses a true point, since the low cofactor is below the answer. The guard there is low. Choose an enabled high proof. Its support still has no conflict and forces truth, so it contains every chosen port and every marker.
3. Weight proof occurrences by the number of distinct vertices supplied inside. From weight $`s^2`$ descend via the chosen OR child and heavier AND child to the first weight at most $`2s^2/3`$. Subadditivity gives weight greater than $`s^2/3`$, hence a binary occurrence. Group incidences by physical gate, one covering rectangle and the set of inside markers, at most $`B'w'2^n`$ groups.
4. Fix one reference per group. Splice its inside into any member's exterior. The marker set stays full even with repetitions. The rectangle certifies low guard, so the splice is conflict-free. Truth on its support forces occupancy. Across any edge leaving the reference inside, the far endpoint is therefore supplied by the member's exterior and reports the reference bit. Every member agrees on all such edges. There are at least $`s/3`$ of them. Either at least that many grid rows are mixed, or balance gives both a full and an empty row, hence a crossing in every column.

Each group covers a fraction at most $`2^{-s/3}`$ of edge assignments. Thus, if neither cofactor restriction succeeds,

```math
B'w'\ge 2^{s/3-n}=2^{n+2}.
```

Recursive cofactoring of an increasing bit by $`h_0\lor X_i h_1`$ costs fewer than $`2^{n+1}`$ positive gates. In all cases $`S_0(h)\le B'w'`$. Equations (9)–(10), the selector cost, and $`B',w'\le p(CN^4)`$ give (1) on enlarging the absolute constant. The original guard and the replacement guard need have no relation.

The [independent verdict](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md) concerns only the historical equivalence for simultaneous disjoint pairs with the original one-miss hypothesis and arbitrary redesign. It does not verify the new reduction, the earlier single-pair argument or the separate [local repair condition](https://github.com/amcnamara/research-complexity/blob/120c207521b6591a0dfd3e54930f3770cd7effab/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md). Both universal bounds remain open.
