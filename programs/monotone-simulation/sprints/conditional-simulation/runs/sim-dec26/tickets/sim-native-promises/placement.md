# When can a signed band be made positive by fixing edges?

**NATIVE · [native](../../../../../../OBLIGATIONS.md).** The [earlier padding test](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) used fewer than $`V/8`$ negative edge labels. Even quadratically many can work. For one use of each data bit there is a local incidence test that is necessary already on two adjacent middle layers. It is sufficient with linear room in the number of sites used plus the original graph order. The same proof charges both the shift in Hamming weight and the threshold for native HALF-CLIQUE (HC).

## Exact scope

Use the [benchmark](../../../../../../../negation-bounds.md). On $v$ labelled vertices put $`n=\binom v2`$, $`k=\lceil v/2\rceil`$. The answer is existence of a $k$-clique. The capital letters $V,N,K$ denote the corresponding larger parameters. All asymptotic claims are for sufficiently large orders. Put $`I_m=[\lceil m/3\rceil,\lfloor2m/3\rfloor]\cap\mathbb Z`$.

The sprint assumes ordinary size at most $`n^A`$ eventually for fixed $A$. The following **additional hypothesis** concerns a particular representation. At each chosen $V$, one signed circuit of size at most $`N^B`$, with $B$ fixed, agrees with HC on every input of weights $`[w,w+D-1]\subseteq I_N`$. It may err elsewhere. It uses binary AND and OR on literals with unary input NOTs charged, free constants, wires, fan-out and arbitrary depth. The same DAG must work throughout that band. Let $R$ be the graph of all edges read negatively, including those also read positively. Its complement $U$ gives the positions eligible for data.

We use raw positive wires and fix every other position to zero or one. This includes every edge of $R$, with both polarities tied consistently. A placement assigns each old edge $e$ to a distinct physical link $`\phi(e)\in U`$. A successful projection maps the old promised inputs into the larger promise and preserves **the HC bit itself** there. This tests a rule for using the source without assumptions on its behavior elsewhere. The necessity results concern this rule. They leave other ways of exploiting or redesigning the circuit open.

## The incidence test

Use $h$ physical vertices incident to data links. Write $L(p)$ for the intersection of all old two-element labels placed on links incident to site $p$. Require

```math
L(p)\cup L(q)=e\qquad\text{whenever }\phi(e)=\{p,q\}. \qquad (1)
```

Each site supplies the old endpoints common to all its uses. A site private to one link supplies both old endpoints. A star with $n$ leaves therefore passes (1), even though it has no triangle. It costs $`h=n+1`$.

**Necessity.** Assume preservation just at $`b-1,b\in I_n`$. For any $k$-set $S$ and any old edge $`f\notin\binom S2`$, put in the complete graph on $S$. Add edges only from independent outsiders to a fixed $`k-2`$ members of $S$, omitting $f$, up to weight $b$. This is possible since

```math
\binom k2\le n/3,\qquad
\binom k2+(v-k)(k-2)-1\ge 2n/3
```

eventually, by the limiting fractions $`1/4`$ and $`3/4`$. The only $k$-clique is $S$. Deleting any one interior edge destroys it. Thus every physical $K$-clique of this positive example contains **both** endpoints of every interior link. Otherwise it survives a deletion at the lower promised weight. It cannot contain both endpoints of the absent $f$.

Consequently the endpoints reached by the links labelled inside $S$ induce no further data label from outside $`\binom S2`$. This closure implies (1). If $`a\in e`$ is missed by both sites, choose an incident label missing $a$ at each site. Their union has at most four old vertices. Extend it to a $k$-set avoiding $a$, using $`4\le k\lt v`$. Now both sites of $e$ are reached, a contradiction. Conversely, under (1) any reached site has its common labels inside $S$, so closure holds.

The example also shows that every old edge must occur even if repetitions are allowed, by making that edge pivotal. Likewise on a larger band of at least two layers every physical bit must occur positively in the signed circuit, since a bit seen only negatively cannot cause an increase. If the old interval contains two adjacent central weights and has the **same width** $`d\ge2`$ as the allowed image interval, repetitions cannot help. Between its extreme weights one can take a chain adding any designated bit and $`d-2`$ others. The image weight can rise by at most $`d-1`$, so each multiplicity is one. This also applies to an exact unit weight shift. We impose no such conclusion with slack for repeated data.

