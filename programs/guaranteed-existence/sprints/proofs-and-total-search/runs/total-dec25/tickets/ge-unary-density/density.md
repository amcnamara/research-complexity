# Small rational mass can intrinsically need many terms

**Obstruction to the two-list conversion.** At logarithmic degree on mixed-width CNFs, polynomial rational mass and a sparse binary integer proof do not guarantee **any** polynomial-support small-mass rational identity at that degree. The obstruction persists up to a degree factor tending to two. It also defeats nearest rounding on explicit inputs after the output cubes have been merged. The latter assertion concerns a procedure. The same CNFs have a polynomial unary proof at a higher degree. The general existence question with unrestricted degree stays open here.

## Statement and costs

Use the [same cost convention](../ge-unary-ratio/ceiling.md) as the two-list argument at `6204b221ac26a48b900125dae39ea18399075da9`. A column is a violated clause times any added literals. Charge the full number of fixed bits, with both signs of literals, all consistent refinements and arbitrary replacement supports. Collapse repetitions, delete contradictions and merge identical columns, keeping an eligible source. The identity is pointwise equality to one on the whole Boolean cube. Count mass as sum of absolute coefficients.

Take an integer $`h\ge 3`$ growing to infinity and set

```math
m=h^2,\quad n=2^m,\quad d=m+4h+1,\quad D=d+m-1,\quad
Q=\frac{\binom n h}{\binom D h}.
```

The explicit CNF has size polynomial in $n$ and at least $n$ variables. Since $`Q\ge(n/D)^h`$, the following statements for sufficiently large $h$ give a superpolynomial gap.

* At degree $d$ there is a polynomial-bit binary integer identity. At the same degree a rational identity has polynomial **mass**, using many tiny coefficients of polynomial bit length.
* Through degree $D$, every real identity of polynomial mass has at least $Q$ distinct terms. Indeed at least $Q$ terms on one side of the formula have coefficient magnitude at least $`2^{-2n}`$. The same bound holds if full-degree terms are paired by the top-monomial cancellation in [the earlier conversion](../ge-unary-ratio/ceiling.md), counting the resulting groups.
* Thus no polynomial unary proof exists through $D$. An explicit construction gives one at $d+m$, so this family has an exact first polynomial unary degree. Since $D/d$ tends to two, one cannot in general recover the missing rational support hypothesis by allowing any fixed degree factor below two.

We take a conjunction of two CNFs $A,B$ on disjoint variables. Either part by itself is inconsistent. On $A$ a delayed recurrence produces a small rational list missing the target by an exponentially small multiple of one leaf. On $B$ a long exact certificate can be scaled to repair this residual. The lower bound uses both parts, even against proofs mixing their variables.

## Part A. Delay before growth

Use $`T=n+n^2`$ stages. Each row $i$ has an incidence set $`S_i`$ of indices. The first two rows are $`I=\{u,a_0\}`$ and $`U=\{u\}`$. At stage $`0\le k\lt T`$ take three more rows, written in order,

```math
\{a_k,c_k\},\qquad \{b_k,c_k\},\qquad
\{a_k,b_k,a_{k+1}\}\cup\begin{cases}\{u\}&k\lt n,\\ \varnothing&k\ge n.\end{cases}
```

For $j$ let $`I_j=\{i:j\in S_i\}`$. Write $`Y_i`$ for the parity of a private word of $m$ bits at leaf $i$. Use the [addition gates and local identities](../ge-unary-ratio/family.md) from the revision above. The following details specify the instance and the properties needed from that proof.

