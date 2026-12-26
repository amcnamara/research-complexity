# CHECK of the switched count chain

**Confirmed for the stated input and costs.** For each $`n\ge 2^{24}`$, set $`D=\lfloor n/(64\cdot4097)\rfloor`$ and $`q=\lfloor D/8\rfloor`$. On one explicit unsatisfiable CNF with all its wires available to the proof, I obtain

```math
2^{q/2}\le L_{\mathbb R}\le L_{\mathbb Z}\le O(n\log n\,2^n).
```

Here mass charges the absolute coefficients in one finite pointwise identity on the whole input cube. Each term is the indicator of a clause violation, optionally refined by fixing any further input bits in either polarity. Collapse repeats, discard conflicts and sum coincident coefficients, retaining a legal source. There are finitely many possible cubes. A feasible integer list below bounds the search for either minimum in a compact ball. The lower argument allows arbitrary real precision, degree and support, exact equality and no extra variables.

## Record and exposure

I checked [ge-unary-sparse-cost, result (1)](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/result.md) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. The [slice](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md) and [transfer](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/transfer.md) files agree with the cited revisions `225ec90248080657951072f4737a76a0d2d15358` and `53d980c6d62e991edf32a5d1515cb1360507409f`. I also checked [count (2)–(3)](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/count.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724`. The default pin fixes the source directory. This verdict covers the displayed claim, its dependencies and the costs of this construction only. Digit ceilings and other transformations are outside the review.

I froze the adverse test and exposure before looking at this proof. Earlier reviews covered related count, parity, sign, matching and bounded occurrence arguments, including a prior finite sign correction. This is a returning reviewer with a new statement. I attacked possible bottlenecks, repeated activity names, observations of internal wires, arbitrary wide extensions and losses at the first rounding thresholds. My checks include a different formula for the kernel, an adversarial choice at a switch, a fixed basis estimate and a discrete interpolation bound. The result record preserves the full freeze.

## Follow one unit on this very input

Write $`M=2^{\lceil\log_2(8n)\rceil}`$ and $`m=\log_2 M`$. Use $`2n`$ new bits per layer with sum $`C_i`$, and set $`C_0=n+1`$. Send $n$ ones and the preceding layer through $512$ successive Beneš networks per main link. Compare the last word to two copies of each new bit in the target word. At the terminal link send the last layer and compare to $n$ ones. Pad with zeros throughout. Each of the $`2m-1`$ rows of each network has $M$ fresh output bits, with fixed wiring between rows. Only these bits and the activities are raw variables. There is no input for a switch setting.

Charge each bad local pattern its incoming sum less its outgoing sum. At comparisons use wire less target. Complete assignments contribute exactly this difference, including both signs of two. Each interior wire cancels in its link even for completely illegal row transitions. Each repeated activity subtracts twice in its incoming link and enters once with twice the coefficient in its outgoing link. Thus the sum is

```math
\sum_{i=1}^n2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n)
=(n+1)+n(2^n-1)-2^n n=1.
```

Use two private bits per raw variable, decode by XOR and take every preimage of every forbidden pattern at unchanged coefficient. These preimages partition its event. This proves unsatisfiability and gives the upper list on every assignment.

* A full switch has eight bad patterns of absolute difference one and two of difference two. Each has sixteen preimages, giving 160 clauses of width eight and mass 192 before weighting. Fixing constants can only reduce these counts. A comparison gives at most eight clauses. A lifted wire bit occurs at two switches or at a switch and comparison, hence at most 320 times. A lifted activity bit occurs at one switch and two comparisons, hence at most 176 times.
* There are $`2(2n^2+(n+1)512 M(2m-1))`$ inputs. Each switch has its own two fresh outputs. Two gates at different depths have different newest names, and comparisons use a single final wire. The interior full switches alone give $`\Theta(n^2\log n)`$ distinct clauses and proof terms, also the upper order. Summing the weighted link budgets gives the upper mass above. A terminal full switch attains the maximum $`2^{n+1}`$. Fixed index input length is separately $`\Theta(n^2\log^2 n)`$ bits.
* For formal twins successively replace each barred factor using $`\bar x=(1-x)+(x+\bar x-1)`$, retaining the equation multiple and continuing on the complement part. For $h$ bars this gives at most $`2^h-1`$ expanded multipliers, with total degree including the equation at most eight. The residual is multilinear and identically one by Boolean uniqueness. Names and sources take $`O(\log n)`$ bits each, weights take $`O(n)`$, and at least half the links have weights needing $`\Omega(n)`$ bits. This list costs $`\Theta(n^3\log n)`$ bits with side terms. All wiring and tables can be generated in polynomial time. Any formal side multiples evaluate to zero in the lower test.

## Can an internal wire expose the endpoint?

Any permutation routes. Pair the inputs and outputs and join the pairs by the requested labels. Each vertex has degree two. Alternating the edges around each even cycle, including a double edge, gives two bijections for the recursive half networks. The base pair takes one switch. This rules out a missing matching for *any* two equal-weight words. Fix all cycle choices from the permutation alone. Each wire now copies a single coordinate. The choice of that coordinate may depend on the entire permutation.

Here is my reconstruction of the kernel used to price those observations. Write $`(z)_j`$ for falling products. On $M$ bits let $`E_z x_S=(z)_{|S|}/(M)_{|S|}`$ on squarefree monomials. This defines a normalized signed measure by expansion in point indicators and gives the uniform slice at integer populations in range.

Let $`\partial_j`$ sum coefficients on immediate supersets of a set of size $`j-1`$ and let $`U_{j-1}`$ be its adjoint. The two orders of adjoining and deleting a coordinate give the same off-diagonal entries and diagonal difference $`M-2j`$ for $`\partial_{j+1}U_j-U_{j-1}\partial_j`$. Taking quadratic forms proves injectivity of $`U_j`$ below the middle. Hence $`\ker\partial_j`$ has dimension $`h_j=\binom Mj-\binom M{j-1}`$ through the middle, with $`h_0=1`$.

For a kernel vector $v$ let $`p_v(x)=\sum_S v_S x_S`$. Its coefficient sums over supersets of any smaller set vanish by repeated deletion. Expand the moment of $`x_Sx_T`$ as a function of $`r=|S\cap T|`$ in the basis $`\binom ri`$. Only the term of order $j$ can survive for $`|T|\le j`$. At equality its coefficient is the alternating sum for $j$ prescribed ones and $j$ disjoint zeros by inclusion and exclusion. The polynomial identity extends from $`0,\ldots,M`$ by degree at most $`2j`$. Thus

```math
 E_z(p_v x_T)=0\quad (|T|\lt j),\qquad
 E_z(p_v x_T)=\alpha_j(z)v_T\quad (|T|=j),\qquad
 \alpha_j(z)=\frac{(z)_j(M-z)_j}{(M)_{2j}}.
