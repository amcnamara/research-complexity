# Why a short proof for each word need not give a short joint certificate

**Fifth oracle, separate from [I–IV](oracles.md).** There is one recursive oracle with the same charged query rules such that

* For **every fixed polynomial-time oracle-free guard** $G$, the forward pointwise absence predicate admits a deterministic decider polynomial per tester at clean bounds. In particular the length assertions hold, even with writers, for all the named guards.
* Neither joint absence nor joint finite soundness for $`B_3`$ admits a nondeterministic recognizer with polynomial shortest accepting time on true inputs per description. The same failures hold for $Y$ and $D$.

This separates the two quantifiers under a common oracle even at the cubic immutable budget. The hypotheses allow arbitrary finite costs on the clean prefixes of globally erroneous testers. They do **not** impose fast answers on all true inputs at mixed bounds.

The proof adapts the [contrary direction for deterministic inspectors](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/oracles.md#oracle-b-gives-translation-without-finite-inspection). A run of a nondeterministic inspector cannot simply be answered with provisional oracle bits chosen along that run. If every provisional path rejects, a different path might accept after completion. Here the construction first specifies an entire base oracle through the time cap. It can then select one actual short accepting path if any exists. The key change is how to prepare the pointwise answers **before** that selection.

## Individual answers

Encode a clocked ordinary guard and a forward tester as one description $E$ of length $l$. A word outside the guard is never an error. Use the same explicit tables, clocks $`A(u+2)^h`$, work coefficients $c$, and $e(E)$ as in [the other construction](oracles.md#summaries-granting-the-positive-part). A word beginning with one frames $E$ and a particular custom word $x$ of length $u$ with the same unary field delimiters and zero padding to $`\lambda=2^{e(E)L(u)}`$. All malformed addresses give zero. For a valid address the bit is

```math
 \text{enabled at this address}\quad\land\quad
 \text{no legal error of }E\text{ on }x .
```

The enable decision is made once at the stage covering the address length. It is never supplied as a separate oracle bit. Require this invariant.

> If any valid address for $E$ is disabled, at least one actual admissible error of $E$ persists forever.

The inspector queries the address. On one it answers absence. On zero it exhaustively decides the finite predicate. Both branches are correct. For globally clean $E$ every address is enabled, so the direct query always suffices in polynomial time. Every other $E$ has a least error length and only finitely many words at clean horizons. Taking the maximum time on these words gives the required per-description bound. This is one total algorithm. There is no test to find a bound on the first failure. For each fixed guard the [deterministic frame argument](transfer.md#proof-length-writers-and-exact-outputs) gives a common proof writer guarantee with the same oracle.

## A test for the joint question

Use the raw graph addresses of [the stage construction](oracles.md#graphs-and-a-fixed-producer-per-target) with just one tag, no marks and one graph per row. At index $i$, scale $`a\ge 8`$, take $`s=\lfloor a^2/8\rfloor`$, $H=3s$, $`K=2^H`$ and $a$ parts of $K$ vertices each. Use only scales with $`t=2^a-2\ge a^2`$ and $`(a+1)H\le a^3`$.

One fixed $`B_3`$ tester $`E_i`$ uses custom length $`u(a)=ta^3`$ and a repeated row containing the row index, the $a$ proposed vertex labels and zero padding. Use one copy per required edge. Reject other scales, malformed fields or missing edges. Accept exactly on a valid full clique. The tester is deterministic, uses $`O_i(a^2)`$ work and query cells and has an effective polynomial clock. It directly reads raw edge bits only. Existence of an error at length $u(a)$ is existence of a full clique in some row at that index and scale. The tested lengths are strictly increasing.

## One stage

Enumerate nondeterministic oracle programs $`I_i`$ on joint instances. Schedule every pair $`(i,D_0)`$ for integer $`D_0\ge3`$, skipping retired indices. For a fresh $a$ let

```math
 P=2^r,\quad r=D_0a,\quad b=r^2 .
```

Use this as a step cap for the inspector on $`(E_i,1^{u(a)})`$. Take $a$ sufficiently large for all current raw addresses to lie above the previous cutoff and through $P$, for the layout, and for the inequalities below. Other new raw words through $P$ are zero. While varying this region, a **base completion** has no full clique in any current row.

### Fix the inner calls

Any valid address of length $`\lambda\le P`$ has

```math
 cL(u)^2\le (\log_2\lambda)^2\le b .
```

A branch violating its actual tape bound is discarded before it could use any longer reply. For a valid address of length at most $b$ its own queries have length at most $`L(b)^2\lt H`$ for all sufficiently large $a$ at fixed $`D_0`$. Such calls cannot reach a current raw edge. Thus set all **new** pointwise addresses of length at most $b$ to enabled with their real individual answers, in increasing length, respecting all older frozen values. This does not fix any current raw edge. A remaining new address through $P$ can depend on current edges directly, but any queried pointwise address already has a fixed answer. In particular the new addresses longer than $b$ cannot depend on each other's enable decisions.

### Reserve one error per affected description

There are fewer than $2P$ descriptions with any address through $P$ since $`l\le r`$. Start with all base completions, keeping a nonempty set of them. For each description with remaining new addresses ask whether **some** still allowed completion and **some** word at one of those addresses have a legal error.

* If so, reserve all queried current raw answers on one such path, including negatives. Retain completions consistent with the reservations. Disable all the remaining new addresses of this description at this stage. One error path suffices for the invariant, regardless of how many words there are.
* Otherwise enable them all. Their error tests reject every later allowed base completion on **every** such word.

This is a finite computation, however large. At most $P$ queries per description need to be reserved. All earlier certificates retain their meanings by the cutoff convention. Choose one remaining base completion and evaluate every address through $P$ according to the rule above. This gives a fully determined oracle prefix before considering paths of $`I_i`$.

### Preserve just one accepting path

If there is **no** accepting path within $P$ steps on this base, keep the base and continue to schedule this index. If there is one, select one. Avoid every row touched by a reservation or by a direct raw query of that path. There is an untouched row since $`2P^2+P\lt K`$ for large $a$. Keep the other rows as in the base. On this row alone, try planting the clique on random independent labels.

The disabled bits are constant zero. Their error witnesses remain genuine by reservation, even after planting. Small and older addresses are fixed. For each remaining enabled address actually queried on the chosen path, its error test with the word hardwired rejects every graph without a full clique on the untouched row. All its inner summary calls are already fixed. It has one layered program of depth $`4P=2^d`$ and state bits $`w=O(r^2)`$ by the [configuration count](oracles.md#summaries-granting-the-positive-part). **There is no charge for choosing the word here** because this is one definite address selected by the base computation. It is the very same word on both completions.

Apply [recombination](recombination.md) with $R=0$, $m=1$, $k=a$, $d=r+2$. For sufficiently large $a$ we have $`s\ge2d+5`$ and $`sa\gt w+6s`$. Each of these at most $P$ tests becomes erroneous with probability less than $1/K$. Since $`P\lt K`$, some planting preserves all the queried affirmative bits. Find it by finite search. Keep the enabled flags and recompute **all** new enabled answers as the actual individual answers on this completion. Unqueried enabled bits may change. No separate access to the flags or to a batchwise answer is permitted.

All replies used by the selected path survive. Hence an accepting path for absence now exists despite a full clique. Retire this incorrect program. In either case freeze the whole prefix through $P$. Stages may be padded by harmless extensions with zero new raw edges and enabled individual answers to guarantee cutoffs tend to infinity even if every currently scheduled index is retired. Recursion terminates on each requested bit, since at any stage the base choices, bounded path searches, restrictions and final recomputation are finite and all inner calls are fixed in advance or strictly shorter.

## Why the short-time promise fails

A correct program is never retired. In that index's regions there is then never a full clique, so every tested horizon is genuinely clean for the **same** $`E_i`$. Later stages cannot change any bounded path or introduce an earlier witness. Thus this program has no accepting computation within $`2^{D_0 a}`$ at those trials for unbounded $`D_0`$. This contradicts any polynomial shortest accepting time in $`u(a)+1=2^{O(a)}`$ per fixed description. This argument needs no uniform selector of the polynomial.

A deterministic forward producer may run that same clique test and print a fixed false formula exactly on success, and the fixed tautology otherwise. Joint finite soundness on this family is exactly the same absence question. A purported recognizer on producers could be composed with the effective transformation on these deterministic tests. Formally the diagonal already works on the restricted input family consisting of the templates $`E_i`$, whose index can be read from a reserved field in the code. On other codes the composed program need have no guarantee. Hence the failure applies to finite soundness too. For $Y$ use the constant-row embedding at a strictly increasing polynomially larger parameter, requiring all pairs equal and zero spare columns. Simulate each old copy from a block. This embeds the same errors exactly and transfers the joint failure. For $D$ impose the same restriction. Equivalently apply the repeated-word maps in [transfer.md](transfer.md). The positive pointwise conclusion holds simultaneously.

## Checks

[Gate.lean](Gate.lean) verifies the enabled-certificate equivalence on globally clean descriptions, agreement for a designated set of observed addresses and a finite avoidance estimate. Its counting argument adapts [the earlier union bound](https://github.com/amcnamara/research-complexity/blob/0680d819f24d71937e4f461a48c2f61a5ae88648/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-cubic/Cover.lean). [gate.py](gate.py) checks 15,360 combinations of ordering, reservations and observed words with conflicting activation requests. A deliberately unobserved word becomes bad while all observed replies persist. Granting one bit for whole-batch correctness would break that example. It also checks 60 nesting scales. The choice of stage extensions, complexity accounting and lower bound are mathematical arguments.
