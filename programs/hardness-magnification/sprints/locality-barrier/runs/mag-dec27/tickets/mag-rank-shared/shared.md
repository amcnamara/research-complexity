# Removing every shared address parity

**TARGET · rank · candidate.** On the exact quadratic MCSP slice, all $`2^n`$ choices of one common address parity preserve a **linear** cost for removing the edited-tree rows from the minimum shifted nonnegative rank. The proof estimates the shared parity from disjoint pairs of entries in the table. It can leave the locations of its errors unknown. Only a small set of correction masks needs a copy of the tree factors.

## Statement

Use the [parent witness and gate conventions](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md). All bounds are for sufficiently large $n$. Put

```math
N=2^n,\quad b=\lfloor\log_2 n\rfloor,\quad
s=\lfloor n^2/8\rfloor,\quad d=\lfloor n/5\rfloor,\quad t=\lfloor nb/8\rfloor.
```

Let $A$ be the tables on $n$ address bits with at most $`n^2`$ De Morgan gates, including constants and NOTs, and $B$ its full complement. Gates AND and OR are binary. Wires, input projections and reuse are free. Write $h$ for Hamming distance. Map a tree $T$ with at most $s$ splits and depth at most $d$, one mask $`a\in\{0,1\}^n`$, and at most $t$ edited locations $E$ to the row

```math
x(z)=T(z)\oplus\pi_a(z)\oplus{\bf1}[z\in E],
\qquad \pi_a(z)=\bigoplus_{i:a_i=1}z_i.
```

Here $z$ ranges over all $N$ addresses in the parent table order. Splits test address bits, with no need to repeat a bit on a path. Leaves are constants. Let $X$ be the set of distinct rows and fix one description per row. Columns use the identity map $`y\mapsto y`$ on $B$. Every entry of the full rectangle is specified. Nothing is assumed about an efficient enumeration of $B$.

For $`U\subseteq A`$ write $`M_\epsilon(U)=(h(x,y)-\epsilon)_{x\in U,y\in B}`$ and $`R(U)=\min_{0\lt\epsilon\le1}\mathrm{rank}_+ M_\epsilon(U)`$. The shift interval is always that of the original full matrix. Then

```math
\begin{aligned}
N+1\ \le\ \mathrm{rank}_+ M_\epsilon(X)&\ \le\ O(N)
&&\quad\left(0\lt\epsilon\le\frac{t+1}{1+N/2}\right),\\[0pt]
\mathrm{rank}_+ M_\epsilon(X)&\ \le\ O(N(\log n)^2)
&&\quad(0\lt\epsilon\le1),\\[0pt]
R(A\setminus X)&\ \le\ R(A)\ \le\ R(A\setminus X)+O(N).
\end{aligned}
```

The first and third bounds need only one fixed majority threshold. The second uses a family of thresholds and the spare gates in the inner budget. All are statements about real nonnegative factors, with no algorithm for deciding full MCSP assumed.

## Slack in the exact gate budget

Even **twice** the requested number of edits is safe. Set $`q=\lceil n/b\rceil`$. The parent construction precomputes literals and indicators of words in $q$ chunks. It pays three gates per split, at most $q$ per edit to build their union, and four for XOR. Building the parity once and adding it costs at most $4n$ more, including the zero case with a shared constant. For $`2t`$ edits the total is at most

```math
n+2+3s+q\,2^{b+1}+2tq+4+4n
\le (5/8+o(1))n^2.
```

Here $`q\le n/b+1`$ and $`2^b\le n`$. In particular $`X\subseteq A`$ and, for **every** $`y\in B`$, mask $g$ and allowed tree,

```math
h(y\oplus\pi_g,T)\ge 2t+1. \qquad (1)
```

