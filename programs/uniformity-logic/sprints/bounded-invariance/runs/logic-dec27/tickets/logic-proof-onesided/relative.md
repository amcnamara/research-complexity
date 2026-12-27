# A shared oracle against the general selection rule

**Candidate deduction, relative only.** This uses the [short path lemma](../logic-proof-logcross/mixing.md#statement) at `8627d01fc3c12ba8393d468b09c9858f52a77487` as a premise. Strengthen the [earlier diagonal](../logic-proof-rereads/barrier.md) at `0586ba6aa2219ad8ef1d533ebe930dd4ecc35860` by granting true **cubic** blank inspection. At this oracle even a single fixed matching test on the proofs of a forward producer can take the required translation beyond all the globally sound cubic-gap competitors.

Use the [shared conventions](../logic-proof-cubic/relative.md) of `0680d819f24d71937e4f461a48c2f61a5ae88648` throughout. A single oracle $O$ is shared by inspectors, producers, writers, targets, formulas and the complete branch. Pay a step per query bit and for the reply, clearing the query tape and returning on reply, retaining visited extents. An oracle literal on the custom branch has squared-logarithmic arity. Count each variable argument separately in order.

There is one recursive $O$ with

```math
 H_3^O,\qquad S^O(C),\quad S^O(Q),\quad P^O(C),\quad P^O(Q),\qquad \neg P^O(F[D_{\mathrm{square}}]),\quad\neg P^O(R).
```

Here $`F[D_{\mathrm{square}}]`$ has the [fixed disjoint equalities](guards.md#two-tests-using-disjoint-pairs-of-bits). We also obtain a boundary test. For positive, nondecreasing, unbounded integer functions $f$ on positive integers computable on unary $a$ in polynomial time and $`O(a^2)`$ work space, consider the enlarged budgets

```math
 C_f:\ bL(m)f(L(m))\text{ crossings per cut},\qquad Q_f:\ L(m)^3 f(L(m))\text{ gap}.
```

Keep the squared work and name bounds. **The same oracle** has $`\neg P^O(C_f)`$ and $`\neg P^O(Q_f)`$ for every such $f$. This deliberately varies a budget to test the scope of a method. Neither enlargement occurs in the original implication. For each fixed multiplier the diagonal family below lies inside the old crossing class. The construction defeats a single writer having to handle a growing range of multipliers.

## Cubic summaries

Raw addresses begin with zero. In the other region frame $M,c,u$ by $`1^{|x|}0x`$ fields, using canonical positive $c$, nonnegative $u$, explicit machine tables and a unary tape count. Let $l$ be the bit length of the machine. Require zero padding to total length

```math
 b_0=\min(u+1,cL(u)^3),\qquad \lambda=\max\{\text{header size},u+2,c,2^{(l+2)^3\lceil\sqrt[3]{b_0}\rceil}\}.
```

Answer the blank acceptance question through $u$ for $M$ with $`cL(t)^3`$ cells **per tape including the query tape** at actual first acceptance $t$. For a chosen $`t\le u`$ enforce $`\min(t+1,cL(t)^3)`$ throughout, including the terminal move. All dependencies have length at most $`b_0\lt\lambda`$. Invalid addresses and the empty word are zero. Thus the definition is well founded. The address writer is polynomial in $u+1$ per fixed machine and coefficient since $`\lceil\sqrt[3]{b_0}\rceil\le \sqrt[3]c\,L(u)+1`$. This gives $`H_3^O`$. The pinned cut verification fits that bound even with only a squared query tape. It gives $`S^O(C)`$, and then the [compiler and timed guard](../logic-proof-cubic/relative.md) give the remaining positive assertions.

Fix a stage cap $`p=2^r`$. There are at most $`J=2p^3`$ valid summaries through length $p$, since $`l\le r`$ and $`c,u\le p`$. Substitute fixed replies to all shorter summaries. Each remaining test can be put in a layered nondeterministic program with $`4p=2^{r+2}`$ transitions, a common start, an accepting sink, and at most one raw-bit probe per step. Guess $t$, simulate and pad the **program** after verification. Hardwire the description. The number of state bits has a common upper bound

```math
 w=O((l+2)^2 b_0+r)\le B r^3
```

for a fixed effective integer $B$, increasing it for small parameters. Indeed the tape count and each symbol cost at most $`O(l+2)`$, positions and visited extents fit linear cost per prefix, and $`(l+2)^3\sqrt[3]{b_0}\le r`$. Charge states, selected time and clocks as well. One can instead count the finite configurations at each proposed stage and check the lemma inequalities on those exact bounds. A bound uniform over varying headers matters here.

## One varying-output candidate per target

Enumerate clocked polynomial-time oracle targets $`V_i`$ and independently writers $`T_j`$, with total defaults. For integer scales $`a\ge5`$ and a multiplier $`1\le v\le a`$, put

```math
 n=2^a,\qquad s=a^2,\qquad k=va,\qquad h=2s,\qquad K=2^h.
```

Use the [two raw address types](../logic-proof-logcross/oracles.md#raw-graph-addresses-for-the-first-two-constructions) with a new unary field $`1^v0`$ just after the scale. For every $h$-bit row $z$ store a $k$-partite graph with $K$ possible labels per part, and independent marks indexed by $h$-bit strings $y$. The two part indices on an edge are increasing, each encoded with exactly $a$ bits, which suffices for $`k\le a^2`$. Every label has $h$ bits. Distinct target indices, scales, multipliers and rows have disjoint addresses. Their lengths are $`O_i(a^2)`$ and at least $h$.

Candidate $`A_i`$ requires custom length $n$, then precisely $a$ bits coding $v$, the row $z$, a list of $k$ labels and zero padding. Enforce fit. Test each of the required edges between the listed vertices by an actual oracle query. On failure output $`\tau`$. On success print $`R_{i,a,v,z}`$, the negation of a one-clause CNF with one positive oracle atom querying that row's mark with variable suffix $`X_0,\ldots,X_{h-1}`$. Its text depends on the row and parameters alone. It is a tautology exactly when the row has no marks.

Use one forward scan per anchor, checking it against all later labels as they pass. Handle padding during the scans, returning only between them. This uses at most $`2k-1`$ crossings per cut, $`O_i(a^2)`$ work and query cells, increasing output names and polynomial time, even on errors. Invalid fields fail before the long loops. This is an $R$ source. Its restriction to $`v\le f(a)`$ is a $`C_f`$ source with coefficient two, since $`L(n)\ge a`$. Compute the extra test before performing the scans and use fallback on failure. The unbounded range of $v$ is encoded **on the proof**, without changing the description for each stage.

## Stages and quantifier order

Schedule every triple $`(i,j,v)`$, $`v\ge1`$, infinitely often. Choose the integer $D$ for the pair $`(i,j)`$ **independently of** $v$ so $`p=2^{Da}`$ bounds the combined computation $`V_i(T_j(1x))`$ on length $n+1$ at all sufficiently large scales, uniformly over oracles. The two polynomial clocks suffice. At each trial choose a fresh scale at least the trial number, greater than all earlier scales, with $`v\le a`$. Write $`r=Da`$. Require all current addresses longer than the last frozen cutoff and at most $p$, the proof fields to fit, and the following inequalities at this scale.

```math
 s\ge2(r+2)+4,\qquad sk\gt w+6s,\qquad pJ\lt K,\qquad 2J+p\lt K.
```

Skip a trial with unmet finite tests, without waiting for a small multiplier to work. One can take the trial scale larger than the previous cutoff, $v$, $D$ and the trial number and test exact program bounds. For each pair **some fixed** $`v\ge BD^3+7`$ works on all sufficiently large trials of that triple, since $`sk=va^3`$ and $`w\le B(Da)^3`$. In particular there are unbounded successful cutoffs. [Scale.lean](Scale.lean) checks the arithmetic and the eventual admission step.

At a successful trial freeze all new raw words through $p$ to zero except for the selected graph and mark addresses of this $`(i,a,v)`$. Use the following argument from the [reservation rule](../logic-proof-logcross/oracles.md#a-reservation-rule), spelling out the dependence on current answers.

1. Initially allow arbitrary marks and all completions with no $k$-clique in any current row. Process summaries in increasing length, treating shorter replies as recorded. If any allowed completion has an accepting path, record yes and reserve all raw answers on one such path, including negative answers. A compatible completion remains. Otherwise record no. There are at most $pJ$ reservations, since the actual blank run uses at most $p$ steps. Choose a row $z$ with neither edges nor marks reserved. Freeze an allowed background on the other rows.
2. For any prescribed marks on $z$, each recorded no still rejects **all** clique-free graphs on $z$ under the provisional shorter summaries. Otherwise that completion would have been admissible at the no decision. All other probes are now fixed. The [short path lemma](../logic-proof-logcross/mixing.md#statement) applies at depth exponent $r+2$ and width exponent $w$ by the displayed tests. For a graph consisting of just the clique on independently uniform labels, the probability of acceptance is less than $1/K$ per no test. This lemma accommodates repeated probes of both signs.
3. Compare no marks on that row with one mark at an independently uniform $y$. The union bound on changed no answers in either case is at most $`2J/K`$. Yes paths survive by reservation. With the provisional replies and no mark, run the composition on the proof built from the labels. Conditional on the labels this transcript is independent of $y$. It queries the changed mark directly with probability at most $p/K$. Do not condition on summary preservation first.
4. Some choice avoids every failure. Find one by finite enumeration. Induction in order of length now proves all provisional summary answers genuine in both completions. The two actual adaptive composition transcripts agree. Both proofs have the same legal output $`R_{i,a,v,z}`$.

If the composition differs from the required string keep the unmarked case. Otherwise keep the marked case, making the proposed target unsound on the very proof the writer produced. Freeze the raw prefix permanently. Every relevant computation and truth test through $p$ is settled by that prefix. These effective finite searches and increasing cutoffs give a recursive oracle.

Fix any target $`V_i`$ sound on the final oracle. It cannot have taken the marked case in **any** trial of that index. The only planted cliques there are on unmarked rows. Thus the entire $`A_i`$ and each restriction to $`v\le f(a)`$ are globally sound. For each writer index $j$, the large fixed multiplier for that pair works at arbitrarily large scales. For each admissible $f$, eventually $`f(a)\ge v`$ there. Therefore the same trials defeat every writer for the restricted candidate too. No enumeration of unbounded functions or effective bound on their growth is used. This proves failure for $R$ and every $`C_f`$. It would not work for a preassigned constant bound on $v$ since $D$ depends on the writer.

### Other access restrictions

- For $`Q_f`$ expand to custom length $`M=2^{2a}`$ with the multiplier, row, padding and $k$ copies of the length-$`kh`$ label list. Read the multiplier and row first to calculate the zero padding before the copies. Require the old format to fit and $`v\le f(a)`$. Check the prefix together, offset one head by $`kh=2va^3\le L(M)^3 f(L(M))`$ and verify adjacent copies in lockstep. Each of the $k-1$ comparisons uses a new anchor against all later labels. This is the [paired-list verification](../logic-proof-cubic/relative.md#transport-just-the-diagonal-competitors) with $k$ in place of $a$. The length suffices since $`kh\le n`$ and $`k+1\le n`$ whenever the old fields fit. Work, arity, charged queries and intrinsic gap through final moves all fit. The map writes copies in polynomial time and sends failed formats to the empty proof. A writer for this sound candidate would compose to a writer on the **old** input lengths, already included in the diagonal.
- For $`F[D_{\mathrm{square}}]`$, serialize the whole filtered computation of $`A_i`$ in the [square history](guards.md#two-tests-using-disjoint-pairs-of-bits). At a reply retain the old query and check the real answer, charged reset and extent. The candidate only issues $`O_i(a^2)`$-bit calls, which fit the forward work and physical query budget at the padded length. Reject oversized claims before use. Thus the equality guard authenticates one computation and the same composition argument gives failure. The guard itself uses no oracle.

### Direct consequence for one-sided proposals

The [strict one-sided transformation](history.md) also works on these oracle candidates. Its local monitor can verify their short calls. To refute a printed oracle atom store its ordered argument bits under the live assignment and query the same oracle. In the emitted tableau use a length selector and imply the correct signed oracle literal for that active argument prefix on a reply transition, with the empty word handled directly if needed. The argument variables are all in the active row and the literal's arity fits the squared bound. This is the [stationary oracle encoding](../logic-proof-logcross/logcross.md#translation-and-the-first-missing-step). Thus polynomial-time selectable auxiliary tautologies in the original gap and a common target for all **sound** producers at that gap coexist here with failure of translation for the displayed larger sources. A blanket rule based solely on those features would be false in this model.

This argument concerns proof writing. It provides no separation for lengths without writers, no ordinary nonexistence theorem and **no** oracle with $`P^O(Q)`$ but failure of $`P^O(C)`$. The proof explicitly grants both at the original charges.
