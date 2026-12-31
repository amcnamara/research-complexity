# One compulsory payment across every silent set

**SILENT · [faces](../../../../../../OBLIGATIONS.md) · author adverse test.** The [unrestricted question](../../../../SPRINT.md) is open. Here is a counterexample to adding row charges even when a position is forced in **every** nonnegative split, the negative optimizers for distinct masks are disjoint, and preimages may be chosen afresh. The example has a strict failure on a further eligible price with one pair term.

## Scope of the counterexample

Use the tagged word $f(x)$, $`U_n`$, $`D=D_n`$, $`r=\lfloor\log_2 n\rfloor`$ and $`k=2^r`$ of the [brief](../../../../TRANSFER.md). Work for all sufficiently large $n$. A mask $T$ is an arbitrary set of $r$ silent labels. For each assignment $a$ outside $T$, give singleton $`i\notin T`$ price $`2a_i-1`$ and all other coordinates price zero. Denote this center by $w$ and the $k$ completions by $X$. Write $`F=\mathrm{conv}\{f(x):x\in X\}`$. Every $`x\in X`$ has a private indicator tag on $X$. Indeed each other word rules out fewer than $n$ primes by divisibility of the nonzero difference, and $`(k-1)(n-1)\lt n^2+1`$. Thus the masses in $F$ are unique and readable from tags alone.

The following properties coexist in **one fixed pair** with polynomially many inequalities, for any chosen real padding scale $`t\ge0`$.

1. For every such $T,a$ and every price $w+v$ with $`\|v\|_\infty\le 1/(64kD)`$ the full face identity holds, including ties and arbitrary perturbations of tags and products. In particular every mask is tested on an open set of prices on its visible singles and pairs.
2. At centers for distinct masks even the negative maximizing faces are disjoint. One positive inequality nevertheless pays the entire loss of the zero word against the other completions on **every** zero-prefix mask. Further, on at least $`(\lfloor n/r\rfloor-1)^r`$ masks with a fixed visible sentinel set to one, the same $k$ positive inequalities pay all $k$ individual losses, in a specified order. This family has size $`2^{\Theta((\log n)^2)}`$. One can also require a common silent label by sacrificing one factor.
3. An individual loss means the support slack after pricing one private tag of that completion at $`-\epsilon`$, $`0\lt\epsilon\le 1/(64kD)`$, in addition to $w$. The perturbed price has fewer winners. We use this slack to test directions **within** the center face, without imposing the sprint identity there. The stated payment holds for every exact nonnegative representation of this slack by the displayed positive lift rows, on the entire preimage of the center face. In particular it holds for fresh preimages above every translate by a center optimizer. No choice of a basic solution or common negative point is needed.

These are claims about a particular presentation of an outer body on a restricted test family. Redesign is allowed in the sprint. The example refutes a necessity on every such presentation and supplies an affordable presentation with overlap. It does not describe the minimizing presentation of any particular body.

## The colorings

Take a balanced partition $`h_0`$ of the labels into $r$ colors. A coloring is good for $T$ if it gives all $r$ colors there. There exists a family $`\mathcal H`$ of size

```math
 H=O\big(1+r^2(2e)^r(1+r\ln n)\big)
```

containing $`h_0`$ such that every mask has a good coloring, **only** $`h_0`$ is good for its own transversals, and every class in every coloring has at least three labels.

Indeed, any nontransversal misses a class of $`h_0`$ and meets another in at most one label, since $`r\ge3`$. For each pair of classes collapse both to color one, and color the remaining $m$ labels uniformly with prescribed balanced counts in all $r$ colors. For large $n$, $`m\ge3r`$. Every original transversal has a collision in every such coloring. If the pair contains zero or one label of a given mask, the chance of success on that mask is at least $`r!/(2r)^r\ge(2e)^{-r}`$. For zero labels sum over $r!$ distinct assignments, with each next required unused color having conditional probability at least $`\lfloor m/r\rfloor/m`$. For one label the bound is $`(r-1)!/(2r)^{r-1}`$, even larger. Taking $`\lceil(2e)^r(1+r\ln n)\rceil`$ independent samples per pair suffices by the union bound over at most $`n^r`$ masks. Fix the family before any tests. All later statements are deterministic and exact.

Write $`H_h(x)`$ for the vector of $r$ bit parities, one on each color of $h$. If $h$ is good then $`H_h`$ bijects the completions with the $k$ vectors $u$. Otherwise each nonempty fiber on $X$ contains at least two words, since flipping two silent labels of the same color preserves the parities.

## A signed moment test of polynomial size