The parent counting bound gives $`|A|\le 2^{(4+o(1))n^2\log_2 n}`$. Already the zero mask and zero tree give $`\binom Nt=2^{\Theta(n^2\log n)}`$ rows. Thus the rectangle has $`2^{\Theta(n^2\log n)}`$ rows and $`2^N-|A|`$ columns. The parent minor on zero and the unit rows still applies. Indeed some word and all its single flips lie in $B$ since $`(N+1)|A|\lt 2^N`$. Both lists affinely span. In signs the augmented bilinear form has diagonal $`(N/2-\epsilon,-1/2,\ldots,-1/2)`$, giving ordinary rank $`N+1`$ throughout $`0\lt\epsilon\le1`$.

**Why the leaves cannot choose independently.** Use a complete tree on $`j=\lfloor\log_2(s+1)\rfloor`$ fixed bits. It obeys both tree bounds. In each of its $`2^j`$ leaves allow an independent parity on the other $`n-j`$ bits with no edits. All $`2^{(n-j)2^j}=2^{\Omega(n^3)}`$ outputs are distinct. For example, the values on the unit suffixes in each leaf recover that leaf's mask. Some output lies in $B$ by the same counting bound. On this rejecting column the independent optimum is zero, in violation of (1). With a shared mask, (1) holds even after changing the tree.

## Estimating the mask on disjoint pairs

The following fixed sample avoids spending $`nN`$ terms on directional differences. Let $`p=\lceil\log_2(4n)\rceil`$. Partition the $n$ address coordinates into $p$ groups of nearly equal size. Color each address by the vector of the $p$ group parities. Each color has $`m=N/2^p`$ addresses, so

```math
N/(8n)\lt m\le N/(4n).
```

For direction $i$, flipping bit $i$ toggles the color bit of its group. Choose a pair of such colors unused by previous directions. This is possible greedily since the color matching in this direction has $`2^{p-1}\ge2n`$ edges and fewer than $2n$ colors have been used. Use all $m$ address pairs from the first color to its partner along $i$. No table location occurs in two pairs, even in different directions.

For any table $u$ let $`V_i(u)`$ be the word of $m$ XORs across these pairs and $`v_i(u)=|V_i(u)|/m`$. For a selected row $x$ put $`e_i=|v_i(x)-a_i|`$, the fraction of incorrect votes. Then

```math
\sum_i e_i\le 4b+2. \qquad (2)
```

To see this, put $`\ell=4b`$. Every group has more than $`\ell`$ bits for large $n$. In any one color the uniform address agrees with any specification of $`j\le\ell`$ coordinates with probability $`2^{-j}`$. At least one free bit remains per group to impose its parity. On a path to a leaf of depth at most $`\ell`$, changing an untested bit cannot affect the tree. The contribution of these leaves to the sum of erroneous fractions before edits is at most the sum of depth times uniform leaf probability, restricted to those leaves, hence at most $`\ell`$. This uses the same leaf probabilities even though the first colors for different directions differ. For each direction the probability of reaching a deeper leaf is at most $`(s+1)2^{-\ell}`$, by keeping just its first $`\ell`$ tests. Summing over directions costs $`n(s+1)2^{-\ell}=o(1)`$. Edits affect at most $t$ sampled pairs altogether, adding at most $`t/m=o(1)`$. This proves (2).

Choose thresholds $`\tau_i\in[1/3,2/3]`$, common to the two sides, and write

```math
\beta_i(u)={\bf1}[v_i(u)\ge\tau_i],\qquad
P(u)=u\oplus\pi_{\beta(u)}.
```

An incorrect decision costs at least $`1/3`$ in (2). Thus $`P(x)`$ is an edited tree translated by a correction mask of weight at most $`k=4(4b+2)`$. There are only

```math
F=\sum_{j=0}^k\binom nj=2^{O((\log n)^2)}
```

such masks. A majority need not identify the original mask. In particular, for a tree outputting one address bit, that direction votes unanimously for the opposite of its mask bit. The correction list includes even such confident errors.

## Charging the normalized rectangle

