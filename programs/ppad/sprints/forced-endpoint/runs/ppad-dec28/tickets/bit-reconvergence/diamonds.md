# What survives reusing both signs of a wire?

**Decision for sharing.** A chain of diamonds can vanish at the output. In a second chain the output itself needs exponential real literal mass, even after arbitrary redesign and even on a single path of the forced-bit promise with locality two. A linear number of shared gates suffices on that family. The logarithm of the mass gives a valid charge per gate. The mass itself fails by an exponential factor.

## One price per physical gate

At a fixed printed length $N$, let $D$ be any set of promised rows and $f$ their prescribed nonzero Boolean column. Discarding all other rows leaves completions free. Each printed bit, including wiring, and constants are free. For a set $A$ of further Boolean columns on these **same rows**, let $M(A)$ be the least sum of absolute real coefficients representing $f$ by a linear combination of conjunctions of literals on available columns. Allow either polarity, the empty product and all refinements. Helpers are actual values on the rows. There are no free independent extension inputs, constraints on inconsistent assignments, rounding or probability of error. The finite minimum exists by compactness after capping mass at the number of positive rows. Evaluation at a positive row gives $M(A)\ge 1$. An identically zero target needs no gates and can be treated separately.

Adjoin a gate $g$ on $d\ge 1$ available bits, charging one for a binary gate, zero for unary negation. The following holds for every context $A$, including columns irrelevant to that gate.

```math
M(A\cup\{g\})\le M(A)\le 2^{d-1}M(A\cup\{g\}).
```

In each product remove repetitions and discard contradictions. To substitute one remaining literal of $g$, split on the first $d-1$ parents. On each disjoint piece the literal is a constant or a literal of the last parent. This makes at most $`2^{d-1}`$ old products with unchanged coefficients. The argument covers correlated parents, repeated use in one product and the same gate in every product. Process gates backwards in topological order so that earlier gates are still available. No factor is charged for number of consumers.

Thus $`R(A)=\log_2(M(\varnothing)/M(A))`$ is monotone and gains at most $d-1$ per gate. At the output $M=1$ since $f$ is itself available. A binary DAG of size $s$ therefore satisfies

```math
\log_2 M(\varnothing)\le s.
```

This holds for **every** exact separator regardless of its off-promise answers. The same argument works separately for least number of products. These are mathematical lower bounds. Computing a minimum is not a free step given to the circuit. In particular, writing a minterm for every positive description caps either logarithm at $N$.

## A locality-two projection with no extra components

Use independent bits $`x_1,\ldots,x_n`$ with $n\ge 1$. Print one [forced-bit instance](../../../../../../CONTROL.md) on $m=2n$ coordinates $`(t_i,p_i)`$ with $`p_n`$ first. The parameters $x$ choose table entries and never serve as vertex coordinates. Put $`t_0=1`$, $`p_0=0`$, $`t_{n+1}=0`$. At cell $i$ the two maps output

```math
\begin{aligned}
S_i(t,p)&=(t_{i-1},\ t_{i-1}\land(p_{i-1}\oplus x_i)),\\[0pt]
P_i(t,p)&=(t_i\land t_{i+1},\ p_i\land t_{i+1}).
\end{aligned}
```

Let $`w_j`$ have its first $j$ activity bits set, the corresponding running parities stored in $p$, and all other bits zero. For a mutual tail, $P(S(v))=v$ forces $`t_n=p_n=0`$. At every earlier cell it forces $`t_i=t_{i-1}t_i`$ and $`p_i=t_i t_{i-1}(p_{i-1}\oplus x_i)`$. Thus the active cells form a proper prefix, inactive data vanish and active data are determined. Conversely all such words satisfy the equations, and $`S(w_j)=w_{j+1}`$ for $`0\le j\lt n`$. This lists **all** mutual edges. The distinct words form a single path. All other vertices are isolated. At its start $`P(w_0)=w_0=0^m`$, and the only other endpoint has colour

```math
f(x)=x_1\oplus\cdots\oplus x_n.
```

Use fixed-width names and tables of fixed arity per coordinate, retaining unused dependencies when convenient. Every printed bit is a constant, one $`x_i`$ or its complement. In particular the second output of $`S_i`$ at previous values $`(1,0)`$ prints $`x_i`$ itself. The encoding has length $`N=\Theta(n\log(n+1))`$, including the names. It can be printed by a deterministic scan of the coordinates and their constant-size tables with logarithmic counters. There is no answer-dependent choice of wiring. Every printed literal product restricts to zero or a subcube indicator in $x$. Every subcube is available. This two-way observation matters if a different encoding prints extra helper bits.

### Stress tests

Add two tag coordinates after the data, retaining the colour. On tag $00$ use the base instance. On $11$ both maps flip the colour coordinate alone, creating $`2^{2n-1}`$ two-cycles. On $01$ the successor proposes tag $10$ with every activity bit one and data $`p'_i=p_{i-1}\oplus x_i`$. At $10$ the predecessor proposes $01$ with data and activities unchanged. Set the predecessor at $01$ and the successor at $10$ to identity. The only mutual edge on these two tags joins the two copies of $`w_n`$, since the tail must equal the full prefix update. Thus the other endpoints now consist of two sinks and one source, all of colour $f(x)$.

