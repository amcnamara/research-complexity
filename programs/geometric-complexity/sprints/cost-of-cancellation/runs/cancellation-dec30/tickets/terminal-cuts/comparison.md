# Terminal cuts and scalar cost

**Decision for the transfer obligation.** A lower bound on the number of vertices of a graph reproducing a cut table cannot be charged at constant loss to every lift or scalar circuit reproducing the table. Already on the common-terminal extremal example with $k=2m$ labels, every realizing digraph needs $m^2+m$ vertices, yet the full request and value hull has a linear lift and its all-real support takes $O(k\log^2 k)$ binary maxima. One fixed pair suffices, with zero negative summand. Both support and projected faces agree, including all tied requests. Requiring paths that explain the answers in a common graph adds a genuine restriction.

| Observation | Evidence and price |
|---|---|
| All ordered requests and values, arbitrary signed scores on them | [The paired family](proof.md) gives the separation and an exact formula for every exception to endpoint deletion. [The rank comparison](rank.md) gives $O(k^4)$ inequalities and $O(k^{13})$ maxima for general directed unit graphs under the indicated external inputs. |
| Every optimal way of placing or deleting the terminals, including in an attached graph | [The copied-terminal argument](traces.md) gives one torso with at most $4k^2-3k$ vertices for $k\ge1$, assuming Capello. Interface deletion prices may vary simultaneously in $[0,1]$. The result includes additive tolerances $\delta\lt1$. Two parallel relays show exactly why equality needs a stronger premise. |
| Best secondary terminal score among minimum cuts | [The price of selecting a request](traces.md#pricing-a-secondary-scalar-on-the-tied-cuts) includes two fixed closure evaluations and a scale on the request inputs. Raw request bits together with arbitrary real secondary scores fail even for one arc. |
| All original internal witnesses | One path has arbitrarily many distinct minimum deletions for two labels. Storing original names or returning all those choices is outside the scalar contract. |

These are author deductions and tests. No independent verdict or priority claim is attached. No implication prices arbitrary virtual lifts for correlation. A separate lower bound would need a forced operation on a competing scalar representation after redesign. A test worth reopening is whether a single formulation can retain the **joint hull of request bits and terminal traces of optimal cuts** at cost comparable to the value hull. The per-request optimal-face equations above do not provide that joint formulation. Its support with directions pricing the request need not answer the raw-bit secondary question.

## Comparison with the source statements

### Directed vertex cuts

**External preprint.** [Javier Capello, Hexagon 2612.09890v1](https://hexagonmath.org/pdf/2612.09890v1), 27 December 2026, Theorems 1, 2 and 12, Lemma 10 and equation (7.1). The release credits AI-assisted mathematics under the project lead. It reports a Lean audit, not rerun here. For fixed populations $S,T$ put $Y=S\cup T$ and $k=\lvert Y\rvert$. The retained set is chosen **before** all $A\subseteq S,B\subseteq T$, including empty, unused and shared labels. Its directed torso contains the terminals and has at most $k(k-1)$ vertices for $k\ge2$, with the labels alone sufficient below this. A torso adds shortcuts through omitted interiors. The simple arc ceiling is quartic in $k$. The theorem supplies no efficient construction. The stronger closest-cut guarantee concerns the particular minimum cut $D$ uniquely optimal from $D$ to $B$ itself. It does not retain every tied cut. Theorem 12, with common terminal populations, supplies the lower example used here.

At unit vertex cost, zero-length paths force

```math
\lambda_G(A\cup F,B\cup F)=\lvert F\rvert+\lambda_{G-F}(A\setminus F,B\setminus F).
```

One can therefore predelete any $F\subseteq S\cap T$. Use $S=T=Y$ when arbitrary terminal failures are required. A label outside both requested subsets remains usable internally unless actually deleted. Repeating a pair gives the same constraint. One request excludes every directed crossing from the surviving sources to the surviving targets. This is more restrictive than separating a specified list of pairs. For demands from $a_i$ to $b_i$ for $i=1,2$, the sole arc $a_1\to b_2$ violates the rectangle but neither demand. Even reversal changes the singleton value. Suppressing the possibility of terminal deletion makes an adjacent pair inseparable by vertex deletions.

**Earlier comparisons.** [Kratsch and Wahlström, JACM, 2 June 2020](https://doi.org/10.1145/3390887), [accepted manuscript, Corollaries 1 and 5](https://pure.royalholloway.ac.uk/ws/files/36953364/Accepted_Manuscript.pdf), already give a randomized polynomial-time cubic cover for a directed four-part partition with predeletions. Their proof uses overlap, and terminal copies to impose high cost are standard. Taking a torso on a successful cover preserves the values. Thus the same arguments give a cubic vertex bound for the doubled test and $O(k^6)$ inequalities for the general value hull without relying on the new quadratic bound. In particular even this weaker exponent rules out polynomially many terminals for the [direct correlation face test](rank.md#applying-it-to-the-cut-table).

[He, Li and Wahlström, ESA 2021](https://doi.org/10.4230/LIPIcs.ESA.2021.52), [full v2, 3 July, Theorem 19 and Lemma 21](https://arxiv.org/pdf/2011.13485v2), already give the quadratic closest-cut result for directed acyclic graphs and a grid lower bound. [Boneh and Krauthgamer, v1, 4 July 2022, Theorem 1.1](https://arxiv.org/pdf/2207.01459v1) give deterministic polynomial-time compression even to quadratic **arcs** for quasi-bipartite digraphs. Capello's paired example meets that hypothesis. Neither an arc bound nor a vertex bound is a lower bound on an unrelated support representation.

### Undirected multicut comparisons

* [Sheng and Xiao, v1, 14 December 2026, Theorem 1.1 and following paragraphs](https://arxiv.org/pdf/2612.22821v1#page=2), external preprint. One deterministic polynomial-time contraction on an undirected unweighted graph leaves at most $\kappa^6+\kappa$ **edges**, where $\kappa$ is the sum of terminal degrees. Terminals stay and edges are deleted. Every partition value survives and the surviving edges contain some minimum cut for each partition. The same graph preserves specified distinct-terminal demands by minimizing over partitions separating them. Duplicate demands do not multiply the charge. For disjoint sets one may use all cross pairs, with no direction. A shared terminal cannot be separated from itself by edge deletion. Two terminals joined by $M$ internally disjoint length-two paths have edge value $M$ and $\kappa=2M$, while the deletable vertex value is one. Thus neither the cost nor the parameter matches.
* [Eiben, Sharma and Wahlström, v1, 5 November 2026, Theorem 1.1 and Corollary 1.1](https://arxiv.org/pdf/2611.07880v1#page=5), external preprint. Undirected vertex deletion allows terminals. All partitions after terminal predeletion are tested, truncating values at $c+1$ on $k^7c^{O(\log c)}$ vertices. Taking $c=k$ gives exact quasipolynomial size. An unused surviving terminal can be assigned a part compatible with its component. This does not add orientation.
* [Bai and Xiao, v1, 22 December 2026, Theorem 1.1](https://arxiv.org/pdf/2612.36034v1), a citation lead from Sheng and Xiao, parameterizes by a deletion budget for an undirected instance. Its kernel size is a different guarantee. No multicut evaluation result is used here.

### What enters the scalar bounds

[Hertrich and Sering, Mathematical Programming, online 25 May 2024](https://doi.org/10.1007/s10107-024-02096-x), [v5, 17 July 2024, Theorem 2](https://arxiv.org/pdf/2102.06635v5), is the published input for maximum flow on one fixed topology with variable nonnegative real capacities. It provides a flow, hence also its value by an affine map. It does not select a discrete minimum separator. [Kaibel and Weltge, published online 24 December 2014](https://doi.org/10.1007/s00454-014-9655-9), [v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6), supplies only the ordinary extension bound used in the face test. [Ferroni and Schröter, 7 February 2025](https://doi.org/10.1017/S0963548325000021), [v2, discussion before Corollary 2.10](https://arxiv.org/pdf/2310.05487v2), is related geometry for the exceptional layer. The linear implementation of its particular forbidden-set inequalities is proved directly here. The general rank comparison uses the classical greedy and threshold formulas. No new priority is claimed for them or for cloning, vertex splitting, disjunctive programming or sorting.

## Coverage and replay

Internal starting revision `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. The [launch comparison](../../../../PRIOR-ART.md), [boundary control references](../../../../../../LITERATURE.md#boundary-compression-and-statistical-mechanics) and the marked-cover and cancellation closeouts linked from the [brief](../../../../SPRINT.md) distinguish projected scores from witnesses and common additions. No earlier ticket verdict is a premise here.

The local lexical and semantic searches covered the programs, archive and papers for terminal cuts and mimicking networks. Additional queries used cut-covering sets, sparse paving, matroid rank polytopes, maximum flow and neural networks. Offline scholar sources were S2AG CS v2 dated 10 November 2026, Crossref to arXiv July 2026 and arXiv 316 with updates through 29 December. Citing and cited records were sampled under arXiv and available journal identifiers, including the directed cubic and acyclic results, split matroids, flow networks and the ordinary extension lower bound. The December arXiv citation records were incomplete. OpenAlex supplied the Bai and Xiao lead, with references unavailable through that route. Semantic Scholar returned a rate limit. The Hexagon text was read from its host, absent from the queried local reading index. Its v1 PDF SHA-256 was `8964f04035f003fa979011c66ac8dbe83bf4808e06833c8db09457db6c525730`. The numeric suffix alone is not an arXiv reference. No exhaustive reverse citation search or formal audit of external libraries is claimed.

At 05:37 UTC the shared requests for arXiv 2011.13485 and 2310.05487 had completed. PDF indexing for 2102.06635, 1111.2195, 2207.01459 and 2612.36034 was still pending. The cited statements were inspected directly from the linked primary texts. The versioned Hexagon PDF needs a separate reading-list entry.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/terminal-cuts
for name in check traces rank; do python3 -B "$d/$name.py"; done
(cd lean && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Deficit.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The checks use exact integers, with half units for the tolerance test. The Lean result covers the count inequalities only. The [first proof](proof.md#evidence-and-boundary), [trace comparisons](traces.md#reproduction) and [rank test](rank.md#all-real-scalar-cost) give individual scopes.
