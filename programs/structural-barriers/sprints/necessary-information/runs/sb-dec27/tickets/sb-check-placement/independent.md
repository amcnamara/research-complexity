# What a report reveals about the hidden placement

This argument is from the isolated placement question and the frozen dictionary test. It concerns the [chain obligation](../../../../../../OBLIGATIONS.md). I chose the hard distribution and derived the count before reading the linked evidence.

Write $`m=2^a`$, $`t=am`$ and $`n=4tm`$ for integer $`a\ge1`$. All messages have fixed binary caps, including control. The supplier knows a placement $`K=(D,\phi)`$ and a word $`X\in[m]^t`$. The observer knows a placement $`K'=(D',\phi')`$, row $u$ and signs $`V\in\{-1,1\}^m`$. A placement reserves up to $`3n/4`$ decoys and injects the entire array into the remaining sites. A legal question $z$ hits a selected supplier site and consists of decoys from $`D'`$ together with exactly one site of the observer's row. The answer is $`V_{X_u}`$ if the placements agree and $-1$ otherwise.

## First test. Can the observer just send labels?

Split the sites into $m$ public blocks of $`4t`$ sites each, one for each column. In block $j$ independently choose a uniform ordered injection of the $t$ rows. Let $D$ be all unused sites, and use this same placement on both sides. Conditional on a requested row and all **other** rows' placements, each column has $`L=3t+1`$ remaining sites. Its target site is uniform among them, independently across columns.

For singleton questions the reader knows the column from the block alone. For the adverse test, choose the word independently of the placement. Let the supplier identify the pair of candidate columns containing $`X_i`$ in every row $i$ by a fixed partition into pairs. Reveal the requested pair and its two labels to the reader, and even reveal all other rows' placements. Fix the row and pair and choose opposite labels in advance. Draw the selected column uniformly from that pair and a uniform subset of all decoys. Give no further information about the placement or selected column. Conditional on the other rows, observations in the remaining blocks are independent of these two blocks and of the choice between them.

For observed sets of sizes $i,j$ in the two blocks the relative likelihoods of the two answers are proportional to $`i(L-j)`$ and $`j(L-i)`$. Indeed, the two target sites must fall respectively inside and outside the observed sets for the first answer, with the roles interchanged for the second. All other individually legal bits are fair. Hence the optimum chooses the larger count. The two counts in the true and false blocks are one plus a binomial and an independent binomial, each with $`L-1`$ fair trials. Averaging, with fair ties, gives success

```math
\frac12+
\frac{\binom{2L-2}{L-1}+\binom{2L-2}{L-2}}{2\cdot4^{L-1}}.
\qquad (1)
```

To see this, subtract the false block's count by adding the number of its absent decoys and subtracting $`L-1`$. This gives a shifted sum of $`2L-2`$ independent bits. At $`a=1`$ success is $`1453/2048`$. At $`a=2`$ it is below $0.613$. The latter obstructs even a randomized rule with just this information. This only rules out that restricted summary. The converse below permits arbitrary encoding, including a different dictionary on every public tape.

## Cover weight

For a supplier let $H$ be its $t$ selected sites. For each of the $n$ sites take the product of suppliers selecting it and questions containing it, with unit weight. This covers exactly the required pairs.

For the reverse direction, realize every $t$-set $H$ by a fixed representative supplier, using an empty decoy set, putting its sites in the first column and filling the remaining injection arbitrarily. Draw $H$ uniformly, then a uniform singleton question from $H$. If a rectangle meets $k$ singleton columns then every supplier in it must select all $k$ sites. Rectangles of positive mass therefore have $`1\le k\le t`$ and probability at most

```math
\frac{k}{t}\frac{\binom{n-k}{t-k}}{\binom nt}
\le\frac{k}{t}\left(\frac tn\right)^k
\le\frac1n.
```

The last inequality uses $`t/n=1/(4m)`$ and $`k\le 2^{k-1}`$. Integrating the covering inequalities against this distribution shows that total weight is at least $n$. Thus $`w=n`$. This reasoning uses the supplier relation alone.

## Separate codes and the upper bound

