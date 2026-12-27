# Moving the cutoff with a product kernel

**Yes.** Take the [exact signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) with $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor`$. If two tables $A,B$ have the same full profile and $A$ has **any** exact fixed reader of worst movement $`O(m)`$, then $B$ has an exact fixed reader of worst movement
```math
 O\big(m a^{2/3}(\ln a)^{4/3}\big)=o(ma). \qquad (1)
```
The bound includes all work moves through halt on every finite input. Both layouts are unrestricted. There is no need for a bound on changed columns or on paid gates. At this same order, linear movement itself need not transfer.

Here is the quantitative form. Put $`k=\lfloor a/2-\Delta\rfloor`$ with
```math
 0\le\Delta=o\big(a/(\ln a)^{3/2}\big),\qquad
 R=\left\lceil(\ln a+\Delta^2/a)(\ln a)^2\right\rceil .
```
Under the same hypotheses the movement bound is
```math
 O\big(m a^{2/3}(R\ln a)^{1/3}\big)=o(ma). \qquad (2)
```
This includes every fixed constant multiple of the requested deviation. It also includes every deficit $`a^\gamma`$ for fixed $`0\lt\gamma\lt1`$.

The proof changes the local descriptions used in the [arbitrary-layout transfer](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interleaving/transfer.md). Its [earlier whole-word argument](https://github.com/amcnamara/research-complexity/blob/915639417fa403f7c9d2c56db2144386e1a1b349/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-scrambled-rows/words.md) used an exactly supported polynomial of the cube adjacency, bounded on eigenvalues through $`\sqrt n/4`$. The required cutoff now exceeds that by a growing factor at the assigned order. We use a product kernel with full support. We subtract its distant entries from the **estimator** as well as the local expression. The sum of squares of these entries is small. Their sum of absolute values need not be small.

## Model and local requirement

On the named $a$-digit cube the $`c=a+1+w`$ base columns are the address digits, zero and the data bits, distinct up to complementation. The logical fields $`I,J,y,K,L`$ have lengths $`2m,2c,m,2c,2m`$. The only ones of $I,J$ select a signed row $`(x,\alpha)`$ and signed column $`(z,\beta)`$ respectively. Require $K,L$ to reverse $J,I$ and the parity of $y$ to equal $`B_z(x)\oplus\alpha\oplus\beta`$ for the target. Reject every other word. The profile uses the logical order throughout. Of the full observations we use just equality of the named joint pattern counts on at most $k$ digits and data positions in total.

Each reader has fixed deterministic finite control, a pausable one-way input with permanent marker and one two-way writable work head with local access. It has no clock, position readout, jump or reset. The physical permutation, initial tape, state and head position can depend on the decision and size and are shared across its inputs. A move of one work cell costs one. All paths must halt. The new control may depend on the old control.

Set $`b=\lceil40\log_2 a\rceil`$, $`n=a-b`$, $`q=2^n`$. Fix the first $b$ digits arbitrarily and work on the remaining $n$ digits. Call a row changed if its data words differ. In this block we will store the change flags and all $w$ bits of both words on each changed row in $`O(qR)`$ bits. Without access to the original tables, reading one selected bit from the block costs $`O(a^{24}(q+1))`$ work moves. This last guarantee matters for (2).

## A matrix on the two parts of the spectrum

Write $`u=\ln a`$. Use natural logarithms unless marked otherwise. Put
```math
 \begin{aligned}
 s&=\begin{cases}32&\Delta\le a^{2/3},\\[0pt]
 \lceil u\rceil&\Delta\gt a^{2/3},\end{cases}
 &\theta&=\frac{64(\Delta+\sqrt{a(s+1)u})}{a},\\[0pt]
 d&=\lceil8a\theta^2\rceil,
 &t&=\lceil100d u\rceil,\qquad h=k-b-t-s-2 .
 \end{aligned}