```

A leading vector in the image of $`U_{j-1}`$ gives $`(|x|-j+1)p_w`$ on the cube for its preimage $w$. Subtract the harmonic part and reduce this expression by replacing $`|x|`$ by $z$ at each step. Indeed $`E_z((|x|-z)x_S)=0`$ for $`|S|\lt M`$ directly. Against a second polynomial of degree at most $d$ the discarded multipliers have degree at most $`2d-1`$. This gives a positive semidefinite Gram form through $`d\le\min(z,M-z)`$, even for real $z$, by the nonnegative factors above. Tensor products give the analogous bound in each independent layer separately.

For integer $`z\le M/2`$ write $`H_j`$ for these harmonic functions and $`V_a`$ for degrees through $a$, of dimension $`\binom M{\min(a,z)}`$. At $`a=z`$ they exhaust the slice. In coefficient space project both incidence vectors of contained $j$-sets onto the kernel and call their inner product $`B_j(x,y)`$. It is bounded by $`\binom Mj`$ on all Boolean words. The normalized projection kernel $`K_j=B_j/\alpha_j`$ has diagonal $`h_j`$ on the slice by symmetry and trace. The sum through $z$ is $`\binom Mz[x=y]`$. Off slice the mean after permuting just one word is zero for positive $j$ by the vanishing coefficient sums, and $`K_0=1`$ everywhere.

**Independent formula.** Average the coefficient outer product of $`\prod_{\ell=1}^j(x_{a_\ell}-x_{b_\ell})`$ over ordered disjoint pairs. The vector is harmonic by cancellation and has squared length $`2^j`$. Entries of the average depend only on intersection size, so the same binomial basis argument makes it scalar on the kernel. Its image lies there, hence it equals $`2^j/h_j`$ times the coefficient projection by trace. Count positions of types 11, 00, 10, 01 in $`(x,y)`$ by $`a,b,c,d`$. A contributing pair joins the first two types or the last two. The orientations cancel the factor $`2^j`$, giving

```math
 K_j(z;x,y)=\frac{h_j}{(z)_j(M-z)_j}
 \sum_{i=0}^j(-1)^{j-i}\binom ji(a)_i(b)_i(c)_{j-i}(d)_{j-i}.
