# Which endpoint can a local certificate name?

UNIQUE · [Promise obligation](../../../../../../OBLIGATIONS.md) · [Counts and transfer](proof.md) · [Finite check](neighbourhoods.py)

The common bit, an unambiguous witness to that bit, and the sink reached from zero are three different requirements. The following controls separate them even when large labelled portions of the paths are visible.

## Observation and conclusions

Use the exact promises $`D_t(K)`$ in [the proof](proof.md). For roots supplied to an observer, give the union of the closed balls of radius $r$ in the undirected version of the mutual graph. Retain **actual vertex names**, directed edges, and the two full proposals at each included vertex, even on the boundary. Also supply $m,K$, the fixed format length and the claimed bit. No observations at unrelated vertices, printed table contents, or instance-dependent advice are allowed. Computation on the view is free. The observer may depend on the length. All claims require exact correctness.

A one-vertex certificate names an actual non-distinguished endpoint $v$ of the claimed colour and supplies the view at $s,v$. One can allow extra proof strings of any fixed finite length per input length if these add no observation roots. Count all accepted strings. Unambiguity requires exactly one accepting certificate at the right bit and none at the other bit. A complete endpoint test uses $m$ bits for the name and at most radius one for both compositions.

For every integer $`n\ge0`$ and either colour $b$, use

```math
K=9,\qquad m=4n+10,\qquad H=5\cdot 2^n-3,\qquad r=H-2.
```

1. **Distinguished sink.** On two instances of $`D_3(9)`$ even the joint view rooted at **all** endpoints, including $s$, is identical. The sink reached from $s$ differs. Consequently no such observer verifies that a specified sink is the terminus, even with arbitrary auxiliary proof strings. It would have the same accepting strings on the same candidate in both instances.
2. **One vertex on exact three.** On a family of three instances of $`D_3(9)`$, every unambiguous one-vertex certificate system must name the extra source, even if it also sees the view at that source for every candidate. In particular no system confined to sink witnesses works. The extra-source verifier meets the requirement.
3. **One vertex with unknown count.** On $`D_1(9)\cup D_3(9)`$, when only $s,v$ are roots and the count is not supplied, every complete one-vertex system has at least two witnesses on some input. The sink test attains the bound. This holds also if certificates may list multiple other endpoints, provided the list is nonempty, every entry must be genuine, and it only adds the named roots. On a one-endpoint instance such a list can only name the sole sink.

These are exponential radius obstructions in $m$, or $`2^{\Omega(N/\log N)}`$ on this family in the fixed-width format. They concern local observations and the specified witness requirements. The two-colour decision itself has identical correct output in every comparison at fixed $b$.

## Graphs and the three tests

Use two halves of $H$ vertices each per path. There are four possible lane labels $0,1,2,3$. The active left lanes form a set $A$ equal to $`\{0\}`$ or $`\{0,1\}`$. For a permutation $`\pi`$ of the lanes, concatenate the left half on lane $i$ to the right half on lane $`\pi(i)`$ for each $`i\in A`$. Right activity is exactly $`\pi(A)`$. Left starts are $`s_0=s,s_1=u`$ when present. Right finishes are $`v_j`$ on lane $j$. Use colour zero on the left half of lane zero and $b$ everywhere else on active paths. Thus all other endpoints have colour $b$. The implementation below makes the names and the proposals near a given active end independent of the other active lanes and of the join.

| Active left lanes | Images in left lane order | Other endpoints | Sink from $s$ |
|---|---|---|---|
| $0,1$ | $0,1$ | $`u,v_0,v_1`$ | $`v_0`$ |
| $0,1$ | $1,0$ | $`u,v_0,v_1`$ | $`v_1`$ |
| $0,1$ | $0,2$ | $`u,v_0,v_2`$ | $`v_0`$ |
| $0,1$ | $1,2$ | $`u,v_1,v_2`$ | $`v_1`$ |
| $0$ | $0$ | $`v_0`$ | $`v_0`$ |
| $0$ | $1$ | $`v_1`$ | $`v_1`$ |

The join touches two vertices at distance $H-1$ from their respective ends. Neither lies in the observed balls. The first two rows therefore prove the distinguished-sink claim.

Use rows one, three and four for the second claim. Let $a$ count certificates naming $u$ and $`w_j`$ count certificates naming $`v_j`$ whenever present. The allowed views make each count well-defined across those rows. Unambiguity gives

```math
a+w_0+w_1=a+w_0+w_2=a+w_1+w_2=1 .
```

Hence all three sink counts equal some nonnegative integer $w$ and $a+2w=1$. This forces $w=0$ and $a=1$. With all endpoint labels supplied, choosing the least sink would be possible. That stronger observation was allowed for the first claim only.

Finally the two single-path rows each require acceptance at their unique sink. Their accepting strings persist in row one because the named endpoint and source views persist. The two sets of strings are disjoint by the different endpoint names. This proves the third claim, including the list extension. An externally supplied **exact** count would break the comparison between the last two rows and row one.

## Realizing the views at fixed locality

Use a colour bit $c$ first, a half bit $h$ (zero for left), two bits for lane $`\ell`$, a word of $n+1$ three-bit cells, and $n+3$ check bits. The word encodes a traversal of a full binary tree of depth $n$. Use six symbols $D,M,U,L,R,E$ for enter, middle, leave, left branch, right branch and blank. Two codes are invalid. Use code zero for $D$ at cell zero and for $E$ elsewhere, swapping the two codes locally. The other fields of $s$ are zero, so $`s=0^m`$.

