# When different trials have different NOT budgets

**Supervisor candidate · [compare](../../../../../OBLIGATIONS.md).** A very large budget on one row cannot always be traded for missing negations on the other rows. The exact rule truncates every row capacity at the width being requested. This gives a criterion for the fixed K3 family, including a three-row normal form for arbitrary pointwise two-thirds laws with a common cap.

## The criterion

Use the [shared basis and targets](../../../../../../negation-bounds.md). At a given length use $H$ equally likely external choices with repetitions allowed. Each row is a nonuniform single-output DAG on the entire cube. Charge every binary AND, binary OR and unary NOT once, including input negations. Wires, fan-out, constants and unrestricted depth and sharing are free. Row $i$ may use at most $`q_i`$ NOTs. On each input at most $e$ rows may be wrong, where $`0\le 2e\lt H`$. Define

```math
b_i=2^{q_i}-1,\quad w=H-2e,\quad
D_*=\max\left\{D\in\mathbb Z_{\ge0}:\ \sum_{i=1}^H\min(b_i,D)\ge wD\right\}.
```

Assume $H$ and every $`b_i`$ bounded by fixed polynomials in the input length, with one common bound for all rows. A width $a$ for a bit $F$ means an integer rank $`0\le r\le a`$ with positive circuits for all thresholds of $`2r+F`$. Prices are bounded by one polynomial on the length set, allowing a change of exponent. Then the following are equivalent.