```
Then $`a\theta^2=\Theta(u+\Delta^2/a)`$. Indeed, in the second case $`\Delta^2/a\gt a^{1/3}`$ absorbs $`(s+1)u`$. We have $`\theta u=o(1)`$, $`d=o(a/u^3)`$, $`t=o(a\theta)`$ and $`h\sim a/2`$. For sufficiently large $a$,
```math
 n-2(h+1)\le 2\Delta+b+2t+2s+4\le n\theta/8. \qquad (3)
```
For the second inequality use $`2\Delta\le a\theta/32`$, $`n\sim a`$ and $`(b+s)/(a\theta)\to0`$.

Write $`r(x,y)`$ for Hamming distance. Let $P$ be orthogonal projection onto Walsh characters of degree greater than $h$. Define matrices indexed by the $q$ addresses,
```math
 M_{xy}=\theta^{r(x,y)},\qquad
 F_{xy}=M_{xy}\mathbf 1_{\{r(x,y)\gt d\}},\qquad
 K=M-F,\qquad E=MP-F .
```
All four depend only on distance, by translation and digit permutation symmetry. We claim
```math
 Pg=g\ \Longrightarrow\ Kg=Eg,\qquad
 \sum_y E_{xy}^2\le a^{-300-2s}\quad\text{for every }x. \qquad (4)
```

The identity follows by subtraction. On a character with $j$ digits the eigenvalue of $M$ is $`(1+\theta)^{n-j}(1-\theta)^j`$, by factoring the sum into one two-point sum per digit. These characters are an orthogonal basis by cancellation in a differing digit. For $`j\gt h`$ the log eigenvalue is
```math
 \frac n2\ln(1-\theta^2)
 +\frac{n-2j}2\ln\frac{1+\theta}{1-\theta}
 \le -n\theta^2/2+2\theta(n\theta/8)=-n\theta^2/4 .
```
Use (3), positivity of the log ratio and its upper bound $`4\theta`$ for $`0\lt\theta\le1/2`$. Thus every row of $`MP`$ has Euclidean norm at most $`\exp(-n\theta^2/4)`$, by the operator norm applied to a unit vector. The spatial tail satisfies
```math
 \sum_y F_{xy}^2=\sum_{r\gt d}\binom nr\theta^{2r}
 \le\sum_{r\gt d}\left(\frac{\mathrm e n\theta^2}{r}\right)^r
 \le 2^{-d}.
```
Here $`\binom nr\le(\mathrm e n/r)^r`$ follows by bounding the term of degree $r$ in $`(1+r/n)^n`$ by $`\mathrm e^r`$. Since $`n\ge a/2`$ and $`a\theta^2\ge4096(s+1)u`$, the sum of the two row norms is at most $`2\exp(-a\theta^2/8)\le a^{-150-s}`$ eventually. This proves (4).

For a fixed address $x$ set
```math
 U(r)=\prod_{i=1}^s(1-r/i).
```
Then $`U(0)=1`$, $`U(r)=0`$ at positive integer distances through $s$, and beyond them $`|U(r)|=\binom{r-1}{s}\le\min(a^s,2^r)`$. Therefore
```math
 |K_{xy}U(r(x,y))|\le a^{-10}\quad(x\ne y). \qquad (5)
```
For $`r\gt s`$ use $`(2\theta)^r`$. In the first case $`\theta=O(a^{-1/3})`$ and $`r\ge33`$. In the second $`2\theta\le\exp(-10)`$ eventually and $`r\gt\ln a`$. The function $`U(r(x,y))`$ has degree at most $s$ in the digits of $y$.

## Recovering complete words

Here are the details needed to use the two decoding rules at the new parameters. A changed address has two endpoints, its data words from $A$ and $B$, with table signs $`-1,+1`$. Fix one endpoint $v$ at $x$ of table sign $`\sigma`$. Choose a position distinguishing it from the other endpoint at $x$. A test $J$ requires agreement with $v$ at that position and at up to $t$ further data positions, allowing repeats. For any data coordinate $j$, define
```math
 g_j(y)=U(r(x,y))
 \left(\mathbf 1_{J(B(y))} B_j(y)-\mathbf 1_{J(A(y))} A_j(y)\right).
