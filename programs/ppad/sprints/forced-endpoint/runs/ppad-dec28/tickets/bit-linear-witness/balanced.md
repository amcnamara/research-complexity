# Balanced inputs, arbitrary affine pieces and shared nonlinear gates

**WIDTH · sharing · conditional on [Euclidean prices](exchange.md#external-premise).** The linear obstruction survives a promise on both words, arbitrary translations depending on the permutation, and many alternative affine relations. Here a single *piece* can already describe exponentially many different successful witnesses. Nonlinear control is still possible, so we count how many such pieces a proposed design would need.

## A large piece is rare

Let $k$ be even, $`L=\log_2 k`$ and $`\eta=2^{-1028}`$. View binary words of weight $`k/2`$ as balanced. Fix a menu of $`D\ge1`$ subspaces of the space of $`(x,y,w_1,\ldots,w_t)`$ in [the linear model](witness.md#model-and-elementary-bounds). At any permutation $g$, a piece uses any translate of one of the $D$ fixed directions together with **any** affine constraints $`w_j\in W_j`$, with each $`w_j`$ having $`q\ge1`$ bits. The translate and all these affine subspaces may be chosen anew for each piece and permutation. Existentially project away all $`w_j`$.

A piece is sound at $g$ if every pair of balanced words in its projection satisfies $`y=P_g x`$. Nothing is required if either word is unbalanced. Let $`\alpha`$ be the fraction of permutations at which **some** sound piece covers at least $`2^{(1-\eta)k}`$ balanced pairs. If $`\alpha\gt0`$, then

```math
 \boxed{\ \log_2 D+\log_2(1/\alpha)+t q\log_2(q+1)
               =\Omega(k\sqrt L)\ } .
 \qquad (1)
```

The statement has no upper limit on the number of pieces one may try. For $`\log_2 D+tq\log_2(q+1)=o(k\sqrt L)`$, outside a fraction $`2^{-\Omega(k\sqrt L)}`$ of permutations, a cover of **all** balanced positives requires more than $`2^{\eta k}/(k+1)`$ sound pieces at that permutation. Indeed the number of positives there is $`\binom{k}{k/2}\ge 2^k/(k+1)`$.

### Linear information forced by the promise

Choose one large piece at each qualifying $g$. Write $K$ for its affine projection onto $`(x,y)`$ and $`K_0`$ for the direction of $K$. The direction consists exactly of the projections of homogeneous solutions, by subtracting one fixed solution in the nonempty piece and using linearity of projection. Put

```math
 S=\{v:(0,v)\in K_0\},\qquad
 X_0=\mathop{\mathrm{span}}\{x+x': x,x'\ \text{covered sources}\}.
```

Then $`\dim X_0\ge(1-\eta)k`$ because all covered sources belong to one translate of $`X_0`$. The graph of $`P_g`$ on $`X_0`$ is contained in $`K_0`$. Also $`\dim S\le\eta k`$. Indeed each covered output $y$ is the sole balanced word in $`y+S`$. Any other such word could replace $y$ at its original balanced source, violating soundness. Distinct covered sources have distinct outputs and hence distinct cosets. There are $`2^{k-\dim S}`$ cosets.

Apply the [minor construction](witness.md#a-small-system-with-the-same-parameters-at-every-copy) to the homogeneous equations for the piece. Choose the row and column sets at full rank, keeping the menu index as well. Use the resulting matrix $`A_g=R(I-C)^{-1}E`$ on all inputs, whether or not the full system is consistent there. For $`x\in X_0`$ the homogeneous system **is** consistent, and $`(x,A_g x)\in K_0`$. Consequently $`(A_g-P_g)X_0\subseteq S`$ and

```math
 \mathop{\mathrm{rank}}(A_g-P_g)
 \le \mathop{\mathrm{codim}} X_0+\dim S\le2\eta k .
 \qquad (2)
```

This argument permits nonunique witnesses, even different output words in the full affine projection. It is important to keep the balance promise in bounding the latter freedom.

### Small total width

Suppose $`tq\le k/16`$. Within one menu direction $H$ at a qualifying permutation, $`(0,v,0)\in H`$ implies $`v\in S`$, since zero is in all homogeneous local spaces. Define $`B=\{y:\exists w,\ (0,y,w)\in H\}`$. By projecting the space of $`(y,w)`$ at $`x=0`$ first onto $w$ we get $`\dim B\le tq+\eta k`$. For two qualifying permutations $`g,h`$ assigned this same direction, intersect their spaces of covered differences. On the intersection, of codimension at most $`2\eta k`$, the difference $`(P_g-P_h)x`$ belongs to $B$. Thus the rank of $`P_g-P_h`$ is at most $`tq+3\eta k`$.

The kernel after composing by $`P_h^{-1}`$ consists of words constant on cycles of $`h^{-1}g`$. The number of moved positions is at most twice the rank, since a cycle of length $`j\ge2`$ contributes $`j-1`$ to the rank. Relative to any one qualifying permutation for a given direction there are therefore at most $`k/4`$ moved positions. The number of possibilities is bounded by $`\sum_{i\le k/4}\binom{k}{i}i!\le (k+1)k^{k/4}`$. So $`\alpha k!\le D(k+1)k^{k/4}`$, proving an even stronger bound in this range.

### Larger width and simultaneous choices

We may now take $`k/16\lt tq\le k\sqrt L`$, since larger widths suffice for (1) directly. Use $`r=2k+tq`$, $`b=2^{1026}\lceil r/k\rceil`$ and $`n=bk`$. Then $`n=O(tq)`$ and $`\log_2 n\le2L`$ for large $k$. The [two shifts](witness.md#a-triangular-matrix-and-a-polynomial-matrix) give the same polynomial matrix as before and a triangular matrix with diagonal blocks $`A_g`$. To change all these blocks to $`P_g`$, add $`I_b\otimes(P_g-A_g)`$ to the triangular matrix and to its correction. By (2) the new rank allowance is at most

```math
 r+2b\eta k\ \le\ (2^{-1026}+2\eta)n\le 2^{-1024}n .
```

This is valid separately at every qualifying permutation, even when all parameters and the directions change together.

Cover the whole group by $`J\le\lceil(1+\ln(k!))/\alpha\rceil`$ left translates of the qualifying set. For independent uniform left multipliers, the expected number missed is at most $`k!\exp(-\alpha J)\lt1`$ at the stated ceiling. Assign each permutation to one translate containing it. For $`h=\rho g`$ in that translate multiply all three matrices for $g$ on the left by $`I_b\otimes P_\rho`$. This preserves triangularity, degree and the rank bound, and puts $`P_h`$ on the diagonal. On each fixed translate, menu index and choice of minor the ordinary part still uses the same $`m=tq^2`$ parameters up to degree $b$. The dimension bound for products of at most $k$ entries now gives

```math
 \begin{aligned}
 \log_2 M
 &\le \log_2 J+\log_2 D+2r+\log_2\binom{m+n}{n}\\[0pt]
 &\le \log_2(1/\alpha)+O(\log k)+\log_2 D+O(tq\log_2(q+1)).
 \end{aligned}
```

The [exchange estimate](exchange.md#statement-for-a-family-of-matrices) proves (1). We pay the translate, direction and minor index once across all copies of a permutation.

## A consequence for nonlinear verification

Suppose the data-side test for a proposed list and auxiliary guesses accepts exactly on an existentially projected union of $D$ affine spaces on $`(x,y,w_1,\ldots,w_t)`$. Each $`w_j`$ is a word naming a test. For fixed $g$ let the set of passing words in position $j$ be a union of $`a_j(g)`$ affine spaces. These choices can use arbitrary functions of $g$ and can overlap. Each choice of pieces from the unions gives a piece as above. Soundness of the verifier on balanced pairs implies soundness of every such piece. Thus if $`\log_2 D+t q\log_2(q+1)=o(k\sqrt L)`$, a correct full cover satisfies

```math
 \log_2 D+\sum_{j=1}^t\log_2 a_j(g)
 \ \gt\ \eta k-\log_2(k+1)
```

for all but $`2^{-\Omega(k\sqrt L)}`$ of the permutations. This is a bound on a way of **describing** the lists, not their number. One piece can use different test names at every positive. The statement applies to any choice of word encoding satisfying the hypotheses. A cover by singletons always exists at a possibly high cost.

A physical version allows a fixed network of free binary affine equations with existential variables, unrestricted reuse and simultaneous consistency checks, $t$ freely adjustable affine word constraints as above, and $d$ physical binary AND gates. We may even allow the constant terms of the fixed affine equations to depend arbitrarily on $g$. Branch on one input bit of each AND. On a given branch, constrain that input to its chosen value and replace the output by zero or the other input. This gives at most $`2^d`$ fixed directions after eliminating the hidden variables, with arbitrary translations and the adjustable constraints still available. Each physical AND is branched on **once**, even if its output has many uses. The same proof works for any fixed binary Boolean gate, since fixing one input makes its output affine in the other.

Consequently at $`q=O(\log k)`$ and $`t=O(k/\log k)`$ a correct implementation in this model needs $`d=\Omega(k)`$, regardless of its fixed wiring, feedback or shared subcomputations. If $`d\le\eta k/2`$ then all complete covers would have too few pieces for large $k$. An unrestricted Boolean circuit can already afford this many gates and may omit this form of verification entirely. There is no extra charge here for the number of times one gate result is used.
