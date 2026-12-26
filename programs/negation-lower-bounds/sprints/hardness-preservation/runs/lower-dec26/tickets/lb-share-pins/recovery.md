# What named pins recover about the ballots of K3

**Candidate reconstruction for transfer.** Suppose an increasing control agrees with K3 in its number of positives at **each** weight of the remaining inputs after fixing **each** named input to **each** of zero and one. The following conclusions hold at all sufficiently large fixed K3 lengths.

1. Every ignored input stays ignored, and every essential input stays essential.
2. Suppose all edge bits enter the function through a single Boolean value of those bits. This value, oriented increasingly, must have exactly the HALF-CLIQUE weight counts and all its own named pins. The control may otherwise use an arbitrary function of the tree bits and this value. Even the profiles with that value forced to zero and to one are determined.
3. Under the same assumption, any original tree subtree whose input set still enters through a single Boolean value must retain its full local profile and all local pins. This includes one individual Harnik–Raz seed. The other parts of the tree may be reorganized freely.

These are **functional** assumptions. A block $S$ enters through one value if every nonconstant section obtained by fixing all outside inputs is the same function on $S$. This is equivalent here to factoring through any one bit on $S$. A bit and its complement cannot both be increasing and nonconstant. A circuit for such a function can share, recompute or mix signals arbitrarily. The conclusion does not require seeing any prescribed wire in the circuit. Conversely the pins alone need not force such a factorization.

## The observations

Write $M(p)$ for the mean of a Boolean function on independent bits of common bias $p$. Its layer counts $`a_k`$ give
```math
M(p)=\sum_{k=0}^n a_k p^k(1-p)^{n-k}.
```
A polynomial identity here is equivalent to equality of all counts for fixed input length. Divide by $`(1-p)^n`$ and compare powers of $`p/(1-p)`$. For input $i$ let $`M_{i,b}`$ be the conditional polynomial after fixing it to $b$, using the remaining bits. Define
```math
I_i=M_{i,1}-M_{i,0},\qquad
G_S=\sum_{i\in S}I_i,\qquad M'=\sum_i I_i. \qquad (1)
```
The last identity follows by differentiating the multilinear expectation on the diagonal. Since $`M=M_{i,0}+p I_i`$, the observations are equivalent to $M$ and all $`I_i`$. For increasing functions $`I_i`$ counts pivotality in probability. It vanishes at one interior bias exactly when input $i$ is ignored. This proves the first claim, including the removal of padding before doing any degree counts.

Let $P$ be the mean of a proposed increasing nonconstant ballot on $S$. Let $U$ be the outer mean with the ballot forced to zero and $V$ the change when forced to one. With $`G=G_S`$, independence and the chain rule give
```math
M=U+PV,\qquad G=P'V,\qquad I_i=V I_i^{\mathrm{local}}\quad(i\in S). \qquad (2)
```
This also follows by conditioning on the outside assignment. At each assignment the function on $S$ is zero, one or the ballot. The same multiplier applies to **all** local pins. For an essential block $V$ is nonzero. Once $P$ is recovered, recover $`V=G/P'`$, $`U=M-PV`$ and the local derivatives by exact polynomial division. Together with the known lengths this gives all claimed counts.

## An inverse for a diagonal mean and one group derivative

Let $`D=\deg M\ge1`$ and $`\deg G\lt D`$. For any trial polynomial $X$ put
```math
R(X)=M X'-G X.
```
**Lemma.** There is at most one $P$ with $`P(0)=0`$, $`P(1)=1`$ and $`\deg R(P)\lt D`$. If such a $P$ has degree $d$, then any other normalized ballot $Q$ satisfying (2) with the same $`M,G`$ and its own $`\deg U\le D-d`$ must equal $P$. Use degree minus infinity for zero.

