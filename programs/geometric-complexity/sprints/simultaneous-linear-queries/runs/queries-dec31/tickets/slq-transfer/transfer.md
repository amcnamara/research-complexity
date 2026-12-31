# One test price per deletion

**TRANSFER · author proof for [the two proposed inequalities](../../../../TRANSFER.md).** Both hold. In the lift statement one may charge **only the inequalities of the positive lift**, even if the other summand has no supplied description. The circuit proof charges physical binary maxima directly. The implications are unconditional. Their right sides still depend on a separate query cost.

Let $`C_m`$ display all single bits and distinct unordered pair products of words in $`\{0,1\}^m`$ by taking their convex hull. Write $`h_m`$ for its support, the maximum score at each real price. Write $`P_+(n)`$ for the fewest inequalities in any real polyhedral lift of $`C_n+Q`$ over all nonempty polytopes $Q$ in the display space. Allow arbitrary affine projections, free equations and unbounded fibers. Denote by $`V(n)`$ the minimum total cost with a lift of $Q$ also charged. For $`G(n)`$ count physical binary maxima in a finite acyclic scalar graph computing $`h_n`$ on all real prices, with arbitrary signed real affine operations, skips and sharing.

Use $`u=\lfloor n/5\rfloor\ge128`$, $`K=u^4`$, $`r=\lceil5\log_2 u\rceil`$, $`b=\lfloor n/(2r)\rfloor`$ and the exact $`T(u)`$ of [equation (1)](../../../../SPRINT.md). Then

```math
 G(n)\ge bT(u),\qquad V(n)\ge P_+(n)\ge bT(u).
```

The circuit bound also holds with any finite uniform absolute error over the entire price space. No lift-to-circuit simulation, integrality of representation coefficients, generic position of the representation or uniform construction is assumed.

## From a single matrix to a common list

Take a fixed store $`D_1,\ldots,D_L`$, $`L=u^3`$, with zero padding if needed. Set $`H_S=\mathrm{span}\{D_i:i\in S\}`$. Write $`A=\{0,\ldots,K-1\}^u`$ and $`E_a=\{az^\top:z\in\mathbb R^u\}`$. There is **one** $`z_*`$ such that simultaneously for every $`a\in A`$ and every list $S$,

```math
       az_*^\top\in H_S\quad\Longleftrightarrow\quad E_a\subseteq H_S.       \qquad (2)
```

Indeed, the inverse image of each $`H_S`$ under $`z\mapsto az^\top`$ is either the whole space or a proper subspace. Avoid the finite union of the latter. Even an integer witness exists. With $`B=1+K^u2^L`$, a proper subspace contains at most $`B^{u-1}`$ points of $`\{0,\ldots,B-1\}^u`$ by solving one nontrivial equation for a pivot. The union misses a grid point. This uses finiteness, independent of precision or conditioning. For $`a=0`$ both sides of (2) always hold, including for the empty list.

Thus for this dictionary there is a single scalar test whose minimum support equals the simultaneous minimum for *each* query, with infinity preserved. The test follows the dictionary. If announced before storage, a nonzero test $z$ could instead be handled with just the $u$ readings against $`e_j z^\top`$. For any list that passes (2), expand $`ae_j^\top`$ in its span, once per output, and pair with arbitrary $W$ to obtain $`(W^\top a)_j`$. The resulting selection and real coefficients can depend on the dictionary and $a$ alone. In particular one can take the lexicographically first shortest spanning list and solve on its first independent basis. The test price and representation need not be made available to a decoder.

## A restriction that allows every test

At length $m$ use disjoint banks $x,y$ of $u$ bits each and a register $U$ of $r$ bits with weights $`2^j`$ for $`0\le j\lt r`$. Keep the other bits free. Let $P$ retain the singles and all pairs on nonregister labels, and $X$ extract the $`x,y`$ cross prices as a matrix. Given $a,z$ set

```math
 d=a^\top x-U,\qquad c=1+\|z\|_1,\qquad\space
 w_a(z)\ \text{scores}\ -c d^2+d\,z^\top y.                              \qquad (3)
```