```

## A mask chosen using the permutation

Use coordinate literals and signs $`1-2x`$ as tests. For integer $`0\le j\le z\le M/4`$ on the slice let $`T_i v(x)=\mathbb E_\pi f_{i,\pi}(x)v(\pi x)`$ in network $i$, with independent uniform permutations. Here $`f_{i,\pi}`$ is a product of $`k_i`$ tests and has degree at most $`k_i`$ and absolute value at most one. Allow $k$ total tests including any endpoint factors kept outside. For fixed endpoints $`x,y`$ let $`g_j`$ be the value of $`T_1\cdots T_{512}K_j(z;\cdot,y)`$ at $x$ times those endpoint factors. Multiplication raises degree by at most $`k_i`$ and the adjoint has the same bound since permutations preserve degrees. Starting at $`K_j(\cdot,y)`$, all components after any suffix of operators are between $`j-k`$ and $`j+k`$.

Take unit functions $u,v$ with $v$ supported in this band. The permutation average of $`v^\pi\otimes v^\pi`$, with $`v^\pi(x)=v(\pi x)`$, commutes with every permutation. Such matrices are constant on the $`z+1`$ intersection orbits. The $`z+1`$ independent harmonic projections therefore span them. Taking traces on each component bounds the average by $`H I`$, where $`H=\max_{\ell:v_\ell\ne0}1/h_\ell`$.

Expand the mask in a fixed orthonormal basis $`e_a`$ of $`V_{k_i}`$ with coefficients $`c_{\pi a}`$. Put $`d_{\pi a}=\langle v^\pi,u e_a\rangle`$. Since $`\sum_a c_{\pi a}^2\le1`$ and $`\sum_a e_a(x)^2=\dim V_{k_i}`$ by invariance, two applications of Cauchy give

```math
 |\langle u,T_i v\rangle|^2
 \le\sum_a\mathbb E_\pi d_{\pi a}^2
 \le H\sum_a\|u e_a\|^2=H\dim V_{k_i}
 \le 2\binom Mk\bigg/\binom M{j-k}
