# Three different reversals under shared oracle access

**PROOF · candidate separations.** Use the [charged oracle model and notation](logcross.md#conventions). For every common oracle $O$ the hand reductions give

```math
 H_3^O\ \Longrightarrow\ H_{3,2}^O\ \Longleftrightarrow\ S^O(C)\ \Longrightarrow\ P^O(C)\ \Longrightarrow\ H_2^O.
```

Here are three separate recursive oracles. Each row uses the **same** oracle in all roles within that row.

| Oracle | Holds | Fails | Resource under test |
|---|---|---|---|
| $A$ | $`H_2^A`$ | $`P^A(C)`$ | The translator gets a particular proof |
| $B$ | $`P^B(C)`$, even with unrestricted proof rereads | $`S^B(C)`$ | Testing one printed formula versus finding any false output |
| $`\Omega`$ | $`S^\Omega(C)`$ | $`H_3^\Omega`$ | Length of one charged query versus work space |

Consequently each one-way implication fails in reverse somewhere. The first two use the [short path lemma](mixing.md). The last needs only a hidden word. None of these oracles separates ordinary assertions.

## Raw graph addresses for the first two constructions

Use $i\ge0$ and integer scales $a\ge2$. Put

```math
 n=2^a,\qquad k=a,\qquad s=a^2,\qquad h=2s,\qquad K=2^h.
```

For each of $K$ rows $z$ there is a $k$-partite graph with $K$ labels per part. A raw word starts with zero. With $`\mathrm{bin}_a`$ denoting exactly $a$ binary digits, define

```math
 \begin{aligned}
 E(i,a,z,l,v,l',v')&=00\,1^i0\,1^a0\,z\,\mathrm{bin}_a(l)\,v\,\mathrm{bin}_a(l')\,v',\\[0pt]
 Q(i,a,z,y)&=01\,1^i0\,1^a0\,z\,y.
 \end{aligned}
```

Require $`0\le l\lt l'\lt a`$ and $`|z|=|v|=|v'|=|y|=h`$. Only the increasing-part edge address is used. The second kind of word is a separate mark, used only for $A$. These lengths are $`\Theta_i(a^2)`$. All unspecified words and the empty word return zero, subject to the explicit summary rules below.

Each stage chooses one index and a fresh scale. Freeze **all** raw words through $`p=2^{Da}`$ for a suitable positive integer exponent $D$ at that stage. The current graph and mark addresses all have lengths in $`(p_0,p]`$ for the previous cutoff $`p_0`$. All other new raw words through $p$ are zero. Always take the scale more than twice every earlier scale, making it larger if needed. Every summary depends only on strictly shorter words, so freezing the raw bits settles the entire oracle through $p$. The choices have effective finite tests. In existence arguments choose the first successful completion in a fixed order. A check for an upper bound on a program may use the exact finite number of configurations, so no unknown asymptotic constant is needed. There is no efficiency requirement on constructing an oracle.

### A reservation rule

At the current scale allow all graphs with **no** clique of size $k$ in any row, arbitrary available marks and all reservations so far. Maintain a nonempty set of these completions. For a nondeterministic acceptance test whose only varying probes are individual raw bits, record yes if some allowed completion accepts. In that case reserve the answers along one witnessing path, including negative answers. The witnessing completion remains allowed. Otherwise record no. The no test still rejects all later allowed completions. This rule also accommodates probes to fixed words by hardwiring the answer.

Suppose a row $z$ is untouched by the reservations. Fix a final allowed background on the other rows. A no test with that background and with any specified marks on $z$ rejects **every** clique-free graph on $z$. For a program with $`2^d`$ steps and at most $`2^w`$ states per layer, if $`s\ge2d+4`$ and $`sk\gt w+6s`$, the [lemma](mixing.md) bounds its acceptance probability by less than $`1/K`$ after placing just the clique on independent uniform labels there. A yes path survives unchanged. We use the probability bound on tests with shorter answers provisionally fixed and then prove that those answers actually hold.

## Oracle A gives inspection without translation

### Padded blank acceptance

Modify the [bounded summary of the earlier oracle](../logic-oracle-space/separation.md) at `4e7190926f5841639eacff992f2045ea54719a8f`. At a word starting with one, frame $M,c,u$ with fields $`1^{|x|}0x`$ and canonical binaries for numbers. Use explicit finite tables, tape count in unary, and let $m$ be the bit length of the machine description. Require exactly zero padding to total length

```math
 b=\min\{u+1,cL(u)^2\},\qquad
 \lambda=\max\{\text{header length},u+2,c,2^{(m+2)^3\lceil\sqrt b\rceil}\}.
```

Return the answer to the $`H_2^A`$ question for this triple. For a chosen time $`t\le u`$ impose $`\min\{t+1,cL(t)^2\}`$ on the entire branch, discarding violations before an oversized call. Every oracle dependency has length at most $`b\lt\lambda`$. This defines all bits inductively. For each fixed $M,c$, printing the address costs polynomial time in $u+1$, since $`\lceil\sqrt b\rceil\le\sqrt c\,L(u)+1`$. Thus $`H_2^A`$ holds.

Write $`r=\log_2 p=Da`$. At most $`J=2p^3`$ valid summaries have length at most $p$ since $`m\le r`$, $`u+2\le p`$ and $`c\le p`$. After shorter nonraw replies are supplied, any such test has a layered program of $`4p=2^{r+2}`$ transitions, guessing the exact time, running the actual machine and padding the **program** after verification. Each step requires at most one answer. There are at most $`2^w`$ states per layer for

```math
 w=O\big((m+2)^2 b+r\big)=O(r^2),
```

uniformly over **varying** headers. Indeed one stores all visited prefixes including the pending query, head positions and extents, the control state, time choice, clock and caps. There are at most $m+O(1)$ tapes, with at most $m+O(1)$ bits per symbol and binary positions costing at most $O(b)$ apiece. The description itself is hardwired. The extra factor in the padding exponent gives $`(m+2)^3\sqrt b\le r`$. This removes the higher power of $r$ in the [prior construction](../logic-proof-rereads/barrier.md). The constants are effective or one may count the finitely many possible configurations at the proposed scale.

### One competitor per proposed target

Enumerate syntactically polynomially clocked deterministic oracle transducers $`V_i`$ and independently $`T_j`$, with total defaults. Any machine polynomial on the final oracle has some such representation there. For each $i$ define one candidate $`D_i`$ at **all** scales. On a custom proof require

```math
 m=2^a,\qquad x=zv_0\cdots v_{a-1}\,0^{m-(a+1)h}.
```

Require the fields to fit and the padding to be zero. For each pair of chosen vertices check the actual $E$ bit. On a format error or missing edge output $`\tau`$. Otherwise output $`R_{i,a,z}`$, the negation of a one-clause CNF with one positive oracle literal on the word

```math
 Q(i,a,z,X_0X_1\cdots X_{h-1}).
```

The header and row are constant arguments. The formula is a tautology precisely when this row has no mark. The text depends only on the row and indices.

Compute $a$ from the length track. In one forward pass store $z$, retain the two labels with successive anchor indices $2j,2j+1$ when encountered, and compare each with all later labels as they pass, including their mutual edge. A final unpaired anchor needs only one slot. Also check the padding as part of the scan. Pause to write each query explicitly. Return between passes only, using at most $`2\lceil a/2\rceil-1\le L(m)`$ crossings per cut. With $`O_i(a^2)`$ visited cells per tape, including the query tape, and a polynomial clock this is a $C$ candidate. Its output names increase and the arity fits by increasing the description constant. Small or malformed lengths use the fallback. There is no access to a mark except through the **meaning** of the printed formula.

### Stage for a pair

Visit every $(i,j)$ once. Choose $D$ so $p$ bounds the combined time of $`V_i(T_j(1x))`$ on this length, for every oracle, at all large $a$. Choose $a$ fresh and large enough for the format, the short path lemma with $`d=r+2`$ and the above $w$, and

```math
 pJ\lt K,\qquad 2J+p\lt K.
```

These tests eventually hold as $D$ is fixed for the pair and $`sk=a^3`$.

Process **all** valid summaries through $p$ in increasing length, substituting previously recorded shorter answers. Apply the reservation rule. At most $pJ$ raw answers are reserved. Pick a row $z$ with neither an edge nor a mark reserved, and fix the allowed background on other rows. On $z$ place the random clique, independently drawing a uniform mark name $y$. Compare the empty mark set with the singleton $`\{y\}`$ on that row.

For every recorded no, condition on the mark and apply the lemma in both completions. The union bound over changes to no answers is at most $`2J/K`$. Every yes path survives in both. If none of the no answers changes with the substituted bits, induction in increasing length proves all summaries are genuine in both oracles.

Use the drawn labels to form $x$. With the recorded summaries and empty mark set, run the composition. Conditional on the labels this run is independent of $y$. Its probability of directly probing $`Q(i,a,z,y)`$ is at most $`p/K`$. We used the provisional answers to avoid conditioning on preservation. Hence there is a draw with all summaries correct in both cases and identical actual compositions. Both completions have the very same legal proof and printed string $`R_{i,a,z}`$.

- If the composition differs from that string, keep the empty mark set. The translator fails on a true output.
- If it agrees, keep the singleton. The proposed target outputs a false formula.

These decisions persist since later stages cannot change the relevant bits. If $`V_i`$ is sound on the final oracle, **every** stage of index $i$ took the first case. Only these stages can plant a clique at index $i$, always in an unmarked row. The same $`D_i`$ is therefore globally sound and defeats **every** translator into $`V_i`$. This proves failure of $`P^A(C)`$, without assuming that the translators can be selected effectively from competitor descriptions.

## Oracle B gives translation without finite inspection

### Truth of an individual padded formula

Use the raw edges above without marks. In the nonraw region store a relative version of the [padded formula language](../logic-proof-rereads/rereads.md#a-single-padded-language-suffices). After an initial one encode $`1^N0`$ and the framed string $F$ using $`1^{|F|}0F`$. Pad with zeros to exactly $`(N+2)^3`$. Require $`N\ge1`$, $`|F|\le N`$, legal negated flat CNF syntax, names below $N$, retreat strictly less than $`L(N)^2`$ in textual order and oracle arity at most $`L(N)^2`$. Return one exactly on valid addresses with $`F\in\mathrm{TAUT}^B`$. Evaluation needs words of length at most $`L(N)^2\lt (N+2)^3`$. Therefore the definition is well founded.

The target uses the fixed branches and on the custom branch returns the formula from a valid address with a positive reply, else $`\tau`$. Address parsing, checking lengths and writing the query cost a fixed polynomial in the submitted proof length. The target is sound and onto. For a fixed sound competitor, copy the fixed branches. On a custom proof compute its exact filtered formula $F$ and use the address with

```math
 N=(m+2)^{2k_0}+q+|F|+2
```

where $`k_0`$ is that producer's work and name coefficient. This ensures $`L(N)\ge k_0 L(m)`$ and dominates every subscript and arity requirement, including fallback. The address is polynomial per description. This proof of $`P^B(C)`$ even allows arbitrary proof rereads under the same remaining resource bounds.

### Uniformly small programs for faults in those answers

Fix the stage time cap $`p=2^{Da}`$ with $D$ fixed before taking $a$ large. A valid address of length at most $p$ tests a single formula with oracle calls of length at most $`L(p)^2`$. Any call to a **summary** inside that formula depends in turn on words of length at most $`L(L(p)^2)^2`$, which is $`O_D((\log(a+2))^2)`$. Take $a$ large enough that this is below the minimum new edge length. These inner summary replies are constants independent of all current edges. In particular a fresh call by an inspector to a larger summary need not be answered in advance for use **inside** a smaller formula.

A valid top-level address has a **falsification** program. With the text hardwired, scan the literals and guess assignment bits by the overlapping window of [the finite argument](logcross.md#from-a-crossing-limit-to-inspection). Track clause and conjunction flags and assemble one oracle argument in order. A completed argument is either a fixed reply or one edge query. Keep that path exactly if the inner CNF is true. All stored data cost $`w=O(L(p)^2)`$ bits with uniform constants, since names are below $N$ and each word and window has length at most $`L(N)^2`$. This works with repeated names **inside** one argument and across calls. The time is at most some fixed polynomial $P(p)$ by serial copying, independently of the formula. Round up to a power of two and pad the program to $`T=2^d`$ steps with $`d=O(\log p)`$. The many distinct formulas create no common memory requirement. Only the ones the inspector actually asks about will be used.

### Diagonal against all inspectors

Enumerate deterministic oracle programs $`I_i`$ without clocks. For each $i$ fix a blank nondeterministic machine $`M_i`$ choosing $a\ge2$ in unary, waiting at least $`2^a`$ steps by counter sweeps, guessing a row $z$ and all $a$ vertex labels, then testing the $`\binom a2`$ raw edges. Accept exactly upon success. The order includes the wait **before** any oracle call. Work prefixes are $`O_i(a^3)`$ and the charged query prefix is $`O_i(a^2)`$ even including resets and delimiters. The clock uses $O(a)$ cells. Thus all accepting times $t$ satisfy the actual-time caps of $`H_{3,2}^B`$ with effective positive coefficients $`c_i,c'_i`$, since $`L(t)\ge a`$. The total time on a chosen scale is at most $`2^{2a}`$ for all sufficiently large $a$, by a fixed polynomial overhead on the wait and the finite loops over the labels.

Visit pairs $`(i,D)`$ of program indices and positive integers in an effective fair order. For a still unresolved $i$ choose the fresh scale as above, with $a$ also large enough for the machine time estimate, the short path lemma on the falsification programs, and $`p(T+1)\lt K`$. This is possible because $`w=O_D(a^2)`$, $`d=O_D(a)`$ and $`sk=a^3`$. Run at most $p$ steps of

```math
 I_i^B(M_i,c_i,c'_i,1^{2^{2a}}).
```

The run sees an oracle built as follows.

1. A direct probe of an unset current edge receives zero and reserves it. This preserves a nonempty allowed set because removing an unreserved edge cannot create a clique. Honor existing reservations. Respond to fixed words as prescribed.
2. On a valid truth address apply the reservation rule to the **falsification** program with the inner replies fixed as above. Reply false if some allowed falsification exists and reserve its path. Otherwise reply true. Repeated calls are consistent since a reserved path stays available and an impossibility remains impossible on further restriction.

At most $p(T+1)$ current edges have been reserved. Pick an untouched row $z$ and an allowed background on the other rows. With a clique-free completion all provisional answers are genuine. There is also a completion putting just one planted clique on $z$ with these same answers. Indeed each true response has a falsification program rejecting every clique-free graph on $z$ with this background. Apply the lemma and a union bound $`p/K\lt1`$. The false answers and direct replies survive by reservation, and inner replies are independent of this planting. Identical replies preserve the adaptive transcript by induction. Under the first completion $`M_i`$ has no acceptance through the trial bound, under the second it does.

If the inspector answers no, plant the clique. If it answers yes or produces an invalid answer, keep all rows clique-free. Either decision makes this index permanently incorrect and retires it. If it times out, keep all rows clique-free and continue scheduling it. At a trial for an unresolved index all its earlier scales are clique-free, other indices have disjoint addresses, and later fresh scales have waits beyond the trial bound. Hence these claims about acceptance survive the entire construction. The transcript through $p$ is also permanent. A correct program would have to time out for **every** $D$, impossible for a polynomial in $`2^{2a}+1`$ at the fixed description. This proves failure of $`H_{3,2}^B`$, hence of finite soundness by the [slice reduction](logcross.md#from-inspection-to-a-proof-with-few-crossings).

## Oracle with a strict query length distinction

For $`\Omega`$ use one raw mark region instead of graphs. At index $i$ and scale $a$ allow the addresses

```math
 0\,1^i0\,1^a0\,y,\qquad |y|=a^3.
```

Store $`H_{3,2}^\Omega`$ in the nonraw region by the same canonical summary method as for $A$, this time with fields $`M,c,c',u`$. Use

```math
 b_q=\min\{u+1,c'L(u)^2\},\qquad
 \lambda=\max\{\text{header length},u+2,c,c',2^{|M|},2^{\lceil\sqrt{b_q}\rceil}\}.
```

Impose the actual-time work and query caps on each proposed branch. The physical query tape bounds every dependency by $`b_q\lt\lambda`$. The same uniform address writer runs in polynomial time per description. Thus $`H_{3,2}^\Omega`$ and $`S^\Omega(C)`$ hold.

Run the preceding inspector schedule for $`H_3^\Omega`$. The new $`M_i`$ chooses $a$, waits as before and guesses one raw mark address of its index and scale, writing every bit to the query tape. It accepts on a positive reply. It fits an effective cubic coefficient on **all** tapes at actual acceptance and has time at most $`2^{2a}`$ for large scales. For $`p=2^{Da}`$ take $a$ so large that $`(Da)^2\lt a^3`$, $`p\lt 2^{a^3}`$ and the whole fresh address region lies between the old and new cutoffs. Every summary through $p$ looks only at words of length at most $`(\log_2 p)^2`$, so no summary can depend on a new mark. Answer the $p$-step trial with the new region empty. On a no reply put one mark at an unprobed address. On any other reply or timeout retain the empty region. Retire or continue the index exactly as above. The same stable transcript and growing exponent argument excludes every correct polynomial-per-description inspector for $`H_3^\Omega`$.

In both schedules one may increase the frozen cutoff with zero raw words and no changes to already defined answers on a skipped pair. Thus cutoffs increase effectively without bound. All reservation choices, tests of possible completions, and simulations with shorter words fixed are finite. This establishes recursiveness in all three cases.
