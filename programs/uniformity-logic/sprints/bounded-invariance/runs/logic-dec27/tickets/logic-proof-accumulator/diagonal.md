# Two separate obstructions to relativizing the writer implications

**Candidate theorem.** In the shared charged oracle extension there are two recursive oracles $U,V$ with

```math
 \begin{aligned}
 P^U(B_0)&\quad\text{and}\quad \neg P^U(A_1),\\[0pt]
 P^V(A_{\rm fin})&\quad\text{and}\quad \neg P^V(B_{\ast}).
 \end{aligned}
```

In particular the second premise includes the single accumulator. The two oracles differ. These are failures against **unrestricted** final verification, including verification that discards all original assignment data. Neither statement settles its ordinary counterpart. This stage targets writers. A [modified stage](length.md) also excludes arbitrary polynomial-length proofs.

## Models

Use the [register definitions](direct.md#definitions-and-result) and [writer convention](transfer.md#what-one-accumulator-can-certify). Follow the [shared oracle convention](../logic-proof-cubic/relative.md) at `0680d819f24d71937e4f461a48c2f61a5ae88648`. The target is an arbitrary total polynomial-time oracle surjection onto the oracle tautologies. Each globally sound competitor must have a deterministic polynomial-time oracle writer on **all** full proofs, preserving the exact bit string. Constants and degrees may depend on the competitor. Use the same oracle for formula meaning, production, proof checking, writers, targets and the complete branch. Each query bit costs a step, as does the reply, which clears the tape and returns to the origin. Charge all visited extents. Include the query tape within cubic path work and squared decoder work. Both conclusions also hold with the path query tape capped at squared instead throughout. The diagonal competitors already respect this smaller cap.

An atom may use ordered variable and constant bits as arguments. The custom output requires squared arity and counts each variable argument in order for the squared retreat test. Include the actual polynomial bounds, initial and final moves, fallback and the same empty and padded truth-table branches extended to oracle syntax. Only filtered custom outputs can give soundness failures. The source families are defined by machines with fixed polynomial clocks and fixed space coefficients. They are effectively enumerable without a soundness test.

## A competitor at every target index

Use $m=2^a$, $`s=a^2`$, $h=8s$, and [the two tables](mixing.md#two-tables). Choose

```math
 \begin{aligned}
 g&=1\text{ in the first construction},\qquad
 g=a\text{ in the second},\\[0pt]
 t&=a^3,\qquad r=2^a,\qquad
 K=2^{\lfloor\log_2\sqrt a\rfloor},\qquad N= t g K r a .
 \end{aligned}
```

Take only scales with $`K\ge8192`$. Let $`\pi`$ be the first permutation of $K$ elements satisfying the [two-order property](direct.md#two-orders-on-a-block-of-labels). Every subset of size between $K/4$ and $3K/4$ has at least $K/64$ adjacent membership changes in natural or permuted order. Exhaustive checking costs $`K!\,2^K`$ times a polynomial in $a$, polynomial in $m$ since $`K\le\sqrt a`$. The permutation, counters and subset masks fit squared space.

Call a group of $r$ consecutive banks one **site**. Use $t$ rounds, with $g$ lanes in each round, and one block of $K$ sites for each round and lane. The two orders of key coordinates are the following lexicographic orders, with bank and within-bank positions always increasing.

| Order | First field | Second field | Third field |
|---|---|---|---|
| Banks for $G$ | Round | Lane | Site in natural order |
| Triples for $R$ | Lane | Round | Site in order $`\pi`$ |

Use disjoint bits for every index $i$ and scale $a$. For instance prefix raw words by a zero, a type bit, $`1^i0`$ and $`1^a0`$. For $G$ give the two increasing key indices in natural bank order, each in $`L(N)`$ bits, and the two $h$-bit values. Require the two indices in one or neighboring banks. For $R$ give the path index in $`L(N)`$ bits and the three $h$-bit values in key, left, right order. Positions are numbered from one for keys, zero for vertices. Require exact lengths and canonical ranges. Invalid raw words are zero. Index conversion uses the permutation. Word lengths are $`O_i(a^2)`$ and at least $h$.

The candidate $`D_i`$ on a typed custom proof checks the scale and chooses one $h$-bit value for each of the $N$ key coordinates in bank order. Check **all** required $G$ edges on them, retaining just the current and preceding banks. This takes $`O(a^3)`$ work and squared query space. During each block write the actual bits of each site into its own ordinary register. Then append these $K$ donors one after another, in order $`\pi`$, into the accumulator of its lane, clearing the donors. Reuse the same $K$ ordinary registers at every block. The $g$ accumulators persist. Put them in lane order at the end. Thus the first source is in $`A_1`$ and the second uses $`g+K=O(L(m))`$ registers and no compound donor. In particular **each donor** can have $`rah`$ bits.

On success the forward decoder gets the key values in path order. Form the negation of the conjunction of $N$ one-literal clauses. At step $j$ require the positive atom giving the corresponding $R$ bit with its actual key value as constants, using vertex variables in two consecutive rows of $h$ names for the other two arguments. Use row $j-1$ then row $j$. The next step reuses the latter row exactly. There is no fixed boundary assignment. The formula ranges over arbitrary paths with independently chosen vertex values subject only to the oracle table. Success in falsifying it is exactly a joint witness using these keys.

The decoder can count the positions, keep a single key and issue names and constants within squared work. Take sufficiently large fixed coefficients and polynomial clocks for all checks, indices, arguments, digits, movements, output and typing. No permission to read a register, recover a donor's earlier contents or retain a copy was used. Invalid types, scales, choices, checks or padding give fallback. For a given vector $x$ the full typed proof $`z_x`$ supplying these choices has polynomial length in $m$ and is independent of the two tables. On $`G_x`$ it prints the prescribed string whether or not any $R$ bit is set. Thus a table with **no** joint witness is safe for all proofs of this competitor. Every joint witness makes the corresponding proof false.

## Why a surviving family of tests rarely detects the planting

For the first construction use a fixed finite set of join-free competitors as tests. For the second take a fixed finite set from $`A_{\rm fin}`$ and let $H$ bound their designated accumulator counts. Set $H=0$ in the first case. Use **all** custom proofs at eligible lengths up to $`2^{Da}`$, with the eligibility rule of the lemma. Fix other replies seen by these tests independently of the two tables. Assume every eligible filtered proof is true on every table without a joint witness.

Call $x$ bad if **any** eligible test on a particular proof has probability $`p(x)\ge 2^{-s}`$ in [the mixing lemma](mixing.md#two-tables). For all large $a$ the bad fraction is strictly below $`2^{-s}`$. Indeed otherwise choose one such proof per bad $x$. We obtain the two simultaneous bounds in [the conclusion](mixing.md#conclusion). Reduce to one representative per site, the median for its first bank. Let $S$ be their generation order and $J$ their formula order. At every prefix of $S$ there are at most $b$ adjacent changes of prefix membership along the natural site order of the banks. At every prefix of $J$ there are at most $c$ changes along the path site order. This uses the subsequence rule in both orders, with the **same** probes.

Freeze generation immediately after the first half of the representative probes in $S$. Call them early. A round is partial if it has both marks in natural order. There are at most $b$ partial rounds since each costs an internal change. Hence at least $`t/2-b`$ rounds are wholly early and at least that many wholly late. Every lane has both kinds of blocks.

In the final order $J$, the early representatives are covered by at most $H$ disjoint intervals from accumulators and $O(a)$ disjoint monotone pieces, each entirely early. All these ranges are mutually disjoint. This follows from the [frozen register description](direct.md#a-cut-in-generation-time). A current ordinary register contributes a reversed prepend list and a forward append list since its last emptying. Including a partial cell causes no extra alternations. When prepending, the elementary steps of the cell were taken in reverse order, hence the processed suffix of that cell is already adjacent to the old contents. Appending gives the prefix rule. The same adjacency holds for a partial insertion into an accumulator. Markers use two extra monotone pieces. Silent cells, multiple atoms per cell and speculative ranks all obey this description on the reconstructed legal run.

Any interval of $J$ can touch at most $2c$ path lanes **partially**, since each such lane has at least one internal change at one or the other boundary cut of the interval. The same assertion holds for partial blocks. Every lane touched by an early accumulator interval is partial for that interval, since that lane contains late probes too. Choose a lane avoiding all those intervals. This is immediate for $H=0$, and otherwise follows from $`g\gt 2cH`$ for large $a$.

This lane contains at least $`t/2-b`$ completely early blocks. Each must meet a monotone piece. Only $O(ca)$ blocks can be partial for any of these pieces, by summing the two-boundary estimate. Hence one entire block lies inside a single monotone piece. Select the first half of its representatives in generation order. This set has at most $b$ changes in natural site order by cutting $S$. Within the block it is a prefix or suffix in $J$, so it has at most $c$ changes in permuted site order by cutting $J$, complementing if necessary. This contradicts the two-order property for $`K/64\gt\max(b,c)`$. This proves the bad-fraction claim.

The conclusion puts no restriction on where a test tries to look up a key, on which addresses or signs it chooses, or on how it rewrites assignments. The thick banks charge the order of producer data. Interval propagation charges the order of refutation data. Neither bound alone gives this contradiction.

## Granting the positive writer requirement

Use the region beginning with one for flags. Enumerate all clocked descriptions of the positive class. An address gives a code $d$ and the **entire custom proof** $z$ with canonical length framing, for instance $`1^{|x|}0x`$ per field, and zero padding to a fixed strictly larger length $`\lambda(d,|z|)`$. Choose this length computable and polynomial in $`|z|+2`$ for each fixed $d$, exceeding the header, proof length and all possible oracle lengths used in production and in testing the meaning of any filtered custom output. One may take the sum of the header length, two, and fixed explicit polynomial upper bounds from the description. This applies also on malformed proofs. It uses only lengths and the code. Invalid encodings give zero.

At the time an address is filled, if the description is active, store **the actual truth bit of the filtered output on this proof**. Otherwise store zero. All dependencies have strictly smaller length. The construction will activate every globally sound description at all sufficiently large address lengths.

One common target uses the empty and truth-table branches. Its other branch takes a framed description, full custom proof, flag address and unary fuel. Verify the description and exact address including its type and padding, require the oracle reply one, and simulate the actual filtered output on that very proof with that very description. Any error or incomplete computation gives fallback. Cap all work including interpretation, constructing queries, filtering and release by fuel with fixed polynomial overhead. Truth of any positive flag makes this safe for **every** frame, including malicious descriptions and mixed proofs. Surjectivity is unchanged.

For a fixed globally sound description its writer copies the common branches, and uses this flag with measured sufficient fuel on every sufficiently large proof. For the finitely many missing proofs at smaller lengths use a finite table of proofs on the complete branch. These exist because the producer is globally sound and the final oracle is fixed. This gives a polynomial-time writer per description with no selector requirement.

## Finite stages

Enumerate every pair $`(i,j)`$ of polynomially clocked candidate unrestricted targets $`V_i`$ and polynomially clocked writers $`T_j`$. Allow total defaults on timeout and all polynomial clocks. At stage $n$ use the next pair. Activate the first $n$ positive descriptions except those already shown unsound by a permanently frozen false proof. Keep these active for this attempt. If a description is eliminated, retry the **same pair** at a new scale with that description removed. There are at most $n$ eliminations in the stage.

Choose a fixed $D$ for the pair so at large $a$ the combined composition $`V_i(T_j(z_x))`$ takes at most $`p=2^{Da}`$ steps for every $x$ and every oracle. On an attempt choose $a$ arbitrarily large and fresh, exceeding the preceding frozen cutoff. All raw addresses at the current index and scale must be longer than that cutoff and at most $p$. All other new raw words through $p$ get zero. Fill new flags through $p$ in increasing length by the rule above, as functions of the two current tables. Earlier bits stay fixed.

An active new flag through $p$ invokes a test of exactly the kind used above. For this finite set of descriptions any production query or formula argument has length at most $`C(a+1)^3`$ for some fixed $C$, since the full proof length is at most $p$. A query of this length to a **new flag** in turn uses only words of length $`O((\log(a+2))^3)`$ in its flagged test, or gives a fixed zero. For sufficiently large $a$ this is less than $h$. Shorter dependencies therefore avoid all current raw words. Old flags were already fixed. Thus only individual current raw bits vary inside the tests. The eligibility of a new flag depends just on the active description and the full proof length through its exact padding and the two cutoffs. In particular it is independent of which choices a mixed path makes.

### Elimination or diagonal step

Search all current tables **without** a joint witness. If some active new flag tests a false output on such a completion, choose it, fill all bits through $p$ accordingly and freeze them. Eliminate the offending positive description. That proof remains false in the final oracle by the length bound on all its dependencies. The current diagonal source at this scale is safe. Retry as stated.

Otherwise every active new flag is one on all these completions. For a uniformly random $x$ start with $`G_x`$ and empty $R$, an allowed completion. Consider the actual transcript of the composition on $`z_x`$. It can query arbitrarily chosen raw words and flags, including flags for completely different proofs. Independently draw $y$ and consider changing just the current raw tables to $`G_x,R_{x,y}`$, recomputing new flags.

- The probability of bad $x$ is below $`2^{-s}`$. For any other $x$, the transcript so far is fixed before drawing $y$. Every active new flag on it refers to a particular eligible proof. If its production trace still avoids positive $R$ entries, the probability of its becoming false **together with this avoidance** is less than $`2^{-s}`$ per proof. This is precisely the bad-fraction estimate.
- Each direct probe of the old composition and each raw probe in any of those old production traces hits a planted triple with probability at most $`2^{-h}`$ conditionally on $x$. Even a correctly specified key leaves an independent vertex. Production includes all checks, excluding evaluation of printed formulas. Calls to inner flags there stay fixed by the preceding length argument. Let $`T=2^{O(a)}`$ bound each production trace.

Consequently the probability of any failure in this comparison is at most

```math
 (1+p)2^{-s}+p(1+T)2^{-h}\lt 1 .
```

A vanishing bound for one fixed test would not suffice without accounting for the selection of its proof based on $x$. The bad-fraction estimate permitted such arbitrary selection. We only union bound over the at most $p$ tests actually requested, leaving unqueried flags free to change. There is **no conditioning** on previous hits being absent in this estimate.

Choose a pair with no failure. Both actual transcripts coincide by induction on the adaptive queries. The source prints exactly the same formula on both. If the composition differs from the required text, keep the unmarked completion with empty $R$. Otherwise keep the planted completion. In the latter the proposed target outputs a false string on the very proof written, since $y$ satisfies every inner clause. Freeze everything through $p$, including the genuine flags for the chosen completion, and advance to the next pair.

These instructions are effective. For example at each attempt search increasing fresh scales, testing the clock, raw lengths and inner dependency inequalities. By exhaustive finite enumeration check for an elimination, or else for a pair of plantings with equal transcripts as required. If neither is found, try a larger scale without freezing anything. The estimates guarantee termination for each fixed active set, old prefix and pair. Use a canonical first choice throughout. The cutoffs increase without bound. All bits, including invalid words and the empty word with reply zero, are therefore recursive. This requires no effectiveness in the writer chosen for a globally sound positive description.

## Final quantifiers

Every globally sound positive description survives every attempted elimination. From the stage that first includes it, all its new flags are truthful, including on unsuccessful stages of the diagonal that ended in an elimination. This proves the premise in each row.

Fix any proposed target index $i$ sound on the final oracle. It cannot have taken a planted diagonal completion in **any** attempt at its index. All eliminated cases there and all its unmarked completions lack a joint witness. No other index can plant its words. At any unused scale the raw entries are zero. Thus $`D_i`$ is globally sound, including malformed custom proofs and the common branches. Every polynomial writer for this same source and target is covered by some index $j$. The successful stage for that pair preserved an exact text failure at the original full length. This proves the two negative assertions.

The transcript estimate uses a proof chosen before drawing $y$. An unbounded search for a short proof may itself have no short transcript. The [length strengthening](length.md) preserves just the eventual verification. An ordinary producer cannot call the two arbitrary tables with short arguments using this model. This is a barrier to a relativizing proof, even though the [ordinary direct lower bound](direct.md) and [ordinary positive transfers](transfer.md) have no oracle premise.

## Consequence for the earlier walk comparison

Both constructions also give $`P^O(W)`$ and $`\neg P^O(C)`$ in the [sweep and crossing notation](../logic-proof-sweeps/writers.md#the-separate-comparisons) at `1bc5836b037bba3356a2cc6cb6c19d77accf68bc`. For the positive assertion take a sweeping proof into a join-free checked path. The [spatial sweep simulation](../logic-proof-sweeps/writers.md#from-sweeps-to-one-checked-path) carries the squared query word, positions and extents in every visit state. Each reply and reset is verified on the shared oracle, including on repeated replay of a pause. The parser counts all argument occurrences. This fits cubic path work with squared individual calls, so the producer used for the positive writer is globally sound. On a supplied proof its actual spatial annotation is polynomial-time writable.

For failure take only $`D_i`$ into $C$ by [the consuming history simulation](../logic-proof-sweeps/joins.md#from-registers-to-a-local-walk). Its production queries are squared. Include the query tape in the checked history rows, verifying a real reply by copying the previous query to the charged tape, checking clearing and cumulative extents. Require all steps and slice comparisons on the same history. These extra checks use stays and the same $O(L)$ validation traversals. Rank seeks retain their crossing count and the decoder keeps its charges. The history map is polynomial, safe on all proofs and exact on supplied ones. A writer on that $C$ source would compose to a writer on the original $`D_i`$, already covered by the enumeration. The [cubic-gap compiler](../logic-proof-cubic/compiler.md) also lands in $W$ by its full scans, using the same charged replay at replies. Thus $`P^O(Q)`$ holds too. This tests the inner arrow left open by [the previous relative comparisons](../logic-proof-cubic/relative.md#reusing-the-same-three-oracles).