Indeed, for a nonconstant trial $X$ of degree $e$, the coefficient at $`D+e-1`$ in $`R(X)`$ is
```math
[\,p^e\,]X\ \big(e[\,p^D\,]M-[\,p^{D-1}\,]G\big). \qquad (3)
```
Consequently any nonconstant solution to the degree drop has the same degree. If two solutions exist, a linear combination cancelling their highest terms again has the degree drop, so it is constant. Values at zero and one force equality. To see the second assertion, note that $`R(Q)=UQ'`$. As $`\deg U\lt D`$, (3) already vanishes and forces $`\deg Q=d`$. Now the stronger bound on $U$ gives $`\deg R(Q)\lt D`$ and the first assertion applies.

This gives an explicit triangular inverse. Read $d$ from (3), set the top coefficient to one temporarily, and determine the coefficients at $`i=d-1,\dots,1`$ in descending order by cancelling coefficient $`D+i-1`$ of the residual. Its multiplier on the next unknown is $`(i-d)[p^D]M`$, always nonzero. Set the constant to zero and normalize at one. No orientation or shape of a matching circuit is used.

For example, consider any disjoint-input composition whose multilinear outer polynomial has a nonzero coefficient on the product of **all** its arguments. If the inputs are nonconstant increasing ballots, the total degree of the diagonal mean is the sum of their mean degrees. All other products have lower degree. Blanking any argument drops at least its degree. Thus (2) gives the lemma's degree drop for every ballot. This proves recovery even between two different such outer functions on the same partition, since both candidate means solve the same residual test. The argument can be iterated down a named hierarchy by recovering the child pins at each step.

## Why one graph bit suffices even with a redesigned context

Use [Kardeş v1, pp. 4 and 6–7, equations (1) and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) and the [fixed seed and padding convention](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md). Write
```math
w=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom{w}{2},\quad k=\lceil w/2\rceil,
\quad j=\lfloor\log_2(Q/m)\rfloor,\quad r=2m(2^j-1),
```
where $m$ is the least prime at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$. Here $r$ counts **just tree coordinates**. Each $`T_0`$ is the specified seed on $m$ inputs. Each $`T_i`$ takes majority of two disjoint $`T_{i-1}`$ copies and a fresh seed. K3 takes majority of two $`T_{j-1}`$ copies and the $k$-clique test on $Q$ graph bits. The rest is padding.

A seed has degree exactly $m$ in the biased mean. Adding a constant to the defining polynomial translates its set of values and therefore acts cyclically on the input positions. A nonempty proper subset has orbit size the prime $m$, so every intermediate positive count is divisible by $m$. The zero input loses and the all-ones input wins, using the identity polynomial for the stated large parameters. Thus the coefficient of $`p^m`$ is one modulo $m$. In particular the seed degree calculation uses no monotone hardness conjecture.

The disjoint majority polynomial is $`ab+ac+bc-2abc`$. All children are nonconstant, so the previous product argument makes every subtree mean full degree in its tree inputs. Write $C$ for the HALF-CLIQUE mean and $`c=\deg C\ge1`$. It follows that
```math
D=r+c,\qquad \deg G_Z=D-1,\qquad \deg R(C)\lt D, \qquad (4)
```
where $Z$ is the graph block. Indeed blanking the graph leaves at most $r$ inputs, and its multiplier has degree $r$. For any proposed control using one graph ballot, its own $U$ has degree at most $`r=D-c`$. Apply the second part of the lemma. This needs **no assertion** that the top graph coefficient at degree $Q$ is nonzero. It also determines the profiles of the tree function with graph ballot zero and one (respectively AND and OR of the original two branches in profile).

For any original subtree input set $S$ of size $s$, blanking that subtree in K3 leaves degree at most $`r-s+c=D-s`$, and its multiplier has exactly this degree by the same product argument. Thus the original subtree mean satisfies the residual test with degree $s$. If $S$ also has a single ballot in the control, fix its bits to zero. The result still factors through the already recovered graph ballot. Its mean has degree at most $`r-s+c`$ by conditioning on that bit. The lemma again applies. In particular the new context need not itself be a majority tree.

## Consequences and boundaries

