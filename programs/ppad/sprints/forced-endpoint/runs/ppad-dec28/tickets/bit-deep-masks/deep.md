# Linear common information at arbitrary depth

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** On the original masked five-symbol family of [the preceding ticket](../bit-overlap-summary/print.md) the answer is **yes**. At every depth, with arbitrary repetitions and all four states, $O(r)$ common bits and a constant number of whole old roles per proposal suffice for reciprocal matching. Exactly one old positive word survives. The construction is deterministic. It allows arbitrary private tables as well as addresses. The proof uses the detached pairs of [the fixed bank](../bit-paired-agreement/bank.md) with the usual projection on the complete old name.

The point of the bank is particularly visible in [the separation](separation.md). A constant-probe test of arbitrary prefixes can require $\Omega(r\log r)$ bits on these same five symbols. Below, when a proposal handles a prefix, the name includes extra labels. They can be checked simultaneously, updated in either direction one at a time, and discarded at the end. No old endpoint needs to supply them.

## 1. The model

Number the slots from $1$ through $r$, with $r\ge1$. Each is a root with a fixed state or reads one privately chosen $p_j\lt j$ with its own state table $T_j$. The signs of $P_0,P_1,P_2$ are positive and those of $N_0,N_1$ negative. A word has product sign. The rows are

```math
\begin{aligned}
 D_0&=\{P_1,P_2,N_1\}, & D_1&=\{P_0,P_2,N_0\},\\[0pt]
 D_2&=\{P_0,P_1,N_1\}, & D_3&=\{P_0,P_1,P_2,N_0,N_1\}.
\end{aligned}
```