The valid words have a prefix of branch symbols, then one head from $D,M,U$, then blanks. A head at the last cell cannot be $M$. The following $n+3$ predicates enforce the complete active state.

* The initial cell is a branch or head. The final cell is $D,U$ or $E$. These are two separate tests.
* For each adjacent pair the first cell is a branch followed by a branch or head, or the first cell is a head or blank followed by a blank. These are $n$ tests. Neither spare code passes.
* One header test enforces left or right lane membership and the specified colour $`c=b\land[h=1\ \lor\ \ell\ne0]`$.

On a valid word the forward move replaces the indicated local pattern. A final $D$ moves to $U$. Elsewhere the rules are

```math
DE\to LD,\qquad LU\to ME,\qquad ME\to RD,\qquad RU\to UE .
```

The backward move uses the inverse replacements, with final $U$ moving to $D$. Each step changes the head and at most one neighbour. At the root, a left $U$ goes to right $D$ on the permuted lane and the inverse step uses the inverse permutation. At a left root $D$ the backward proposal stays put. At a right root $U$ the forward proposal stays put. Recompute the colour for the proposed half and lane. The end conventions apply to the root, including at depth zero where the forward and backward rules still describe different directions.

Inductively the complete order in one half is root $D$, all words under $L$ in their recursive order, root $M$, the corresponding block under $R$, root $U$. At depth zero there are just $D,U$. Thus $`H_0=2`$ and $`H_n=2H_{n-1}+3`$ for $`n\ge1`$, giving the stated $H$. All valid words occur once. The moves are inverse on adjacent words and across the joins.

For each test the forward proposal writes zero to its check bit if the test passes, and flips that bit otherwise. The backward proposal copies all check bits. In any mutual edge these vectors must therefore agree and be fixed by the forward update. This forces every test at the tail to pass and all check bits to be zero. From such a tail the forward rule preserves validity at the head. Thus invalid states and every nonzero check vector are isolated, regardless of any other proposals made there. In particular, a self proposal at a path boundary does not give a loop, since the other proposal goes to a different vertex. We have $P(s)=s$, $`S(s)\ne s`$, $P(S(s))=s$, and exactly the stated paths.

Every interior cell reads at most three adjacent cells, or nine bits. At the first cell the half bit and the first two cells suffice. The header updates need at most the half, lane and first cell. Check-bit outputs use their own bit and at most six test inputs. Fix arbitrary local defaults for malformed patterns as in [the code](neighbourhoods.py). Use the same supports at each width for all controls, padding unused inputs if needed. This proves the advertised locality and $`N=O(m\log(m+1))`$ including all tables and wiring. At every observed path vertex all tests pass, so no check bit discloses a change of active set.

## What the test rules out

Access to the printed tables breaks these indistinguishability arguments. On the family the lane table at a left root $U$ reveals $`\pi(0)`$ directly. The colour at any right header after recomputation reveals $b$. These entries are available even if their vertices are outside every observed ball. The unrestricted lower-bound route lacks an implication from a cheap decision to a verifier confined to the indicated views. No separation between general unambiguous and bounded-ambiguity verification follows. A distinct follow-up would test whether the reverse direction of the [one-to-three reduction](proof.md) can preserve agreement and locality without identifying the terminus.

**Reproduction.** Run `python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-multiplicity/neighbourhoods.py` from the root. For both colours and all six rows at depths $0,1$ it compared every mutual edge, including at malformed vertices, to separately generated path lists. This covers $`12\,288+196\,608=208\,896`$ vertex-instance pairs. At depths $2,5,8$ it checked the proposals along the listed paths and the identical views, reaching radius $1275$ at width $42$. This is a finite check. The general construction and local impossibilities are hand proofs.

**Comparison.** [Goldberg, Papadimitriou and Savani, ACM TEAC, May 2013, section 2.2](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/a9-goldberg.pdf#page=4) distinguish the designated path problem from ordinary endpoint search. We use that distinction, with no hardness transfer from arbitrary circuits. The failed-test flip is the fixed-point idea credited in [the proof](proof.md). Here the check vector is updated in only one direction. The quantitative control and forced choice on three pairs are derived above.

**Search limits.** The programs and papers indexes were searched for unambiguous endpoints and Unique-End-of-Line, including vector search. The broader local history reported a stale snapshot. The bounded ambiguity hit in `branches/sparse-core.md` at `0672388456494e1a404a210718f85dd660b7e53b` also requires a deficiency bound in a different model. Academic searches covered unambiguous computation, isolation and unique lines. The local arXiv changes ran through 25 December 2026, the S2AG CS subset was dated 10 November 2026 and Crossref links to arXiv came from July 2026. Reference and citation checks included arXiv 2612.13114, 2612.13413, 1006.5352 and the publication DOIs [for the path problem](https://doi.org/10.1145/2465769.2465774), [CCC 2017](https://doi.org/10.4230/LIPIcs.CCC.2017.5) and [SIAM 2019](https://doi.org/10.1137/17M1130538). The December papers lacked resolved corpus IDs there, and the SIAM DOI lacked a local match. The older works have incomplete historical references and citations. The cited primary texts were checked directly. Later proceedings editions of the December papers were not compared. Priority remains open.