* Each internal node is again an $m$-bit word. For children $P,Q'$ and output $R$, the intended output bits are the pairwise XORs, with four flags at each position recording the input pair. A faulty triple for an XOR or flag is guarded by one positive flag at each earlier position and a specified bit of a single node at every later position. Also include the joint flag patterns for two odd input words, with both values of two free pad bits listed. All these violations have width $m+2$.
* The addition error $P+Q'-R$ is a signed integer list of mass $`O(4^m)`$ at width $m+2$. The product $PQ'$ has a list of mass $`(m+1)4^m`$ on the same sources of width at most $2m+1$. Both are pointwise identities on arbitrary inputs and flags. They follow by replacing the actual bit indicators with sums of flags one position at a time. The remaining simultaneous carry is twice the joint odd event for the error and once for the product.
* Build a left-associated tree on all leaves with root $`R_*`$ and one for every $`I_j`$ with output $`Z_j`$. A singleton output is the leaf itself. Give all internal nodes and gate flags distinct variables. Include the root test $`1-R_*`$ and all exposed tests $`Z_j`$ by listing the proper parity words and both pad bits in all four ways. Add a separate gate on every pair of distinct leaves with no test on its output, to make the product lists available.
* Merge duplicated raw clauses. Give each remaining raw clause its **own** $d-m-2$ new bits and list every padding assignment. All $A$ clauses now have width $d$. Each padded group sums to its old indicator. For any previously refined term use all pads on its source. This adds the same $d-m-2$ to its width.

The total number of gates is $`O(T^2)`$, including the pair gates and the larger tree for $u$. A bound on clauses and total unweighted list mass for the errors and tests is $`O(T^2 4^m 2^{d-m-2})`$. The variable count is $`O(T^2(m+4^m d))`$, including the private pads. All estimates here are polynomial in $n$.

As before the test on the global root minus all its addition errors realizes $`K=1-\sum_iY_i`$. The test on $`Z_j`$ plus its tree errors realizes $`G_j=\sum_{i\in I_j}Y_i`$. With seed $`w_{a_0}=z`$ use

```math
w_u=1,\qquad w_{b_k}=w_{a_k},\quad w_{c_k}=1-w_{a_k},\quad
w_{a_{k+1}}=[k\ge n]-2w_{a_k}.
```

Every row sum is one except the initial sum $1+z$. Hence $`K+\sum_jw_jG_j=1+zY_I`$. Seed zero gives the required sparse integer witness on $A$ alone. Each weight has $O(T)$ bits including sign. Unmerged coefficients on local clauses need at most one further magnitude bit, and ordinary addition when merging costs at most the logarithm of the number of summands in extra bits.

Instead use $`\delta=1/(3(-2)^n)`$ as seed. At stage $n$ we have $`w_{a_n}=1/3`$, the fixed point for all remaining stages. The absolute weights are at most two, and denominators divide $`3\cdot 2^n`$. Thus this list has polynomial mass. The residual to subtract is exactly $`\delta Y_I`$.

## Part B. A dense selector identity

This is a cut encoding of the relativized pigeonhole principle. A cut of length $s$ has endpoints $`x_0=1,x_s=0`$ and free internal bits. Use the descent $`L_v=x_{v-1}(1-x_v)`$ and ascent $`J_v=(1-x_{v-1})x_v`$ at $`1\le v\le s`$. Simplify the endpoints and omit impossible patterns. Then $`\sum_v(L_v-J_v)=1`$ with no monotonicity assumption.

Take $h$ selector cuts of length $n$ with steps $`L_{iv},J_{iv}`$, and for each label $v$ a hole cut of length $h-1$ with steps $`L'_{vk},J'_{vk}`$. Include the following violations wherever the displayed indices exist.

```math
J_{iv},\qquad L_{iv}L_{jv}\ (i\lt j),\qquad
L_{iv}J'_{vk},\qquad
L_{iv}L_{jw}L'_{vk}L'_{wk}\ (i\lt j,\ v\ne w).
```

There are $O(hn)$ bits and $`O(h^3 n^2)`$ clauses of width at most eight. An exact signed identity of degree at most $4h$ is

```math
\prod_{i=1}^h
\left(\sum_{v=1}^n (L_{iv}-J_{iv})
                \sum_{k=1}^{h-1}(L'_{vk}-J'_{vk})\right)=1 .
```

Every surviving term extends a listed violation. A selector ascent suffices on its own. Otherwise repeated labels or a hole ascent suffice, and in the remaining case two of the $h$ distinct labels use the same one of $h-1$ holes. Expansion costs at most $`(4nh)^h`$ signed units before merging.

Multiply by $`-\delta Y_I`$ and add the approximate proof on $A$. These new terms have degree at most $m+4h=d-1$. Their combined mass is at most

```math
\frac{2^{m-1}(4nh)^h}{3\cdot 2^n}=o(1).
```