For a mixed control flip the last parity bit in **both** cross-tag proposals. The two flips cancel in the tail test, and the new edge has opposite endpoint colours. No value is required there. All cases have fixed wiring within each format, $m=2n+2$ and locality at most five. A successor output uses the tags, its own bit and at most two preceding bits. A predecessor output needs the tags and at most two data or activity bits. The same projection and length estimates hold. Adding a separate printed bit equal to $f$ instead would collapse the initial mass to one.

## Counting the diamonds

For this table count each physical AND, OR and NOT once. Wires and input leaves cost zero. Unfold recursively into a formula, copying each subcircuit at every occurrence. For raw summands use disjoint OR as addition, AND as multiplication and NOT as $1-q$. Distribute without collecting or cancelling. These counts refer to the stated implementations.

| Output on $n$ independent inputs | Physical gates | Unfolded gate occurrences | Raw summands |
|---|---:|---:|---:|
| Repeated equal data | $`4(n-1)`$ | $`4(2^{n-1}-1)`$ | $`2^n-1`$ |
| Same output by direct wire | $0$ | $0$ | $1$ |
| Serial parity | $`5(n-1)`$ | $`5(2^{n-1}-1)`$ | $`(3^n-1)/2`$ |
| Balanced parity, $n$ a power of two | $`5(n-1)`$ | $`5(n^2-1)/3`$ | $`(3^n-1)/2`$ |

Start with $`q=x_1`$. The first chain updates with fresh $a$ by $`(q\land a)\lor(\neg q\land a)`$. Each step doubles the old occurrences and adds four gates. The expansion $`qa+(1-q)a`$ doubles the old term count and adds one. The answer is just the last input. A gate union, in contrast to the unfolding, takes a common ancestor only once. With ancestor sets $U,V$ the new binary root costs $`1+\lvert U\rvert+\lvert V\rvert-\lvert U\cap V\rvert`$. This is an accounting identity for one implementation.

In the parity chains combine $q,a$ by $`(q\land\neg a)\lor(\neg q\land a)`$. Either child is used twice. For subtrees of sizes $i,j$ the occurrence recurrence is $`U_{i+j}=2U_i+2U_j+5`$ for that split. Raw term counts satisfy $`T_{i+j}=T_i+T_j+2T_iT_j`$ with $`T_1=1`$, so $`1+2T_n=3^n`$ for every shape. After collecting, the ordinary multilinear polynomial has coefficient $`(-2)^{\lvert I\rvert-1}`$ on each nonempty support $I$, by expanding $`(1-\prod_i(1-2x_i))/2`$. This leaves $`2^n-1`$ monomials. Even the balanced unfolding is polynomial while this expansion remains exponential.

## What no redesign can remove

Use the alternating sum $`L(h)=\sum_x(-1)^{\sum_i x_i}h(x)`$. Its magnitude on parity is $`2^{n-1}`$. A literal product on the printed bits either cancels on a free coordinate, is zero, or specifies one point. Its magnitude under $L$ is at most one. Summing odd minterms attains the resulting bound. Hence on the family, with **one common pool** of at most $r$ arbitrary binary helpers and free negations,

```math
\min_{\text{pools}} M(A)=2^{\max(n-1-r,0)}.
```

The lower bound follows from substitution. For equality compress $`\min(r,n-1)+1`$ inputs into their parity by successive binary XOR gates. Take odd minterms of that signal and the remaining inputs. Each helper is paid once. All coefficients in this construction are one. With no helpers the same mass lower bound applies to the **full** promise at these lengths by restriction. Equality and the linear circuit upper bound refer only to the displayed family.

Even unlimited coefficient magnitude cannot reduce support to polynomial size. Restrict to any face of the input cube of positive dimension and take the alternating sum on its free bits. It is nonzero on parity. A contributing product must meet that face in one point. A singleton odd face must also be hit. There are $`3^n-2^{n-1}`$ such tests. A nonempty subcube meets exactly $`2^n`$ faces in a singleton. At a fixed coordinate the face can agree or be free, and at a free coordinate it must choose one of the two values. Thus $s$ products after a shared budget of $r$ binary gates satisfy

```math
2^r s\ \ge\ (3/2)^n-1/2.
```

Here substitution into the products uses at most $`2^r`$ pieces each. The same mass and support arguments survive pointwise error $`\epsilon\lt1/2`$ on the rows, multiplying the alternating mass lower bound by $`1-2\epsilon`$. The support bound uses the nonvanishing of the restricted sums. It charges any constant term explicitly.

### A sharper bound for mixed circuits