Reduce bit squares to singles and merge like pair terms. Exactly $`Xw_a(z)=az^\top`$, with no factor two. Each retained word has exactly one completion with $`d=0`$ since $`0\le a^\top x\le u(K-1)\lt u^5\le 2^r`$. Every other word scores at most $`-|d|(c|d|-\|z\|_1)\le -1`$. This includes the all-zero query, which fixes the register to zero. The winning face $F$ therefore satisfies $`P F=C_{m-r}`$. The coefficient $c$ permits unrestricted $z$ in (2). Equivalently divide the price by $c$ to obtain the unit-penalty family on the open ball in the proposed transfer.

The proofs below derive membership of **one** matrix $`az^\top`$ for every price (3). Neither requires a stable patch. The original patch argument also works. On the open ball one can fix ternary gap signs by successively shrinking a nonempty open set whenever the next affine gap is not identically zero there. In the lift case one can fix projected maximizing faces by the same procedure for finitely many vertex comparisons. Differences on such a patch span every variation in $z$, giving the simultaneous claim. No claim of a common gap pattern or common optimizer across queries is needed.

## Physical signed graph

First evaluate every wire at $`tw`$, divide by $`t\gt0`$ and take the limit as $`t\to\infty`$. Acyclic induction deletes biases, retains linear wiring and commutes with maximum by continuity. An absolute output error bounded by $M$ becomes at most $`M/t`$ after division. By positive homogeneity the resulting graph is exact at every $w$. A bound on a fixed box would not justify this step. Counts below use this homogeneous graph.

Order its $N$ physical maxima topologically. Replace $`\max(p,q)`$ by $`q+[p-q]_+`$. Keeping each hinge output as a separate signal, all other wires are linear combinations of raw prices and earlier hinge outputs, so the gaps satisfy

```math
 g=Bw+A[g]_+,\qquad A\ \text{strictly lower triangular}.
```

The final output is linear in raw prices and hinge outputs, including bypasses. If $`Bw=0`$, all gaps vanish along the whole line through $w$ by forward substitution. The output is linear there. Then $`h_m(w)+h_m(-w)=0`$, so all words have equal score. The zero word makes it zero, singletons kill every single price and doubletons kill each pair price. Thus $B$ is injective. Fix a linear left inverse $J$ before choosing $a$ or $z$.

Store $`XJe_i`$ and $`XJ(e_i-Ae_i)`$ for each gate $i$. At each price,

```math
 Bw=g-A[g]_+=\sum_{g_i\lt0}g_i e_i+\sum_{g_i\gt0}g_i(e_i-Ae_i).
```

Applying $`XJ`$ to (3) in this identity gives $`az^\top`$ in the span of a list of length exactly the strict gate count, one slot per strict gate. Tied gates contribute nothing. Both candidate columns per gate were fixed before any signs were known.

At this same price take the right directional derivative in $`P^\top v`$. A strict comparison passes through its winner's derivative to **every** consumer. A tied one takes the maximum of both derivatives, computed once and shared. Signed linear maps act on derivatives by the same maps. These rules follow by subtracting base values and dividing by a positive step. They give one graph fixed before $v$ is supplied. For each $v$, the finitely many losing words stay below a winner at small enough positive steps. Hence the scalar derivative is $`\max_{p\in F}\langle v,Pp\rangle=h_{m-r}(v)`$ on the entire child price space. The step size may depend on $v$. With $s$ strict gates, the child costs at most $`N-s`$. Breaking ties at the base price would lose this conclusion.

## Positive lift, with or without a negative lift

Fix any $`R=C_m+Q`$ and its lift $H$ with $N$ inequalities, projected by $`\pi`$. The affine hull of $H$ has direction space $E$. Restrict row normals $`\ell_i`$ and the linear part $`\pi_0`$ of the projection to $E$. All equations, including implicit affine equalities, have zero linear part there. Since $R$ contains a translate of the full-dimensional $`C_m`$, $`\pi_0:E\to\mathbb R^{m(m+1)/2}`$ is onto. Fix a linear right inverse $J$. No feasibility of the section is required. Store one matrix $`X(\ell_i\circ J)`$ per positive inequality, identifying covectors with prices.

At (3) let $Y$ be the **whole** preimage in $H$ of the maximizing face of $R$. It is nonempty because $R$ is a polytope and the projection is exact. Let $I$ be the rows tight throughout $Y$. For each other row choose one point of $Y$ with positive slack and average these points. With no other rows choose any point of $Y$. The result is a maximizer with simultaneous positive slack on every row outside $I$. From it any $`v\in E`$ annihilating the rows in $I$ permits sufficiently small steps in both signs, by finiteness of the other rows. Optimality then gives $`(w_a(z)\circ\pi_0)(v)=0`$. By linear algebra the pulled objective belongs to the span of $`\ell_i`$ for $`i\in I`$ (factor the functional through the map of tight row values). Compose with $J$ and apply $X$. This places $`az^\top`$ in the span of $`|I|`$ stored matrices. Neither a lifted vertex nor a fiber bound was used.