Any two have a common positive. A word is legal when every digit belongs to its row. The full print at `a89549076ac04496e30b4ba14af4962949e608e0` supplies exactly one canonical old answer $w_x(v)$ per legal word, with the indicated sign. The scan sends the colour inputs $x$. Each full-word test below submits the **whole** proposed canonical name to the old-role predicate. Either nondistinguished endpoint role accepts. This works because the selected address operations vanish in the trace at legal names. The local computation can build the proposed name even before knowing legality. An arbitrary original endpoint yields its digit fields. See [the compiler hypotheses](../bit-overlap-summary/print.md#compilation-and-decoding).

Fix the shared message after a scan of the print, before any local names are supplied. Both proposals use it. All bank endpoints have their fixed roles. Match opposite roles only on reciprocal proposals and omit the distinguished source. The two constructions with bank edges below use disjoint, preallocated index formats. An unused edge always pairs internally.

## 2. Normal rows and simultaneous visible tests

We first produce one **normal row** $D_{b_k}$ per slot. A digit there is called normal if it belongs to this row. Roots have their actual row. Classify a nonroot edge into $j$ as visible if its table varies on $D_{b_{p_j}}$ and hidden otherwise. We will arrange two properties.

1. On a hidden edge, every normal parent digit gives exactly $b_j$.
2. Given any complete vector $v$ of candidate parent digits and any Boolean functions $F_j$ on the five symbols for the visible edges, we can test with constantly many whole roles whether

```math
\bigwedge_{j\ \mathrm{visible}} F_j(v_{p_j})=1.
\qquad (1)
```

Use the constant true function to omit a slot. The vector and functions may depend on the local name and earlier replies. They need not be consistent with any legal word.

### Choosing the rows and query templates together

Use depth modulo four, counting edges from a root. Make four panels of $80$ query templates. In a given panel the levels cycle through **send**, **receive**, **reset**, **align**, offset so each level sends in exactly one panel. Process slots in printed order. A template stores just fixed digits or two alternatives and local control flags at each slot.

* In its sending panel a slot $k$ sees a fixed incoming row in each copy, since a parent there is aligning. A root always sees its root row. Select a most frequent incoming state $b_k$ among these copies. At least $20$ copies have it. Assign the ordered pairs of distinct digits in $D_{b_k}$ to different such copies. There are at most $5\cdot4=20$. In an assigned copy let the sender choose either member of the pair. In all unused copies use a fixed legal digit.
* In a receiving panel a visible child $j$ can select a copy at its parent with ordered pair $a_0,a_1$ and a digit $z$ satisfying

```math
z\notin D_{T_j(a_0)},\qquad z\in D_{T_j(a_1)}.
```

  Indeed, two different rows have a nonempty difference in at least one direction. Both orientations were assigned. Mark that child for testing in just this copy. The child can use $z$ or an untested digit common to both rows. In all other copies, and for an unmarked child, use a fixed common digit for the possible parent choices. A root in a receiving panel needs only a fixed legal digit.
* In a reset position use a fixed digit legal for both possible parent digits. An aligning position now has just one incoming row in this copy. Choose a digit common to that row and $D_{b_k}$, using the normal state selected in the sending panel at this very slot. For roots use the root row.

These simultaneous instructions have no circular dependence. Selection of $b_k$ uses only previously fixed parent entries. In particular every sender below a hidden edge sees the same state on all $80$ aligned parent choices, proving property 1. All fields used by the proposals can be sent by position. No child needs its address to operate a template.

For (1) run each template for each of the $32$ Boolean functions $F$ on the alphabet. Every sender $k$ uses its alternative indexed by $F(v_k)$. A marked receiver uses $z$ precisely when $F_j=F$ and its untested digit otherwise. The only possible failures are at the selected receivers, where the test is exactly $F(v_{p_j})$. This proves (1), with at most $4\cdot80\cdot32$ roles. Multiple receivers of the same parent can make different requests. Each is tested in its assigned copy and function run. Root predicates can be checked directly.

### The two kinds of hidden slots

A hidden table is constant on at least three of the five digits, so it uses at most three distinct states. If it omits at least one of $0,1,2$, choose as its **fixed filler** a positive never excluded. This is normal and legal for every parent. Call these slots weak. Every remaining hidden slot, called saturated here, has range exactly $`\{0,1,2\}`$. In particular it never takes state $3$ and its normal state occurs on exactly its parent's normal row. Its two other values occur one apiece on the two exceptional parent digits. Send the classification, normal states, local tables, fixed fillers and one depth parity bit per slot. This takes $O(r)$ bits. No hidden parent addresses are sent.

## 3. An intermediate word test with visible holes

For now allow an entire word with holes at any subset of its visible positions or roots. Fill the holes in increasing order, choosing the first positive common to the actual incoming row and the normal row there. These digits are normal, even when the supplied word is illegal elsewhere. Then test the whole word. Call this an **intermediate test**. Section 7 implements the use of this test in proposals. The test itself is not presumed to have a constant-probe implementation.

In every suffix below, unless specified otherwise, give weak slots their fixed filler and leave visible slots and roots as holes. Only saturated slots need further instructions. Thus a later hidden slot sees its normal row whenever its parent is a normally filled suffix slot. This remains true if visible digits are recomputed by a different completion in each question.

Write $C(e,f)$ for the first common positive of two rows. For a prefix $u$ of length $s$, define on each saturated $k\gt s$

```math
g_k(u)=
\begin{cases}
 T_k(u_{p_k})&p_k\le s,\\[0pt]
 b_k&p_k\gt s.
\end{cases}
\qquad (2)
```

These are exactly the states with normal digits everywhere after the prefix. In particular a nonnormal state $g_k(u)\ne b_k$ certifies that the parent is in the prefix. When these labels are supplied correctly, a normal legal padding at $k$ is $C(b_k,g_k(u))$.

## 4. Checking a record in the middle of an update

Take slot $i$, an earlier prefix $u$ of length $i-1$, a digit $c$ at $i$, and $i\le t\le r$. Write $v=uc$. Store $v,i,t$ and one label $d_k$ for every saturated $k\ge i$. A valid record requires $v$ legal and

```math
d_k=
\begin{cases}
 g_k(u)& i\le k\le t,\\[0pt]
 g_k(v)& t\lt k\le r.
\end{cases}
\qquad (3)
```

Thus we start at $t=r$ and change the labels from **right to left**. In particular $d_i$, when present, stays old. Reject bad field syntax, including nonzero unused bits, before testing. The following constant tests suffice even on malicious label vectors.

### Tests from the new prefix

Keep $v$. At saturated slots $i\lt k\le t$, use

```math
\begin{cases}
 C(b_k,T_k(c)) & d_k=b_k,\\[0pt]
 C(b_k,d_k) & d_k\ne b_k.
\end{cases}
\qquad (4)
```

If (3) holds, the second case has a parent already in $u$. In the first case the new state is $b_k$ or $T_k(c)$. Hence these are legal normal fillers.

In two parity groups test all saturated $j\gt t$ against their labels. For each parity make two intermediate tests, setting every such $j$ of that parity to the first and then the second positive of $D_{d_j}$. At every other saturated $k\gt t$ use

```math
\begin{cases}
 C(b_k,T_k(a)) & d_k=b_k,\\[0pt]
 C(b_k,d_k) & d_k\ne b_k.
\end{cases}
\qquad (5)
```

In the first line $a$ is the exceptional positive of a potentially tested parent, namely $P_{b_{p_k}}$. This subscript can be sent at $k$ by the scan. A saturated slot's parent has a nonstar normal row, as otherwise the table would be constant. A tested parent either stays normal or uses exactly $a$. If the parent is in $v$ it does not move, and the first line is still legal when its label is correct.

Each tested slot has its parent in $v$ or at an untested normal position, by depth parity. This holds even with false labels since untested fillers are normal by construction. The two positives therefore check its actual $g_j(v)$ exactly, as the three possible rows exclude different positives. No test here alters an earlier slot of (4). Acceptance also forces legality of $v$. Run the tests even for empty groups.

### Tests from the old prefix

Keep $u$. At $i$ use the usual suffix rule for a weak slot or a hole. If $i$ is saturated, use $C(b_i,d_i)$. In each of two parity groups test the saturated $j$ with $i\lt j\le t$ by their two positives, as above. For every other saturated $k\gt i$ use (5), including those already carrying a new label.

To see why this padding works, suppose a label in the updated part is nonnormal. Its parent lies in $v$, so it cannot be one of the tested $j$. Its old state is either that label or $b_k$. For a normal new label the old state must be normal since a change was possible only from the old state $b_k$. Only a tested suffix parent can change this normal state now. Formula (5) covers that change. The same verification for an old label follows directly from (2). Conversely every tested position sees its old state regardless of corrupted labels elsewhere. Thus acceptance forces the remaining entries of (3) beyond $i$.

### Checking the row at the switching position

For saturated $i$ with normal $c$, the two sets of labels beyond $i$ coincide. Test the two positives of $D_{d_i}$ at $i$, using $u$ and normal suffix padding at all saturated $k\gt i$. For a trial digit $a$ at $i$, use $C(b_k,T_k(a))$ when $d_k=b_k$ and $C(b_k,d_k)$ otherwise. A nonnormal label now excludes $i$ as parent. This verifies $d_i$.

For saturated $i$ with exceptional $c$, legality of $v$ already implies $g_i(u)\ne b_i$. Require $d_i\ne b_i$ and use the old-prefix check above, which tests $C(b_i,d_i)$ at $i$. The two possible nonnormal rows meet $D_{b_i}$ in **different positive digits**. Testing this common positive therefore determines which row it was. This avoids a second exceptional perturbation at $i$ while later slots are under test. These arguments prove both necessity and sufficiency of the record checks.

## 5. Recovering adjacent fields

At a valid record only one new row at a time has to be computed.

* To decrease $t$ when $t\gt i$ and $j=t$ is saturated, hold $v$ and vary $j$ over the three positives. Use (4) at intervening saturated slots $i\lt k\lt j$. Every later label is already new. For each saturated $k\gt j$ with $d_k=b_k$ use $C(b_k,T_k(a))$ for this trial digit $a$ at $j$. Otherwise use $C(b_k,d_k)$. Such a nonnormal label has its parent in $v$, so cannot be affected. The uniquely excluded positive identifies $g_j(v)$.
* To increase $t$ with $j=t+1$ saturated, hold $u$ and give $i$ its old normal padding as in Section 4. Use $C(b_k,d_k)$ at intervening saturated slots. Vary $j$ over the three positives with the same later padding as in the preceding step. A nonnormal new label has old state either itself or normal and cannot have $j$ as parent. The replies give $g_j(u)$. For nonsaturated $j$ in either direction simply change the index.
* At $t=r$ all later labels are old. To find the entire row at $i$, test each positive at $i$ with $u$ and the later padding from the first step, using the trial digit at $i$. The replies identify the row including state $3$. No knowledge of $p_i$ is required.
* At $t=i$ the field $d_i$ is about to be dropped. It can be reconstructed from $v$ and just the new labels beyond $i$. If $i$ is saturated and $c$ normal, use the preceding three-positive test. If $c$ is exceptional, test only the two **normal positives** at $i$. Use $C(b_k,d_k)$ at every later saturated position. The old state there is the new label or normal. Exactly one tested positive at $i$ is legal and determines the nonnormal row. There is no field to recover for a nonsaturated $i$.

These tests use a bounded number of intermediate questions. In particular the right-to-left order ensures that the first operation never has to handle a later slot with unknown response to both $c$ and an exceptional trial at $j$.

## 6. Core bank matching

At each row prefer the first allowed positive, pairing the other positives with the allowed negatives in order. Generate the legal word $w$ of successive preferred digits in preprocessing and send it. Its sign is positive. For each record in Section 4 use a bank edge with entrance of sign $\mathrm{sign}(v)$ and exit of opposite sign. Pair an edge internally if its record is invalid or $v$ is a prefix of $w$. The remaining rules apply to valid records off that path.

* Link an exit at $t\gt i$ to the entrance at $t-1$ with the updated labels. The reverse restores the old field.
* At $t=r$ pair entrances for the nonpreferred digits at $i$ by their row mates. They have identical earlier prefix and old labels. Connect the preferred entrance to the preceding level's exit at the end of its updates. In reverse that exit supplies the current prefix and all old labels for the next step, so it can find the preferred digit by Section 5. To go back to the previous exit reconstruct its dropped field by the last operation in Section 5.
* At $i=t=r$ connect the exit to the corresponding genuine old word. Conversely that word supplies the entire prefix and no later labels are needed. Reconstruct the dropped field when present. Leave the old $w$ unmatched.

For clarity, the preceding level of a preferred entrance at $i$ ends at the record with both indices equal to $i-1$. If $i=1$ the preferred entrance has already been disabled. In general a preferred step extends the distinguished prefix exactly when its predecessor is distinguished. A nonpreferred digit and its mate both leave that path. Thus disabling the indicated records removes no link needed elsewhere. The recurrence covers every other entrance and exit once, since a valid prefix determines a unique label vector at every indicated step. All links have opposite signs, using positivity of a preferred digit at the interlevel links. This proves reciprocity with a single survivor in the intermediate model.

## 7. Compiling the visible holes into the same bank

Each proposal in Section 6 can be evaluated with a fixed constant bound on intermediate tests. We give a local simulation of the matching. Computing a whole completion on demand in one proposal would not justify the information bound.

For a particular intermediate question, store a partial completion in printed order. The next fixed position is copied. At a hole determine its state with at most four applications of (1) restricted to that slot, or read the root state, then put the prescribed common positive. **The whole partial completion can be checked at once.** Verify all fixed positions and roots directly. At a filled visible hole $j$ request in (1) the predicate of a parent digit that says the stored value is the prescribed common positive for this $T_j$ and $b_j$. Use the supplied partial word for the vector, with arbitrary later symbols. Every relevant parent is already present. This gives a unique valid partial completion at every length by induction. Once complete, its actual whole role gives the answer, including when the prescribed prefix or a tested digit is illegal.

Use as core names all reserved core bank endpoints and the genuine old words other than $w$. An old name is represented inside auxiliary records just by its raw digits and is checked by a full role. A core bank endpoint has its record bits and side, including invalid records whose partner is internal. Section 6 defines a total fixed-point-free involution $P$ on these names.

For **each** core name $y$ use a path of further bank edges. Store $y$ and the growing transcript of the computation of $P(y)$, then also of $P(P(y))$. Use a fixed schedule with unused question slots padded by a prescribed word. Each question has $r$ filling steps and an answer step. At any partial stage check the starting name and replay the local deterministic control with the supplied prior replies. Check every partial or complete vector by the preceding simultaneous test, recomputing the actual role for each recorded answer. Require unused bits zero. The second computation uses exactly the first output as argument. At completion require the final output to be $y$. There are constantly many question slots. The test therefore takes a constant number of whole roles even for an invalid record. For every core name there is exactly one valid record at each stage, and successive records can be computed locally in both directions by one extension or erasure. No earlier answer has to be trusted. On malformed transcripts one may stop as soon as a check fails, and otherwise bound every replay by the same fixed schedule.

A valid path edge has entrance opposite in sign to $y$ and exit of the same sign as $y$. Link $y$ to the first entrance, and each exit to the next entrance. At the end link the exit to the final exit for $P(y)$ by swapping the two completed transcripts and replacing the start name by $P(y)$. The control is deterministic and the second transcript makes this a local inverse. Opposite signs follow from the core involution. Invalid auxiliary edges pair internally. This **replaces** the core links. The old $w$ stays unmatched and every other bank or old endpoint is covered. In particular no auxiliary index, including any projecting to zero, is left as an answer.

## 8. Width, communication and gates

The two directions are a single algorithm with a side input. The scan uses the original designated address and table fields, computes the panels in topological order and sends fixed-size data per slot plus $x$ and $w$. Panel copies, alignments, tests, the subscript in (5), parity and every local table are included. The price is $O(r)$ common bits. Each application of (1) uses at most $10240$ old roles and no other post-scan access. A core proposal uses at most $20$ intermediate questions, allowing the eight grouped checks, two tests at $i$, and at most two three-positive operations from Section 5. These are alternative proposal branches, so even allowing four spare slots suffices. Two such transcripts suffice. Direct checks, next-step extension, completed answer checks and (1) for each stored vector are a constant number of calls, independent of height.

For explicit space, encode digits in three bits, states in two, and pad each array to $r$ fields. A core index needs two binary indices, one prefix, one row vector, tags and side bits, within $20r$ bits. In the simulation store one such argument, $40$ partial or complete vectors with their answer bits, and one stage number. The questions and derived arguments are recomputed. The stage count is at most $40(r+1)+1$, needing at most $7r$ bits for $r\ge1$. Together with four bits for format tags this uses at most $20r+40(3r+1)+7r+4\le191r$ index bits.

Even the [existing layout](../bit-map-cost/transfer.md#4-cost-on-the-printed-input) has room. In its notation an input block has $n\ge3r$ bits when digits have three-bit fields. Its ordered source array has $s\ge3n$. Each stored primary word contains six reserved array blocks of size $s$. The [distinct slots](../bit-map-cost/transfer.md#3-two-input-records) $C,L_{-1},M_{-1},L_0,M_0$ each store at least one full trace with such a word. This gives $m\ge30s\ge270r$ on that template. No increase in the printed width is needed. No copies of long compiled traces appear in the index. The full size parameters are

```math
m=\Theta(r),\qquad
N=m+1+2m(6+2\lceil\log_2(m+1)\rceil)=\Theta(r\log(r+1)).
```

All the paths use distinct existing detached edges on this one print. All alignment and any original padding are included in the width. The argument uses that compiled layout, with no hypothesis on extra storage available outside the bank.

The precomputation, including comparison with the template, uses $O(r^2+N)$ binary gates by addressed multiplexers on bounded records, with constants for all panel copies. All visible tests, record checks and control outside the physical roles use $O(r\log(r+1))$ local gates or fewer by parallel comparisons of indices with fixed positions, table lookups on constant-size fields and Boolean reductions. In particular checking a vector runs one simultaneous test and a linear number of such field checks. It does not run an unrolled sequence of $r$ oracle invocations. A canonical old-name construction costs $O(r)$ gates. A physical role implementation including all legality lookups and canonicality costs $O(r^2+N)$ gates. Hence the scan, proposals in both directions and their physical observations fit a joint $O(r^2+N)$ fan-in-two DAG, counting shared gates once. The information bound restricts what the local computation observes even when the physical implementation reads private fields inside roles.

The proof uses the specific overlap and missing-positive structure. With [the disjoint seven-symbol rows](../bit-overlap-summary/cuts.md), even the reset and align choices can fail. The construction preserves the residual and projection requirement at any allowed cap at least one. It establishes a matching on the stated synthetic prints. It neither imposes a response on any mixed separator query nor bounds all separators or arbitrary printed graphs.
