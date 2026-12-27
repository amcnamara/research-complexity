# Independent review of the deterministic chain

**Upper bound confirmed.** For the two given codes and factored legality, the pinned argument proves $`p\le a+48\sqrt{rb}`$ and $`q\le a+b+48\sqrt{rb}`$. Counting unions gives a second proof that also works for overlapping rectangles.

**Table family confirmed.** Both separate optima, the chain inequalities and the control hold for every stated parameter. In fact the minimum number of supplier–reader rectangles is exactly $th$.

This is `sb-dec27/sb-check` for `sb-chain`, obligation `chain`. I had no prior exposure to the proof or claim before the isolated assignment. I froze the conflict and incidence tests first, then recorded the independent counting argument before opening the proof. The sole pin is [BASELINE.md at the launch revision](https://github.com/amcnamara/research-complexity/blob/1c13d1b9d550debd9ff2a4080578a3061b70d837/programs/structural-barriers/BASELINE.md). The SHA-256 of the bytes read with `git show` is `6e2a21a1635893ea640f23d66e6aefddba958b5344a5b417813395d50435e17b`. This verdict covers only the two assigned deterministic statements.

## Scope

The alphabets $X,Y,Z$ are finite and nonempty. Take integers $`r\ge1`$, $`a\ge0`$ and $`b\ge1`$. The Boolean answer is required exactly when $`P(x,z)\land Q(y,z)`$. There the two given codes obey

```math
f(x,y,z)=D_1(\alpha(x),y,z)=D_2(\beta(x,y),z),
\qquad |\alpha|=a,\quad |\beta|=b.
```

All maps are deterministic and public. Local computation is free. Only the observer receives $`A(x)`$, and the reader must return $`D(B(A(x),y),z)`$ with zero error on every legal triple. Both lengths are fixed in bits.

## Why a group of inputs might be expensive

Write $`P=\bigcup_{i=1}^{r} L_i\times R_i`$ and $`S(x)=\{i:x\in L_i\}`$. Fix a value $c$ of $`\alpha`$ and a group $G$ of suppliers with that value. For each $i$ make a graph on $Y$. Join $y$ and $`y'`$ when some $`z\in R_i`$ satisfies both observer promises and

```math
D_1(c,y,z)\ne D_1(c,y',z).
```

For one fixed first message identifying $G$, the second message must properly color the union of these graphs over all $`i\in\bigcup_{x\in G} S(x)`$. Each such edge has a supplier witnessing both legal triples. Conversely, for a known group, color and question, all possible legal answers agree. Forwarding the group identifier makes this argument valid for a single decoder across groups. For each $`x\in G`$, the second cut gives the coloring $`y\mapsto\beta(x,y)`$ on the graphs for $`S(x)`$. The adverse case is a union requiring more colors than any one mask.

This happens in [the sparse test](check.py). Seven tiles each allow a private question and share question zero with constant answer zero. Masks have size at most two. The private answers are seven independent bits flipped by $c$. A gate in $y$ can hide a question when the next cyclic bit is one. With the gate off, every question in the mask is allowed. Index the seven questions by nonzero binary vectors of dimension three. A three-bit word realizing the required dot products exists because any two different vectors are linearly independent. That word is a valid separate report. One constructed group needs all 16 patterns on four questions. Thus one three-bit report can fail within a group. Two representatives suffice in this test.

## An independent upper proof by counting unions

For any integer $`k\ge1`$, retain one supplier per distinct mask in the current $c$ class. Consider any nonempty residual family of $n$ masks. Draw $k$ of these masks independently and uniformly with replacement. Their union takes at most $`2^r`$ values. Some union $U$ therefore occurs with probability at least $`2^{-r}`$. If $m$ of the residual masks lie inside $U$, every draw has to be one of those $m$ for that outcome. Hence

```math
2^{-r}\le (m/n)^k,\qquad m\ge n\,2^{-r/k}.
```

Fix a tuple attaining $U$ and group all the residual masks contained in it. Use their full supplier fibers, including duplicates. Repeat on the remaining masks. Public tie breaking fixes the lists before any input is seen. The sampling argument establishes existence with no protocol randomness.

Let $`s=\sqrt{rb}`$, $`k=\lceil\sqrt{r/b}\rceil`$, $`d=\lceil s\rceil`$ and $`M=2^d`$. Since $`r/k\le d`$, each step removes at least a $`1/M`$ fraction. A block of $M$ steps more than halves the residual size whenever it starts positive, by $`(1-1/M)^M\le e^{-1}\lt1/2`$. With at most $`2^r`$ masks initially, $r$ blocks suffice. Thus each class has at most $`rM`$ group identifiers. Use the same length $`\ell=d+\lceil\log_2 r\rceil`$ in every class. Since $`r\le d^2`$ and $`d\le 2^{d-1}`$ by induction, $`\ell\le 3d-2\le 3s+1\le 4s`$.

Send $c$ and the group identifier. The observer repeats both and sends $`\beta(x_j,y)`$ for the $k$ public representatives. From this header and $z$ alone the reader selects a representative satisfying $`P(x_j,z)`$. A tile witnessing legality for the original supplier belongs to the union, so such a choice exists. The same $`Q(y,z)`$ still holds. The second decoder recovers the representative answer and the first decoder equates it to the original answer. Arbitrary defaults suffice on unused codes or if no choice exists. This also covers empty masks, unused tiles and an empty legal domain. The fixed lengths satisfy

```math
p=a+\ell\le a+4\sqrt{rb},\qquad
q=a+\ell+kb\le a+b+5\sqrt{rb}.
```

The construction uses free public tables and local work. It does not bound their sizes.

### Audit of the pinned recursion

The original proof also works. For $`b\ge r`$ the entire mask costs $`r\le\sqrt{rb}`$. Otherwise the padded powers of four satisfy $`R_0\ge B_0`$. At a nonterminal node $`R/B_0=4^j`$ with $`j\ge2`$. The local threshold $`K=\sqrt{RB_0}`$ is integral and each of the $`4K`$ buckets has $`2^{j-2}`$ slots, including the boundary case of one slot. Each greedy choice removes at least $K$ fresh tiles. All remaining masks hit fewer than $K$ buckets, so extending the recorded hits to $K$ buckets retains all outstanding tiles in $`R/4`$ slots. Fresh empty slots can implement padding. Public choices are determined by the path, and the last exact mask supplies one representative in each inhabited leaf.

The two geometric sums for bucket bits and nonterminal report bits are bounded respectively by $`8\sqrt{R_0B_0}`$ and $`2b\sqrt{R_0/B_0}`$. The last mask costs at most $`\min(R_0,4B_0)\le 2\sqrt{R_0B_0}`$. Hence the repeated header beyond $a$ plus the nonterminal reports cost at most $`12\sqrt{R_0B_0}\lt48\sqrt{rb}`$. The terminal report adds $b$ bits. Padding the lists to the common maximum and using the header to locate the valid entries costs no extra length field.

## The table family

Use $`[m]=\{1,\ldots,m\}`$. Take integers $`h\ge2`$, $`b\ge1`$ and $`t=bh`$. The supplier knows $`x\in[h]^t`$, the observer knows $`(u,V)`$ and the reader knows $`(u',i,j)`$. The position $`u=u'\in[t]`$ must satisfy $`x_{u'}=i\in[h]`$. Each of the $h$ table entries is an arbitrary $b$-bit word, with $`j\in[b]`$. The two separate codes for $`V_i[j]`$ use no supplier bits and the word $`V_{x_u}`$ respectively. For fixed $x,u$ all $b$ bit positions of this word are legal questions. Distinct words must give distinct second-cut messages. This proves optimality. For $`V_1[j]`$ use the same argument varying row one, with the reader still asking about $`i=x_u`$. The observer can now send $`V_1`$ directly with an empty first message.

**Exact rectangle count.** The $th$ rectangles specified by the pair $`(u',i)`$ are disjoint and cover the supplier–reader relation. For a lower bound choose a uniform word $x$, an independent uniform position $u'$ and bit $j$, and set $`i=x_{u'}`$. A nonempty complete rectangle whose reader side mentions $d$ distinct positions can mention only one value of $i$ at each such position. All words on its supplier side agree on those $d$ positions. Even allowing every bit index, the rectangle has mass at most

```math
\frac{d}{t h^d}\le\frac{1}{th},
\qquad d\le 2^{d-1}\le h^{d-1}.
```

Summing masses proves a lower bound of $th$ even with overlap. The same sum works with nonnegative weights covering every pair to weight at least one. The pinned argument also gives the requested $`t(h-1)`$ directly. Its one-change words fail every cross question, including two different values at the same position.

**Reports in every first-message cell.** For each used message $m$ and position $u$, put $`I_{m,u}=\{x_u:A(x)=m\}`$. At this one $u$, each of the $`2^{b|I_{m,u}|}`$ assignments of words on these indices requires a different observer report. If two assignments collided, take a differing index and bit and any supplier in the cell selecting that index at $u$. The identical report and identical legal reader input would require opposite answers. The argument permits reuse across positions or cells.

Consequently $`|I_{m,u}|\le\lfloor q/b\rfloor`$. Encode each supplier injectively by its message and the ranks of its entries in the corresponding ordered sets. This gives the integer bound and its consequence

```math
h^t\le 2^p\lfloor q/b\rfloor^t,\qquad
q\ge b\left\lceil h2^{-p/t}\right\rceil\ge bh2^{-p/t}.
```

If $`p\lt t`$ then $`q\gt bh/2`$. In the other case $`p\ge t=bh`$. Thus $`\max(p,q)\ge bh/2`$ throughout. This also verifies the projection step for the largest cell used in the pinned proof. There is no assertion that the local minimum numbers of reports always fit into a common optimal decoder.

## Replay and limits

Run from the repository root.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check
python3 -B "$ticket/check.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$ticket/Chain.lean"
node graph/github_math.cjs "$ticket/review.md"
```

