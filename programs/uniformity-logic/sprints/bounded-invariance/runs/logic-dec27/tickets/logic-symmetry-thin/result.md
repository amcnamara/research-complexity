# A square root of starts on each side suffices for full bounded inspection

**Candidate theorem.** There is one algorithm for the following problem, polynomial in the unary bound for each fixed sentence, if and only if there is such an algorithm for the [full order inspector](https://github.com/amcnamara/research-complexity/blob/0385798b75050bc3a9aedd7df16428c85517311c/programs/uniformity-logic/STATE.md#full-target).

> Given a two-variable sentence $`\theta`$ using equality, simple adjacency and a unary first-point predicate $F$, and a bound $`1^H`$, is there **one** labelled simple graph of some size $`1\le n\le H`$ with $`\min(b,n-b)\ge\lceil\sqrt n\rceil`$? Here $b$ counts vertices for which interpreting $F$ by just that vertex makes $`\theta`$ true.

Every vertex begins a traversal, since the traversals are arbitrary permutations independent of adjacency. All starts use the **same edges**. The threshold is applied before taking existence over graphs. The full inspector asks whether every structure through its unary bound gives the same value of a supplied least fixed-point sentence in all auxiliary orders. Complementing its bit asks for a disagreement. Neither problem supplies a degree bound for the algorithm. No computable choice of degree is assumed.

The equivalence holds separately for **every fixed rational** $`a/d`$ with $`0\lt a\lt d`$ in place of $`1/2`$. The sentence may depend on that ratio. In contrast, [any fixed number of required starts](#a-fixed-number-on-each-side) admits a direct polynomial algorithm per description.

## Why a single failed check matters

Use a two-variable source $`\varphi`$ over two genuine orders with their respective immediate successors and unary predicates. Let $`A_\varphi(x)`$ count the second orders and unary assignments on $`[x]`$ with the first order natural that satisfy $`\varphi`$. The [graph construction](layout.md) computes $`M\ge2`$ and $`\theta`$ from the source and the two exponents. For each $`n\ge1`$ the number of passing labelled graphs is exactly

```math
 Q_\theta(n)=
 \begin{cases}
 n!\,A_\varphi(x) & n=(M+x)^d,\quad x\ge1,\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
```

For the square root the key inequality on **every** graph for this sentence is $`n\ge b^2`$. Failed parsing gives $`b=0`$. Otherwise count only groups whose root passes every check, say $x$ groups. There are $`M^2`$ structural vertices, $2M$ private positions per certified group, and at least one separate vertex per ordered pair of certified groups, including equal groups. Only $M$ structural starts and the $x$ certified roots vote true. This gives $`n\ge(M+x)^2=b^2`$. The threshold forces equality. One extra vertex already requires one more true start. An uncertified root is itself an extra vertex, even if many other positions are missing.

For general $`a,d`$, positions represent [words](words.md) of length $d$ over the $M$ fixed letters and the $x$ certified roots. Each certified root checks extension of parent words by its letter and copying of retained coordinates on **every** relevant edge. This forces space for all words without presuming validity of other groups. A voting vertex must represent a word with $`d-a`$ fixed final zeroes, and two voters cannot represent the same word. Thus with $`s=M+x`$,

```math
 s^{da}\le n^a\le b^d\le s^{ad}
```

on a passing graph. Equality uses every vertex once and leaves no uncertified group. Now all the order and truth tests hold, the root role is nonempty, and all positions are recovered canonically. Conversely each model realizes $`n=s^d`$, $`b=s^a`$ and $`n-b\ge b`$. This explains the factorial and the zeros, including below the first size. This argument needs exactly the power ratio. With a smaller exponent the [one failed row](layout.md#one-failed-row) eventually passes for an impossible source. A larger exponent rejects even valid layouts. This gives no transfer for irrational exponents.

## Compiling order disagreement

For a fixed least fixed-point sentence $`\chi`$, let $`W_\chi(j)`$ mean that some structure of size $`j\ge1`$ has two auxiliary orders giving different answers. The following compiler takes $`\chi`$ before any bound is given.

1. On input $`1^j`$ guess one table per relation of the structure on $`[j]`$ and two permutations. Check the permutations, then evaluate $`\chi`$ twice using the shared tables. Accept exactly for disagreement. The vocabulary fixes the polynomial lengths of all tables. For a fixed point of arity $h$ starting from empty there are at most $`j^h`$ strict increases. Charging for a full pass over tuples and the body at each stage, with the analogous bounds for quantifiers and nested subformulas, gives an effective polynomial bound for every branch.
2. Apply the [blank timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions). Guess a positive number $j$ of marks between delimiters simultaneously on the input and timer tapes. Writing and returning to the left delimiter, including a tick there, costs $`2j+3`$ steps. Infinite guessing never accepts. Run the evaluator with $`D\ge1`$ timers. The first receives one signal per step. Each crosses to the other delimiter, waits there one signal and relays on that same turn, giving one signal per $`j+2`$ received. The fixed simultaneous control can relay several turns on a step. Choose $D$ from the evaluator bound to cover setup and every branch. Store an early answer and accept only on success at the first final signal. The only accepting times are
   $`\tau(j)=2j+3+(j+2)^D`$ for the $j$ satisfying $`W_\chi(j)`$.
3. Use the [two projections of a history](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#why-the-local-checks-suffice-with-equal-projections) with [direct unary letters](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders). This yields the required two-variable source at exactly $`x=2(t+1)(2t+1)`$ points for each accepting time $t$. The count includes both projections, with one point per event.
4. Apply the graph transfer. With $`\theta`$ and $M$ now fixed, define
   $`L_\chi(j)=(M+2(\tau(j)+1)(2\tau(j)+1))^d`$.

At **exact** size $`L_\chi(j)`$ a passing graph exists precisely when $`W_\chi(j)`$ holds. At every positive size outside the image the answer is no. The count identity gives this even if some sizes have many accepting histories.

### Checking the history interface

In order one the finite scan reads a front top row, then a sequence of groups, each consisting of alternating new front and old rear cells aligned by column. A rear bottom row ends the scan. Row ends, top and bottom status, origin, one head per tape, symbols and a common transition index for the row are checked. The top is initial and the bottom has an accepting stop tag. A bounded window of paired columns suffices for each instruction, including the state change, reads, writes, copying, shifted heads and tests at the boundaries. Unary letters code transitions of this deterministic check, including side and cell. Require legal codes, initial and final states and compatibility at each immediate step.

Order two must alternate from front to rear, agree with order one on all same-side comparisons and match cells on each **front-to-rear** step. Compare the full cell including row ends and tag, omitting side and finite control. This fixes the entire merge even with repeated cells. All the tests are on one or two positions. Equal projections identify each old row with the preceding front row. Two markers start at the origin and move outwards by one cell at each group, each reaching its boundary for the first time at bottom. Hence $t$ groups force $`t+1`$ rows per side, origin at zero-based column $t$ and last column $2t$. This includes $`t=0`$. Every accepting history conversely fills that rectangle with a unique scan and second order. Both successors in this use of the trace come from actual orders recovered in the graph.

### Translating the bound

For $`J\ge1`$, use one graph query **through** $`L_\chi(J)`$. Strict increase together with zero in the gaps makes its answer exactly $`\bigvee_{j=1}^J W_\chi(j)`$. Complement to report invariance. Computing the fixed description costs a computable amount depending only on the input description and ratio. Since $`D\ge1`$, the unary query takes

```math
 O_{\chi,a,d}\big((J+2)^{2Dd}\big)
```

steps to write, in particular $`O_\chi((J+2)^{4D})`$ for the square root. For example on a multitape machine compute the length by fixed-degree binary arithmetic, then decrement a binary counter at its low end per output mark. Traversing and restoring the trailing zeroes costs linear time in the output in total by the geometric sum. Reading the input and the initial arithmetic fit the same bound. For a graph horizon on this compiled sentence, scan to the greatest $j$ with $`L_\chi(j)`$ within the horizon, returning no if none exists. The scan is polynomial since $`L_\chi(j)\ge j`$. For an exact-size question also require equality to the image. A zero horizon has no witness. The empty structure has only one order.

## Compiling the graph test back to the inspector

Take **any** first-point sentence $`\theta`$. In full least fixed-point logic guard that the input binary relation is irreflexive and symmetric and the domain nonempty. Write $`T(z)`$ by replacing each $`F(v)`$ in $`\theta`$ with $`v=z`$, using a fresh variable and avoiding capture. The resulting property is independent of the order. The larger logic allows the additional variables.

For each of $`U=T`$ and $`U=\neg T`$ use the auxiliary order to list lexicographically

* all ordered $a$-tuples of vertices, and
* all ordered $d$-tuples of vertices satisfying $U$ in **every** coordinate.

Repetitions are allowed. For the square root this compares the whole domain with the ordered pairs on one side, including the diagonal. In each list the first, last and next tests are first-order, by excluding any eligible earlier, later or intermediate tuple respectively. Use a positive fixed point $R$ of arity $`a+d`$ generated by

```math
 (\mathrm{First}_1(\bar u)\land\mathrm{First}_2(\bar v))\lor
 \exists\bar p\,\exists\bar q\,
 (R(\bar p,\bar q)\land\mathrm{Next}_1(\bar p,\bar u)
                   \land\mathrm{Next}_2(\bar q,\bar v)).
```

The seed has rank one in both lists. Each step adds the next pair of equal ranks while both exist. Require the last tuple of list one to be matched to some tuple in list two. This fails for an empty right list. Thus the two tests together say exactly $`n^a\le b^d`$ and $`n^a\le(n-b)^d`$ in **every** order.

Finally conjoin $T$ at the first vertex of the auxiliary order. On a qualifying graph both kinds of start exist and yield two orders of the same structure with different answers. All other structures give constant false. This translation preserves each exact size and every inclusive horizon unchanged. The bound can be copied in linear time. Again take the complement of the invariance answer.

These reductions compose with any common algorithm polynomial per fixed description. The effective clock used to encode **evaluation** never needs to bound that algorithm.

## A fixed number on each side

Fix a positive integer $k$ independent of $n$. On labelled graphs of size $n$ form

```math
 \sum_G (b_G)_k(n-b_G)_k,\qquad
 (z)_k=z(z-1)\cdots(z-k+1).
```

This counts two ordered lists of $k$ distinct starts each, one true list and one false list on the **same** graph. A graph may contribute many times, but positivity is precisely the desired existence test. At $`n\lt 2k`$ the sum is zero. For $`k=0`$ any graph suffices.

Use $2k$ pairwise disjoint unary singleton predicates. Conjoin a copy of $`\theta`$ for each positive singleton and its negation for each negative one, always reusing the graph. Apply the [signed calculation](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#the-ordered-pair-comparison) as follows.

* Write quantifiers as existential tests and negations. Include in each vertex type the singleton memberships and the hypothesized truth bit for each quantified subformula, which has at most one free variable. Give closed occurrences the same bit at all vertices. Check the outer Boolean expression. In each body substitute the bits for the proper quantified subformulas.
* For a false bit forbid every witness. For a true bit use inclusion-exclusion over failures to have a witness. Mark any subset of the true bits at each vertex, forbid every witness for a marked bit, and charge a factor of $`-1`$ per mark. For closed bits one can repeat the requirement at every vertex. For each assignment, summing the signs cancels exactly when a required witness is missing. The surviving truth assignments are unique by induction on subformulas.
* For each population vector of the finitely many decorated types totaling $n$, check singleton totals, signs and diagonal prohibitions with no loops. For each unordered pair of types there are zero, one or two choices of the common symmetric edge bit satisfying the prohibitions at both endpoints. Raise this number to the product of the populations for distinct types or the binomial pair count within one type. Multiply these factors by the multinomial for labels and the signs, and sum.

The number of population vectors is polynomial per fixed $`\theta,k`$. Even the unsigned sum is bounded by a fixed number of decorations per point raised to $n$ times $`2^{\binom n2}`$, giving $`O_{\theta,k}(n^2)`$ bits. This is a uniform algorithm at exact size. Sum through the bound or test successive sizes for the inclusive question. Substituting the growing cutoff for $k$ would make the number of types depend on $n$. The polynomial guarantee of this calculation would be lost.

## Exact sizes and the endpoint

The two translations above also relate the respective **exact-size** existence questions. In fact for each fixed ratio one fixed $`\theta`$ has an exact unary spectrum complete for nondeterministic polynomial time on unary inputs under polynomial-time unary many-one reductions. Membership follows by guessing one graph and testing every vertex. For hardness use the [fixed interpreter](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#a-source-count-with-no-additional-guesses) in place of the evaluator. Encode the source machine and a positive clock exponent $h$ by a fixed integer $e$ with $`(r+2)^h`$ bounding its time at positive length $r$. Query the interpreter at

```math
 j=2^e(2(r+2)^h+1).
```

The valuation recovers $e$, then capped powers and a scan recover the unique $r$ if it exists. The interpreter simulates the decoded machine up to $j$ steps using an explicit table, in a fixed polynomial in $j$. The same timer, trace and graph translation now give a single description. Writing the exact query length $`L(j)`$ takes $`O_{e,h}((r+2)^{2hDd})`$ steps for this fixed construction. This exact-size observation is separate from the inclusive result. A fixed inclusive problem is just a threshold at its first positive size or is always negative. The issue there is one algorithm across descriptions.

For the [symmetry obligation](https://github.com/amcnamara/research-complexity/blob/0385798b75050bc3a9aedd7df16428c85517311c/programs/uniformity-logic/OBLIGATIONS.md), the bounded simulation reaches the full endpoint. The inspector followed by evaluation gives the bounded-semantics model checker. Conversely ask that checker about the sentence and its negation on the same structure of the bound size with empty relations. If invariance through the bound fails, both answers are false. Otherwise exactly one is true. These conversions are polynomial for each fixed vocabulary with explicit domains and relational tables. By [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) and [Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), existence of the common through-bound graph algorithm is therefore equivalent to existence of a p-optimal proof system for TAUT. The equivalence decides neither existence question.

[Evidence, source comparison and limits of verification](evidence.md).