This proves the rational premise. The list may be printed deterministically in time polynomial in its unmerged length and $n$, without implying polynomial time in $n$ alone. Its numerators and denominators use $`O(n+h\log(nh))`$ bits apiece after merging. The dense input length is not the benchmark for polynomial unary size.

## A signed functional adapted to any short list

The next construction yields more than a support lower bound. It will also test the size of the multipliers before two input assignments are identified.

### Extract the last coordinate on A

On row $i$, draw the leaf words independently uniformly with $`Y_i=1`$ and all other leaf parities zero. Evaluate all gates and flags correctly, and fix all padding bits to zero. Every gate has disjoint child leaf sets, so there is no simultaneous carry. Only exposed tests with $`j\in S_i`$ can fire.

For a refinement of an exposed clause of $j$ through degree $D$, the expectation on the rows is a number in $[0,1]$ times the incidence column of $j$. Indeed any added bits of $A$ read at most $m-1$ positions besides pads. To swap two active rows, flip their two leaf bits at an untouched position. This preserves the entire exposed word of $j$ and all other queried positions, and bijects the two distributions. The argument applies to both positive and negative flag queries and includes the new pair gates. The proof of [`UnaryShares.equalRows`](../ge-unary-ratio/Shares.lean) formalizes this bijection.

For an arbitrary list of row values $f$ define a linear map by

```math
x_0=f_I-f_U,\qquad
x_{k+1}=f_{k,3}+f_{k,1}-f_{k,2}-[k\lt n]f_U-2x_k.
```

Apply this to the expected values and return $`x_T`$. Call the resulting signed measure $`\lambda`$. When $f$ consists of row sums of arbitrary weights, substitution gives $`x_k=w_{a_k}`$ at every stage. Thus every $A$ column through degree $D$ has absolute evaluation at most one. On the constant function and in total variation we have

```math
\lambda(1)=Z=\frac{1-(-2)^{n^2}}3,\qquad
\|\lambda\|_{\rm TV}\le 6\cdot 2^T.
```

For the first equality the first $n$ steps keep zero, then the update is $`1-2x_k`$. For the bound the initial norm is at most two and every step at most doubles the previous norm and adds four.

### Ignore any short list of selector terms

For any cube of width at most $D$, record the labels whose **hole bits** it reads. This set covers at most $`\binom D h`$ different $h$-subsets. Given fewer than $Q$ such sets, choose $h$ distinct labels whose set $H$ is contained in none of them. Fix the selector cuts to single descents selecting these labels bijectively. Set all hole cuts outside $H$ to descend at the first hole.

For each proper subset $J$ of $H$ use a uniform injection from $J$ into the $h-1$ holes. Give those labels single descents at the assigned holes, and the other labels the default first hole. Take the signed sum of these probability measures with sign $`(-1)^{h-1-|J|}`$. Call it $`\mu`$. Its total variation is at most $`2^h-1`$. On any proper subset $K'$ of selected labels the marginal is the uniform injection law on $K'$. Indeed pick one omitted label. Pair the terms with and without that label. They have opposite signs and identical marginals on $K'$ by restriction of uniform injections. The unpaired subset omitting just that one label contributes with positive sign. In particular $`\mu(1)=1`$.

Every chosen cube extending a $B$ violation has zero evaluation under this functional on its $B$ bits. It sees only a proper subset of the selected hole cuts. Under that marginal there are no ascents, selection collisions or hole collisions between selected labels. No assertion of a probability law injecting all $h$ labels is needed.

### Product bound

Use $`\Lambda=\lambda\otimes\mu`$, so $`\Lambda(1)=Z`$ and $`\|\Lambda\|_{\rm TV}\le V=6\cdot 2^{T+h}`$. Each $A$ source through degree $D$, including refinements into $B$, has absolute evaluation at most $`2^h`$. Each covered $B$ source has zero evaluation, even when it reads bits of $A$. The functional is chosen after the list is fixed.

Suppose the identity has fewer than $Q$ distinct $B$ terms with absolute weight at least $`\tau=2^{-2n}`$. Apply this construction to those terms. If there are $N$ variables then at most $`P=(1+2N)^D`$ distinct cubes occur. Even all the smaller terms together can contribute at most $`P\tau V`$, which is $`o(|Z|)`$ because $`\log_2 P=O(m^2)`$ whereas $`n=2^m`$. We get