```
These data indices refer to the $w$-bit words. A character of degree at most $h$ times the distance polynomial expands into functions of up to $`h+s`$ digits per term. Including the block digits, test and output coordinate uses at most $`b+h+s+t+2=k`$ named positions. The equal counts cancel each term in the inner product with $`g_j`$. Thus $`Pg_j=g_j`$ and
```math
 \sum_y K_{xy}g_j(y)=\sum_y E_{xy}g_j(y). \qquad (6)
```
The identity holds separately for every test chosen at any endpoint. Unchanged addresses contribute zero. The diagonal contribution on the left is exactly $`\sigma v_j`$.

Call a match an endpoint of another changed row within distance $d$ of $x$ passing the test. Use one common sample for the whole block, independently keeping each changed row with probability $`p=a^{-4}`$ and storing both its words and address.

**Few matches.** If some test has at most $`a^6`$ matches, fix one before sampling. By (5) and the support of $K$, the left side of (6) is within $`a^{-4}`$ of $`\sigma v_j`$. Estimate the right side by
```math
 Z_j=p^{-1}\sum_{y\ \mathrm{sampled}} E_{xy}g_j(y).
```
This has the indicated mean, and independent sampling, (4) and $`|g_j|\le a^s`$ give
```math
 \mathrm{Var}(Z_j)=\frac{1-p}{p}\sum_y E_{xy}^2g_j(y)^2
 \le a^4 a^{-300-2s} a^{2s}=a^{-296}.
```
Declare a literal exception if any of its $w$ estimates deviates from the mean by more than $`1/8`$. The probability is at most $`64w a^{-296}\le a^{-20}`$. Store the $`n+1`$ distance coefficients of $E$ rounded with absolute error at most $`2^{-3a}`$. This adds at most $`q a^{s+4}2^{-3a}\lt1/8`$ to the error, since $`s=O(\ln a)`$. On every remaining endpoint the signed rounded estimate crosses $`1/2`$ exactly for a one bit. The stored test works for all output bits, including those on which both words agree.

**Many matches.** Otherwise every test has more than $`a^6/2`$ distinct matching rows. The probability some test misses the sample is at most
```math
 (w+1)^t\exp(-a^2/2)\le a^{-20},
```
by padding lists with blanks and using $`t\ln(w+1)=o(a^2)`$. Declare that endpoint a literal exception on this event. For a remaining endpoint consider the sampled matches to its distinguishing position. There are at most $`2(a+1)^d`$, by specifying up to $d$ flips and a side. For every distribution on the data positions some such match has disagreement mass at most $`1/4`$. Otherwise on $t$ independent draws the probability that **any** of them agrees with every draw is at most
```math
 2(a+1)^d(3/4)^t\lt1,
```
contrary to hitting every test.

Start all position weights at one. For $`l=\lceil100\ln a\rceil`$ rounds choose a sampled match wrong on at most a quarter of their weight and double all weights where it errs. Total final weight is at most $`w(5/4)^l\lt2^{l/2}`$ eventually. Even a tie on a single coordinate would give that coordinate weight at least $`2^{l/2}`$. Thus strict majority recovers the entire word. Save each chosen match as at most $d$ digit flips and a side.

**A fixed description.** The expected total number of sampled rows and literal exceptions over both sides is at most $`qa^{-4}+2qa^{-20}`$. Fix a single outcome with that total at most $`2qa^{-4}`$. Tests and votes are fixed in preparation and the reader is deterministic. Each literal entry or sampled pair costs $`O(a^2)`$ bits with names. Flags, fields and the two endpoint records for all rows cost
```math
 O\big(q(1+t\ln a+l d\ln a)\big)
 =O\big(qd(\ln a)^2\big)=O(qR).