We describe a polytope $P$ by a finite collection of word functions. Its variables are the values of a **linear functional** $L$ on their real span, with $L(1)=1$. All pointwise linear identities among listed functions are free equations. Its displayed output is $y=L(f)$ coordinate by coordinate. It need not be a probability law. We include the zero-word indicator $z=[x=0]$ and $`M_{h,u}=[H_h(x)=u]`$. The following mass rows are paid once.

```math
 L(z)\ge0,\qquad L(M_{h,u})-[u=0]L(z)\ge0\quad(h\in\mathcal H,\ u\in\{0,1\}^r).
 \qquad (1)
```

For each bit include the two rows $`p_{i,b}=L([x_i=b])\ge0`$. Use the following list of bit products $`g x_i`$, with $`|g|\le1`$ pointwise.

* Include $g=1$ for singles, and the first factor for each pair. Include the successive products for the zero-word indicator, so that the next prefix indicator is the preceding one minus its bit product.
* For prime $p$ include all prefix residue indicators $`g_{j,a}`$ on the first $j$ bits and all products $`g_{j-1,a}x_j`$. Suppress $p$ in the notation. With indices modulo $p$ the identity is

```math
 g_{j,a}=g_{j-1,a}-g_{j-1,a}x_j+g_{j-1,a-2^{j-1}}x_j .
```

  Include also $`g_{n,a}x_i`$ for every attached tag bit. There are $O(D)$ functions and bit products at this stage.

For each $`M=M_{h,u}`$ include the products of $M$ with these functions, including $z$ and the outputs. For every listed bit product impose

```math
 |L(Mg x_i)-bL(Mg)|\le8p_{i,1-b}\qquad (b=0,1).
 \qquad (2)
```

In addition write $`s_j=1-2x_j`$ and take the other labels of the color $c=h(i)$ in increasing order $`j_1,\ldots,j_\ell`$. Include $`A_d=Mg\prod_{v=1}^d s_{j_v}`$ starting at $`A_0=Mg`$. Impose

```math
 |L(A_d)-(1-2b)L(A_{d-1})|\le16p_{j_d,1-b}
 \qquad(1\le d\le\ell,\ b=0,1).
 \qquad (3)
```

The last function is $`A_\ell=(-1)^{u_c}Mg(1-2x_i)`$ pointwise. Finally bound every listed function value under $L$ between $-6$ and $6$. Use just the word functions above, each bounded by one in absolute value. The resulting lift is bounded, and evaluation at every word is feasible. At a deterministic word, each individual slack in (2) or (3) is positive **exactly** when its right side is positive. The left sides have absolute value at most one and two respectively at such evaluations.

There are $B=O(HknD)$ physical inequalities, counting both orientations of every absolute value and both bounds on each variable. In particular $`B=n^{O(1)}`$. No variables or rows for all words are needed. For instance a basis of the evaluation vectors specifies the allowed vector subspace, using at most the number of listed functions many vectors with entries in $`\{-1,0,1\}`$. Equality to a linear combination is free. This gives polynomial total bit length for an existential description even including equations. No efficient selection of a basis is assumed.

## Both inclusions, with the whole tag vector

Fix $T,a$ after $P$. Choose a good $h$ and let $x(u)$ be the corresponding completion of parity $u$. Put $`m_u=L(M_{h,u})`$. These are nonnegative and sum to one. Set $`\delta_i=p_{i,1-a_i}`$ off $T$, $`\delta=\sum_{i\notin T}\delta_i`$. For a listed multiplication by bit $i$ define $`d_i=\delta_i`$ if visible, and $`d_i=\sum_{j\ne i:\ h(j)=h(i)}\delta_j`$ if silent. Then $`\sum_i d_i=2\delta`$. We have

```math
 |L(Mg x_i)-x_i(u)L(Mg)|\le 8d_i . \qquad (4)
```

For visible bits this is (2). For a silent bit use (3) with all the prescribed signs. Errors add since each multiplier has absolute value one. The product of those signs is $`(-1)^{u_c}(1-2x_i(u))`$. Subtract the last-function identity and divide the resulting bound by two. This proves (4), without positivity of the mixed moments.

For each displayed coordinate except the attached products, and also for $z$, the absolute difference of its $M$-moment from $`m_u`$ times its value at $x(u)$ is at most $`16\sum_i d_i=32\delta`$. In detail, each single or pair costs at most $`8d_i`$ per factor. Every step for $z$ propagates the old error multiplied by zero or one, adding at most $`8d_i`$. At each residue step (4) leaves **one** predecessor selected by the prescribed bit and two errors of size at most $`8d_j`$. The initial indicators are constant. An attached product costs another $`8d_i`$, possibly reusing a bit, so for these coordinates the common bound is instead $`24\sum_i d_i=48\delta`$.

Summing over $u$ gives

