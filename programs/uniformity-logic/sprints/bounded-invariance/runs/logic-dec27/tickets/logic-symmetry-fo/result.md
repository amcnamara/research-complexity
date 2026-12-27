# Three variables suffice for full bounded order inspection

**Candidate for the syntax question.** With equality, a single arbitrary digraph relation $E$ and an auxiliary strict linear order, three first-order variable names suffice. Two cannot give the same effective translation. The restriction is on the sentence being inspected. The inspector itself can be any deterministic algorithm.

For a sentence $`\varphi`$, let $`\mathrm{Bad}(\varphi,n)`$ mean that **one** finite structure of size at most $n$ admits two linear orders giving different answers. The structure interprets every nonauxiliary symbol identically in both evaluations. The input bound is unary. An inspector decides the complement of $`\mathrm{Bad}`$ by one computable procedure in polynomial time per fixed sentence. Neither a common degree nor an algorithm producing the degree is required.

## Exact machine translation

For every fixed blank-input nondeterministic multitape machine $M$ in the [step convention](machine.md), effectively form one $`\mathrm{FO}^3(E,\lt)`$ sentence $`\theta_M`$ and a positive integer $`K_M`$. For **all** $`n\ge0`$,

```math
M\text{ has an accepting history of at most }n\text{ steps}
\quad\Longleftrightarrow\quad
\mathrm{Bad}\bigl(\theta_M,K_M(n+1)(2n+1)\bigr).
```

There are no auxiliary colors, arithmetic, primitive order successor or fixed points. The sentence rejects every digraph other than a single spanning directed path, for every order. It also rejects malformed comparison tables. At exact size $`F_M(t)=K_M(t+1)(2t+1)`$ the satisfying orders of a fixed path correspond to accepting histories of exactly $t$ steps with indexed transition choices. No other sizes satisfy the sentence. Consequently if the machine first accepts at $t$, the first disagreement size is exactly $`F_M(t)`$. This claim about first failure uses inclusive bounds.

- The [grid proof](grid.md) derives a rectangle and a **single** path on all vertices. In particular the row-end links must commute with vertical movement. Removing that check admits an accepting tableau with a detached cycle.
- The [history proof](machine.md) forces a joint transition across each row and checks consecutive configurations. Two markers moving oppositely from the origin force exactly $`2t+1`$ columns for $`t+1`$ rows. A splice of individually legal rows cannot change the carried state.
- Any disagreement gives a satisfying order, hence a real accepting history. Strict growth of $`F_M`$ gives the time bound. Conversely encode the history on the path and exchange just the least two order ranks. The old first path vertex is still present. The new minimum fails the anchor test. This is the *same* vertex set and edge relation in both evaluations. No variable is used to compare different orders inside the sentence.
- [Two-variable control](two.md) gives the decidable neighbor and a direct bound on every true model when the sentence is false off paths. Its impossibility result concerns one effective sentence per machine with unbounded size cutoffs. It does not preclude arbitrary reductions between decidable problems.

## From the full inspector to the restricted one and back

A full least fixed-point (LFP) inspector on arbitrary finite relational vocabularies applies immediately to these first-order sentences. Conversely suppose we have the three-variable inspector. It suffices that it be correct on the compiled family above. We give the reduction to that family explicitly.

**Fixed verifier.** For each LFP sentence $`\varphi`$ with an auxiliary order, build a machine for an *exact* positive size $k$. Given $k$ in unary it guesses the relation tables once on $k$ points and two order tables. A relation of arity $r$ has $`k^r`$ entries, including one bit at arity zero. Reject malformed orders, evaluate the same sentence on the two expansions and accept just for true followed by false. Reversing the guessed orders covers the other polarity. All finite witnesses have a presentation on these points.

For fixed syntax this verifier has a computable time bound $`C(k+1)^a`$ on all branches. Indeed, table generation and testing the order axioms use bounded loops over tuples. Evaluate first-order subformulas by enumeration. For a positive fixed point of arity $r$ with the other parameters fixed, start at the empty table, recompute every entry and stop on equality. There are at most $`k^r`$ strict increases and one final comparison round. Recursing over the fixed nesting, and allowing even full sequential scans for table lookups and unary counter updates, gives a polynomial by finite sums and products. The compiler can take integer $`C,a\ge1`$ dominating this syntactic estimate. This bound belongs to the verifier.