Decompose each nondegenerate binary gate as XOR or AND with arbitrary complemented wires. These two types exhaust all binary truth tables up to constants and unary maps, by the two diagonal patterns and the patterns with a unique exceptional entry. Let $b$ count XOR-type gates and $r$ count AND-type gates. Write $`U_2`$ for the case $b=0$, which includes AND and OR with free NOT. Permit any top conjunction $H$ of available literals at no further cost, even with internal wires and direct input tests side by side. Then

```math
\lvert L(H)\rvert\le 2^{b+\lfloor r/2\rfloor},
\qquad M(A)\ge 2^{n-1-b-\lfloor r/2\rfloor}.
```

Prove the first bound by induction on the number of input variables for all budgets. Set $`w=2b+r`$, so the exponent is $`\lfloor w/2\rfloor`$. The zero-variable case is immediate. Simplify constants and gates with repeated parents. If the top conjunction tests an input directly, at most one restriction contributes and no gates are added. An unused input gives zero. If an input feeds at least two distinct gates, both restrictions eliminate at least two units of $w$ by simplifying unary operations. The triangle inequality and $`2\cdot 2^{\lfloor(w-2)/2\rfloor}=2^{\lfloor w/2\rfloor}`$ suffice.

All remaining inputs now have one use. Pick the first gate in topological order. Its parents are literals on two distinct private inputs. For XOR, replace the gate by a fresh input equal to their parity and absorb signs in its outgoing wires. Each parity has two preimages inducing the same alternating sign. The alternating sum doubles in magnitude relative to the smaller problem, and $w$ drops by two.

For an AND write $`g=\ell(x_i)\land y`$ with $y$ the other literal. Write $`H_c`$ for the top conjunction after forcing the **one shared output** $g$ to $c$ everywhere. Summing over $`x_i`$ first leaves, up to a global sign, the remaining alternating sum of

```math
y H_1-y H_0.
```

The extra factor $y$ is an allowed top literal. If $g$ feeds another binary gate, each substitution removes both $g$ and at least one child gate, so the same two-branch bound applies. Otherwise either $g$ is unobserved or the top conjunction fixes it and at most one branch survives. This proves the bound through arbitrary reconvergence. Apply it to each term to get the second inequality.

The atom bound is attained when $`n-b\ge\max(1,2\lfloor r/2\rfloor)`$. Use $b$ XOR gates to reduce to $n-b$ independent bits, retaining total parity. Impose inequality on each of $`\lfloor r/2\rfloor`$ disjoint pairs with two clauses per pair, fixing every other bit. Each reduced word has $`2^b`$ preimages, all of the same parity. In a model giving each term its **own** budget, the same pairing attains the mass bound in this range by using equality or inequality according to each odd pattern of pair parities and unpaired bits. That construction can change its two clauses from term to term. We do not claim equality for the shared $`U_2`$ pool.

## Coverage and comparisons

* [Path.lean](Path.lean) proves the untagged edge characterization on arbitrary nonempty lists of cells, the forward step and final parity. Lean 4.19.0 reports only `propext` and `Quot.sound` across the four printed theorems. The wire count, distinctness of prefixes, tagged variants, signed bounds and circuit accounting are hand arguments.
* [controls.py](controls.py) checks 42,120 vertex cases at $`1\le n\le4`$ over all words in all three formats, including every printed column and both projections. It checks diamond counts through $n=16$ and polynomial evaluations through $n=7$. For $`n=2,3,4`$ it exhausts distinct $`U_2`$ helper sets up to complementation, omitting constants and duplicates since these never enlarge the available product family. The maxima of $`\lvert L(H)\rvert`$ at budgets starting at zero are respectively $`(1,1,2,2)`$, $`(1,1,2,2,3)`$ and $`(1,1,2,2,4)`$. The three-input check with XOR first followed by up to two AND-type gates gives $`(1,2,2,4)`$ including the empty start.
* [Lee, §1 and Theorem 1](https://dmcher.me/biblio/articles/98e2fb0f.pdf#page=1) gives the balanced parity construction and exact **leaf** complexity. The counts here include explicit NOT gates. [Basu, Bhatnagar, Gopalan and Lipton, v1, §6, Theorem 6.5](https://arxiv.org/pdf/math/0702773#page=16) study threshold of conjunctions, with a $`(3/2)^n`$ sparsity bound. We give the face argument with our constant convention to avoid relying on threshold normalization. [Chen and Kabanets, COCOON 2015, p. 8](https://www2.cs.sfu.ca/~kabanets/papers/linsize-COCOON.pdf#page=8) use gate elimination for ordinary single-output parity correlation. Our $`U_2`$ estimate leaves an unbounded final conjunction uncharged and bounds a signed sum per term.
* [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11 and Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11) treat general exact search with a local validity test. Here the mutuality equations themselves enforce the prefix condition. The only prior question needed is the [program definition](../../../../../../CONTROL.md), as at `42aa24a52fe90123a9fdf7eb7d71019900045588`. No hardness transfer or external theorem is assumed. These are candidate deductions without independent review or a priority claim.

Run from this ticket directory with the repository's pinned toolchain.

```sh
python3 -B controls.py
lean +leanprover/lean4:v4.19.0 Path.lean
```