```
Polynomial-size headers and radial coefficients fit as $q$ is exponential. In particular at the assigned deviation $`d=O(\ln a)`$, so the description uses $`O((\ln a)^3)`$ bits per address on average. Fixing a reference table in any profile, all descriptions for the blocks determine any other member, with the reference supplying the unchanged rows. This also bounds the log of the number of tables in one profile by $`O(mR)`$. No cost of accessing that reference is implicit in the movement bound below.

**One local lookup.** Scan the records with a moving binary register. For a literal exception or a vote compare names in a list. For an estimate scan sampled pairs, compare their data to the saved test, and use the distance to the selected address to fetch the rounded coefficient. Keep a common scale $`2^{3a}`$. Even when $s$ grows, the products defining $U$ have $`O(s\log a)=o(a)`$ bits and division by $`s!`$ is exact. The absolute sum before scaling is at most $`2q a^{s+4}`$ so signed accumulators and coefficients require $`O(a)`$ bits each. An $`O(a^3)`$ register suffices including the radial table, both words, test, votes, address and scratch. A one-site shift costs its length by a sweep and return. With schoolbook arithmetic, even allowing $`O(a^3)`$ field comparisons each scanning $`O(a^3)`$ bits and a register sweep for each bit access, $`O(a^{20})`$ moves per record suffice, including multiplication and long division on $`O(a)`$ bits. There are $`O(q+1)`$ records and at most $`O(a)`$ passes including one per vote. This fits the claimed $`O(a^{24}(q+1))`$ local budget with room for setup. The reader never constructs a projection or chooses a sample.

## From storage to movement

Apply the [placement and replay construction](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interleaving/transfer.md#grouping-the-real-scan) at the new $R$. We spell out the dependence, since transporting a binary address throughout a scan of length $m$ could use the entire budget we seek to beat. Take
```math
 G=\lceil(a/(R\log_2 a))^{1/3}\rceil,\qquad H=\lceil m/G\rceil .
```
Then $`R\log_2 a=o(a)`$, $`G\to\infty`$, $`qR=o(H)`$ and $`a^{24}(q+1)=o(m)`$. All nonexponential parameters and all routing label ranges are polynomially bounded in $a$.

Permute only the four slots per changed row, sorting this subsequence by row, sign and copy. All other slots stay fixed. For the first physical row one in an unchanged slot, acceptance forces the identical mate and zeros in every changed slot, so both decisions agree. Before this hit the scan can replace the preceding payload by its parity at the first earlier physical payload slot. The prefix has at most three ones after this replacement, including up to two column ones. The real suffix remains in place. For a changed hit the paired order and the local record give direct validation and the **target** answer for any column.

The input groups in the pinned proof have cumulative position plus $R$ times last changed address in the same bin of width $H$. Thus there are $`O(RG)`$ groups and each needs at most $`O((H/R+2q)R)=O(H)`$ cells for the descriptions, even with holes in the address range. With one possible change of column name, refining by position and the two source movement totals for the possible parities still gives $`O(RG)`$ visits. This uses the linear through-halt bound also on the dummy words. Each visit costs $`O(G^2H\log a+\mathrm{poly}(a))`$ moves including routing past the two periodic copies of the initial work tape. They place either possible head block in the same selected slab. On an unchanged hit a script of at most four events, identified by work site and ordinal of a fresh request there, restores the chosen start. Only one short replay needs a mobile long counter. The continuation is on the actual input, so delayed checks and arbitrary lengths are preserved. An absent dummy request can only give a rejection. On a changed hit the scan checks the row mate, all remaining bits and the exact marker, then returns with the short column name. All of these uses of the pinned construction depend on the flags, whole-word lookup and linear source bound, independently of $k$.

The total, including return travel and at most one local lookup, is
```math
 \begin{aligned}
 O\big(RG^3H\log a+aH+m+a^{24}(q+1)+\mathrm{poly}(a)\big)
 &=O\big(m(R G^2\log a+a/G)\big)\\[0pt]
 &=O\big(m a^{2/3}(R\ln a)^{1/3}\big).
 \end{aligned}
```
This proves (2). Substituting $`\Delta=\sqrt{a\log_2 a}`$ gives (1). A fixed control may cover finitely many smaller sizes directly. The proof provides an upper bound on the optimum over all target permutations. It does not claim that storing answers alone supplies this bound.
