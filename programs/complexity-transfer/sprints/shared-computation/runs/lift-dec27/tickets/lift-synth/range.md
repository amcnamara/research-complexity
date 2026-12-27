# A graduated width lower bound for triangle DAGs

The full [Lovett–Meka–Mertz–Pitassi–Zhang paper, §§6–7](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=20) (LMMPZ, October 14, 2021) treats graduated rectangle lifting. Its §7.3 leaves out the corresponding triangle estimate. Here is a direct synthesis of their localized range idea with score ordering as in [de Rezende and Vinyals, §2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6). It bypasses two problems in the full comparison text detailed below. The only external input to the proof is a published spread lemma. Hand proof, review and priority open.

## Statement for GADGET

Let $S$ be a total search relation on $`n\ge1`$ Boolean letters. Suppose every invalid answer at any word can be certified invalid by fixing at most $`h\ge1`$ bits of that word. Take $h=1$ for clause search since one true literal suffices, irrespective of arity. For arbitrary relations take $h=n$. Let $w$ be the minimum possible maximum codimension in a subcube DAG solving $S$.

Lift with $`m\ge2`$ addresses per coordinate. A triangle has the form $`a(x)\lt b(y)`$ for separate real scores. Every rectangle is a triangle. All DAGs here have a full root, binary covers allowing overlap and enlargement, and one output valid throughout each sink. Count all $s$ vertices of a triangle DAG solving the lift including sinks, with arbitrary reuse.

For an absolute constant $C$, every integer $`1\le t\le w`$ gives

```math
s \ge \left(\frac{m}{C\left(t\log_2 m+\log_2(2h)\right)}\right)^t . \qquad (1)
```

At $`m=\lceil(\log_2 n)^3\rceil`$ and $`w=\Theta(n)`$ take $`t=\lfloor c m/\log_2 m\rfloor`$ for a sufficiently small absolute $`c\gt0`$. The base is at least two for large $n$, giving $`\log_2 s=\Omega((\log n)^3/\log\log n)`$ even with $h=n$. For $`w=\Theta(\log n)`$ take $t=w$ to obtain $`\log_2 s=\Omega(w\log m)`$. This proof tunes the simulation directly. It does not need a restriction argument. Fixed $m$ allows only bounded $t$ with a useful base. See the [degree comparison](degree.md) for stronger rectangle results on specific sources.

## Proof

Write $`X=[m]^n`$, $`Y=(\{0,1\}^m)^n`$. Densities refer to the entire corresponding side. Call a nonempty row set $R$-spread off $J$ if under its uniform law fixing any $k$ distinct coordinates outside $J$ to specified addresses has probability at most $`R^{-k}`$. A subset retaining at least half the rows is $(R/2)$-spread off $J$ by the factor-two loss for $`k\ge1`$.

### One query set per row

[CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7) at inclusion probability $1/2$ supplies an absolute $K$ with the following property. Take a uniform family of distinct sets of size at most $`L\ge2`$ with $`\Pr[T\subseteq F]\le R^{-|T|}`$ for each specified set $T$. A random independent half-set contains a member with probability at least $`1-\epsilon`$ if $`0\lt\epsilon\le1/2`$ and $`R\ge K\log_2(L/\epsilon)`$.

Let $A$ be $R$-spread off $J$ and $`B\subseteq Y`$ have density greater than $`\epsilon`$. For each $`x\in A`$ choose one set $`D_x`$ outside $J$ of size at most $L-1$. Under the same numerical condition there is a row $x$ for which $`(y_i[x_i])_{i\in D_x}`$ attains **every** Boolean pattern as $y$ ranges over $B$.

Indeed, otherwise each row has a missing pattern. The corresponding cylinders in table space are disjoint from $B$. Requiring all specified cells to equal one instead can only shrink their union. Fix all other cells and count the two possible values of a single cell. If a cylinder ignoring the cell already applies, both work. Otherwise all applicable demands on that cell coalesce to at most one value. Iterate.

The cell sets $`\{(i,x_i):i\in D_x\}`$ might repeat. Make $`\lceil R\rceil`$ copies per row, adjoining one new private element per copy. Under the uniform law on this distinct family the real cells satisfy the spread bound by dropping the requirement $`i\in D_x`$. Incompatible specifications have zero probability. One specified private element together with $k$ real cells has probability zero or $`1/(|A|\lceil R\rceil)\le R^{-k-1}`$, since in the latter case those real cells occur with probability at least $`1/|A|`$ and at most $`R^{-k}`$. Two private elements cannot occur together. The spread lemma applies. Dropping the private demand can only increase the probability of containing a set. Thus the original union has density at least $`1-\epsilon`$, a contradiction.

### Delete exceptional strips once per vertex

Put $`\eta=m^{-4t}`$, $`L=1+\max(t,h)`$ and $`r=4\max(1,K\log_2(4L/\eta))`$. Assume for contradiction $`s\lt(m/(2r))^t`$, so $`m\gt2r`$. Process vertices with children earlier than parents. Start with all rows and columns live. Let $`X_v,Y_v`$ be the live sets immediately **before** vertex $v$, with scores $`a_v,b_v`$.

