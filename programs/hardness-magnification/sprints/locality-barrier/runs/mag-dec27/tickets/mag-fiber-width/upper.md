# Two one-sided encoders at the stated depth

**Density · upper controls.** Take $`m=2^w`$, $`b=2w`$, $`Q=m^2`$, $`P=\binom m2`$, and $`r=b-1`$. Both controls reject every collision for every seed. For each fixed distinct input their rejection probability is at most $`m^{-3}`$ for large $w$. There is no conditioning on an average list in either guarantee. All randomness is independent of the list.

## A convenient projection

For each nonzero direction $h$ of the binary word space, choose a pivot $j$ with $`h_j=1`$. The map

```math
L_h(x)_i=x_i+h_i x_j\quad(i\ne j)
```

has kernel $`\{0,h\}`$. For a pair of indices $e$, write $`z_e`$ for the word difference. A flag for $e,h$ indicates $`L_h(z_e)=0`$, using $r$ fixed parity observations. In implementing these flags for one pair, compute the raw difference just once. Each further direction takes $`O(w)`$ gates including conjunction, since a binary XOR has constant De Morgan cost. No evaluation of a full dense matrix is necessary. This uses the uniform kernel description of the [one-query control](../mag-fiber/controls.md) at `6834c6d366f40fe5f3cc71faa2977f30c83aca84`.

## Free decoder with exactly two flags per pair

For every pair draw two distinct nonzero directions uniformly without replacement, independently across pairs. Output the two flags. Reject if both flags of any one pair are set, or if at least $`4w`$ flags in total are set. A true equality sets both flags. For a fixed distinct list each pair sets at most one flag, and does so with probability $`2/(Q-1)`$. The number $Z$ of flags set has a binomial distribution with mean

```math
P\frac{2}{Q-1}=\frac{m}{m+1}\lt1.
```

Indeed, even pairs sharing a position use independent directions once the list is fixed. For $`t=4w`$ the probability of at least $t$ hits is at most $`\mathbb E\binom Zt\le1/t!\le2^{1-t}\le m^{-3}`$. This is an elementary union bound over $t$ chosen pairs. Using a single common kernel for all pairs could leave very many simultaneous hits on a structured list.

Correctly accepted strings have weight less than $t$ among $`2P`$ coordinates. They number at most $`(2P+1)^t\le 2^{8w^2}\le 2^{w^4}`$ for large $w$, by listing positions with padding. For every seed the width up to complement is **exactly** $`2P`$ for $`w\ge2`$. Each flag has uniform mean $`2/Q`$ and is nonaffine. Different kernels on a pair are distinguished by a word difference in only one kernel. For different pairs vary a position belonging to just one pair. All flags agree at the zero list, excluding complements.

The ordinary encoder costs $`O(Pw)`$ gates. Even if charged, the decoder can test all double hits and count up to the threshold with $`O(Pw)`$ gates by successive binary additions. A single-query transfer to the exact decision slice requires an additional property. Sparsity of the valid output strings alone supplies no bound on the witness complexity of invalid ones.

## One exact quadratic-slice query with a linear number of groups

Use [the grouped construction](../mag-fiber/rows.md) at `6834c6d366f40fe5f3cc71faa2977f30c83aca84` with the following changed group count and projections. This reduces the width guarantee from $`O(Pw\log w)`$ to $`O(Pw)`$ at the particular error here. We include the budget because the original proof chose more groups to obtain a smaller error.

Let $`G=2^{\lceil\log_2(128w)\rceil}`$ and choose one independent uniform nonzero direction per pair and group. Use

```math
d=\lceil3\log_2 w\rceil,\quad n=2w+d,\quad
s=n^2,\quad L=\lceil\log_2 s\rceil,\quad
B=2^{\lceil 2\log_2 L\rceil},\quad
R=G\left\lceil\frac{s(L+16)}{GB}\right\rceil .
```

