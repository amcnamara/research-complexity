# An ordinary input model at the same oracle

The [cubic separation](cubic.md) can be made simultaneously with the following unary language comparison. Here $r$ is the length of a read-only unary input with endmarkers and $`L(r)=\lceil\log_2(r+2)\rceil`$. Keep the charged unreadable append-only membership interface. There is a recursive oracle $A$ for which both statements hold.

1. Every unary language accepted nondeterministically in simultaneous polynomial time and $`O(L(r)^2)`$ work space is in $`\mathrm P^A`$. Questions may be as long as the time bound allows.
2. A unary language accepted nondeterministically in simultaneous polynomial time and $`O(L(r)^3)`$ work space, using questions of length $`O(L(r)^{3/2})`$, is outside $`\mathrm P^A`$.

This separates the two nondeterministic unary resource classes at that oracle. The smaller space requirement in the first statement concerns the nondeterministic machine only. No restriction besides polynomial time is placed on the deterministic decider. This strengthens the [previous unary comparison](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/workspace.md#a-variant-that-makes-the-smaller-unary-class-easy).

## Add one kind of stored answer

Choose the oracle from the outset with three disjoint header tags. Besides the two blank problems, allow a machine code, a binary input length $r$, a positive coefficient $c$ and a binary horizon $`n\ge r`$. Store whether this machine accepts $`1^r`$ by $n$ with at most $`cL(n)^2`$ cells per ordinary tape. There is no further word limit in this tag. Use the square padding with the machine constant enlarged to accommodate a position in $r+2$ input cells. Every address still pays for its header, so there are fewer than $T$ accessible shorter addresses **in total**. Queries from all three kinds of computation have length at most $n$.

For the new tag remember the input head at each boundary. The read-only input is known throughout a stretch. Both the width and length estimates in the [transition argument](cubic.md#from-replies-to-transitions) hold. Thus exactly the same positive path preservation, rare negative exceptions and history induction apply. The original two inspectors and diagonal keep their bounds.

Given a machine as in statement 1, take a fixed polynomial horizon at least its running time and $r$. Choose a fixed coefficient sufficient for its space. The new address sees every genuine acceptance and none can arise on a nonmember. Its length is polynomial in $r+2$ for that fixed machine, coefficient and polynomial, proving statement 1.

## A single hard language

Reject the empty input. Uniquely decode $`r=2^i(2n+1)`$ for positive $r$. Ask whether any graph in column $i$ with

```math
\max\{8,i\}\le h\le\lfloor\sqrt{L(n)^3}\rfloor
```

has a transversal clique. A binary counter suffices for the input scan and decoding. Guess $h$ within the range, guess the $h$ labels and check all pairs. The uniform machine stores $i$ and emits the column prefix by a loop. All branches can be bounded by polynomial time in $r+2$. Workspace is $`O(L(r)^3)`$ and even the longest question has length $`O(L(r)^{3/2})`$. Queries are deterministic after the guesses.

Use injective blank templates $`M_i`$ with a recognizable control prefix encoding $i$. If a polynomial-time deterministic oracle decider existed, wrap it as one of the programs of the [main enumeration](cubic.md#one-recursive-completion). On a template input the wrapper reads the column number and the horizon $n$, constructs the unary string of length $`2^i(2n+1)`$ and invokes the decider. Supply an arbitrary default on malformed descriptions. The wrapper does not need its own enumeration index.

At its own index $i$, a timely no at any tested horizon $`n\ge N`$ would install a clique with $`h=\lfloor\sqrt{L(N)^3}\rfloor`$, in the tested range for $n$. The preserved no would be incorrect. Thus the wrapper never gives a timely no on these trials. Its whole column remains colorable block by block, so every such input is negative. The wrapper must take at least $T$ steps on the repeated trials, impossible since for this **fixed** $i$ its time is polynomial in $n+2$. The argument requires correctness only on the decoded unary inputs.

The larger machine here has an ordinary unary input. The proof still uses a recursive oracle and yields no unrelativized time or space separation.
