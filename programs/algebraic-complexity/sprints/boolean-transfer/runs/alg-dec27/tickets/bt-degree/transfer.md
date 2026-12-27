# Boolean multilinearization and one product of two read-once formulas

**SYNTH · comparison candidate for the formal obligation.** The supervisor asks about a binary division-free arithmetic DAG over $`\mathbb F_2`$ with $s$ gates on $N$ variables. The degree bound $`1\le D\le N`$ is on its **formal output** $f$ after cancellation. All intermediate degrees are unrestricted. Put $`M=N+s+2`$. Count binary additions and multiplications, with constants, inputs and fan-out free. Write $C$ for minimum such size and $L$ for the linear map replacing every monomial by the product of its distinct variables. This gives the unique multilinear representative on the whole cube, by successive restrictions at zero and one. The target is the exact polynomial $L(f)$.

**Comparison.** The following three upper bounds imply one another unconditionally. Truth of any one bound is a separate question.

| Source | Parameter | Bound on exact size |
|---|---|---|
| An arbitrary DAG of output degree at most $D$ | $D$ | $`M^{o(D)}`$ |
| A product of two DAG outputs that are multilinear | Smaller degree $k$ | $`M^{o(k)}`$ |
| A product of two read-once formulas | Smaller degree $k$ | $`N^{o(k)}`$ |

In the last two rows use the union of the variables and count both DAGs in $s$. Each formula in the last row reads a given variable at most once. All bounds mean that for each positive $`\epsilon`$ the exponent is at most $`\epsilon`$ times the parameter for all sufficiently large parameters, uniformly in the other quantities. The equivalence also holds with the exponent $`O(1+u/\sqrt{\log(2+u)})`$ for parameter $u$. The reductions below use **one** instance in each direction with a polynomial increase in the base and a linear increase in the parameter. None assumes a circuit construction time.