Write $`H=h(x,y)`$, $`H'=h(P(x),P(y))`$ and $`D=h(\beta(x),\beta(y))`$, all viewed as matrices. We first factor $`H'-(t+1)J`$, where $J$ denotes all ones. The column $`P(y)`$ need not be in $B$. What matters is that for **every** correction mask $u$ its distance after a further translation by $`\pi_u`$ to every permitted tree is at least $`2t+1`$. This follows from (1) with $`g=\beta(y)\oplus u`$.

Here is the cost from the [parent factorization](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md#one-factorization-for-all-the-trees). For each $u$ price a state by the minimum number of errors against $`P(y)\oplus\pi_u`$ on a reached address subcube with a remaining split budget. Price a stop by its error count minus the state price. Price a split with allocated child budgets by the sum of the two child prices minus the state price. These differences are nonnegative since the two child choices are feasible together for this **fixed** $u$. Summing action counts times these differences cancels the intermediate prices. The number of actions per mask is at most

```math
K=(s+1)(2+ns)\sum_{j=0}^d\binom nj 2^j
\le(s+1)(2+ns)8^d(5/4)^n.
```

For the row's correction $`u=a\oplus \beta(x)`$, put $`c=T\oplus\pi_u`$. The action sum equals $`h(c,P(y))-p_u(y)`$, with $`p_u`$ the root price. Select these terms by multiplying row factors by the mask indicator. Add one column factor $`p_u(y)-2t-1`$ per mask with the same indicator. Finally add

```math
t-|E|+
2\sum_z\sum_{v\in\{0,1\}}{\bf1}[z\in E,\ c(z)=v]\,{\bf1}[P(y)(z)=v].
```

Each flip changes distance by minus one plus twice the old agreement. This gives $`H'-(t+1)J`$ entry by entry at width at most

```math
W=2N+1+F(K+1)=2N+o(N),
```

since $`8^{1/5}(5/4)\lt2`$. The edit factors are shared over all corrections. Direct substitution of $`F=N`$ in the old accounting loses the target budget. The old $`2^{n/16}`$ range now suffices for the corrections alone.

## Pulling back the subtraction

Fix the thresholds and a block of rows. Let $`\gamma\gt0`$ be a common vote-count gap such that, whenever the two decisions in direction $i$ differ, the one and zero sides have counts separated by at least $`\gamma`$ across a fixed cut **for that orientation**. We use either of two sufficient conditions.

1. For any thresholds use $`\gamma=1`$. Counts for a one are at least $`\lceil m\tau_i\rceil`$ and those for a zero are at most $`\lceil m\tau_i\rceil-1`$.
2. If every row in the block has $`|v_i(x)-\tau_i|\ge\gamma/m`$ for every $i$, the cut $`m\tau_i`$ gives the gap. There is no margin assumption on columns.

The following matrices have the stated nonnegative factorizations.

**Votes.** The matrix $`H-\sum_i h(V_i(x),V_i(y))`$ costs at most $2N$. Unmatched locations use two oriented disagreements each. For a matched pair the two input disagreements minus the XOR disagreement equal twice the indicator that both bits differ. Its width is at most four by inspecting the two row bits. Disjointness gives the total $`2(N-2mn)+4mn`$.

For each $i$, abbreviate the vote words by $u,v$. The matrix $`h(u,v)-\gamma{\bf1}[\beta_i(x)\ne \beta_i(y)]`$ has width at most $`6m+4`$. Partition by the two decisions and pad factors by zero outside their rectangles. Each of the two equal cases costs $2m$. In the one-zero case choose $L$ with $`|u|\ge L+\gamma`$ and $`|v|\le L`$. Then

```math
h(u,v)-\gamma=(|u|-L-\gamma)+(L-|v|)+2\sum_j(1-u_j)v_j.
```

For the zero-one case interchange the words. In condition 2 take $`L=m\tau_i`$ when the row is high and $`L=m\tau_i-\gamma`$ when the row is low. Each unequal case costs $`m+2`$. Combining all directions gives

```math
S=H-\gamma D,\qquad \mathrm{rank}_+(S)\le2N+n(6m+4).
```

**One shared parity.** Distinct address parities disagree on exactly half the addresses, by pairing along a differing coefficient. Their distance is $`G=(N/2){\bf1}[\beta(x)\ne \beta(y)]`$. Hence $`(N/2)D-G`$ is nonnegative and has at most $N$ distinct rows, one per possible estimated mask. The matrix $`H+G-H'`$ costs at most $4N$ by the two-input XOR identity, with the raw table bit and the parity bit as inputs. Thus

```math
Q=H+(N/2)D-H',\qquad \mathrm{rank}_+(Q)\le5N.
```

**Composition.** Put $`U=1+N/(2\gamma)`$. The full price, including every correction for changing the column, follows from the identity

```math
U(H-\epsilon J)
=\frac{N}{2\gamma}S+Q+\big(H'-(t+1)J\big)
 +(t+1-U\epsilon)J. \qquad (3)
```

When $`U\epsilon\le t+1`$ all terms have nonnegative factors. The width per block is at most $`W+7N+n(6m+4)+1=O(N)`$. Rescaling by $`1/U`$ changes no widths. With a single majority vector and condition 1 this proves the linear statement, uniformly down to zero.

## Paying for shifts up to one

Use $`\gamma=64m/b`$. Then $`U=1+Nb/(128m)\lt1+nb/16\le t+1`$ for large $n$. It remains to cover $X$ by few row blocks satisfying condition 2. This requires a margin only for the row, one reason to keep the two orientations distinct.

At most $`k=4(4b+2)`$ directions on a row have $`v_i(x)\in[1/4,3/4]`$, by (2). For large $b$, outside this interval every threshold in $`[1/3,2/3]`$ works. Take $`L=\lfloor b/512\rfloor`$ equally spaced thresholds including both endpoints of that smaller interval. Their spacing exceeds $`128/b`$, so each exceptional direction forbids at most one threshold.

Choose threshold vectors with independent uniform entries from this grid. There are at most $`(1+nL)^k`$ patterns of at most $k$ forbidden pairs of a direction and a grid value, with at most one per direction. For each pattern the probability of avoiding it in a single vector is at least $`(1-1/L)^k`$, bounded below by an absolute positive constant since $`k=O(L)`$. For $`O(k\log(1+nL))=O((\log n)^2)`$ vectors the union bound gives a family simultaneously avoiding every pattern in at least one vector. Fix one such family. The constants in this asymptotic argument can be large. Neither randomness nor approximation enters the factorization after the choice.

Assign each row to the first vector with sufficient margin. For each block compute both masks with that block's vector, using **all** columns in every block. The block selection depends on the row alone. Stacking the factorizations of (3) by zero padding proves the uniform upper bound. The factors need not be efficiently generated. At width $w$ a dense listing would have $`w(|X|+|B|)`$ real entries. This is a rank statement, with the ordinary gate accounting used only to ensure (1).

## Effect on the minimum

A minimizing residual shift need not be small. Let it be $`\epsilon_0`$, and take $`\eta=\min\{\epsilon_0,(t+1)/(1+N/2)\}`$. On the residual rows add $`(\epsilon_0-\eta)J`$, one nonnegative factor. Stack the linear factorization of the removed rows at $`\eta`$. Restriction gives the reverse inequality. Hence the cost in the minimum is linear even though the bound just proved for every shift is larger. If a residual block is empty use width zero.

[Hrubeš, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) compare $`R(A)`$ with ordinary circuit size and linear separation complexity, with additive terms of order $N$. The first theorem uses the minimum, and Observation 3.8 compares it to the right limit within one. The selected rows have both minimum and right limit of order $N$. A full rank exceeding every $`cN(n+1)^c`$ budget on suitable lengths would have to survive their removal. We obtain no such lower bound on the residual rows and no ordinary circuit lower bound.
