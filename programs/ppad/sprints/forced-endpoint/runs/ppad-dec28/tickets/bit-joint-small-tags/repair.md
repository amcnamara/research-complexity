# Ordinary controls and the cost of a correction

Use the [per-assignment condition (3)](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/printed.md). For an explicit circuit $C$ with accepting set $W$ let $s(C,w)$ be the sum of unit signs of polynomial length codes accepted above $w$. There is one uniform deterministic polynomial time checker. Write $P$ for a polynomial upper bound in the printed length, including assignment arity, on the number of passing codes for **each** assignment on **every** circuit. No code passes over an assignment outside $W$. The hypothesis is

```math
\sum_{w\in W}s(C,w)=1\quad\text{if }\lvert W\rvert=3 .
```

The target adds the same equation when $`\lvert W\rvert=1`$. These conditions correspond to printed pairs by using the circuit testing two actual answers for a common label, with their concatenation as the assignment. Its evaluation checks mutuality in both directions without guessing intermediate wires. It has linear gate count up to a constant number of copies of the given maps, hence polynomial printed length including wire names. Every sign below belongs to the **same pair and verified label**. For a singleton intersection the required sizes count common pairs of its unique label. A mixed instance has no required sum at all.

### Two cheap tests that do not compose directly

If only one pair is required, keep every positive sign as it is and add two positive copies to every negative sign. This works on both labels and costs one or three slots, tight by retention and unit signs. It also gives total three on three pairs. Conversely, the selector of the [oracle construction](coupling.md) returns one unit on triples and may return zero on the sole pair. Even a bit on each word leaves a problem.

For a direct simultaneous rule, fix an ordering. A word with $k$ earlier accepted words can contribute $`1-k+\binom k2`$. The first three contributions are one, zero, zero. Guessing the earlier word or an increasing earlier pair works for the sum. But it uses $`1+k+\binom k2`$ passing terms, plus two if retaining and cancelling the old sign. In the [mixed family](separation.md) with all $`N=2^n`$ raw marks set, the last word has

```math
k=N+2(N+1)\binom N4-1 .
```

Even guessing just one earlier word already costs exponentially many passing terms there. Changing the order leaves a last word.

### Sharp limitation of changing only the integer score

Fix a common label and original sign. Ask for a single function $`f:\mathbb Z\to\mathbb Z`$ of the old score, preserving **every** integer triple of sum one. This is a restricted postprocessing question. Distinct words can carry identical scores. Finite examples with any specified integer triple use finitely many unit signs above each, and the printed test can give them all the same old sign. No claim is made that every triple occurs in one given verifier.

Put $a=f(0)$. The triple $(1,0,0)$ gives $f(1)=1-2a$. Comparing $(t,1,-t)$ and $(t+1,0,-t)$ gives $f(t+1)-f(t)=1-3a$. Hence for every integer $t$,

```math
f(t)=(1-3a)t+a.
```

Conversely each such function preserves every required triple. To correct the fixed singleton value $c$ we need $f(c)=1$, or

```math
(3a-1)(3c-1)=-2.
```

The only possible $c$ are zero and one. For zero use $f(t)=1-2t$, for one use the identity. Requiring **both** singleton values is impossible even if the only triple pattern is $(1,0,0)$. A fixed scalar correction therefore fails on arbitrary singleton scores. This alone would say nothing about a new verifier using the description or additional predicates.

### Two presentations can correct nonbinary scores

Suppose two polynomial time constructions of circuits for the same $W$ are given. For example they may be syntactically different paddings of $C$. More generally, for each presentation require a polynomial time map of the given accepted assignment into its corresponding accepted assignment, inducing a bijection on every input. Let the old verifier's scores on the two images be $x,y$. Suppose the singleton scores are a specified pair of integers $(c,d)$. For a single function of the two scores, again allowing all possible exact-three patterns in the two coordinates, the **exact criterion** for a correction is

```math
\gcd(3c-1,3d-1)\mid 2 .
```

To see this, for any two integer vectors $X,Y$ use the same third vector $(1,1)-X-Y$ in triples beginning with $X,Y$ and with $X+Y,(0,0)$. Their image sums agree. Thus $f-f(0,0)$ is additive and $f(x,y)=a+ux+vy$ for integer coefficients. The conditions are

```math
3a+u+v=1,\qquad a+uc+vd=1 .
```

