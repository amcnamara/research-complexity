# How large can a single disjoint block be?

**Confirmed for one block.** For each fixed real $C$, one polynomial works for every allowed length, packing and increasing Boolean function. The circuit may depend on all three. This review concerns [the launch argument](https://github.com/amcnamara/research-complexity/blob/14590c8342504b7ee1ac2ccf5f7bdab340196f1c/programs/negation-lower-bounds/STRATEGY.md#where-independent-copies-stop) linked through `lower-dec26/lb-copy` under `copies`. It gives no verdict on subsequent work about overlap.

I had no prior exposure to the argument. Before disclosure I recorded a test using the smallest allowed integer $q$, the largest packed $b$, a threshold with a full middle layer of minimal true sets, and a recursion on restrictions with no shared gates. The pinned proof uses a positive DNF.

## The count and an independent construction

Take integers $`n\ge 2`$ and $`q,b\ge 0`$ with $`q\ge\log_2 n-\log_2\log_2 n-C`$. Each of the $`2^q`$ blocks uses $b$ distinct input positions. Pairwise disjointness lets us add these counts, even when $n$ includes padding. Hence

```math
\begin{aligned}
2^q &\ge 2^{\log_2 n-\log_2\log_2 n-C}=\frac{n}{2^C\log_2 n},\\[0pt]
b2^q &\le n,\qquad b\le\left\lfloor\frac n{2^q}\right\rfloor\le 2^C\log_2 n .
\end{aligned}
```

Rounding $q$ up can only reduce the capacity. The inequalities allow negative and nonintegral $C$. For $`b=0`$ the two possible functions are free constants, even if $`2^q\gt n`$.

For a monotone increasing $f$, let $`f_0,f_1`$ be its restrictions on one bit. Both are increasing and $`f_0\le f_1`$ pointwise. Use

```math
f(x,z)= f_0(z)\lor\bigl(x\land f_1(z)\bigr).
```

At zero this returns the low restriction. At one the high restriction absorbs the low one. Continue through every variable even on constant subtrees. Each internal split costs one binary AND and one binary OR. Leaves are constants, and input wires can fan out freely. This gives one exact output for all assignments to the block and hence all ambient assignments by ignoring the other wires. It uses no NOT gates. With $`d=\lceil 2^C\rceil`$, the entire unshared formula costs

```math
S(0)=0,\qquad S(b+1)=2S(b)+2,\qquad
S(b)=2(2^b-1)\le 2(n^{2^C}-1)\le 2(n^d-1).
```

The pinned DNF also works. For each true row take the conjunction of its set bits. Any input satisfying this term dominates the row and is true. Every true input satisfies its own term. The empty conjunction is one and the empty disjunction is zero. With $`b\ge 1`$ each term uses at most $`b-1`$ binary ANDs and the outer OR uses at most one gate per term. This accounts for the claimed $`O(1+b2^b)`$ in the binary basis.

## Why the degree can depend on the constant

As a scope check, a single polynomial **across all** $C$ would fail. Against a prospective size cap $`s=n^k`$ with fixed positive integer $k$, choose an integer $`C\ge 0`$ with $`a=2^C\gt k`$. Take $`n=2^{2^r}`$ for large integers $r$, $`q=2^r-r-C`$ and $`b=a2^r`$. Both inequalities are equalities. Every subset of the middle layer has a distinct increasing upward closure, as seen on that layer itself. The binary logarithm of the number of available functions on a fixed block is at least

```math
\binom{b}{\lfloor b/2\rfloor}\ge \frac{2^b}{b+1}=\frac{n^a}{b+1}.
```

Even allowing all $n$ input wires, at most $`(s+1)(n+2+s)[2(n+2+s)^2]^s`$ descriptions suffice to list every monotone circuit of size at most $s$. Choose the length, the output and, in topological order, each gate type and two predecessors. The binary logarithm is $`O(n^k\log n)`$, eventually smaller since $`a\gt k`$ and $`b=a\log_2 n`$. Every fixed polynomial is eventually bounded by some such power cap. This counting check concerns arbitrary functions and says nothing about hardness of a specified seed.

## Scope and verification

The first indispensable packing step is $`b2^q\le n`$. Repeating the same coordinates need not satisfy it. The ceiling excludes deriving superpolynomial size in **ambient** $n$ solely from the cost of one such block. It leaves joint constraints across blocks, compatible extractions with reused inputs and the K3 lower budget open. The construction is nonuniform. The truth table supplies the constant leaves separately for each function and length.

* [OneBlock.lean](OneBlock.lean) proves exact synthesis on any wiring into the ambient cube and the cost bound from packing and $`2^n\le n^{d2^q}`$. This integer premise follows by hand from $`n\le 2^C 2^q\log_2 n\le d2^q\log_2 n`$. The disjointness count, real logarithms, DNF audit and scope check above are hand arguments. Lean 4.19.0 reports only `propext` and `Quot.sound` for both `synthesize` and `ceiling`.
* [check.py](check.py) compares the recursive output with every truth table through four bits, checking that it agrees exactly for the increasing tables. It tests 3,066 extremal packings for $`2\le n\le512`$ and $`2^C\in\{1/4,1/2,3/4,1,3/2,2\}`$ by integer powers. At $`(n,C,q,b)=(256,0,5,8)`$ the weight-at-least-four threshold has 70 minimal true sets. All 256 rows agree using 510 gates.
* **Attribution.** The recursive identity is standard, see [Savage, Models of Computation, §9.1, p. 392](https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter9.pdf#page=2). The [earlier ledger](https://github.com/amcnamara/research-complexity/blob/14590c8342504b7ee1ac2ccf5f7bdab340196f1c/metrics/2026-12-25-circuits/README.md#local-reuse-and-a-stopping-rule) already gives the DNF ceiling. The [earlier freezing argument](https://github.com/amcnamara/research-complexity/blob/14590c8342504b7ee1ac2ccf5f7bdab340196f1c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/faces.md#several-gates-including-adaptive-choices-of-faces) uses the same truth-table estimate under different hypotheses. No extraction theorem is needed here. This is verification, with no priority claim.

Replay from the repository root.

```sh
dir=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check
python3 -B "$dir/check.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$dir/OneBlock.lean")
```
