# Boolean Index range for binary rectangle DAGs

**Verdict — confirmed.** The [pinned implication (1)](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md#L3-L8) holds under the published results below. With $`K\ge1`$ the spread constant for binary logarithms, $`C=192K`$ suffices. For all positive integers $`n,m,t,d`$, every total Boolean-input search relation $S$ with finite answer set and minimum binary subcube width $w$, and every exact full-product Index rectangle DAG of size $D$,

```math
t\le w,\qquad m\ge C(\log_2(2n)+t+d)2^{d/t}
\quad\Longrightarrow\quad D\gt2^d .
```

## Scope and prior exposure

I checked only the assigned statement in `lift-localize/bound.md`. The sole file in the default pin at `48b9a1ba46f191c0d22847420851adaa68f4d7a7` matched `git show`, SHA-256 `058da5afb0d2f93424335b949c7ba9eb14ab1e9464a232b65f4319d2e473d616`. The inputs are all pairs of $n$ addresses in $`[m]`$ and $n$ tables of $m$ arbitrary bits each. The decoded bit at $i$ is $`y_i[x_i]`$. The argument allows arbitrary overlaps, enlargement, unrestricted reuse, any depth and any number of valid answers. It counts each physical vertex once, including sinks and separate vertices carrying identical rectangles. The uniform laws below serve only for counting.

**Prior exposure.** Before the 05:27:05 UTC freeze I had reviewed TRACE, SIGNED and the two-address host claim. I knew the sprint and related lifting arguments. I had seen launch material, degree evidence, portions of the synthesis comparison, a range filename and digest, and related assignment and commit text. I had no recollection of auditing this precise implication. My frozen tests targeted joint versus marginal row spread, correlated tables, width versus certificates, merge accounting and the strict endpoints.

## External premises

1. **Lovett, Wu and Zhang**, [JACM 68(6), 2021](https://doi.org/10.1145/3485007). I checked the definitions and locators in [v2, 18 February 2020, §2](https://arxiv.org/pdf/1909.10658v2#page=7). Claim 2.9 and Lemma 2.12 give $`\sum_i q_i\le8^t`$ at free probability $`1/2`$. Corollary 2.18 at $`\beta=1/2`$ gives $`p_i^2\le q_i^3`$, where $`p_i`$ is the ambient first-match mass and $`q_i`$ the probability that a restriction admits that first match. Rules of zero first-match mass also have $`q_i=0`$. To meet the useful-index convention, remove them and make the last useful rule the default. This preserves every remaining first-match region, even when the appended default was unreachable. Keep the original marked indices for the deletion sum. The [independent column count](checks.md#column-deletion-on-a-common-surviving-domain) also verifies the needed allowance directly.
2. **de Rezende and Vinyals**, [CCC 2025, 29 July, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7). Let a nonempty family consist of sets of size at most $s$, with $`s\ge2`$. Suppose a uniformly chosen member contains any prescribed subset $P$ with probability at most $`R^{-|P|}`$. A sample retaining each ground element independently with probability one half contains no member as a subset with probability at most $`\epsilon`$ when $`0\lt\epsilon\le1/2`$ and $`R\ge2K\log_2(s/\epsilon)`$. I use this published spread lemma as external. The paper's Theorem 11 has a different range and is unnecessary for this implication.

## Check of the pinned proof

**Constants.** Set $`L=\log_2(2n)`$, $`\delta=2^{-d-2}`$, $`\eta=2^{-3d-6-9t}`$ and $`r=4K(L+9t+3d+8)`$. Since $`L,t,d\ge1`$, $`L+9t+3d+8\le12(L+t+d)`$. The hypothesis gives $`m\ge4r\,2^{d/t}`$, so

```math
(r/m)^t\le4^{-t}2^{-d}\le\delta,\qquad
r/2\ge2K\log_2(4\max(2,n)/\eta).
```

The latter uses $`\max(2,n)\le2n`$, including $`n=1`$. Assume $`D\le2^d`$.

**One charge per vertex.** Process reachable nonroot vertices children first, intersecting both sides with the globally surviving inputs. In the row residue of ambient mass greater than $`\delta`$, choose a maximum-size position set $I$ with an address pattern of conditional mass at least $`r^{-|I|}`$. The empty pattern qualifies. Extract its entire group. Its ambient mass is strictly greater than $`\delta r^{-|I|}`$ and at most $`m^{-|I|}`$. Thus $`|I|\lt t`$, even at equality in the address bound. On any additional positions, a violation of the $r$-spread bound in the group would yield a larger eligible set in that same residue. Extraction terminates and deletes globally only the residual rows of mass at most $`\delta`$.

Use the same remaining column side $V$ for all groups at this vertex. Each group fixes its addresses on $I$, so each decoded pattern there specifies a cylinder of fewer than $t$ ambient table bits. Mark those whose intersection with $V$ has ambient mass below $`\eta`$. Order just the marked cylinders, append a default and use their first-match regions $`F_i`$. The deleted union has disjoint masses $`a_i=\mu(V\cap F_i)`$ over marked rules. Since $`a_i\le\eta`$ and $`a_i\le p_i`$, one has $`a_i^3\le\eta p_i^2\le\eta q_i^3`$. Their sum is at most $`8^t\eta^{1/3}=\delta`$. No estimate conditions the product law on $V$.

**Timing.** Store each group crossed with the intersection of $V$ and each of its unmarked cylinders, even when another group's deletion intersects that cell. Each still-live pair in the vertex just after this step has a stored cell, whose group is determined by its row. Each stored cell uses only pairs live before this vertex, hence live just after any of its children. This implication is sufficient at every incoming edge. No charge recurs per visit. Total losses on each side are at most $`D\delta\le1/4`$. At the root the final live product has column mass at least $`3/4`$ and row pattern probabilities at most $`(4/3)m^{-k}\le r^{-k}`$ for $`k\ge1`$.

**One row for all completions.** Use the final live product as the root cell with empty memory. In any stored cell let $J$ be its fixed positions. Both their addresses and decoded bits are fixed. For an internal vertex intersect with a child retaining at least half of each side. If the first child fails on one side, the part missed there crossed with the entire opposite side lies in the second child. This yields the required product. The row loss costs at most a factor two on every nonempty pattern outside $J$, giving $`(r/2)`$-spread. The retained column mass is at least $`\eta/2\gt\eta/4`$.

Use $`s=\max(2,n)`$ and $`\epsilon=\eta/4`$. Each row specifies a distinct set of table positions outside $J$ since the addresses on $J$ coincide. Compatible prescriptions have the required spread bound and incompatible ones have probability zero. If each row missed a free word, we could choose one such word per row. The union of these word cylinders would avoid the retained columns. Aligning demands to one cannot increase that union. On each fiber of one table bit, a viable term ignoring the bit covers both values, and otherwise all viable demands coalesce to at most one value. After alignment the spread lemma gives union mass at least $`1-\epsilon`$, a contradiction. With no free position the empty word is automatic.

At a sink the same argument on the entire stored cell makes its answer valid on the **whole** memory cube. At an internal vertex fix the row just obtained. Its chosen child's group has a single support $I$ for every completion of the current memory. All such pairs were still live after that child, so every compatible bit assignment on $I$ has a stored continuation. Forget down to $`J\cap I`$, then split on $`I\setminus J`$. Width stays at most $`\max(|J|,|I|)\le t-1`$, including leaves. [The rank induction](Memory.lean) gives a finite binary proof at the full root. This contradicts $`t\le w`$.

**Endpoints.** For $`t=1`$ all memories are empty. A root sink would already have a common answer. If $`w=0`$ no positive $t$ qualifies. The proof permits $`t=w`$, $`D=2^d`$ in the contradiction, and arbitrary positive ratios $`d/t`$ with no rounding of the exponent.

## Verification limits

[Replay and adverse cases](checks.md) separate the finite tests and the locally checked Lean induction from the hand proof of its premises. I checked the external statements and their use. Priority remains open. The local literature check used title and citation records from the partial S2AG snapshot of 10 November 2026 and metadata through 25 December. Two broader abstract queries hit a temporary storage limit. The primary texts above were available directly. No other claim or revision is assessed.