1. The list exists at polynomial size per row.
2. The bit has width at most $`D_*`$ at polynomial price.
3. For **K3**, there are polynomial-price widths $u$ for its actual seed and $g$ for its graph ballot with $`tu+g\le D_*`$, where $`t=2(2^j-1)`$ as in [the K3 parameters](face-runs.md#statement).

The first equivalence works for every total Boolean bit. All claims are eventual on any fixed common length set. For equal caps the rule gives $`\lfloor Hb_1/w\rfloor`$, the [previous finite-list theorem](https://github.com/amcnamara/research-complexity/blob/bea3fcf518d57d427bd96a03868f0145422e1399/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md). For $`H=4,e=1`$ and capacities $`(7,1,0,0)`$, summing without truncation would allow width four. The rule here allows just one.

## Necessity by deleting rows

The feasible integers form an initial interval because $`\min(b_i,D)/D`$ decreases weakly for positive $D$. The maximum exists since $`w\ge1`$. Put $`D=D_*+1`$ and discard all $k$ rows with $`b_i\ge D`$. Infeasibility implies

```math
k\lt w,\qquad \sum_{\rm kept}b_i\lt (w-k)D.
```

Every word still has at most $e$ errors among the retained rows, and the new voting difference is $`w'=w-k\gt0`$. For each retained circuit use its topologically ordered NOT inputs as a binary integer $`a_i\le b_i`$ and write $`y_i`$ for its output. Each threshold of $`2a_i+y_i`$ is positive at polynomial cost by [freezing the comparator](https://github.com/amcnamara/research-complexity/blob/b3c59c521c81532e37acabf565078b1d15f26a0e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md). Thus $`U=\sum a_i`$ and $`V=\sum(a_i+y_i)`$ are counts of positive signals, using the even and odd cuts respectively. Count with binary prefix updates. The rank $`r=\lfloor U/w'\rfloor`$ is below $D$. Its even score cut at $`2j`$ tests $`U\ge jw'`$. Its odd one at $`2j+1`$ is

```math
[U\ge(j+1)w']\lor([U\ge jw']\land[V\ge(j+1)w'+e]).
```

Inside the cell, $`V-U`$ is at most $e$ on a no word and at least $`e+w'`$ on a yes word. This is the same calculation as [the per-draw graph result](face-trials.md#from-a-mean-to-one-exact-score), now after discarding exactly the rows that would overstate capacity.

## Sufficiency by exchanging prefixes

Take an available width $`D\le D_*`$. Form columns for **every** integer score from zero through $`2D+1`$, with parity as the desired output. Start with $w$ rows following parity and $e$ constant rows of each sign. Each column has exactly $e$ errors. On even-to-odd transitions every row is nondecreasing, and on odd-to-even transitions every row is nonincreasing. The row drop counts start at $D$ on the first $w$ rows and zero elsewhere.

Sort the $`b_i`$ decreasingly and choose a nonincreasing vector $`c_i\le\min(b_i,D)`$ of sum $`wD`$ by filling in order. Any surplus over target lies among the first $w$ rows and any deficit lies later. Transfer one drop at a time from a surplus row to a deficit row. When a transfer is needed the two current counts differ by at least two, since the earlier target is at least the later one.

**Meeting lemma.** Two rows $A,B$ following the common transition directions with at least two more drops on $A$ have an equal-valued column where the prefix of $A$ has exactly one more drop. Follow the cumulative difference until it first reaches one. The last transition was a drop on $A$ alone. If the rows differ now, their values are zero and one. They cannot cross in a single transition because changes at a given step have the same direction. Their next meeting either raises $A$ alone or lowers $B$ alone. In the latter case the difference returns to zero.

To ensure the meeting with difference **one**, take the *last* transition from zero to one in cumulative difference before the first transition from one to two. While the rows remain at opposite values no further drop on $A$ is possible. A meeting by lowering $B$ would return the difference to zero, contradicting the chosen last transition. A meeting by raising $A$ leaves the difference at one, as required.

Exchange the two prefixes through that column, leaving the tails where they were. Equality at the join preserves every transition direction and changes the two drop counts by minus and plus one. Every column keeps its vote count. Repetition terminates since each transfer reduces total surplus. Restore the original row order.

For each resulting row, take the number of drops so far as its rank. Twice this rank plus the row bit is nondecreasing along the score columns, so every cut is a suffix of the original score. This costs only an existing positive cut or a constant. Binary recovery by [the shared depth-by-depth decoder](face-trials.md#back-to-three-choices) uses at most $`\lceil\log_2(c_i+1)\rceil\le q_i`$ NOTs and $`O(c_i+1)`$ extra gates. The table is a nonuniform existence proof. The rows need no access to one another.

## K3 and arbitrary external laws

For the K3 equivalence use [the majority interval split](https://github.com/amcnamara/research-complexity/blob/b3c59c521c81532e37acabf565078b1d15f26a0e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) directly on an integer rank of width $`D_*`$. The split uses monotonicity and clipping, with no power-of-two requirement. The sum of the leaf widths is at most $`D_*`$. Take the smallest seed width. Conversely use as rank the sum of all the local ranks, with width at most $`tu+g`$. At a candidate total $a$, recover a ballot by testing whether its rank plus its bit plus the sum of the other ranks is at least $`a+1`$. These are positive counts. Evaluate the majority tree with those ballots. Gate this answer by the total being at least $a$ and OR with the total exceeding $a$. This gives the odd cut at $`2a+1`$ everywhere. Even cuts are plain totals. Replication of all these counts is polynomial.

In particular for **any finite input-independent law** with per-draw cap $q$, common polynomial size and pointwise success at least $`2/3`$, the K3 criterion is

```math
tu+g\le 3(2^q-1).
```

Indeed [the mean-to-score proof](face-trials.md#from-a-mean-to-one-exact-score) works directly on the full K3 cube with $Q$ there replaced by $n$, $`M-1`$ replaced by each transcript width bounded by $`2^q-1`$, and its saving set to zero. It produces an exact score of the displayed width with polynomial cuts when $`2^q`$ is polynomial. The converse needs only $`H=3,e=1`$ above. A uniform choice from three rows is external randomness. No bounded fair-bit implementation follows. This characterizes the resource but does not establish that the required cheap widths exist.

[Finite checks](trial_caps.py) enumerate 75,943 cases through eight rows, all allowed error counts, sorted capacities zero through five and requested widths zero through six. They check 45,978 feasible tables, 25,505 prefix exchanges and the deletion inequality on every remaining case. The proof is by hand. The table tests include arbitrary integer row widths beyond the special NOT capacities. No independent review or priority claim for the unequal-budget result.