```

for $`j\ge\max(8,8k)`$, since $`h_\ell\ge\binom M\ell/2`$ through $z$. This allows correlation of each coefficient with the entire permutation. Put $`R=M/j\ge4`$. Each of the $`j-2k`$ ratios is at most $`4/(3R)`$, whose fourth power times $`R^3`$ is at most one. Since $`2\le R^{j/16}`$, each operator costs at most $`R^{-j/4}`$ in norm on these inputs. Initial norm and final evaluation together cost at most $`\binom M{j+k}\le(3R)^{9j/8}\le R^{9j/4}`$ using the constant diagonals. Thus $`|g_j|\le R^{9j/4-512j/4}\le R^{-125j}\le2^{-250j}`$.

The sum through $z$ is the conditional expectation given the final word by completeness and uniformity. This has magnitude at most one and vanishes on a forced final disagreement. For $`k\ge1`$ and $`8k\le L\le z`$ truncating to $`G_L=\sum_{j=0}^L g_j`$ costs at most $`2^{-250L}`$ in error by geometric summation.

## From matched words to one signed law

Take independent activity laws on $`2n`$ bits at $`c_i=n+2^{-i}`$. Fill all wires from independent uniform permutations as above. Multiply the weight once by the product over links of the kernel sums through $D$ on their final and target words. Use $`z_i=2n+2^{1-i}`$ on main links and $n$ at the terminal. The denominators stay positive. Each unobserved link averages to one for every fixed pair of words, even off slice. This normalizes the law. Assign tested activities to the incoming target via one copy. Now a forced final disagreement stays inside one link, while every switch violation is impossible on this support. Conditional on activities the observations contribute the product of the corresponding $`G_D`$.

Each $`g_j`$ has degree at most $`j+k`$ separately in each incident layer after multilinearization, even when target names repeat. The signed Gram estimate applies through $`D+q\le n-1`$. Use its seminorm $`\|F\|=(E F^2)^{1/2}`$ on those layers at their given parameters. For a main link with $`1\le k\le L/8`$ and $`L\le D`$, take $F$ equal to $`G_L`$ or $`g_L`$ and set

```math
 B(z)=(z)_L(M-z)_L,\qquad
 P(z)=E_{z-n,z/2}\big[(B(z)F(z))^2\big].
```

At $`z=z_i`$ the two moment parameters are the adjacent populations, with the left population equal to $`n+1`$ in the first link. The first link needs a fictitious left population on exactly $`n+1`$ bits in place of the initial ones. At $`z_1`$ they are deterministically one. The other $n$ ones stay fixed. All routes stay fixed as functions of permutations. After clearing, coefficient degree is at most $`2L`$. Squaring costs at most $`4L`$ in coefficients and $`2(L+k)`$ in moments per layer. Thus $`\deg P\le h=10L`$.

**Rounding and extrapolation.** Set $`A=4096`$, $`b=h/A`$, $`x_j=j+\lfloor j^2/b\rfloor`$. Use $`z=2n-2x_j`$ for $`0\le j\le h`$, distinct even integers between $`3n/2`$ and $`2n`$ since $`2x_h\le20n/64`$. Every supported list pair has the same weight $`z\le M/4`$ here. At a power of two the first physical parameter actually exceeds $`M/4`$. Only the nodes use the slice tail estimate.

I get the needed interpolation loss by twelve dyadic ranges. At $`-t=-2^{-i}`$ in grid coordinates the central Lagrange weight is $`\prod_{j=1}^h(1+t/x_j)\le e^b`$, since $`t\le1/2`$ and $`\sum_{j=1}^h1/x_j\le b\sum_{j=1}^h j^{-2}\le2b`$. For $`1\le a\le h`$ the weight relative to the central one has magnitude

```math
 \frac{t}{x_a+t}\prod_{1\le j\le h,\,j\ne a}\frac{x_j}{|x_j-x_a|}
 \le \frac{t}{x_a}\frac{2(h!)^2}{(h-a)!(h+a)!}
 \prod_{j=1}^h(1+b/j).
```

Indeed the linear term absorbs the rounding error so the gaps are at least $`|j^2-a^2|/b`$. Factor those differences to get the factorial ratio, at most two. Through $`l=\lfloor b\rfloor`$ the excess product is at most $`\binom{2l+1}l\le2^{3b}`$ (empty if $`l=0`$). For $`j\gt l`$ use twelve ranges. In each range $`u\lt j\le2u`$ for $`u=2^r b`$, $`0\le r\lt12`$, there are at most $`\lfloor u\rfloor+1`$ terms and each index is at least this large. The sum of reciprocals per range is at most one. They exhaust the remaining indices up to $`4096b=h`$. Thus

```math
 \sum_{a=0}^h|\ell_a(-t)|
 \le e^b(1+2b)2^{3b}e^{12b}
 \le 2^{27b}\le 2^{h/128},