Eliminating $a$ gives $u(3c-1)+v(3d-1)=2$. Conversely any integer solution gives both equations with $a=1-uc-vd$. Bézout's identity gives exactly the displayed criterion. [Repair.lean](Repair.lean) proves both directions, including additivity.

This gives a uniform construction also for known polynomial time, polynomially bounded $c,d$ varying by arity, with the criterion at each arity. Write $L=3c-1$ and $M=3d-1$. Choose a solution with $`0\le u\lt\lvert M\rvert`$ by reducing $u$ modulo $`\lvert M\rvert`$ and adjusting $v$. This leaves $`\lvert v\rvert\le 2+\lvert L\rvert`$. One can simply try the displayed polynomial range for $u$. With per-word bounds $`P_1,P_2`$ on those presentations, retain and cancel the genuine sign, add $`\lvert a\rvert`$ constant terms of its coefficient's sign, and replicate the first and second lists by the absolute values of their coefficients, multiplying each sign by its coefficient's sign. Zero coefficients contribute nothing. The bound on every pair is

```math
2+\lvert a\rvert+\lvert u\rvert P_1+\lvert v\rvert P_2.
```

Use a type, a binary index for the chosen copy and one constituent code, all canonically padded. Each slot checks at most one constituent after the input pair and its label. For $(c,d)=(2,3)$ take $2x-y$. Each score separately fails the one-score test. On a dense predicate with $m$ cancelling pairs plus two or three positives per respective list, this uses $6m+9$ tags per word including retention and cancellation. More generally the same formula works whenever singleton scores satisfy $2c-d=1$, even if they vary unpredictably. No relation between singleton scores of different presentations follows merely from agreement at size three.

### A sufficient additional hypothesis with explicit witnesses

Suppose $s$ takes values in $`\{0,1\}`$ on singletons. Allow a second signed code list above each accepted word with polynomial per-word bound $Q$ on all inputs and sum $b(C,w)$. Require just these two promises on $b$.

* At size one it equals $s$ on the sole word.
* At size three its sum above a word is independent of **which** of the three words is supplied. This common value can be any integer and may vary by circuit.

Then the new score

```math
G(C,w)=1-2s(C,w)+b(C,w)\bigl(3s(C,w)-1\bigr)
```

is one on the sole word. On a triple, letting $v$ be the common second score, the sum is $3-2+v(3-3)=1$. Neither verifier has to recognize the promise. For instance, when the singleton bit is constant for a given assignment arity across all descriptions, use the old list on the reference circuit of that arity accepting just the all-zero word. This works even if the bit varies by arity and is unavailable in advance. A second example is a supplied polynomial time bit depending on the printed input and agreeing with $s$ when there is exactly one word. Simply setting $b=s$ fails on the triple $(1,0,0)$, giving total three.

To implement this on graphs, first recheck the actual pair, sign $u$ and common label. Reject everything over an invalid pair. Use disjoint canonical code types as follows.

| Type | Unit signs contributed | Number of passing slots at most |
|---|---|---:|
| Distinguished original, cancellation, constant | $`u,-u,1`$ | $`3`$ |
| Two copies of the first list | Each sign negated | $2P$ |
| One copy of the second list | Each sign negated | $Q$ |
| Three copies of the Cartesian product | Each product of the two signs | $3PQ$ |

Unused code fields must be zero. Code length is at most the sum of the two widths plus a constant, with at most one check of each constituent code for any proposed slot. Retention is distinguished by its type even if extra signs coincide. Products use the same input word for both lists, with the reference circuit substitution internal to the second checker when applicable. The bound $3+2P+Q+3PQ$ holds before any cancellation, including when both labels occur. For example, on the dense family above take lists of $m$ cancelling pairs and one positive unit each. Every word has net one and costs $`3+3(2m+1)+3(2m+1)^2`$ passing slots. Such lists can be produced for a dense control without any promise inference. No iteration over other assignments occurs.

[Repair.lean](Repair.lean) checks the scalar restriction and the sum, length and retention identities using lists of signs. [Finite tests](check.py) also cover varying signs, padding, both singleton cases and dense counts. The [shared-oracle separation](separation.md) implies that even for a deterministic bit selector there need not be any such second bounded list relative to the same oracle. The extra hypothesis is substantive. The general implication on ordinary circuits remains open here.
