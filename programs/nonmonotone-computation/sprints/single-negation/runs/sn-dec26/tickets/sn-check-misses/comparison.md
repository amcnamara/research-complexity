# From the marker comparison to both size assertions

**Method and exposure.** This is a second derivation before inspecting the assigned parent bytes. I used the [earlier price report](https://github.com/amcnamara/research-complexity/blob/39bf66d35f58bbdb8042e4a5622c80d0a50e2a53/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-005846-prices.md#prices-and-shared-object) after freezing. It disclosed the repeated producer and the unique fitting condition. I also consulted the [level comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison). The lower bound used below is the [separate audit of the marker argument](separation.md). This avoids a sparse matching hypothesis.

Use binary AND and OR, unary NOT including input inversions, and free constants, wiring, sharing and depth. Count each physical gate once. All minima are over arbitrary nonuniform redesigns. I use all $`n=q^2`$ point-value labels, including any points outside the groups of the separation proof.

## Weight levels

Let $G$ test that the input cannot be contained in the graph of any polynomial over $`\mathbb F_q`$ of degree less than $d$. This is increasing. A set with two values at a point fails to fit. Otherwise any $d$ labels at distinct points determine the only possible polynomial. Every set of fewer than $d$ labels at distinct points fits. These facts give a polynomial-size ordinary circuit. Check conflicts, select the first $d$ occupied points by prefix counts if there are that many, and check agreement of the interpolant at the remaining points. The interpolation formula is a sum of $d$ products of at most $d$ factors. Field operations on valid point and value representations have polynomial cost in $q$ even by fixed binary tables. Use an arbitrary default for unused cases. No uniform construction is required.

Write $`G_{[a,b]}`$ for zero below weight $a$, $G$ from $a$ through $b$, and one above $b$. The root interval starts at $d$ and has power-of-two length $`2^\ell`$, where $`\ell=\lceil\log_2(q-d+1)\rceil`$. Its end is between $q$ and $`2q`$ and below $n$ for large $q$. The positive tests of the separation proof have weight $`2d`$, and the negative tests have weight $`2dL_0`$ and fit. Thus the root needs more than $`q^{r/40}`$ positive gates.

Divide this interval into aligned blocks of length $`2^i`$ at level $i$, starting at level zero. Each singleton clip is positive at polynomial cost. On its layer of weight $j$, replace a negative literal by a comparison with $j$ on all other bits. Propagate both signs through the ordinary circuit by the dual gates and exchange at NOT. AND the result with the threshold at $j$ and OR with the threshold above $j$. Unary prefix tables use at most two binary gates per entry. The full circuit, including the input-literal simulations, has fixed polynomial cost in $n$.

Let $`B_i`$ be the base-two logarithm of the maximum of $`2^{\ell^2}`$ and the least positive sizes of **all** the blocks at level $i$. Eventually $`B_0=\ell^2`$. Consequently

```math
\max_{0\le i\lt\ell}\frac{B_{i+1}}{B_i}
\ge \left(\frac{r\log_2 q}{40\ell^2}\right)^{1/\ell}
=2^{1/5+o(1)} .
```

The first inequality telescopes the product of the ratios. In the last equality $`\log_2 r=(\log_2 q)/5+o(1)`$ and $`\ell=\log_2 q+O(1)`$. This uses the logarithm of the **number of weights in the interval**, which is about half the logarithm of the raw input count.

Put $`\alpha=2^{1/5}`$. Choose a maximizing step and set $`t=2^{B_i}`$. Eventually the ratio exceeds one, so the next maximum is attained by a real block. Write $`f=G_{[a,b]}`$ for that block, and $p$ for the first weight of its right child. Its positive minimum $M$ and child prices satisfy

```math
M\ge t^{\alpha-o(1)},\qquad
S_0(L), S_0(U)\le t,\qquad n=t^{o(1)}.
```

Indeed the children are exactly $`L=f\lor H`$ and $`U=f\land H`$ for $`H=[|x|\ge p]`$, and $`\log_2 t\ge\ell^2`$. No path of successive maximizers or monotonicity of the maxima is assumed. The source, with separate positive child circuits, its threshold and its one-NOT switch, costs at most $`2t+2np+3`$.

## A support rule and all its matrices

Take a least positive circuit $B$ for $L$. Drive both ordered inputs of one new AND by its output and leave the rest of the producer unchanged. Thus the producer still computes $L$. Use the single rule that the **union of the distinct labels** fails to fit. This rule is defined even on proof supports at or above the split.

On a positive circuit the enabled inputs are exactly those containing a complete proof support. This follows from the tagged choice at OR and independent ordered choices at AND, with a singleton at a raw leaf, empty support for one and no proof for zero. In particular every proof of $B$ has at least $`a\ge d`$ distinct labels because $L$ vanishes below $a$. An accepted proof of the new AND therefore gives a true input of $f$ by non-fit at weight at least $a$ and monotonicity. Conversely, if $f$ holds below $p$, choose an enabled proof of $B$. Its support is still below $p$ and satisfies $L$, so is true for $f$ and cannot fit. Choose that same proof twice. The support stays unchanged. At or above $p$, $U$ supplies every true value. This proves $`U\lor J_K=f`$ everywhere.

At an old physical node denote its row support by $S$ and the support outside a column's hole by $T$. All occurrences use the same matrix. Each context includes an untouched complete proof on the other input of the new AND, even if the hole is deep inside a shared gate, at the old root or at a leaf. Hence $`|T|\ge d`$. If $T$ fits, it has at least $d$ distinct points, determining a unique polynomial. Let $`Y_T`$ be its full graph.

* Take all rows against the columns whose outside does not fit.
* For each raw label $v$, take the rows containing $v$ against the columns with fitting outside and $`v\notin Y_T`$.

These $`n+1`$ rectangles are all-one and they cover exactly the accepted entries. A collision between $S$ and $T$ does not affect the argument. A column may have both lower proofs passing through the physical gate, but only one occurrence has a hole. The new root needs at most one rectangle because it has only the empty context. Empty matrices need none.

Merge duplicate input and constant leaves, leaving at most $`t+n+2`$ old nodes. Thus

```math
C\le t+1+(t+n+2)(n+1)+1,\qquad s+C+1\le t^{1+o(1)}.
```

This is an upper bound on the **joint** minimum from one witness. It does not require the minimum producer to minimize the separate covers. Together with the bound for $M$, it gives the first assertion.

## Essential padding and equality of exponents

Each original bit is essential. Take a set of size $a$ containing the selected label, another value at the same point and $`a-2`$ other labels. It fails to fit. Deleting the selected label takes the weight below $a$. This works for every label, including any outside the test groups.

For fixed real $`A\gt1`$ choose

```math
N=\left\lceil (n+1)^4\max\{t^{1/A}, M^{1/(A\alpha)}\}\right\rceil.
```

One may use the actual finite minimum $M$ to choose the length nonuniformly. For all sufficiently large instances $`N\gt n`$. Let $Y$ be the OR of the $`N-n`$ new inputs. Take $`F=f\lor Y`$ and $`H'=[|x|+|y|\ge p]`$ with $x$ the old and $y$ the new input. The two positive clips are

```math
L'=L\lor Y,\qquad U'=U\lor(Y\land H').
```

When $Y$ is false the old and new thresholds agree. When it is true the old guard still implies the full threshold. This proves both identities. Charge $`2Np`$ binary gates for the full threshold and use the same one-NOT switch. The new bits are essential at old input zero. The old ones remain essential by setting all new bits to zero.

OR the old producer with a disjoint OR tree on the new labels. Accept supports with a new label or with non-fitting old part. No old proof acquires new labels in its context. The old matrices keep their covers and each tree node and new root needs at most one rectangle. The new enabled answer is $`J_K\lor Y`$, as required. With $`p\le n`$ the joint source and witness price including one is $`O((n+1)t+(n+1)N+(n+1)^2)`$. Now $`N^A\ge (n+1)^{4A}t`$ and $`n=N^{o(1)}`$. Each term is little-oh of $`N^A`$ for every **fixed** $`A\gt1`$, proving the literal price bound eventually. Every cover in the witness has size at most $`n+1=N^{o(1)}`$.

Finally $`M\ge t^{\alpha-o(1)}`$ gives $`\log t\le(1/\alpha+o(1))\log M`$, and $`\log(n+1)=o(\log M)`$. Taking logs of the maximum in the chosen length, both upper and lower estimates give $`\log N=(1/(A\alpha)+o(1))\log M`$. Restricting the new bits or adding their OR gives

```math
M\le S_0(F)\le M+N,\qquad S_0(F)=N^{A\alpha+o(1)}.
```

Here $`A\alpha\gt1`$. Merely taking a power of the child budget would have supplied no matching upper bound if the minimizing parent were unexpectedly costly.

## Lean boundary

[Cuts.lean](Cuts.lean) proves `intact` and `rectangles` for arbitrary row and column types given a full sibling and unique containment for each proof. `missed` proves the two-choice enabled identity assuming exact positive proof semantics, monotonicity and the two indicated implications about non-fit. `pad` proves the padded identities assuming the old threshold persists and agrees at zero padding. These statements have no gate counts. The circuit interpretation, polynomial uniqueness, separation and limiting estimates are by hand.

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-misses"
export PATH="$HOME/.elan/bin:$PATH"
cd lean
lean -t0 -DwarningAsError=true -j 2 --root="$dir" "$dir/Cuts.lean"
```

`intact` uses no axioms. The other declarations report `propext`, `Classical.choice` and `Quot.sound`.