```

using $`e\lt3`$ and $`3^5\lt2^8`$. Each paired factor of $B$ increases from the nodes to the physical point below $`M/2`$. Interpolation, division by $`B(z_i)^2`$ and a square root therefore cost at most $`2^{10L/256}`$ on the largest supported node value of $`|F|`$.

For $`1\le k\le q`$ interpolate $`G_{8k}`$ and then each remaining $`g_j`$ separately. By the triangle inequality,

```math
 \|G_D\|\le 2^{5k/16}(1+2^{-2000k})+\sum_{j=8k+1}^D2^{-249j}\le2^{k/2}.
```

The relative excess is below $`1/16`$ and $`(17/16)^8\lt2`$. On a forced disagreement take $`L=D`$ immediately. The node bound is then $`2^{-250D}`$, so the norm is at most $`2^{-249D}`$.

**Last displacement.** Hold the terminal kernel at $n$. On the actual $n$-slice the truncation error is at most $`2^{-250D}`$. On arbitrary words $`\alpha_j(n)\ge64^{-j}`$ through $D$ since the two numerator factors per step are at least $`n/2,M/2`$ and $`M\lt16n`$. Hence $`|G_D|\le(D+1)(64eM/D)^D\le2^{33D}`$ using $`n/D\lt2^{20}`$. The law at $`n+\delta`$, $`\delta=2^{-n}`$, interpolates the slice laws at $`0,\ldots,2n`$ exactly on each atom by degree. Its central weight is $`\prod_{a=1}^n(1-\delta^2/a^2)\in[0,1]`$. At $`s\ne n`$ the absolute ratio is

```math
 \frac{\delta}{|n+\delta-s|}\frac{\binom{2n}s}{\binom{2n}n}\le2\delta.
```

By normalization the sum of absolute atom changes is at most $`8n\delta`$. In the squared norm this costs at most $`8n\,2^{-n+66D}\le2^{-500D}`$, since $`566D\le n/2`$ and $`8n\le2^{n/2}`$. The square root adds at most another $`2^{-250D}`$ to the slice bound. This gives both norm estimates also at the terminal for $`k\ge1`$. When $`k=0`$ use exact normalization.

## Every legal extension under one functional

Split the link product into odd and even links, counting the terminal last. Each class has disjoint incident layers and hence degree at most $`D+q`$ in each. Cauchy in the tensor Gram form bounds the absolute joint expectation by the two norms. Within each norm the squared expectations factor. This handles arbitrarily concentrated observations and shared activities. With $`s\le q`$ distinct raw tests the bound is $`2^{s/2}`$ for sign or literal products, and $`2^{-249D+s/2}`$ for a violation refinement using the switch or comparison estimate.

Preserve every sign moment through $q$ and set the others to zero. Orthogonality of the Boolean characters defines a single signed measure of total mass one. A cube of width $s$ expands into $`2^s`$ characters each with absolute coefficient $`2^{-s}`$. Its value is unchanged through $q$ and at most $`2^{q/2}`$ in absolute value at any width. Draw each lifted pair independently and uniformly given its XOR. With $s$ complete pairs and $p$ additional single bits, the multiplier on the decoded cube is $`2^{-s-p}`$. A lifted clause violation includes a complete raw violation even at constant ports. Hence the absolute price of every legal lifted term is bounded by

```math
 \begin{cases}
 2^{-249D-s/2-p} & s\le q,\\[0pt]
 2^{q/2-s-p} & s\gt q
 \end{cases}
 \ \le\ 2^{-q/2-p}.
