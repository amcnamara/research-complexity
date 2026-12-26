# Independent check of the prefix matching communication bounds

**Confirmed for the assigned relation.** For every odd prime $p$ and every fixed choice of incidence orders, take $m=64p$, $E=(p-1)(2p-1)$ and $N=3E$. The two upper bounds and the lower bound apply to the same clause search problem $S$.

```math
\begin{aligned}
\max\{\mathrm{PPA}^{cc}(S),\mathrm{PPADS}^{cc}(S)\}
  &\le \log_2(11(2E+3p-2)+p)+3(1+\lceil\log_2 m\rceil),\\[0pt]
\mathrm{PPAD}^{cc}(S) &\gt p/3 .
\end{aligned}
```

I checked the [endpoint argument](https://github.com/amcnamara/research-complexity/blob/f7ab8a78912dbadd3921825716f27799f513d98a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/endpoints.md) and the [matching and communication steps](https://github.com/amcnamara/research-complexity/blob/f7ab8a78912dbadd3921825716f27799f513d98a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/transfer.md) of `ge-lift` at `f7ab8a78912dbadd3921825716f27799f513d98a`. All eight files in the default pin matched their recorded digests. The verdict covers these inequalities only.

**Independence.** I had reviewed the ordering dual, signed recursion and unary boundary in this run. I knew the sprint goals, had seen an endpoint conventions commit title and had read related work on query classes, matching and signed hitting. I had no prior reading of this construction or its proof. Before opening the parent I recorded tests for malformed prefixes, simultaneous faults, self and one-sided proposals, all root cases, label and address costs, and failure of the modular obstruction. The lower proof below counts full injections and uses only tables with one set bit. The pinned proof uses a recurrence and alternating columns of the full table matrix.

## Inputs, outputs and the two upper bounds

Alice has one address in $[m]$ per bit. Bob has an arbitrary Boolean table of length $m$ per bit. The entry at that address is the decoded bit. There are $E$ shared edge bits on $`K_{p-1,2p-1}`$ and $2E$ independent prefix bits. At each vertex with degree $D$, start at $`s_0=0`$. The first update has the two implications for $`s_1=x_1`$. Each later update has the three clauses for $`s_i=s_{i-1}\lor x_i`$ and excludes two true inputs. The terminal requires $`s_D=1`$. Any single false clause is a valid fixed answer, without addresses.

Over the integers a correct update is exactly $`s_i-s_{i-1}-x_i=0`$. In particular two true inputs fail for either output. The terminal residual is $`1-s_D`$. Negate both kinds of residual on the left. Summing first at each graph vertex gives $`1-\sum_i x_i`$ on the right and its negative on the left. The edge terms cancel. The total is $p$ on **every** assignment, proving totality even for arbitrary prefix errors.

Realize each residual as the difference between active incoming and outgoing wires at a site. A site is one update or terminal. Give every wire end its own port and each local clause two vertices labelled with that clause. All other vertices get arbitrary fixed clause labels.

1. On the right, receive $`s_i`$ from the next site and send $`s_{i-1}`$ to the preceding one when it exists. Send $`x_i`$ across to its left occurrence. The right terminal receives a permanent wire and sends $`s_D`$ to the last update. Reverse these directions on the left. A variable wire is live exactly when its common bit is one.
2. Send permanent wires from the left terminals to distinct right terminals. Supply the remaining $p$ right terminals from $p$ separate roots. Distinguish the first root $r$.
3. Let $a,b$ count active incoming and outgoing ports at a site. Start paths at the former and end them at the latter. If the counts differ, add $`\lvert a-b\rvert`$ copies of the first failed clause to the shorter list, using the public order. The residual guarantees a failure and absolute value at most two. Pair the lists in order and put all remaining vertices, including inactive ports, inside the first path. For two empty lists, use a cycle through the entire site.

The two lists are disjoint. Every port has one incoming and one outgoing edge after the internal connections. Each new source or sink inside a site is a copy of a failed clause. This holds independently at each site even when many clauses fail at once.

For **PPADS**, propose both ends of each actual arc and propose self for a missing pointer. No vertex is isolated, so those self proposals cannot give a mutual loop. The distinguished root is always a source with an outgoing edge. All sinks have valid labels. The extra roots are sources, which explains why the same directed construction gives no PPAD upper bound.

For **PPA**, forget direction and pair the last $p-1$ roots by new undirected edges. These roots were pairwise nonadjacent. The internal paths are simple, cycles have at least four vertices, and external edges use separate ports across sites. No neighbors collapse on forgetting direction. Proposing these neighbors gives degree one at $r$ and degree two elsewhere except at vertices with a failed clause.

There are $2E+3p-2$ sites. A site uses at most three ports and eight clause vertices. At any single vertex the public wiring and at most three decoded bits determine the proposals. Alice sends $`\lceil\log_2 m\rceil`$ bits per address and Bob returns one bit, so both parties know the same proposals. The cost adds the logarithm of the vertex count to the largest local cost. The definition only requires local proposals, and the vertex labels are fixed. This gives the displayed upper bound.

## Lower bound for every PPAD protocol

### Count the rectangles with the root correction

Let $V$ be the protocol vertices, $r$ its distinguished vertex and $q$ its maximum local communication. Write $`i_v,o_v`$ for the incoming and outgoing degrees using **only mutual** proposals. They are zero or one, even if many vertices name the same neighbor. A mutual self-loop contributes to both. Give $v$ weight

```math
g_v=1[v=r]+i_v-o_v .
```

The weights sum to one since every actual arc contributes once with each sign. Away from $r$, nonzero weight requires a source or sink. An isolated nonroot has weight zero even though its label must be correct. At $r$ the four cases are exhaustive.

| $`(i_r,o_r)`$ | Weight | Label requirement |
| --- | --- | --- |
| $(0,1)$ | $0$ | None |
| $(0,0)$ | $1$ | Sink |
| $(1,0)$ | $2$ | Sink and non-source |
| $(1,1)$ | $1$ | Non-source |

In particular, just counting sinks minus nonroot sources would give zero on a single vertex with a mutual loop.

Run the deterministic local protocol at $v$, then those of its proposed successor and predecessor. The common outputs test both mutual edges in at most $3q$ bits. Each transcript leaf is a rectangle, since each transmitted bit restricts only the speaker's inputs conditional on the preceding transcript. Every leaf with nonzero weight has the same valid clause everywhere by the fixed label at $v$. Summing these weighted indicators over vertices gives the constant one with at most $`\lvert V\rvert 2^{3q}`$ terms. Reduce modulo $p$. This argument allows overlapping rectangles, negative weights and all choices among simultaneously valid answers.

### A polynomial from complete injections

Work in $`\mathbb F_p`$. For each injection $f$ from the left part to the right part let $`w^f`$ be the word consisting of its edge indicators and the truthful prefixes. Prefixes equal sums of the edge indicators in the corresponding prefix because each vertex has at most one chosen edge. The only false clauses on this word are the terminal units at the unused right vertices. The injection count $`D_0=\prod_{j=p+1}^{2p-1}j`$ is nonzero in the field.

Fix a right vertex $v$. Sum any monomial in at most $p-2$ coordinates of $`w^f`$ over the injections missing $v$. Expand the prefixes as linear sums and collapse repeated edge factors. A conflicting choice of edges or a choice meeting $v$ contributes zero. For a compatible choice of $`k\le p-2`$ distinct edges the number of completions is

```math
\frac{(2p-2-k)!}{(p-1)!} = \prod_{j=p}^{2p-2-k}j .
```

There remain $p-1-k$ left vertices to place in $2p-2-k$ places. The product has at least one factor and vanishes modulo $p$. The same conclusion holds for products of at most $p-2$ affine coordinate factors by expansion. This test reaches its limit at the next width. Requiring the missed terminal and all $p-1$ edges of a specific such injection isolates one word.

Define the multilinear polynomial in **all** decoded bits by

```math
H(z)=D_0^{-1}\sum_f\prod_{i=1}^{N}(z_i+w_i^f-1).
```

Its full monomial has coefficient one. Fix the falsifying pattern of a clause $A$. Every disagreement with a fixed bit kills that injection's product, while a match gives a fixed sign. Thus the restriction $`H_A`$ is identically zero except possibly for a right terminal. In that case the fixed bit is zero and only injections missing that vertex survive. The coefficient on a set $U$ of free variables uses, up to a common scalar, the product of $`w_i^f-1`$ on the other $`N-1-\lvert U\rvert`$ free variables, summed over the surviving injections. For $`\lvert U\rvert\gt N-p`$ that number of factors is at most $p-2$. The preceding count proves

```math
\deg H_A\le N-p \qquad\text{for every clause } A .
```

The words $`w^f`$ define the coefficients. No restriction to truthful prefixes was imposed on the input $z$. In particular, the same counting test would rule out a modular identity for one using only refinements of false clauses of width below $p$. Summing such an identity on the words would give $`D_0`$ on the left and zero on the right.

### Use a square submatrix of the actual input

Restrict Bob to exactly one set bit per table, at address $`y_i`$. With Alice's addresses $x$ the decoded coordinates are $`z_i=1[x_i=y_i]`$. Any protocol for all tables works on these inputs, with each leaf still a rectangle. Write $M$ for the resulting $`m^N`$ by $`m^N`$ matrix of $H$.

The full monomial gives the identity. Each lower monomial is a tensor product with an identity at each used coordinate and an all-ones matrix $J$ at each omitted coordinate. These products commute. Every lower monomial has square zero since it omits at least one coordinate and $`J^2=mJ=0`$ in this field. In fact any product of $N+1$ lower monomials repeats an omitted coordinate and vanishes. Thus $M$ is the identity plus a nilpotent matrix and has rank $`m^N`$.

Multiply the weighted rectangle sum entrywise by $M$. On a rectangle labelled $A$ replace $H$ by $`H_A`$ before applying the row and column indicators. This equality holds everywhere on the rectangle even when the addresses are correlated. No address refinement of the output is needed. For a fixed column, each monomial of $`H_A`$ depends on at most $N-p$ row coordinates. Cover its coordinates by a set of size exactly $N-p$. For each such set the indicators of its $`m^{N-p}`$ possible values span all these functions. Row and column scaling preserve the rank upper bound. Summing over rectangles gives

```math
m^N\le \lvert V\rvert 2^{3q}\binom{N}{p}m^{N-p}.
```

Since $`\binom{N}{p}\le(eN/p)^p`$ by the binomial expansion of $`(1+p/N)^N\le e^p`$, and $`N\lt 6p^2`$,

```math
\lvert V\rvert 2^{3q}\ge\frac{m^p}{\binom{N}{p}}
 \ge\left(\frac{mp}{eN}\right)^p
 \gt\left(\frac{64}{6e}\right)^p\gt 3^p .
```

Hence $`3(\log_2\lvert V\rvert+q)\ge\log_2\lvert V\rvert+3q\gt p`$. The stated PPAD lower bound already holds on this smaller set of Bob inputs. The argument uses divisibility of $m$ by $p$ and the explicit ratio above.

## Checks, attribution and scope

**Pinned proof.** A matching of size $j$ occurs in a fraction $`1/\prod_{h=0}^{j-1}(2p-1-h)`$ of the injections. These denominators are units for $`j\le p-1`$ and the values satisfy the pinned recurrence. On Boolean words the product defining $H$ at a matching word gives the pinned alternating sign. I also checked the parent's column extraction. Alternating over a zero table or a singleton at each requested address cancels in pairs on a different row. On the requested row it extracts the full coefficient. This explains why that step works in positive characteristic. The pinned [Lean file](https://github.com/amcnamara/research-complexity/blob/f7ab8a78912dbadd3921825716f27799f513d98a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/IndexRank.lean) and both Python checks replayed successfully, including the 28 local patterns and 932 structured inputs on $`K_{2,5}`$.

**Finite checks.** [The replay](verify.py) loads only the pinned `ports.py` by revision and digest. It uses the parent's local patch, independently builds the wires and falsifying patterns, and compares the standard wiring to the parent. The second order uses neighbor $`v-k`$ modulo the degree in position $k$ at vertex $v$, numbered from zero. Each vertex and all its possible counterparties together read at most five distinct bits. The test checks every assignment to their union. Each local row on $b$ bits covers $`2^{N-b}`$ completions, so this exhausts the endpoint predicates on the full decoded cube for those orders.

| $p$ | Bits | Vertices | Local rows, standard | Local rows, second | Injections per order | Terminal monomials per order |
| --- | --- | --- | --- | --- | --- | --- |
| $3$ | 30 | 216 | 2,152 | 2,168 | 20 | 150 |
| $5$ | 108 | 784 | 9,560 | 9,608 | 3,024 | 1,838,376 |

The monomial count includes every right terminal and every squarefree product through degree $p-2$ on the remaining bits. The control at width $p$ isolated one injection at every terminal. A separate test enumerated all directed proposal pairs on one through four vertices, respectively 1, 16, 729 and 65,536 systems with the root fixed by symmetry.

**Formal coverage.** [OneHot.lean](OneHot.lean) proves `full_monomial`, `fullRank` and `partitionBound`. Its monomials are indexed by their **omitted** coordinates. The hypotheses require that the alphabet size vanish in the field, the leading coefficient equal one, the product weights sum to one and each support admit a polynomial of degree at most $N-p$ agreeing there with the original matrix. From these it proves the rank and summand count. The count includes the projection to $N-p$ coordinates. All three declarations report only `propext`, `Classical.choice` and `Quot.sound`. The wiring, protocol conversion, injection counts, construction of the coefficients and final numerical estimate are hand proofs.

Run from the checkout with Python 3.12 or later, Lean 4.19.0 and the sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-four
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d/review.md"
(
  root="$PWD"
  work="$root/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd "$root/../math"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/OneHot.lean"
)
```

**Earlier results.** [Göös, Kamath, Robere and Sokolov, ITCS 2019](https://doi.org/10.4230/LIPIcs.ITCS.2019.38), Appendix A, Definitions 15–17 give the conventions and Remark 9 the partition comparison. Their Theorem 6 uses $`m=N^C`$ for sufficiently large $C$. It would leave an alphabet gap here. [Braulov, Filmus and Smal, 22 December 2026 preprint](https://arxiv.org/pdf/2612.37676v1#page=15), §2.5 and Lemmas 5.3–5.4 give the matching and prefix arguments before XOR. [Li, Pires and Robere, ITCS 2024](https://doi.org/10.4230/LIPIcs.ITCS.2024.74), Theorem 39 separates the intersection of SOPL and PPA from PPAD in the decision-tree model. The communication cost here prices both the vertex set and the local protocols.

I checked primary statements, including the published version of [the 2018 report](https://eccc.weizmann.ac.il/report/2018/163/), and searched for communication and intersection variants. The local index covers S2AG CS through 2026-11-10 with limited citing years, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. The local index ran out of temporary space on a broad abstract query. Title and identifier searches succeeded. The local index could not link the new preprint to an S2AG record. Priority remains open.

**Decision.** Accept these deterministic zero-error communication bounds under the stated fixed labels. The parent's other partition and coefficient comparisons are outside this verdict. A smaller alphabet would require its own rank estimate or a different argument. No conclusion about ordinary PPAD or P versus NP follows.