**Threshold replacements fail.** The recovered graph ballot cannot even be a linear threshold with different coefficients allowed on each layer. On the first nonempty layer, at $`e=\binom{k}{2}`$ edges, the original ones are exactly the $`\binom{w}{k}`$ clique edge sets. Both colors occur and the incidence count of each edge among the ones is equal by symmetry. By the pins this remains true of the new ones. Their centroid and that of the zeros are both the uniform vector of coordinate $`e/Q`$. A strict separation of the finite sets is impossible. The same reasoning excludes a final colex segment on that layer, in any coordinate order.

**A graph ballot invariant under homomorphisms is exact.** Require acceptance to be preserved by adjacency-preserving vertex maps between graphs on these $w$ vertices. Any accepted graph on the first nonempty layer has chromatic number at least $k$. Otherwise a coloring maps it to a smaller clique with isolated vertices, forbidden by the profile. A vertex-minimal subgraph of chromatic number at least $k$ has minimum degree at least $`k-1`$ (delete a vertex, then extend a coloring). It has at least $k$ vertices, so equality of the total edge count to $e$ forces a $k$-clique. All such cliques must be accepted, and monotonicity and the rest of the profile force exact agreement on **all** words. Fixing outside bits at any nonconstant section therefore gives the actual HC restriction of the control.

**The pins do not reconstruct the labeling or force the tree.** An arbitrary permutation of graph edge positions preserves the named pins by transitivity. Swapping an edge of a $k$-clique with an edge outside its vertex set changes the answer on that clique when the root branches disagree. For a separate example swap just the two local seed blocks at the tops of the two $`T_{j-1}`$ branches. Paired coordinates have equal pins by whole-branch symmetry, so this also preserves every pin. In the original left branch write $`A,B`$ for the two recursive child values and $h$ for its local seed. Set the graph to zero and the original right local seed to one. With the right recursive children both one, the new output on the original left inputs is $`A\lor B`$. With those children opposite, it is $`h\land(A\lor B)`$. The two distinct nonconstant sections preclude even an abstract one-bit factorization of that branch. These examples preserve the original circuit costs under a wire permutation.

**The degree condition matters.** Use four data bits $`a,b,c,d`$ and three selector bits $`u,v,w`$. At selector $100$ return $`a\land b`$, at $011$ return $`c\lor d`$, elsewhere return $`u\land(v\lor w)`$. The two special settings are incomparable, with strict predecessors rejected and strict successors accepted. The four data pivotal polynomials are all $`p^2(1-p)^2`$. Swapping the two pairs therefore preserves every named pin, yet the first pair enters through AND in one function and OR in the other. Here $`M=2p^2+2p^3-5p^4+2p^5`$. Blanking the first pair can leave degree five, and the inferred ratio of top coefficients in (3) is one instead of the ballot degree two.

## Checks and related work

[Recover.lean](Recover.lean) proves `factor`, `top`, `recover` and `moduleRecovery` over rational polynomials. For zero it uses mathlib's natural degree zero, which suffices with positive $D$ and positive ballot degrees. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The chain rule, input allocation, symmetry, identification of the degrees and applications are hand arguments.

[profiles.py](profiles.py) converts exact counts and inverts by the high coefficients. It checks all 1,494 cases meeting the degree sum among four-bit nonconstant increasing ballots and three-bit nonconstant increasing outer functions on the ballot and two other bits. In 612 cases the ballot degree is below four. A ten-bit two-branch example with a four-variable degree-three graph placeholder changes 128 words after a swap, with six distinct nonconstant left sections instead of one. The script also verifies monotonicity and all pins for the seven-bit counterexample.

Compare [Marichal, Mathonet and Spizzichino, Theorem 2 and Corollary 4](https://arxiv.org/pdf/1208.5658#page=6) on forward composition of module signatures, and [Marichal, p. 3 and Algorithm 2](https://arxiv.org/pdf/1403.2247#page=3) on diagonal partials and computation of subsignatures from a bivariate polynomial. Here one common bias and the sum of the named derivatives suffice for an inverse under the degree condition. This recovers layer counts, with no priority claim for the inverse or for the earlier reliability identities.

Run from the repository root using the sibling math checkout.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins"
python3 -B "$ev/profiles.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/Recover.lean"
)
```