[Chain.lean](Chain.lean) passed on Lean 4.19.0. The three `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`.

* `ChainCheck.largeUnion` proves that if $`2^r D^k\lt n^k`$, some tuple of $k$ masks covers at least $`D+1`$ indices. Taking $D$ equal to the maximum number covered shows $`2^r D^k\ge n^k`$. The greedy iteration, lengths and bucket arithmetic above are hand proofs.
* `ChainCheck.relay` derives the observer and reader maps given mask coverage, equal first-cut codes and both decoder identities. It treats the header and list positions as types. The conversion of these types to lengths is counted above.
* `ChainCheck.tableBound` proves the integer bound for arbitrary $t$ directly from the legal output equations with fixed message alphabets. The real exponent, rectangle masses, separate optima and matched control are hand deductions.

[check.py](check.py) passed the following independent finite checks.

| Check | Coverage and result |
|---|---|
| Residual families | All 65,535 nonempty families on four tiles with list lengths one through three, totaling 196,605 checks |
| Sparse example | Five groups per first-cut value, 33,152 legal triples and a 16-vertex clique in one group |
| Rectangle mass | Every nonempty reader side for $`(h,b)=(2,1),(2,2),(3,1)`$, respectively 15, 65,535 and 511 sides. The maximum achieves the bound. |
| Reader codebooks | All 15 first partitions for $`h=t=2,b=1`$. Testing sets of full reader answer columns gives minimum report lengths $`(2,2,1)`$ for $`p=0,1,2`$ and $`(1,1,1)`$ for the control. |
| Padded costs | 3,844 pairs around powers of four through $`4^{20}`$, with integer squared comparisons |