## Realizing any placement that passes

Assume (1) and

```math
V\ge\max\{256,64(37v+3h)\}. \qquad (2)
```

Build a multipartite graph. The sites occupy their prescribed vertices. Use any other vertices for the construction. Within each part all edges are zero. Between parts put constant one exactly for compatible records, except for the data links specified below. The only test of compatibility is equality of the values assigned to any shared named bits.

1. Select a subset $S$ of the old vertices by membership bits and require $`|S|=k`$. Pad to a power of two $`P\in[v,2v)`$ with zeros. Give each input a part listing its possible bit values. Add the counts up a binary tree. At level $i$ each of $`P/2^i`$ sums adds two $i$-bit counts using $i$ full adders, initial carry zero, final carry the top bit. Give each full adder a part of at most eight records for its valid input and output assignments. A last singleton part prescribes the root bits of $k$. A transversal clique now gives a consistent addition, and every $k$-set gives one. There are fewer than $`2P`$ adders by $`\sum_{i\ge1}i/2^i=2`$, hence at most $`2P+16P+1\le37v`$ vertices. These are constant graph records, with no circuit for discovering the set at evaluation.
2. Give every site $p$ its own part. The actual vertex $p$ carries no assignment. For each $`a\in L(p)`$ add one alternative vertex requiring $`a\notin S`$. This costs at most $`3h`$ vertices including the sites. Between the actual vertices of each placed link use exactly the bit $`x_e`$. Every such pair is compatible before the data test.

For an interior edge $e$, both actual sites are forced, since each common label belongs to $S$. Thus a transversal clique requires every interior bit. Conversely, choose actual sites exactly when $`L(p)\subseteq S`$, taking a compatible alternative elsewhere. By (1) both ends of a data link are chosen exactly for interior labels. This gives a transversal whenever $S$ is a clique.

### Adjusting both length and weight

Let $p$ now count the parts and let $r$ be the excess of vertices over parts. Each is at most $`V/64`$. Add $`K-p`$ completely joined singleton parts, then $`z=V-K-r`$ independent spares. Each spare can link to one fixed representative in each of $`K-2`$ parts. Omit two of the new singleton parts. The $`F=z(K-2)`$ links are independently settable constants. A spare misses two parts and no pair of spares is adjacent. Every $K$-clique must be a transversal of the nonspare parts.

Let $c$ count fixed ones before these choices. All $n$ data positions are distinct nonspare links, so

```math
\binom{K-p}{2}\le c,\qquad
c+n\le\binom{K+r}{2}\le N/3,\qquad c+F\ge 2N/3. \qquad (3)
```

Indeed $`K+r\le13V/25`$ and $`K-p-1,z,K-2\ge12V/25`$ by (2), including odd $V$. The joint upper bound on $`c+n`$ allows quadratic $n$ at linear blowup. There is no separate linear restriction on $n$.

For any old interval $`[a,a+d-1]\subseteq[0,n]`$ with $`d\le D`$, tie exactly $`w-a-c`$ optional links high. This lies in $`[0,F]`$ by (3). The new weight is $`w+|X|-a`$. The HC bit is preserved everywhere by the graph construction. On the interval the restricted circuit therefore gives a positive answer at cost at most $`N^B`$. All choices are fixed per interval before evaluation.

### The cofactor variant