Thus the [pinned two-factor upper bound](https://github.com/amcnamara/research-complexity/blob/eee1f1a19408dcef5b491e0586e311188670bed7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/upper.md) of CONTEXT gives the supervisor's candidate under its graph premise. Separately the [later finite bound](https://github.com/amcnamara/research-complexity/blob/a0d6017116615127b1f2d78851b970d1f5b84d9d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/rate.md) gives the displayed quantitative exponent under its crossing premise. These are applications of the respective arguments, without an independent review verdict. The supervisor's direct sorted-interval proof is separate.

## One extraction rule

For markers $y$ use $`y_T=\prod_{j\in T}y_j`$. Suppose every term of $A(y)$ has marker degree $a$ and is squarefree. Suppose $B(y,x)$ is multilinear in the remaining variables $x$ and uses no other variables of $A$. Then

```math
 [z^a]\, L(A B)\big|_{y_j=z}
     =\sum_{\lvert T\rvert=a} [y_T]A \cdot B(\mathbf 1_T,x).
 \qquad (1)
```

Indeed a marker support $U$ in $B$ makes the union have size $a$ exactly when $`U\subseteq T`$. Powers of markers in $B$ are harmless. If $`y_j=z w_j`$ is substituted instead, each surviving summand acquires the weight $`\prod_{j\in T}w_j`$. Do this **after** $L$. For example with $A=y$ and $`B=1+(x-1)y`$ the answer is $x$, whereas taking the coefficient of degree one in the ordinary product gives one.

One useful multilinear factor for a disjoint family of sets of markers $`F_i`$ is

```math
 H=\prod_i \left(1+(x_i-1)\left(1-\prod_{j\in F_i}(1-y_j)\right)\right).
 \qquad (2)
```

This expression reads every $`x_i`$ once and every listed marker once. On the marker set $T$ it returns one factor $`x_i`$ for each $i$ touched by $T$, regardless of multiplicity. No sign choice or division by a factorial is needed. After the substitutions, extraction through degree $a$ costs $`O((a+1)^2)`$ binary gates per gate by storing coefficient lists and convolving at products, even for an unrestricted circuit for $L$. This is the usual homogeneous-component construction, also in [Hrubeš, Lemma 4](https://users.math.cas.cz/%7Ehrubes/PDFs/Mult.pdf#page=4).

## Short reduction to two multilinear DAGs

Fix the order of the two ports of each product. Evaluate the source on upper shift matrices of dimension $D+1$ with row and column indices starting at zero. For input $`x_i`$ set the entry at $`(j-1,j)`$ to the distinct marker $`y_{ji}`$ for $`1\le j\le D`$ and all other entries to zero. A constant is a scalar identity matrix. For the output matrix $P$ put

```math
 A=\sum_{t=0}^D P_{0,t}\prod_{j=t+1}^D b_j ,
 \qquad F_i=\{(j,i):1\le j\le D\}.
 \qquad (3)
```

Here $`b_j`$ are distinct neutral markers and $B=H$ from (2) ignores them. At every gate a monomial in entry $`(l,r)`$ uses one variable from each of the positions $`l+1,\ldots,r`$. Matrix multiplication concatenates two consecutive intervals, including empty ones. Thus $A$ is multilinear of marker degree $D$ whenever nonzero, with construction cost $`O(M(D+1)^3)`$. A shared gate needs one matrix even if both ports use it.

To see what forgetting order does, identify $`y_{ji}=x_i`$ in the matrix computation alone. Each variable matrix is then $`x_i`$ times the same nilpotent shift. They commute, and $`P_{0,t}`$ becomes the ordinary homogeneous part $`f_t`$ for every $`t\le D`$. The marker computation need not preserve commutative cancellations before this identification. Equations (1) and (2) apply exactly the linear map taking each ordered term to its squarefree support after identification. Consequently the extracted result is $`\sum_{t=0}^D L(f_t)=L(f)`$. The last equality is where output degree matters. One cannot discard high-degree terms merely because $L(f)$ has small degree.

Optionally discard the terms of $H$ above marker degree $D$ by coefficient lists. They cannot survive (1). Each selected $`x_i`$ requires at least one marker from its own set in (2), so the truncated factor has total degree at most $2D$. Both outputs remain multilinear, even if the implementation reuses gates. Thus even the two-factor DAG question with **both** degrees bounded by $2D$ suffices. For the read-once argument below retain the untruncated hit factors.

## One pair of read-once formulas

This strengthens (3) in the direction that requires read-once input syntax. It combines the positive expansion at zero with the incidence sums of [CONTEXT, equations (5)–(6)](../bt-product/lower.md). The tree itself will be selected by the two formulas. No enumeration of its shapes outside the formulas is needed.

Introduce a fresh variable $`x_0`$ and form an $`O(s+D+1)`$ gate DAG for

```math
 G=f(x)\,(1+x_0+\cdots+x_0^D).
```

We use only its homogeneous part of degree $D$. After $L$ set $`x_0=1`$. The result is $L(f)$ because each degree $t$ of $f$ is padded with exactly $D-t$ copies of $`x_0`$.

**Local expansion.** Put $`c_g=g(0)`$ and $`g^+=g-c_g`$ for each gate or input. At a sum, pass to either child with coefficient one. At a product with ports $l,r$ use

```math
 g^+=c_r l^+ + c_l r^+ + l^+ r^+.
 \qquad (4)
```

Regard the first two terms as unary steps, and the last as a binary split. For every start $g$ and endpoint $h$ let $`p_{gh}`$ sum the weights of all unary paths from $g$ to $h$, including length zero. Compute these constants by acyclic propagation, counting the ports separately even if $l=r$. End a path only at a variable or at a product used to split. Deleting zero weights is exact. Acyclic expansion now gives the positive homogeneous layer of length $d$ by taking a variable endpoint for $d=1$ or a split endpoint with child lengths $a,d-a$ for $`1\le a\lt d`$. Use the prescribed input gates at that split as new starts. This follows by grouping the terms of (4) according to their first non-unary step. Independent path choices multiply even when the graph reconverges.

**Slots and options.** Take $D$ leaf slots in left-to-right order, and $D-1$ branch slots numbered in preorder among branches only. A demand consists of a consecutive leaf interval $`[p,p+d)`$ in $`[1,D+1)`$ and a starting gate $g$. The root is branch one, or the sole leaf if $D=1$, and accepts just the full interval with the output as start.

* Leaf $p$ accepts length one at $p$ and chooses a variable endpoint $`h=x_i`$ with nonzero $`p_{gh}`$.
* Branch $j$ accepts $`d\ge2`$ with $`j+d-2\le D-1`$. It chooses a product endpoint $h$ of nonzero weight and a split $a$. The left call sends $`[p,p+a)`$ and the left input of $h$ to leaf $p$ if $a=1$, otherwise to branch $j+1$. The right call sends $`[p+a,p+d)`$ and the right input to leaf $p+a$ if $d-a=1$, otherwise to branch $j+a$. These addresses skip exactly the $a-1$ branches of the left subtree.

An option includes its incoming demand. All choices are local. A call specifies one destination and one demand. For each option allocate a fresh receiving marker if nonroot, a fresh sending marker per call, and a fresh hit marker if a leaf. All nonzero path weights here equal one.

**First formula.** At each slot sum the monomials of its options, using the product of that option's own markers. Multiply the slot sums. Every marker is read once. An empty sum gives a zero answer. Every selection uses $2D-2$ receiving markers, $2D-2$ sending markers and $D$ hits, hence degree $5D-4$. For $D=1$ there is just the sum of hit markers at the root. Distinct selected options have distinct marker sets.

**Second formula.** For each nonroot slot $v$ take the factor

```math
 Q_v=\sum_b
 \left(\sum_{\text{options at }v\text{ accepting }b} y_{\mathrm{receive}}\right)
 \left(\sum_{\text{calls to }v\text{ sending }b} y_{\mathrm{send}}\right).
 \qquad (5)
```

Sum over demands $b$, with missing sums zero. Multiply these factors and (2), using for $`F_i`$ precisely all hit markers for $`x_i`$, including the neutral variable. A receiver has one slot and one demand. A sender has one destination and one demand. Thus each incidence marker appears at most once here. Hits are disjoint from incidences. In particular no $`x_i`$ is duplicated across the options that selected it. Empty products are one.

**Counting.** At a selected set $T$, the factor (5) counts calls matching its one chosen receiver modulo two. For all factors to be nonzero each receiver needs at least one such call. There are exactly as many calls as receivers. All calls must therefore match, each exactly once. Conversely a match everywhere gives coefficient one. All branch-to-branch calls increase the branch index and leaves make no calls. Tracing parents backwards therefore ends at the root. The demands force the intervals recursively, hence an ordered expansion of (4). Conversely each such expansion fixes the leaf order and branch preorder, every option and every marker. This counts shared subcomputations with their actual multiplicities. At $D=1$ there are no incidence conditions. By (1) with $a=5D-4$, (2) retains the required support term in every case.

There are $`O(M)`$ possible start and end states each. Counting a slot, interval, start, endpoint and split gives $`O(M^2(D+1)^4)`$ options, a constant number of markers per option, and linear formula size in this bound after omitting empty summands. Computation of the path constants costs $`O(M^3)`$ even by a coarse estimate. Thus the third row suffices for the first with a polynomial base, even at growing $D$.


## Reverse reduction when one degree can be much larger

Let $A(x),B(x)$ now be the two multilinear outputs with $`\deg A=k\ge1`$. Paying their total degree would lose the claim for $`\deg B\gg k`$. The following compression gives a single arbitrary source of output degree at most $4k-1$ with a polynomial increase in $M$.

Pad the homogeneous layers of $A$ as before, this time using ordinary markers $`y_i`$ and fresh dummies $`b_j`$,

```math
 A^*(y,b)=\sum_{t=0}^k A_t(y)\prod_{j=t+1}^k b_j .
```

It has degree $k$ and is multilinear. For $B$ consider

```math
 B\big(x+(1-x)y\big),\qquad
 \text{coordinate }i\text{ equal to }x_i+(1-x_i)y_i.
 \qquad (6)
```

Retain its layers of degree at most $k$ in $y$. The $x$-degrees in the coefficients may be enormous inside the circuit. We will keep them **outside** the source to which $L$ is applied.

For each gate $g$ in $B$, (4) works for positive $y$-degree with $`c_g=g(x)`$. The aggregate path weights become polynomials $`p_{gh}(x)`$ obtainable for all pairs in $`O(M^3)`$ gates by the same propagation. For each nonempty interval $I$ of positions in $`[1,k]`$, make a new variable $`w_{I,g,h}`$ for an aggregate path. Its later substitution is $`p_{gh}(x)`$ if $h$ is a split, or $`p_{gh}(x)(1-x_i)`$ if $h$ is a variable $`x_i`$. Define $`R_{I,g}`$ by the following recurrence.

* For length one sum $`w_{I,g,h} y_i`$ over all variable endpoints $`h=x_i`$.
* Otherwise sum $`w_{I,g,h} R_{J,l} R_{K,r}`$ over all product endpoints $h$ with ordered children $l,r$ and all divisions of $I$ into a nonempty prefix $J$ and the remaining nonempty suffix $K$.

Include all endpoints if desired, substituting zero for an unreachable path. With $o$ the output, put

```math
 R=w_*+\sum_{r=1}^k R_{[1,r],o},
 \qquad w_* \mapsto B(x),\qquad F=A^* R .
 \qquad (7)
```

By (4) and induction on interval length, restoring the weights in $R$ gives exactly the retained part of (6). The apparent tree expansion has a DAG implementation with $`O(M^2(k+1)^3)`$ gates. Each length-$r$ term uses $r$ ordinary markers and $2r-1$ path symbols. Its nodes have **distinct intervals** because child intervals are proper and siblings are disjoint. Even equal path endpoints therefore give distinct variables within a term. Reuse between terms is allowed. It follows that $R$ is multilinear in the auxiliary symbols and $`\deg F\le4k-1`$. It need not be multilinear in $y$. Add unused inputs if necessary to meet the first row's degree convention.

Compute $L(F)$, then restore all $w$, send $`y_i\mapsto z x_i`$ and $`b_j\mapsto z`$, and extract degree $k$ in $z$. For a monomial of $A$ with support $S$ the padded set in (1) contributes $`x_S`$ times the restored $R$ evaluated at $`y=\mathbf1_S`$. Because the output $B$ is multilinear, (6) is multilinear in $y$ **after restoration**. Every omitted $y$-degree above $k$ vanishes there since $`\lvert S\rvert\le k`$. The result equals

```math
 \sum_S [x_S]A \cdot x_S\, B\big|_{x_i=1,\ i\in S} = L(AB).
 \qquad (8)
```

The identity follows on monomials and is formal. Restoring before $L$ could destroy powers contributed by different paths. Without multilinearity of $B$, (8) can itself fail, as for $`A=x_2`$ and $`B=x_1^{64}`$. This is a limitation of the reduction.

## Cost and quantifiers

All three constructions give an inequality of the form

```math
 C(\text{desired output})\le M^c\big(1+C(\text{one new representative})\big)
```

for an absolute $c$, using a new base at most $`M^c`$ after increasing $c$. The new parameter is at most a constant times the original. In the read-once question arbitrary strings of constants can be pruned to $`O(N)`$ gates by composing unary affine maps between the variable-bearing branches, as in the pinned proof. Hence the second row implies the third. Equations (1)–(5) give the third to first implication and (6)–(8) give the first to second.

For any fixed parameter threshold the cases below it already cost polynomial size in the new base. For general sources enumerate all squarefree supports up to the threshold, using their true coefficients as constants. For the two-factor cases use (8). Zero products and degree-zero factors are immediate. For larger parameters apply the assumed bound with the exponent coefficient divided by more than the product of the base and parameter expansion constants. The fixed polynomial overhead is absorbed as the original parameter grows. This proves the uniform comparison, including instances where the smaller degree drops. The quantitative version follows by the same argument since $`u/\sqrt{\log(2+u)}`$ is increasing and stable up to constants under constant rescaling.

## Verification and replay

* [Markers.lean](Markers.lean) proves the expanded finite-sum identity (1), the support selected by (2), and the pointer count in (5) once the receiving options have been selected. The proofs work over a commutative coefficient ring. The three printed dependencies are `propext`, `Classical.choice` and `Quot.sound`. They do not formalize the DAG constructions, slot reconstruction, gate bounds or graph inputs.
* [markers.py](markers.py) tests the unlabelled selections through five leaves. It accepts $1,1,2,5,14$ respectively, including $14$ of $2560$ at the last size. Nine labelled examples include a sole root, an empty choice, two identical ports, different orders, shared parents and a three-leaf cube with $40960$ selections. The script checks literal reads and compares with truth-table inversion, fully multiplying out the smaller cases. It also checks the shift rule against $115$ further small DAGs, a power of $64$ by its known support, and two degree-$`2^{120}`$ terms canceling by Frobenius. Truncating a surviving large power fails as expected.
* [reverse.py](reverse.py) checks (7) and restoration against direct support reduction on $18$ cases including $k=1$ and $`\deg B=8`$. The adverse nonmultilinear example leaves degree $65$.

Run from the repository root with Lean 4.19.0 and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree
python3 -B "$d/markers.py"
python3 -B "$d/reverse.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/Markers.lean"
```
