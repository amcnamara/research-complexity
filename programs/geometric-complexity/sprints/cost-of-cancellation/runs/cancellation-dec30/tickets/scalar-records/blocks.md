# Reusing selectors as payload doubles the leading lower bound

**Author candidate for signed and faces.** In the [replicated models](records.md) let $`D=n(n+1)/2`$. For each sufficiently large $`n`$ there is a **single proper face** $`F`$ of $`C_n`$, specified independently of the lifts and circuits, with

```math
\log_2 N(F)\ \ge\ \tfrac12 n^2\log_2 n-O(n^2).
```

Thus every positive lift of $`C_n+Q`$ for arbitrary nonempty real polytope $`Q`$ needs that many inequalities. Every real signed scalar graph with finite absolute error on all real prices needs

```math
G\ \ge\ \tfrac12 n^2\log_2 n-O(n^2\log\log n).
```

In fact at a **fixed nonzero price** exposing $`F`$, at least this many physical binary maxima must be tied in the graph after zeroing biases. The bound applies to the surviving maxima even after simplifying the derivative graph. A separate count of uses on multiple inputs is unnecessary. This improves the coefficient $`1/4`$ in the [historical argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. The asymptotic order remains $`D\log D`$.

## A common face for every order

Partition $`N`$ data bits into $`q\ge2`$ ordered nonempty blocks $`I_r`$ of sizes $`b_r`$. Let $`J_r`$ be the union of all **later** blocks and $`m_r=|J_r|`$. Use $`q`$ extra mode bits $`z_r`$ and for each block a binary integer $`c_r`$ using $`\lceil\log_2(b_r+1)\rceil`$ further bits. Denote the data bits by $`x_i`$ and the count in a block by $`u_r`$. We allow additional padding bits $`v_a`$. All are among the $`n`$ original coordinates before forming products.

Use the negative of the following penalty as price, dropping its constant. This is legal since on a binary word all squares are singles.

```math
H=\left(\sum_r z_r-1\right)^2+
 \sum_r\left[(u_r-z_r-c_r)^2+z_r\left(c_r+\sum_{s\lt r}u_s\right)\right]
 +\sum_a v_a.
```

It is integer and nonnegative. Its zero set has exactly one mode $`r`$, one active label $`i`$ in that block, no earlier labels and arbitrary later bits. Indeed the nonnegative terms force $`c_r=0`$, $`u_r=1`$ and all earlier counts zero. Other counts determine their auxiliary bits uniquely. Conversely all these words with zero padding attain zero. The exposed face $`F`$ is proper since the all-zero word fails. In the absence of the auxiliary counts, imposing a one-label condition on **every** block would destroy the arbitrary payloads.

## One quadratic price carries compatible orders

For every $`i\in I_r`$ choose an arbitrary order of $`J_r`$, denoted by $`\prec_i`$. An unordered pair can serve as a selector interaction for one order and as a payload interaction for earlier blocks. Assign strictly positive integer weights $`w_{ij}=w_{ji}`$ as follows.

1. Start the within-block pairs at weight one.
2. Process blocks in reverse. All pairs inside $`J_r`$ already have weights. Put $`B_r=1+\sum_{\{j,k\}\subseteq J_r}w_{jk}`$, summing over distinct unordered pairs. For each $`i\in I_r`$ and $`j\in J_r`$ put

```math
w_{ij}=B_r-\sum_{k\prec_i j}w_{kj}.
```

This assigns each cross pair once and leaves its weight at least one, **whatever the orders**. Use on $`F`$ the single objective

```math
A=\sum_{\{i,j\}\subseteq [N]}w_{ij}x_ix_j-\sum_r B_r z_r\sum_{j\in J_r}x_j.
```

On a word with active selector $`i\in I_r`$, no pair of current or earlier data bits contributes. The first sum contains later pairs and the row $`w_{ij}x_j`$. Combining that row with the mode charge and grouping each later pair by its later endpoint in $`\prec_i`$ gives

```math
A=\sum_{j\in J_r}\sum_{k\prec_i j} w_{kj}(x_k-1)x_j\ \le\ 0.
```

Equality holds exactly when no chosen label skips an earlier label of this order. Thus for **every** selector the entire prefix chain ties, with no other winners. On all words one may equivalently expose the same subface by $`A-MH`$ with $`M=1+\sum_{\{i,j\}}w_{ij}`$, since $`A\le M-1`$. These are ordinary integer prices. Each reverse step increases the largest weight by at most a factor $`1+N^2`$, so $`O(q\log(2n))`$ bits per expanded coefficient suffice, including the penalty.

From the maximizing binary vertices, read each mode, then each selector and successive payload increments. This recovers the independent orders and proves

```math
N(F)\ \ge\ \prod_{r=1}^q(m_r!)^{b_r}.
```

The winners form a simplex. In a linear relation among these vectors, process blocks from first to last. Once earlier coefficients vanish, coordinate $`x_i`$ and the products $`x_i x_j`$ for $`j\in J_r`$ see only the chain with selector $`i`$. Their columns are a leading one followed by prefix vectors. Successive differences give the individual units, so all coefficients on that chain vanish. This argument covers the empty tail as well.

## Cost in the original dimension

For large $`n`$ take $`q=\lfloor\sqrt n\rfloor`$ and all $`b_r=b=\lfloor n/q\rfloor-1-\lceil\log_2(n+1)\rceil`$. There is space for all counters, modes and padding, and $`N=qb=n-O(\sqrt n\log n)`$. In particular

```math
\sum_r b m_r=\tfrac12(N^2-qb^2).
```

For $`0\le m\le n`$ integral comparison and the boundedness of $`s\log(1/s)`$ on $`[0,1]`$ with value zero at zero give $`\log_2(m!)\ge m\log_2 n-O(n)`$ uniformly. Multiply by $`b`$ and sum. Losing $`O(n^{3/2}\log n)`$ cross pairs costs only $`O(n^2)`$ bits here. This proves the face count.

For the lift conclusion use $`N(C_n)\ge N(F)`$ and [face recovery](records.md#2-addition-and-lifts). For the scalar conclusion first take the ray limit. Then differentiate in a variable direction at the price $`-H`$ with constant removed. The derivative is $`h_F`$. Each strict maximum becomes a free wire and each tied maximum uses at most one original binary maximum. This holds also for paths bypassing earlier maxima. Apply [the record bound](records.md#3-signed-scalar-work) to this derivative on $`\mathbb R^D`$. It applies to any finite target hull, since a vertex can be exposed alone. Any further exact simplification of that graph still computes $`h_F`$ and has at least the stated cost. In the original biased graph a strict gap can converge to an equality under scaling, so the physical tie statement concerns the zero-bias graph.

## What remains

The weighted prefix identity is the elementary ordered marginal inequality for positive pair interactions. See [Bach, Proposition 3.2](https://arxiv.org/pdf/1111.6453#page=23) for the ordered marginal vector of a submodular function, applied after negating the pair sum. Strict positivity here makes every skipped predecessor visible. That single-row inequality leaves open how to set weights that are themselves marginals for several overlapping rows. The historical count already places independent orders across one selector split. The change here is to use a block as both selector and payload in one input space, assigning the overlapping pair weights backwards to keep every later pair attractive. Neither the scale nor this argument bounds how often the same maximum can be charged at different prices. The [binary ceiling](records.md#4-binary-ceiling) still applies. No transfer from scalar work to arbitrary lifts or to uniform running time is asserted.

## Checks

[blocks.py](blocks.py) enumerates the four small block patterns, all mode, count and data assignments and every order in each. It finds 12, 4, 36 and 12 distinct faces in the respective tests, with 376,832 evaluations. [OrderedPairs.lean](OrderedPairs.lean) checks the weighted identity after fixing a selector and the nonpositivity and equality criterion given positive weights and binary entries. On Lean 4.19.0, `#print axioms` reports `propext` and `Quot.sound` for `identity`, with `Classical.choice` added for `rowPrefix`. The ordering of the recursion, common face, asymptotic, lift and graph arguments are hand proofs. No independent verdict or priority claim.

```sh
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records
python3 -B "$T/blocks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/OrderedPairs.lean"
)
```