```math
 y_*=\sum_u m_u f(x(u))\in F,\qquad
 \|y-y_*\|_\infty\le48k\delta,\qquad
 w\cdot(y_*-y)=\delta.
```

Thus for the stated perturbations $`(w+v)\cdot(y_*-y)\ge\delta/4`$. At $`\delta=0`$ the output already equals $`y_*`$. All of $F$ is present by evaluation and convexity. Consequently $`P^{w+v}=F^v=U_n^{w+v}`$, using $`F\subseteq U_n\subseteq P`$. The assertion includes the reverse inclusion at ties. At the center, **every** lifted point reads the true barycentric masses as $`m_u`$ by private tags. Its $L(z)$ likewise equals the actual zero-word mass by the preceding bounds. The proof need not identify all its other hidden moments.

## Optimizer changes and padding

In singleton coordinates only, add the zonotope $Z$ with independent intervals $[-1,1]$ in each direction $`e_i+e_j,e_i-e_j`$ for $`i\lt j`$. Use $`C=4\binom n2`$ inequalities. For distinct masks take one label silent only in the first and one silent only in the second. A choice of sign gives strictly opposite readings in the two prices. The maximizing faces of $Z$ are disjoint since **any** preimage of a maximizer must maximize every interval. This argument applies also with the stated perturbations. It does not require disjoint visible assignments or even consistent values on their intersection.