**Clock on a blank machine.** Compile a blank-input machine $`M_\varphi`$ that chooses $`k\ge1`$ by continuing or ending a unary prefix. Use independent tracks on separate tapes for the verifier input and $a$ timer scans. On all these tapes simultaneously write a left delimiter and move right, write $k$ marks moving right, write an end delimiter and move left, cross the $k$ marks to the left delimiter, then move right to the first mark. This takes $`2k+3`$ steps. The first mark is mandatory. A branch that writes forever never accepts.

For fixed $`C,a`$ use timers with durations

```math
U_0(k)=C,\qquad
U_{i+1}(k)=(U_i(k)+2)(k+1),\qquad
T_\varphi(k)=2k+4+U_a(k).
```

The base timer idles. At level $`i+1`$, run the inner timer once at each of the $k$ marks and the end delimiter on this level's tape. After each invocation spend one step advancing right on a mark or starting the rewind left on the end delimiter. Rewind across $k$ marks, then move right from the left delimiter. This adds $`k+1`$ further steps and restores the scanner. All returns and call sites are fixed control states because the depth is fixed. Run the verifier and the outer timer in lockstep by a product of their finite controls on disjoint tapes. Latch acceptance or rejection and idle after the verifier stops. Use just one final step to accept on the accepting latch and reject otherwise. This accounts for the fourth constant step in $`T_\varphi`$.

The duration satisfies $`U_a(k)\ge C(k+1)^a`$ and $`T_\varphi`$ is strictly increasing. [Clock.lean](Clock.lean) checks both numerical implications. Each positive $k$ thus admits an accepting computation at exactly $`T_\varphi(k)`$ iff size $k$ admits disagreement. All accepting computations arise this way. The empty structure cannot disagree. The same polynomial evaluated at zero lies strictly below every realizable accepting time.

**Use of the inspector.** Compute once from $`\varphi`$ the sentence $`\theta_{M_\varphi}`$. On input bound $n$ use

```math
\mathrm{Bad}(\varphi,n)
\quad\Longleftrightarrow\quad
\mathrm{Bad}\bigl(\theta_{M_\varphi}, F_{M_\varphi}(T_\varphi(n))\bigr).
```

The equivalence follows by taking the union of exact-size witnesses through $n$ and applying both monotone cutoffs. Writing the new unary bound costs polynomial time for fixed $`\varphi`$. Compilation is a finite cost depending only on $`\varphi`$. The inspector's unknown polynomial for this one fixed target sentence composed with the displayed polynomial is still polynomial in $n$. Negate both sides for agreement. The argument never needs to read a polynomial from the inspector. It also works for inspection over a path promise, because every constructed positive witness is already a path and every truth off that class has been excluded.

## Consequence and scope

In the semantics of [Chen and Flum, Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), model checking $`L_{\le}`$ combines the full agreement test with ordinary ordered evaluation. Conversely, on the structure of size $n$ with empty relations, disjoin those model checks for $`\varphi`$ and its syntactic negation. A failed agreement test makes both false and otherwise exactly one succeeds. Use $`n\ge1`$ here and answer agreement at zero directly. Encoding a structure of the given cardinality explicitly costs polynomial time per fixed signature. Thus the same existence question about a p-optimal proof system for TAUT survives the three-variable restriction.

This is a proposed equivalence. It neither constructs the unrestricted inspector nor proves its nonexistence. It gives no separation of time classes, no comparison of head distances and no lower bound for arbitrary preprocessing. The exact-size spectrum should not be confused with access to an oracle answering exact-size queries from inclusive queries.

[Sources, tests and verification limits](evidence.md) separate the prior grid and bounded-invariance results from the present candidate. The next decision is independent review of this translation, particularly whether a malformed block layout or a change of row order can evade the two commutation equations.