Start with residual rows $`U=X_v`$. While $`|U|\gt(r/m)^t|X|`$, choose a largest coordinate set $I$ with a pattern $`\alpha`$ of probability at least $`r^{-|I|}`$ under uniform $U$, allowing the empty set. Let $F$ be this fiber. Then $`|I|\lt t`$, since

```math
|U|r^{-|I|}\le |F|\le m^{n-|I|}\quad\Longrightarrow\quad |U|\le (r/m)^{|I|}|X|.
```

Maximality makes $F$ $r$-spread off $I$, since any violation would give a larger admissible choice. Order $F$ by increasing $`a_v`$. Store its first $`\lceil |F|/2\rceil`$ rows as support $`A_F`$ and assign its last $`\lceil |F|/2\rceil`$ rows to this group, removing only the assigned rows from $U$. The halves may share the median. The support is $(r/2)$-spread off $I$. For each assigned row $x$ every support score is at most $`a_v(x)`$. Each step assigns more than $`|X|r/(2m^t)`$ rows by the stopping threshold and $`|I|\le t-1`$, so there are at most $`m^t`$ groups. Delete only the final residual $U$ from the live rows.

For each group and $`\beta\in\{0,1\}^I`$, consider for its assigned rows $x$ the sets

```math
B(x,\beta)=\{y\in Y_v: a_v(x)\lt b_v(y),\quad y_i[\alpha_i]=\beta_i\ \text{for all } i\in I\}.
```

For fixed group and $`\beta`$ these sets are nested, hence the union of those of density at most $`\eta`$ has density at most $`\eta`$. Delete all such unions from the live columns. Per vertex the column loss is at most $`m^t 2^{t-1}\eta\le m^{-2t}`$ and row loss at most $`(r/m)^t`$. Thus more than half of each side survives all vertices since $`s\lt(m/(2r))^t`$.

For any pair $(x,y)$ still live **after** $v$ and in its triangle, the assigned group of $x$ fixes $`I,\alpha`$ independently of $y$. With $`\beta_i=y_i[\alpha_i]`$, the rectangle $`A_F\times B(x,\beta)`$ is in the triangle by score ordering. Its columns have density greater than $`\eta`$ and all pairs give $`\beta`$ on $I$. Its rows and columns need only be live **before** $v$. The support need not contain $x$.

### Simulate with width below the threshold

A state at $v$ consists of a rectangle $`A\times B`$ in its triangle with $`A\subseteq X_v`$, $`B\subseteq Y_v`$, and a decoded restriction $`\rho`$ on $`|J|\lt t`$ bits valid throughout the rectangle. Require $A$ to be $(r/2)$-spread off $J$ and $B$ to have density greater than $`\eta`$. At the root use the final live sets and $`J=\varnothing`$. More than half the rows remain and $`m\gt2r`$.

At a sink the output works on every extension of $`\rho`$. Otherwise take an invalidity certificate at such an extension. Its at most $h$ free bits can be realized in the state by the localized lemma with $R=r/4$ and $`\epsilon=\eta/4`$, contradicting the sink condition.

At an internal vertex one child triangle contains a subrectangle $`A'\times B'`$ retaining at least half of each side. Indeed if at least half the rows see at least half of $B$ in the first child, nested neighborhoods give the common columns. Otherwise use the remaining rows and their nested complements within $B$ in the second child. Call the chosen child $u$. These pairs were live after $u$, since they are live before $v$.

For each $`x\in A'`$ take $`D_x=I(x)\setminus J`$ from its assigned group at $u$. Apply the localized lemma with $R=r/4$ and $`\epsilon=\eta/4`$ to $A',B'$. Choose the resulting row $x$ and put $I=I(x)$. Forget $`J\setminus I`$, then query $`I\setminus J`$ in any fixed order. Every resulting pattern $`\beta`$ on $I$ agreeing on the overlap is realized by $(x,y)$ for some $`y\in B'`$. The stored support and $`B(x,\beta)`$ give the next state at $u$ for each branch.

Forgetting is a cover by a larger cube. Each query splits one cube into two. Intermediate widths are at most $`\max(|J|,|I|)\lt t`$. Recursing to earlier vertices terminates. One may duplicate the **query** construction since only its width is measured. Every density loss was counted once per physical communication vertex. We have obtained width at most $t-1$, a contradiction. Finally $`2r\le C(t\log_2 m+\log_2(2h))`$ for an absolute $C$, proving (1).

## Finite alphabets and the author version

With $`q=|\Sigma|\ge2`$ use certificates of at most $h$ letters and allow $q$ children in the subcube DAG. Communication covers still have two children. Then

```math
s \ge \left(\frac{m}{C q\left(t\log_2 m+\log_2(2h)\right)}\right)^t
\quad (1\le t\le w).
```

Here are all changes needed. Use uniform tables in $`\Sigma^{mn}`$, compress demands to one distinguished letter and sample a set with probability $1/q$ per cell. In a single cell the number of allowed values in the union is either $q$ when some applicable cylinder omits that cell, or the number of different applicable requested letters, which cannot increase. Use Lemma 13 with threshold $`Kq\log_2(L/\epsilon)`$ and take $`r=4q\max(1,K\log_2(4L/\eta))`$. The nontrivial case $`m\gt2r`$ implies $`q\lt m`$, so the loss in columns is at most $`m^t q^{t-1}\eta\le m^{-2t}`$. Split each new query into all $q$ children. The contradiction and all other bounds follow as before.