Start with $`R_0=P+Z,\ Q_0=Z`$. Apply the [positive-body padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at scale $t$:

```math
 R=(1+t)R_0,\qquad Q=Z+tR_0=tP+(1+t)Z.
```

Use direct products for both sums on the right, with the scale outside the positive product. The total count is at most $2B+2C$, or $B+2C$ at $t=0$. Scaling on the displayed outputs is free. For rational $t$ add its bit cost for each occurrence. No bit claim is made for arbitrary real $t$. Since exposed faces add and $P$ agrees with the target on the boxes, the complete identity holds there. This does not infer any identity at other prices. The negative faces remain disjoint across masks by the $Z$ component.

## Payment on the same physical inequality

Consider any nonnegative split of the positive support slack at the singly penalized price $`w'=w-\epsilon e`$ with $e$ a private indicator for a designated $`x\in X`$. This means equality on the lifted feasible set with a nonnegative combination of physical slacks. Equality multipliers contribute nothing. Such splits exist by ordinary linear programming duality at a maximizer, and a nonnegative constant would vanish at a maximizing point. The assertion also applies to a split restricted by the center face equation alone.

Take the deterministic lifted evaluations of all $X$, using the same arbitrary maximizing interval coordinates of $`Z^w`$. The tag price does not affect $Z$. The positive loss is $`(1+t)\epsilon`$ at $x$ and zero at all other words in $X$. Any position positive at $x$ and also positive elsewhere on this list must have multiplier zero. This removes the interval rows, all variable bounds, the bit rows, (2) and (3). Indeed a positive bit guard holds on the whole list or half of it, and $`k\ge4`$.

* If $a=0$ and $x=0$, all corrected parity rows vanish at zero. **Only** $`L(z)\ge0`$ can pay, for all $`\binom nr`$ masks.
* Fix one visible label at one, and use any $`h_0`$-transversal avoiding it. Here $z$ vanishes on the list. Every other coloring has at least two words at each occupied parity. **Only** the row of (1) for $`h_0,H_{h_0}(x)`$ can pay for $x$. Each parity occurs once. The independent choices of one label per class avoiding the sentinel give the claimed count.

In either case call this position $i$. Its slack is one at $x$ on the deterministic list, forcing its multiplier to be $`(1+t)\epsilon`$. No alternative nonnegative split can spread this payment. The same holds if one deletes inequalities while preserving the projected body and keeps the given equations, since any such split would extend by zeros. A replacement by other inequalities would require a new test.

For a general positive point on the original center face, the tags divided by $1+t$ determine the masses on $F$ uniquely. The slack at $i$ equals the mass of $x$ on **every** preimage, by (4) and the moment bounds. Its payment therefore equals the entire perturbed support loss there. In particular fix **any** $`q\in Q^w`$ and write $q=tp+(1+t)z'$ with $`p\in F,\ z'\in Z^w`$. Let $`\mu`$ be the mass of $x$ in $p$, arbitrary when $t=0$. At $f(y)+q$ for $`y\in X`$ the slack is

```math
 \frac{[y=x]+t\mu}{1+t}.
```

The difference in payments between $x$ and any other completion is $`\epsilon`$ for this translate. A new $q$ is allowed at each center. Even if translations also change between words, the formula for the whole loss is valid separately. One cannot subtract unrelated translation losses as if they were equal.

## Explicit failure on an eligible visible pair price

This outer example cannot answer all silent projections. On all word functions take the signed expectation relative to uniform bits with density

```math
 d(x)=1-2s_1s_2+s_1s_3.
```

It has mean one, absolute value at most four, $L(z)=0$ since $d(0)=0$, and $`p_{i,b}=1/2`$. Conditional on **any** of the color parity vectors, each of $`s_1s_2,s_1s_3`$ still has mean zero. Flip label one together with another label of its color outside the given pair to reverse that sign. Thus $`L(M_{h,u})=1/k`$. The left sides of (2),(3) are at most four and eight respectively by the pointwise bounds, and every variable bound holds. This signed point is feasible. Yet $`L(x_1x_2)=-1/4`$.

Choose any mask avoiding labels one and two. The score

```math
 -x_1x_2-\frac{1}{8n}\sum_{i\notin T} x_i
```

has unique best visible assignment zero and exactly $k$ winning words. The signed point has value $`1/4-(n-r)/(16n)\gt0`$, while the true maximum is zero. The displayed pair has $`h_R-h_Q=h_P`$ everywhere, so padding cannot fix this discrepancy. This failure pins the missing demand on **other prices for the same completions**. A single extra bound on negative products would exclude this point. The example does not rule out other obstructions or show that those bounds suffice.

## Attribution and checks

* The encoding and list separation come from [TRANSFER, Sections 1 and 4](../../../../TRANSFER.md) at revision `838e8edcaf69575fd5b0c04c9acc4dd84edf111e`, also the pin for all earlier checkout links here. [Eppstein, Goodrich and Hirschberg, conference version, pp. 89–90, Theorem 1](https://ics.uci.edu/~goodrich/pubs/C-107.pdf#page=4) use prime powers and residue classes. At $`2^n`$ items and $`k=\Theta(n)`$ defectives their test count bound gives $`O(n^4/\log n)`$ tests. Here the prescribed first $`n^2+1`$ primes and bit copies use $`D=O(n^5\log(n+1))`$ coordinates by the standard bound for the prime of given index. Neither number counts inequalities after cancellation. The private-tag argument above is elementary.
* [Maksimenko, 2013, English edition 2014](https://www.mathnet.ru/eng/fpm1501), [author version, Theorem 5 and Corollary 1](https://www.researchgate.net/publication/264204903_k-neighborly_faces_of_the_Boolean_quadric_polytopes), gives neighborly Boolean quadric faces, in particular the fixed-neighborliness superpolynomial vertex comparison. The quoted corollary with ambient label count $N$ requires the neighborliness parameter at most $`3\lfloor(\log_2 N)/2\rfloor`$. It cannot simply be applied at $`k=\Theta(n)`$ with $N$ polynomial in $n$. Existence of simplex faces would still leave the cost of the pair open.
* The coloring argument uses the familiar [Alon, Yuster and Zwick, Color-coding, March 1995 revision, p. 2](https://web.math.princeton.edu/~nalon/PDFS/col5.pdf#page=2) perfect family idea. Here all other colorings must fail on one particular transversal family. The signs, mass rows and mandatory payments are the present derivation. The [earlier common subspace example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/overlapping-bases/common.md) drops products. The [shared relation test](../../../../../price-of-reuse/runs/reuse-dec31/reports/2026-12-31-155734-hour-03.md) permits basis changes and includes an expensive forced representation. This example retains the full completion data and gives compulsory ordinary nonnegative payments at polynomial cost, with restricted centers. It does not establish a large lower bound for full projected lifts.
* Offline lexical and semantic searches covered simultaneous projection, shared inequalities, positive padding, Boolean neighborliness and perfect families. The local history index warned of staleness. Academic snapshots were S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv through 29 December 2026 and Crossref to arXiv of July 2026. Reference and citation checks for `cs/0505048` and `10.1137/050631847` matched the journal and preprint with missing local references. For `10.1007/s10958-014-2171-x` the local lookup lacked an S2 identifier and I did not identify a separate arXiv copy. No priority or independent review claim.

[Overlap.lean](Overlap.lean) proves accumulation of the guarded sign errors, (4) for the omitted bit given the endpoint identity, the compulsory multiplier from the support pattern, and the padded difference. Each `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`. The coloring, realization of the signs by the listed functions, moment propagation on residues, geometry, physical count and scope are hand arguments.

[replay.py](replay.py) checks one family of 577 colorings on all 10,626 masks at $n=24$, with 1,080 sentinel transversals and 16 payer positions. On six selected faces it checks the supports on deterministic completions, products and all 577 primes for 96 words in sparse form, and 1,536 rational padding differences. The signed density check uses the three relevant bits and parity cancellation for the rest. The support excess witness is $19/96$. These finite checks do not establish the general proofs.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-silent
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d/overlap.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Overlap.lean")
```