```

Apply this same normalized test to the full real identity and take absolute values. This proves the claimed lower bound after arbitrary collection. Integer lists are a subset of the real lists. The conclusion covers all replacements on this input, regardless of the number of helper literals or coefficient cancellation.

## Adverse tests and limits of verification

* [tables.py](tables.py) expands all twelve oriented local tables and checks their formal coefficients and all their values. For $`n=1`$ and one network per link, the chain has 164 lifted bits. Enumeration of each row transition and then all terminal words and activities checks the identity on every assignment by composition, including illegal transitions. No enumeration of all global words is needed. The compressed count at $`n=2^{24}`$ is 122210812672497156096 variables and 4888273755003357757436 clauses for the stated port ordering.
* [harmonic.py](harmonic.py) checks the paired formula by exact projection products and completeness. For eight wires of weight two take $`v=(x_0-x_1)(x_2-x_3)`$. Reverse the cycle at the last switch if observing the sign of output zero on its first incoming wire would give negative correlation of $v$ with its permuted copy, averaged over the slice for that permutation. The choice depends only on the permutation. A fixed output gives zero on degree two. The new rule switches in 8448 of 40320 cases, with squared Hilbert–Schmidt norm $`16/945`$ on that space. The largest absolute kernel contribution is $`10/9`$ after one network and still $`2431853/540225000`$ after five with one test apiece. This rules out exact cancellation as a shortcut. These toy degrees lie below the tail hypothesis.
* [endpoint.py](endpoint.py) uses an incoming wire selected according to the input label sent to output two. It counts compatible labels conditional on the final word. With $`M=8`$, $`n=L=2`$, Newton differences for cleared squared expectations agree with direct signed enumeration at five parameters for each left layer. Including a forced disagreement gives squared values $`6/125`$ at the first link and $`1244253061/55761592320`$ at the second, outside the production range. In a separate test a shared activity sign squared has value one where separate averaging gives $`1/16`$. This is why a product of adjacent means would fail.
* [stress.py](stress.py) checks thresholds, rounded Lagrange sums with upward rational rounding through degree 640 at selected degrees, terminal weights through size 17 and every one of $`3^{12}`$ lifted masks in a small signed example. Of 62568 legal masks the maximum absolute value is $`3/2048`$. The first production threshold gives $`(D,q)=(63,7)`$ and the change to $`(64,8)`$ is at $`n=16781312`$.
* [Observation.lean](Observation.lean) checks the fixed basis inequality given the unit, covariance, diagonal and mean bounds, then the single operator exponent from the ratio bound. Both print `propext`, `Classical.choice` and `Quot.sound`. The construction, harmonic and covariance inputs, transfer, composition and final lower bound are hand proofs. The finite tests isolate possible failure modes. I found no unmet mathematical premise for (1).

## Comparison and scope of the finding

The earlier [complete chain](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/result.md) uses cubic variable count. Here the common input has quadratic times logarithmic size in variables and clauses. The exponential lower bound retains a smaller leading constant. The unit expansion of a collected integer list costs exactly its mass. This supplies the obstruction in the specified ledger for [Göös et al., v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10). [Braulov, Filmus and Smal, v1, p. 3 and CGR+26](https://arxiv.org/pdf/2612.37676v1#page=3) already attribute the qualitative Signed versus Weighted Hitting separation to Cavalar, Göös, Riazanov, Sofronova and Sokolov via personal communication. Priority for the simultaneous quantitative bounds remains open.

For the harmonic inputs compare [Filmus v2, Theorems 3.1–3.2](https://arxiv.org/pdf/1406.0142v2#page=6) and [Filmus and Mossel v5, Theorem 6.1](https://arxiv.org/pdf/1507.02713v5#page=27). [Potechin and Zhang, ICALP 2024, Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=6) give the linear functional criterion for weakenings in their pigeonhole setting. I derived the signed slice estimate and the uniform price for this formula directly. I used the cycle argument above for routing. I could not verify the figures in the [Nassimi and Sahni scan](https://www.cise.ufl.edu/`sahni/papers/benesSetup.pdf).

After the freeze I compared the shared program and academic indexes and sampled citations and references under preprint and DOI identifiers where available. The local history index flagged stale vectors, full text search was interrupted, and the sources cover only part of the literature. They include the S2AG computer science snapshot of 2026-11-10 with citing years from 2020, Crossref to arXiv from 2026-07 and arXiv metadata through 2026-12-25. The latest preprint lacked an S2AG match. Unchecked editions and personal communications limit attribution. My recommendation is to record the checked quantitative claim separately from priority and from any proposed change of input.

## Replay from the repository root

Use Python 3.12 or newer, Node and the sibling math checkout with Lean 4.19.0 and the indicated Mathlib commit.

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen
for script in tables harmonic endpoint stress
do
  python3 -B "$d/$script.py"
done
node graph/github_math.cjs "$d/review.md"
root="$PWD"
work="$root/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/Observation.lean"
```