Impose optimality as one free equation and replace each row in $I$ by its equality. This gives exactly $Y$ at cost $`N-|I|`$. For the same price the maximizing face of $R$ is $`F+F_Q`$, where $`F_Q`$ is the maximizing face of $Q$, since the two support deficits are nonnegative and add. Consequently $`P\pi(Y)=C_{m-r}+P F_Q`$ with a nonempty polytope summand. This is another positive lift of the required kind. If a lift of $Q$ was supplied, impose its own maximizing equality and project by $P$, at no added inequality cost. The resulting pair is fixed for all future prices. A row tight only at a chosen representative cannot be counted by this argument. For instance adjoining a free fiber $`t\ge0`$ makes its row tight at $`t=0`$ and slack elsewhere above the very same projected winner.

## Budgets and order of choices

1. Fix either initial representation, with $N$ counting maxima or just positive inequalities, respectively. The coordinate store gives $`T(u)\le u^2`$. Since $`5u\le n\le5u+4\le6u`$ and $`r\ge35`$, we have $`2b\le n/r\le u`$. If $`2N\gt u^3`$ then $`bT(u)\le u^3/2\lt N`$. This handles the two models separately, including an arbitrarily expensive negative lift. On the positive side one could instead split at $`N\gt u^3`$.
2. Otherwise the current dictionary always fits, with at most twice the current cost in the graph and at most the current cost in the lift. Start each step with the current representation, choose the banks and register, then fix its maps and dictionary. Take a query of maximum minimum list length, at least $`T(u)`$, and a test as in (2). Every query is feasible by (3) and the respective price identity. The actual strict or tight list for this one price must therefore cost at least $`T(u)`$. A canonical shortest list may be smaller than the actual list. Charge only the deletion realized by the actual child.
3. There is room for $b$ steps since $`br\le n/2`$ and $`n-br\ge n/2\ge 2u`$. Before every step there remain at least $`2u+r`$ labels. Even the coarse estimate $`r\le u/2`$ holds since $`5\log_2 u+1\le u/2`$ at 128 and the right side grows faster thereafter. Use a fresh dictionary on the child while keeping the original $u,r$ and cap fixed. No repairs are needed. Replacement by a cheaper representation is optional. The last cost plus $`bT(u)`$ is at most the starting cost. No charges from sibling choices are added.

## Provenance and formal boundary

Read the [pre-launch argument](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/simultaneous-linear-queries/TRANSFER.md) and historical inputs at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. The weighted price, gap expansion and iteration build on RECURSE's [register (5)](https://github.com/amcnamara/research-complexity/blob/1df88cf1ad6586c1c9a003e1f04c0fd7ede0c265/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/register.md), [path (12)](https://github.com/amcnamara/research-complexity/blob/6644d776ce6a4e392acd92a97d43d1fca6f5bef7/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/path.md) and [sign iteration (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). Compare RESTRICT and [CHECK-PINS on zero pins](https://github.com/amcnamara/research-complexity/blob/f9b609732e729bd902aa1eaf846e9a8081026ad1/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check-pins/review.md), especially the derivative and full-preimage arguments. That review concerns the stated zero pins. Here (2) replaces the patch argument and the section uses only the positive lift. No priority claim.

[Charge.lean](Charge.lean) proves (2) over the reals for any finite family of linear query maps and checks the cap split and one-path iteration from the single-matrix restriction property, the stated arithmetic hypotheses and the universal common-list bound. Take $`F(a):z\mapsto az^\top`$ and $`t=T(u)`$ there. [Prices.lean](Prices.lean) proves the strict sum from the gap vector and linear map, and the tight span from optimality with translated slacks on the equation direction space. All five axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The grid witness, model reductions including the existence of the translated maximizer, child semantics, substitutions of numerical parameters and asymptotics remain hand proofs. Replay from the root with the pinned Lean 4.19.0 and adjacent Mathlib cache.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-transfer
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Charge Prices; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d/transfer.md"
```