In particular, taking $h=n$ recovers the adjustable threshold of [de Rezende and Vinyals, author copy, Theorem 2.1](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6) since $`t\log_2 m+\log_2(2n)=O(t\log_2(mn))`$. That copy explicitly permits any $`t\le w`$ and hence already gives GADGET's predicted scale. The extra gain here comes from localizing the row-wise pattern and counting groups by mass instead of enumerating pointers. At fixed $q$ and linear width this removes a factor of order $`\log n/\log\log n`$ from the denominator at the cubic-log test. In the author proof, Appendix A after (41) bounds the constructed width by **at most** the threshold. This alone contradicts a strictly larger minimum. The strict fiber cutoff in our proof gives width **below** the threshold and handles equality too.

## What fails in the comparison text

The version here is the [full author-hosted PDF](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf), SHA-256 `2b0177c1ca54f9b586654e375236fced3d8f164a35d5bf7d3a407da882ecc334`. These observations concern this text and the specified models only.

**The upper half of the displayed equality in Theorem 7.3(2).** Take the minimally inconsistent implication chain $`x_1`$, $`\neg x_i\lor x_{i+1}`$ for $`1\le i\lt n`$, and $`\neg x_n`$. A width-two subcube DAG queries a bit, forgets the preceding true bit after checking its implication, and continues. Each clause is forced as the unique output on some word. Use a prefix of ones followed by zeros, including the two constant words. Every word is realized at every $m$ by constant tables. Thus even just the sinks number at least $n+1$. All invalidity certificates have width one as in footnote 21. For fixed $`\varepsilon\gt0`$ one can take $`m=\lceil\log_2 n\rceil\ge w^{1+\varepsilon}`$ eventually. Then $`\log_2 s`$ cannot be $`O(w\log m)`$. A width simulation must also pay for the number of distinct proof states. This objection concerns the upper direction. For the lower direction (1) gives $`\Omega_\varepsilon(w\log m)`$ log size with $h=1$ and large enough $`m\ge w^{1+\varepsilon}`$.

**Counting in Algorithm 4 and the proof of Claim 6.4, pp. 23–24.** The earlier half-partition argument in Lemma 5.5 uses that at least half the initial mass remains. Algorithm 4 runs to exhaustion. Probability in the current residual need not give the same mass in the starting set. Here is an explicit violation of the intermediate assertion $`|\mathcal F(1)|\le 2m^{0.95}`$ even for $`m=n^{1.1}`$.

Take $`n=2^{60}`$, $`m=2^{66}`$, $b=m/32$, $`R=m^{0.95}`$, so $`2b\lt R\lt4b`$. Identify addresses with residues modulo $m$. Use 18 disjoint blocks of $b$ symbols each for the first coordinate. A row with first symbol in block $`j\in\{1,\ldots,18\}`$ is admitted just when the sum of all remaining symbols modulo $m$ belongs to $`\{0,\ldots,2^{18-j}-1\}`$. No other rows are admitted.

Peel the first-coordinate symbols one by one, block by block from block one through block 17. Each symbol in block $j$ has weight proportional to $`2^{18-j}`$. At its turn the current probability is greater than $1/(2b)$ by summing the remaining geometric series and at most $2/b$ because the entire next block remains. In particular it exceeds $1/R$. Conditioned on that symbol every proper subset of the other coordinates is uniform. Thus for $`2\le k\lt n`$ any extension to $k$ coordinates has mass at most $`(2/b)m^{1-k}\le R^{-k}`$, using $`R^2\le bm/2`$. A complete word has mass at most $`m^{2-n}\le R^{-n}`$. On coordinates omitting the first, the only possibly nonuniform marginal is all $n-1$ others together, where the same last bound suffices. The singleton is therefore a permissible maximal violation every time. This already gives $`17b\gt m/2\gt2R`$ distinct pairs before the last block. The calculation challenges the enumerated bound, without asserting that the final exceptional mass must be large. The stopped partition in (1) bypasses this count.


The $2R$ failure also persists for arbitrarily large powers. For any integer $`j\ge1`$ use $`n=2^{200j}`$, $`m=2^{220j}`$, $`R=2^{209j}`$, $b=R/4$, ten blocks, and the same descending powers of two from $512$ through one. Now $`10b\le m`$, $`R^2\le bm/2`$, and the first nine blocks already give $`9b\gt2R`$. This variant targets the stated count, without needing $`9b\gt m/2`$.

**Replay.** Run `python3 -B checks.py` in this directory. [The script](checks.py) checks the inequalities by integer powers at the finite example and the first four scales of the infinite family. It also checks all 44 chain prefixes through eight bits, 230 nested three-by-three neighborhood matrices and 6,561 signed cylinder families on the two-by-two gadget. These checks test individual steps. The argument for arbitrary sizes is by hand.