The observer's placement and a legal question determine a unique nondecoy column $j$. If $`K=K'`$ then $`j=X_u`$, since a supplier site can never lie among its own decoys and the placement is injective. To use a first code, test the equality of the **whole placements** and output $`V_j`$ on acceptance, $-1$ otherwise. Equality on the visible cell alone would not suffice.

With two bits, assign independent uniform four-valued public labels to all placements. Send the supplier's label. Matching placements always pass and a distinct pair passes with probability $1/4$. A false match is the only possible error.

For one bit, a fair binary label followed by acceptance on two thirds of matches works with exact public sampling. Here is an alternative using finitely many fair bits even at the exact error boundary. Inject all placements into binary vectors of length $d$, and put $`M=2^d`$. Draw two independent uniform vectors, use the first if nonzero and otherwise the second. Send the parity of the inner product with the chosen vector. Independently allow acceptance at matching parity with probability $`\lceil 2M/3\rceil/M`$. For distinct names exactly $`M/2`$ vectors have zero inner product with their difference. The collision probability is therefore

```math
\frac{M/2-1}{M}+\frac1{2M}=\frac{M-1}{2M}.
```

A match passes with probability at least $2/3$. A mismatch passes with probability at most $`(1-1/M)(1+1/M)/3\le1/3`$. The second separate sender sees both placements and the word and sends the exact answer as one bit.

A chain can use the two-bit test. On rejection the observer sends blanks. On acceptance it lists the sites in its requested row with positive labels. Use $m$ slots of $`\lceil\log_2(n+1)\rceil`$ bits each, with zero reserved for blanks. The reader answers positively exactly on a hit. There is at most one relevant site in the row, even on a mismatched legal input. Thus the worst error is at most $1/4$, and the larger length is $`O(am)`$. The random labels are public and their descriptions are free.

## Converse for all chains

Use the independent block placements above. Choose $X$, $u$ and $V$ independently and uniformly. Draw a common uniform decoy subset $`T\subseteq D`$ and present

```math
z=T\cup\{\phi(u,X_u)\}.
```

Every triple is legal and its answer is $`V_{X_u}`$. Fix the entire public tape by averaging under this law. Any chain of pointwise error at most $1/3$ has a fixing with mean signed correlation at least $1/3$. Let $p,q$ be the caps of the two messages. Use the fixed lengths, padding within each cap. Write $b$ for the report and $`h_b(z)\in\{-1,1\}`$ for the corresponding deterministic reader, completed arbitrarily on unused inputs.

### A small first message cannot select enough columns

We may assume $`p\le t/512`$. At fixed placement, for each hypothetical supplier message $r$ and row $i$ define

```math
g_{r,i}(j)=\mathbb E_{V,T}
  V_j h_{B(r,K,i,V)}(T\cup\{\phi(i,j)\}),\qquad
\bar g_{r,i}=\frac1m\sum_j g_{r,i}(j).
```

The functions are fixed before the word is drawn. At each fixed $r$ the summands $`g_{r,i}(X_i)-\bar g_{r,i}`$ are independent and centered, with range length at most two. Their log moment generating functions are bounded by $`\lambda^2/2`$. Indeed the value and first derivative at zero vanish and the second derivative is a variance under a tilted law, at most one by the same range. For every $`\lambda\gt0`$, exponentiate the maximum, dominate it by the sum over all $`2^p`$ padded messages and apply Jensen to obtain

```math
\mathbb E_X\max_r\frac1t\sum_i
   \big(g_{r,i}(X_i)-\bar g_{r,i}\big)