A fixed template $H$ on $d$ bits has its first $R$ rows of $B$ columns available, with the remaining rows zero. These fit since $`RB\lt s(L+16)+GB\le 2^d`$ eventually. Partition the used rows by row number modulo $G$. Choose $H$ requiring more than $s$ gates even with free constants. For completeness, a depth-first traversal of at most $s$ reachable gates uses at most $`2s`$ predecessor slots, at most $`s+1`$ of which refer to already named nodes, inputs or constants. The other slots discover a new gate. Thus a root bit, three type bits per gate, one discovery bit per slot and $`L+1`$ bits per reference give at most $`1+5s+(s+1)(L+1)\lt RB`$ bits, by $`s+d+2\le2^{L+1}`$. This also covers a direct output and permits padding. Counting therefore gives such a nonuniform $H$.

At each address consisting of a pair, a row and a column, return the entry of $H$ times the flag for that pair and row group. Unused pair addresses are zero. Length $`2^n\le2m^2w^3`$ is polynomial in $m$. The decision accepts exactly tables with a binary De Morgan circuit of at most $s$ gates, charging negations and constants with free fan-out. Fixing an equal pair exposes the entire hard template at no extra cost in the free-constant model, so every repeated list is rejected.

For any fixed distinct list, all $PG$ hits are independent with probability $`1/(Q-1)`$. The probability of a clean group, meaning no hits at any pair, is at least $`1-P/(Q-1)\gt1/2`$. Let $C$ count clean groups and $Z$ count hits. By exponential Markov using $`e^{-C}`$ and $`2^Z`$,

```math
\Pr[C\lt G/4]\le e^{-(1/2-1/e)G/2},\qquad
\Pr[Z\gt 2G]\le e^{-(2\ln2-1/2)G}.
```

For the latter use $`\mathbb E 2^Z\le\exp(PG/(Q-1))`$. The sum is below $`2^{-3w}`$ for all large $w$.

When neither event occurs, one witness circuit computes the whole table. Form a mask for the hit addresses on $`2w+\log_2G`$ bits, splitting those bits into $U$ chunks of length at most $`k=\lfloor\log_2w\rfloor`$ with $`U=\lceil(2w+\log_2G)/k\rceil`$. Precompute the minterms of each chunk by a binary tree and then combine and disjoin the $Z$ matching terms. With shared literals this costs at most $`U2^{k+1}+UZ=O(w^2/\log w)=o(s)`$.

Zero all clean groups in $H$. At most $`3R/4`$ rows remain to be supplied. Put $`\ell=L-\lceil5\log_2 L\rceil`$ and $`A=\lceil B/\ell\rceil`$. Precompute all subset disjunctions of each block of $`\ell`$ column minterms, including the shorter last block. One selected wire per block suffices for a row. Joining the row with its indicator and accumulating the answers costs at most $`A+1`$ gates per supplied row. The mask AND this common table is the required answer, even on unused addresses. With the prefix trees, negations, constants and final gate the total is at most

```math
U2^{k+1}+UZ+\frac{3R}{4}(A+1)+A2^\ell+2B+5R+d+n+3
\le (3/4+o(1))s.
```

Indeed $`R=O(s/L)`$, $`A=O(L)`$, $`2^\ell\le 2s/L^5`$, and $`R(A+1)\le RB/\ell+2R\le (1+o(1))s`$. The witness is allowed to depend on the table. Its mask and list of clean groups are never computed by the encoder.

For each seed at most $PG$ nonaffine functions are used. The gate count *before* the decision is $`O(PGw)=O(m^2w^2)`$ by the pivot projections, with every flag reused at all its specified addresses. A circuit of size $`C(f_{n,2})`$ for the exact decision gives total size at most $`O(m^2w^2)+C(f_{n,2})`$ at fixed seed. The yes set has at most $`2^{O(w^2\log w)}`$ tables, hence meets the required $K$ cap. These costs concern a particular encoding. A lower bound on realizing that encoding would still leave arbitrary redesign of the composite decision unrestricted.