These finite checks exercise the proposed failure cases. The general conclusions follow from the arguments above.

## Precedents and decision

The core count has a direct antecedent in list decoding for superimposed codes. Regard the $n$ distinct masks as columns of a binary matrix with $r$ rows. If each union of $k$ columns contains at most $m$ columns, including its generators, then

```math
\binom{n}{k}\le 2^r\binom{m}{k}.
```

This is the counting step of [D’yachkov, Vorobyev, Polyanskii and Shchukin, v5, Proposition 1, pp. 6–7](https://arxiv.org/pdf/1401.0050v5#page=6), using list parameter $`m-k+1`$ for $`2\le k\le m\lt n`$. It gives the same fraction since the binomial ratio is at least $`(n/m)^k`$. That version credits D’yachkov and Rykov (1983), as does [Ngo, 2011, Proposition 1.6](https://cse.buffalo.edu/~hungngo/classes/GT-Seminar/lectures/4.pdf#page=3). The [v6 withdrawal](https://arxiv.org/abs/1401.0050) identifies an incorrect proof of Theorem 4. I checked the displayed count in v5 and the lecture notes. I did not verify the 1983 scan or the journal edition. The proof here counts ordered tuples, allows repetition even when $`n\lt k`$, and applies the estimate anew after every removal. It requires no external lemma.

[Du et al., Theory of Computing 19(10), 2023, Theorems 3.1 and 4.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) give a non-product separation and a deterministic simulation for total symmetric functions. The former permits coupled legality and the latter permits unrestricted continuation of a representative. Here a list must preserve every legal continuation of its class. It may cover extra questions. [Chen, Papadimitriou and Peng, v1, §1.2.1, p. 5](https://arxiv.org/pdf/2204.10830v1#page=5) already exploit ambiguity in a three-party indexed problem with a later query. Their excluding set depends on the first input. Here the observer table varies freely. [Sundaresan, ITCS 2025, Theorem 3](https://doi.org/10.4230/LIPIcs.ITCS.2025.89) prices total communication for Chained Index with a common-bit promise. That promise couples the first two inputs at a fixed reader question. These comparisons leave priority of the precise conversion open.

Search was bounded to the project records, semantic paper search, the academic index and targeted primary sources. I checked the preprint and publication identifiers of the comparisons and sampled references and citations. The index uses S2AG CS of 10 November 2026, arXiv changes through 25 December and July 2026 Crossref links. The historical local index reported staleness, and the ITCS DOI lacked a resolved S2AG record. The conference and journal records for the Du comparison had different coverage. The shared PDF cache requested the withdrawn v6 and received HTTP 404. The direct v5 link above gives the text reviewed. No absence result follows.

**Decision for the supervisor.** The deterministic worst-case square-root scale survives. On the table family $`r=th=bh^2`$ gives $`\sqrt{rb}=bh`$, yet the matched control at the same domain and separate optima has maximum cost $b$. The two cuts and the domain therefore fail to determine the optimum of an individual task. For testing a fractional replacement, this family has identical weighted and integral costs. A separating test needs a different relation. Randomized extensions, alternate access orders and unrestricted computation remain outside this verdict.