The same sufficient test applies to the [earlier intermediate wire](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/orbits.md#separation-on-labelled-inputs) with a fixed number $j$ of forgotten edges $T$. Precisely, the root agrees with HC on the stated band. The wire at $X$ lies between the root at $`X\setminus T`$ and at $`X\cup T`$. Its signed source need only give that wire on inputs missing $T$ of weights $`[w,w+D-1-j]`$. Test (1) after excluding all endpoints of $T$ from the sites. Put those at most $`2j`$ vertices among the spares with all incident links zero. The loss of at most $`2j(K-2)`$ optional positions is absorbed by the strict quadratic margin in (3) for large $V$. Restoring $T$ can only create cliques among these isolated vertices, too small to reach $K$. Both root weights are in the promise, so the wire gives the required answer. Use width $`D-j`$ below. This sufficient variant makes no converse claim for intermediate wires.

## Charging every output and selector

For every sufficiently large $v$ choose one such $`V=V(v)`$ with $`V\le v^C`$ for fixed $C$, and require $`D(V(v))\to\infty`$. Use the actual usable width after any loss. No monotonicity in the width schedule is needed. Split positive weights from one through $n$ into $`m=\lceil n/D\rceil`$ intervals of length $D$, shortening the last. Use $m$ differently wired copies of that same signed source, now positive. Put $`q=\lceil\log_2 m\rceil`$. An exact single output on all inputs has at most $q$ NOTs and total size at most

```math
mN^B+2n^2+4(2^q-1)+q+2m+1. \qquad (4)
```

For completeness, the [selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) computes all prefix weight thresholds by OR of the previous threshold and the current bit AND the preceding cut, with constant boundary values. Use at most two gates per table entry. Pad the ordered list to $`2^q`$ with empty intervals starting at $`n+1`$. In a balanced binary tree start the root active. At each depth OR the conjunctions of activity and the threshold starting that node's right half. This gives the unique active decision. Invert it once. AND the two polarities with each node's activity to produce its two flags. Induction gives exactly the correct active leaf on each positive weight. At most four binary gates per internal node and one NOT per depth suffice. Mask each answer by its flag, take the union and mask out zero by the first threshold. This includes $`m=1`$. Use zero off triangular lengths and handle any fixed initial lengths separately.

Since $`N=O(n^C)`$, (4) is $`O(n^{CB+1}+n^2)`$ at fixed degree. The saving below $`\lceil\log_2 n\rceil`$ is at least $`\log_2\min(n,D)-O(1)`$. This conditional saving does not follow here from ordinary size alone. In the other direction any positive central band already satisfies the signed hypothesis with $R$ empty. When using the [sparse matching lower bound as in the earlier support proof](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md#weight-check-on-native-inputs), the projected positive circuit on a central old interval forces $`\min(D,\lfloor n/4\rfloor)=O_{B,C}(\log v)`$. Thus the hypothesis still leaves a real distinction between growing and superlogarithmic widths. No lower bound is needed for (1)–(4).

## Support tests at linear blowup

**Small cover.** A direct copy on $v$ physical vertices needs an independent set of $R$ of size $v$, and this suffices at $`V=7v`$. From the [direct construction](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) add $`3v`$ joined core vertices and $`3v`$ independent spares linked only to the core. The threshold increases by $`3v`$. There are $`b=3v^2+\binom{3v}2`$ fixed ones and $`9v^2`$ adjustable links with $`3(b+n)\le N`$ and $`3(b+9v^2)\ge2N`$. Use $`w-a-b`$ highs. It is immaterial whether a constant link is read negatively. For instance all pairs touching a chosen quarter of $V$ can be negative, or take just $`\lfloor V/\log_2 V\rfloor`$ cover vertices for $`\Theta(V^2/\log V)`$ negative labels.

**Uniform guarantee with a power saving.** For fixed $`0\lt\delta\le2`$, suppose $`|R|\le V^{2-\delta}`$ at every sufficiently large $V$, writing graph size here for edge count. Take $`r=\lceil3/\delta\rceil`$ disjoint copies of the $v$ old vertices chosen by a uniform injection into $V$ sites. For a given old pair the probability that all $r$ corresponding links lie in $R$ is at most $`(4V^{-\delta})^r`$ by exposure without replacement. A union bound over pairs gives less than one eventually. Use one surviving link per pair. At each used site its old vertex belongs to all incident labels, proving (1). Choose $`V=64(37+3r)v`$, so $`h\le rv`$ suffices. Fix the successful injection nonuniformly.

**Sparser distributed obstruction.** There exist $R$ with $`O(V^2/\log^2 V)`$ edges and maximum degree $`O(V/\log^2 V)`$ that prohibit *every* bounded linear blowup for the one-use rule. To see this, include pairs independently with probability $`\rho=1/(\log_2 V)^2`$. For $`d=\lceil4V\rho\rceil`$ the chance of degree at least $d$ at any vertex is at most $`V(\mathrm e V\rho/d)^d=o(1)`$ by a union bound. The same draw can meet the next requirement.

If (1) holds, color each site with one member of its common labels, using a blank when there is none or the site is unused. A link with neither end private has at most one common label at each end, since data labels are distinct. It must realize the corresponding pair of colors in $U$. At most $V$ pairs may fail, one per private site.

Put $`c=\lceil\log_2\log_2 V\rceil`$. Fix any $`V/c\le v\le V`$ and any assignment of $v$ colors and blanks. At least half the colors have classes of size at most $`2c`$, allowing empty classes. For each pair of these classes, the event of no $U$-edge between them has probability at least $`\rho^{4c^2}`$. The events are independent since their sets of tested edges are disjoint. The number $Z$ of such missing pairs has mean

```math
\mu\ge\binom{\lfloor v/2\rfloor}{2}\rho^{4c^2}=V^{2-o(1)}.
```

By applying Markov to $`\exp(-Z)`$ and multiplying expectations,

```math
\Pr[Z\le V]\le \exp\bigl(V-(1-\mathrm e^{-1})\mu\bigr).
```

Even after multiplying by $`V(V+1)^V`$ for all choices, the bound tends to zero. Fix one successful graph at each large $V$. Thus no fixed linear enlargement can guarantee these placements even with fewer negative edges than in the sublinear cover example and full freedom in all constants. These graphs test the projection rule as a function of the support. Existence of a small signed circuit with any specified support remains a separate premise.

## Checks and attribution

* [Incidence.lean](Incidence.lean) proves `pivotal_closed` from abstract clique witnesses and pivotal deletions, `closed_iff_covered` for labels of cardinality at most two, and `choices_iff` for the site parts with a fixed $S$. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report only `propext`, `Classical.choice` and `Quot.sound` for each. The pivotal graphs, physical graph interpretation, count records, padding, circuit accounting and probabilistic arguments here are hand proofs.
* [checks.py](checks.py) compares closure, (1) and the actual-site truth tables over all $`35`$ four-sets at $`v=7`$. Among 36,711 ways to share either endpoint of a distinguished link with up to two other labels each, 871 pass. Every other link in these tests retains at least one private endpoint. At $`k=3`$, closure can hold while (1) fails, since the two incident labels can be disjoint. The script also checks three positive constructions, 8,184 addition inputs, 59,862 padding bounds through $`v=10{,}000`$ and 73,058 selector cases, including zero. The tests are finite.
* From this ticket directory with `mathlib_project` pointing to a built project at the stated pin, replay with

```sh
python3 -B checks.py
file="$PWD/Incidence.lean"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Koroth and Sarma, v2, Theorems 6–7](https://arxiv.org/pdf/1404.7443v2#page=4) study depth under an orientation condition on an induced vertex subset ([journal](https://doi.org/10.3233/FI-2017-1515)). [Kardeş, v1, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) uses multipartite compatibility for a monotone projection. [LIMIT, selected layers](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) gives a one-edge-per-bit construction with free choice of positions and safe padding. Here the positions may be prescribed in advance. The extra step is to characterize when they can carry all required clique incidences, with room linear in $`v+h`$.

The coloring test without exceptions is [pseudocomplete coloring, Meddaugh, Sepanski and Venkataraman, v1, p. 1](https://arxiv.org/pdf/2408.16739v1#page=1) ([publication](https://doi.org/10.26493/1855-3974.3475.83e)). The star demonstrates the difference made by private sites. Compare [Fountoulakis, Kühn and Osthus, v1, Section 2](https://arxiv.org/pdf/0705.0325v1#page=4) ([journal](https://doi.org/10.1002/rsa.20215)) for a related first moment bound on missing adjacencies in the clique minor problem. Here classes can be disconnected and up to $V$ pairs may be missing. The proof above includes this allowance directly.

The indexed history (with stale local vectors), program graph and academic index were searched for omitted negative literals, central bands, projections and pseudoachromatic colorings. The local CS citation slice is dated 2026-11-10 with citing years from 2020, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. The coloring and minor papers were checked under both arXiv and journal identifiers, with sparse citation coverage and no resolved local record for [the earlier coloring DOI](https://doi.org/10.1007/s10012-000-0129-z). Comparisons use the linked preprint versions. Journal differences, priority and independent verification remain open.