\le\frac{p\ln 2}{\lambda t}+\frac{\lambda}{2}.
\qquad (2)
```

At $`\lambda=1/16`$ the right side is below $1/16$. In particular this controls $`r=A(K,X)`$, even if the encoding changes with the entire placement. Keep this actual first message and its resulting report, but replace the requested column in both the target and the question by an independent uniform $J$. The original **mean correlation** minus the new one is the expected centered row score at the actual message, bounded above by (2). No correctness on the replacement questions is required. It follows that

```math
\mathbb E V_J h_b(T\cup\{H_J\})\ge 1/3-1/16\gt1/4,\qquad
H_j=\phi(u,j).
```

Subtract the response to the bare noise. Even when $b$ uses the entire sign table, $J$ is independent of $`(V,b,T)`$, so

```math
\mathbb E V_J h_b(T)
\le\mathbb E\left|\frac1m\sum_j V_j\right|\le m^{-1/2}.
```

The bare noise need not be a legal question. Its only use is as a common baseline. For $`m\ge64`$ the signed mean change is at least $1/8$.

### A fixed report locates sites in many blocks

Condition the counting argument on $S$, the row number and the placements of all other rows. In particular $S$ does **not** include $D$. Write $`R_j`$ for the $L$ remaining sites in block $j$. The $`H_j`$ are independent uniform choices from those sets before observing messages and noise.

From fixed $`S,b,T`$ alone form one list per block. For $`r\in R_j`$, let $`T_{-j}`$ be the decoys in the other blocks and define the difference

```math
\Delta_{j,r}=
\mathbb E_{W\subseteq R_j\setminus\{r\}}
\left[
 h_b(T_{-j}\cup W\cup\{r\})-h_b(T_{-j}\cup W)
\right],
\qquad (3)
```

with a uniform subset $W$. Keep $r$ when $`|\Delta_{j,r}|\ge1/16`$. The list ignores the actual noise in its own block.

For a uniform subset of $`R_j`$, the membership signs of the sites are orthonormal. Their inner products with the restricted reader are $`\Delta_{j,r}/2`$. Subtracting the orthogonal projection and expanding the nonnegative squared residual gives

```math
\sum_{r\in R_j}(\Delta_{j,r}/2)^2\le1.
```

Every list therefore has size at most $`32^2=1024`$. [Sites.lean](Sites.lean) proves `change_eq`, `energy` and `shortList` for arbitrary finite blocks, using unnormalized sums. Each assignment to all the sites except $r$ occurs twice in `totalChange`, so dividing by the full cube size gives (3).

The actual report is generated before the decoys and does not see them. Conditional on placement, word, row, signs and the other blocks' noise, the remaining noise in block $j$ is a uniform subset of $`R_j\setminus\{H_j\}`$. Consequently the preceding correlation estimate yields $`\mathbb E V_J\Delta_{J,H_J}\ge1/8`$. This is an average over the whole experiment, including $S$. Outside a list the contribution is at most $`1/16`$ and everywhere it is at most two, so the expected fraction of lists containing their actual site is at least $1/32$. A fraction of at least $1/64$ must occur with probability at least $1/64$, since the fraction is bounded by one.

### Counting all dictionaries and paying for the decoys

Take $`a\ge512`$, put $`k=m/64`$ and $`c=L/1024\ge1`$. For each fixed $S$, fixed subset $T$ of all $mL$ remaining sites and fixed report, consider a fresh uniform row $x$ of addresses. Each list in (3) is fixed at this point, even if $T$ would be illegal with some rows. If $`N(x)`$ counts list hits then

```math
\mathbb E_x c^{N(x)}
=\prod_{j=1}^m\left(1+(c-1)\frac{|\mathrm{list}_j|}{L}\right)
\le2^m.
\qquad (4)
```

For independent uniform addresses and a fully uniform subset, the chance that **some** report hits at least $k$ addresses is thus at most $`2^{q+m}c^{-k}`$. This comparison permits a report chosen after seeing the subset. It does not condition the actual addresses on the report and assume they remain independent.

In the real law given $S$, the address row is uniform but the subset must miss every marked site. Each legal joint atom has probability $`L^{-m}2^{-m(L-1)}`$, exactly $`2^m`$ times the corresponding independent mass. Thus the real chance of success is bounded by $`2^{q+2m}c^{-k}`$ at every $S$. This pays once for the entire common subset across all tests. [Dictionary.lean](Dictionary.lean) proves the unnormalized version of (4) in `moment` and the union and atom bound in `dictionary`. Identify each $`R_j`$ with $`[L]`$ in order. Use $`2^{mL}`$ possible subsets, $`2^q`$ possible reports and the displayed real atom cap. The hit event can be existence of **any** suitable report, so all random choices of the actual sender are covered.

Averaging over $S$ now gives

```math
2^{-6}\le 2^{q+2m}c^{-m/64},\qquad
q\ge\frac{m}{64}(\log_2 L-10)-2m-6.
```

Since $`L=3am+1\ge2^a`$, this forces $`q\ge t/128`$ for $`a\ge512`$ whenever $`p\le t/512`$. In either case the larger length is at least $`t/512`$. Even a convention granting observable length for free gives the same order. There are then fewer than $`2^{p+1}`$ and $`2^{q+1}`$ messages, so we can apply the fixed-length proof with one extra bit per cap. Finally

```math
\frac{\sqrt{w\log_2 w}}{t}
=2\sqrt{\frac{2a+\log_2 a+2}{a}}
```

is bounded above and below by positive constants. Together with the fixed upper layout this gives exactly the asserted asymptotic order.

## Exact computational controls

Run `python3 -B checks.py` in this directory. [The script](checks.py) tests singleton rectangle sizes, dyadic collision and acceptance arithmetic, and 32,768 matched and 114,688 mismatched legal choices of placement, word, requested row, observer column and decoy set at the smallest scale on the specified four supplier placements. In 40,960 mismatch cases the visible label index differs from the true word index. It checks each sign table too. It evaluates (1) directly by likelihood counts and checks the squared-change bound for all 65,536 Boolean readers on two blocks of two free sites each. The last example attains the factor four for two marks by considering a fixed pair of addresses and a subset missing both. This tests the density change alone. The hand and Lean arguments above provide the uniform bounds.