```math
|Z|\le 2^h L + P\tau V,\qquad L\ge |Z|/2^{h+1}
```

for sufficiently large $h$, where $L$ is the mass of the identity. This proves the stated tradeoff even over the reals. For full-degree pivot pairs apply the same test to each retained group, using its variable set. Both members read the same hole labels. Charge a factor two in the small tail and in the bound per outside group. In particular at degree $d$ the $B$ groups are separate from the $A$ groups, since every $B$ source reads a bit of $B$ and a degree-$`d`$ $A$ source cannot. The group-count claim applies at degree $d$, or with a separately retained source for each member of a mixed group at a larger budget. In the latter case count a group as touching $B$ if either member has a $B$ source.

## Exact higher-degree escape

For each leaf $i$ choose any incident $j$. Use the pointwise identity

```math
Y_i=Y_i G_j-\sum_{\ell\in I_j\setminus\{i\}}Y_iY_\ell.
```

The first term uses at most $`2^{m-1}`$ odd words multiplying the degree-$`d`$ realization of $`G_j`$. Use the added pair gates for the subtracted products, at degree at most $2m+1+(d-m-2)=d+m-1$. Sum over the leaves and add $K$. This is a degree-$`d+m`$ integer identity of polynomial mass. For example, if $W$ is the total unweighted mass of the gate error, root, test and pair-product lists after padding, a bound is $`(1+(3T+2)(2^{m-1}+1))W`$. The indexed unit terms can be generated deterministically in polynomial time in $n$ from the construction, independently of the dense rational input.

Each printed term uses $`O((d+m)\log(2+N)+\log(2+M))`$ bits for literals and a source among $M$ clauses, plus its coefficient. For formal twin identities, Boolean side terms vanish on the distributions. For each upper bound convert barred literals one at a time by the complement axiom. The resulting unbarred multilinear equality is formal by uniqueness. As in [the previous proof](../ge-unary-ratio/ceiling.md), charge at most $`2^s`$ times the unmerged mass or coefficient bits at degree $s$ including side terms, with no degree increase. These factors are polynomial in $n$ here.

## Verification and provenance

[Density.lean](Density.lean) checks `recover`, `norm` and `target` for the recurrence using `propext` and `Quot.sound`. [density.py](density.py) checks the row extraction, actual cut-selector identities and the partial-injection functional with exact fractions. For three selectors and six labels it checks all 6,044 merged selector terms for source containment, and vanishing whenever the selected set is not covered. It also assembles the raw parity gates for smaller controls, using delay four and nine subsequent stages. The new private pads are summed symbolically, with their pivot behavior tested separately. The proof of the support count, resource estimates and the general constructions are hand arguments. Replay from this directory.

```sh
python3 -B density.py
file="$PWD/Density.lean"
old="$PWD/../ge-unary-ratio/Shares.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$old"
```

* [Atserias, Lauria and Nordström, Narrow Proofs May Be Maximally Long, v1, §3 and Lemmas 3.2 and 4.8](https://arxiv.org/pdf/1409.2731v1) supply the relativized pigeonhole comparison, random restriction principle and proper-subset injection distributions. Here the cut encoding, signed extension and interaction with the delayed recurrence are derived directly. The published [journal version](https://doi.org/10.1145/2898435) is indexed separately. No equality of theorem numbering across versions is assumed.
* The question is a restriction of [Göös et al., §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10). The unrestricted separation reported by [Braulov, Filmus and Smal, v1, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1) from a personal communication is not used. A short signed fractional description and polynomial coefficient mass are separate requirements.
* Searches used the shared index, semantic retrieval with lexical fallback for stale vectors, the offline academic graph and primary web texts. Terms included rational support, sparsification, relativized pigeonhole, Nullstellensatz, pigeon degree, coefficient size and narrow proofs. Citation searches included the preprint and published records and the earlier [benchmark comparison](../ge-unary-ratio/ceiling.md). The snapshot includes S2AG CS through 2026-11-10 and arXiv metadata updates through 2026-12-25. Coverage of recent work and historical references is partial. Priority is unresolved.
