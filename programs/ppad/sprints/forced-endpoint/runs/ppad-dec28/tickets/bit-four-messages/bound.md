# A wide fourth reply is necessary when the other fields are short

## Claim

Use the [full unique split](prints.md#domain-and-layout). A deterministic protocol has four messages $`\alpha,\beta,\gamma,\zeta`$ from the successor holder, predecessor holder, successor holder and predecessor holder respectively. Each party sees its whole print and all earlier messages when speaking. The successor holder finally decides privately. Local computation and message boundaries are free. The only requirements, including length bounds, are on unique inputs. No information about a proposed witness, position or transcript structure is required.

Let $A$ be the maximum **combined** length of the first two fields, $C$ the maximum third length and $Z$ the maximum fourth length. Maxima may come from different inputs. Already on the [one family of short paths](prints.md), for all sufficiently large $m$,

```math
     Z\ge \tfrac12 n\log n
       \qquad\text{or}\qquad (m+A)(m+C)=\Omega(mN). \qquad (1)
```

Here and below an asymptotic alternative uses a uniform positive constant in the second inequality whenever the first fails. In particular, for maximum total length $`D_{\rm tot}`$,

```math
                D_{\rm tot}=\Omega(m\sqrt{\log m}).
```

Indeed $`n\log n=\Theta(N)`$, $`N=\Theta(m\log m)`$ and each of the three budgets is at most $`D_{\rm tot}`$. This also covers always-correct randomness with worst-case length bounds by fixing tapes simultaneously on the finite promised domain. It gives no expected-cost or bounded-error claim.

## A finite choice of scale

Take $n,p$ as in the [layout](prints.md). Put $`\varepsilon=2^{-15}`$. For every power of two $`1\le k\le p`$ let $h=p/k$. We prove, uniformly in the choice of scale,

```math
    A\le\varepsilon nk,\quad C\le\varepsilon nh
          \quad\Longrightarrow\quad Z\ge\tfrac12 n\log n. \qquad (2)
```

Only the analysis chooses a scale. All tests use the same print family. We may assume both hypotheses.

Restrict $D,X,Y$ separately to balanced arrays, meaning that each $p$-bit column occurs exactly $`n/2^p`$ times. Let $R$ be arbitrary. A balanced array is in the largest column type by the multinomial formula, since transferring one occurrence from a count to another smaller by at least two increases the number of orderings. There are at most $`(n+1)^{2^p}`$ types. Thus we lose at most $`\lambda=3\cdot 2^p\log(n+1)=o(n)`$ bits in the logarithm of the number of inputs.

The cap zero ensures every successor occurs on a promised pair, so fewer than $`2^{A+1}`$ different first fields are possible. Fix a first field with at least $`2^{4np-\lambda-A-1}`$ inputs. Read consecutive blocks of $h$ rows from all four arrays together. A prefix tree of $k$ levels has at most the maximum branching raised to $k$ leaves. Some fixed prefix of $e$ rows, $`0\le e\le p-h`$, therefore has a set $`\mathcal L`$ of next blocks with

```math
 |\mathcal L|\ge 2^{4nh-(\lambda+A+1)/k}
                  \ge 2^{4nh-2\varepsilon n}.
```

For each child choose one whole successor print witnessing the prefix, that child and $`\alpha`$. Its later rows can be arbitrary. All prefixes through a given row of a balanced array are balanced as well, since projecting uniform columns remains uniform.

## Many private permutations survive

Let $`\Pi`$ consist of permutations for which $`Y_j=X_j\circ\pi`$ throughout the fixed prefix. The histograms agree. Pair positions bijectively inside corresponding history classes to see that $`\Pi`$ is nonempty. A uniform permutation applied to the prefix of $X$ gives each possible rearrangement equally often, since composition with a fixed bijection between any two rearrangements transports their fibres. There are at most $`2^{ne}`$ rearrangements, hence $`|\Pi|\ge n!\,2^{-ne}`$.

For **each** child, balance of $X,Y$ through row $e+h$ supplies a permutation in $`\Pi`$ matching that child as well. For uniform $`\pi\in\Pi`$, the probability of matching is at least $`2^{-nh}`$. Indeed the rearranged next block has at most $`2^{nh}`$ values, and the same equal multiplicity holds inside the prefix condition. Explicitly, let $s,t$ realize two such values. Right composition by $`s^{-1}\circ t`$ sends the fibre of $s$ bijectively onto the fibre of $t$ and preserves the prefix.

For each $`\pi`$, at most $`2^{3nh}`$ children match, since $Y$ is then forced by $X$. The average is at least $`2^{3nh-2\varepsilon n}`$. Splitting the sum at half this lower bound gives a set $`\Pi_*`$ satisfying

```math
 |\Pi_*|\ge n!\,2^{-ne-2\varepsilon n-1},\qquad
 \#\{\text{matching children for each such permutation}\}
             \ge 2^{3nh-2\varepsilon n-1}. \qquad (3)
```

[Extensions.lean](Extensions.lean) checks the histogram bijection, the fibre bound and the incidence estimate. This is where fixing the successor's first field before choosing a permutation matters. Sending information about the relation between $X$ and $Y$ in that field has already been allowed.

## One predecessor for many independent targets

Fix $`\pi\in\Pi_*`$ temporarily. For each matching child its marker block is the next $h$ rows of $D$, and the free blocks are $X,R$. Write $`Q=2^n`$ for the size of a row alphabet. Retain only markers with at least $`2^{2nh-2\varepsilon n-2}`$ distinct free block pairs. At most half the lower bound in (3) is discarded since there are at most $`2^{nh}`$ markers. No marker has more than $`2^{2nh}`$ alternatives, so at least $`2^{nh-2\varepsilon n-2}`$ markers survive.

Use the [two-column lemma](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/array.md#statement) with the balanced common marker prefix. Its assumptions hold since $`kh=p\le(\log(16n))/64`$ and $`2\varepsilon n+2\le n/1024`$. It yields $k$ surviving marker blocks $`D^1,\ldots,D^k`$ such that on the stack of the prefix followed by these blocks, any vector of $`e+kh`$ bits is the XOR of two distinct column positions. Denote the sets of free block pairs by $`\mathcal X_u`$ for $`1\le u\le k`$. For each $`(x,r)\in\mathcal X_u`$ use the chosen successor with data $`x,x\circ\pi`$ and guards $r$ in that marker block. Permutations act within each row.

Independently select one target $`(x^u,r^u)\in\mathcal X_u`$ for every $u$. Form **one** predecessor print for this tuple. Set the cap to $J=e+h$ and use $`\pi`$. Prescribe the following outputs of $F,G,H,K$ on the marker stack.

| Rows | $F$ | $G$ | $H$ | $K$ |
| --- | --- | --- | --- | --- |
| Common prefix | Previous marker, starting at zero | Prefix guard | Prefix first data | Prefix second data |
| Block $u$ | Previous marker within this block, starting at $`D_e`$ | $`r^u`$ | $`x^u`$ | $`x^u\circ\pi`$ |

For the first block row the previous marker is always the last **common** marker, taken zero at $e=0$. Each of the $`4n`$ output bits specifies one vector across the stack. Use one realizing pair of names per vector, with arbitrary reuse. These choices depend on the tuple and permutation and can be fixed once. They do not depend on which successor will actually be tested.

On the selected successor for sample $u$ and pair $`(x,r)`$ the first $e$ comparisons all pass and the suffix beyond $J$ is disabled. At active row $j$ the two flags reduce to

```math
                [r_j=r^u_j],\qquad [r_j=r^u_j]\,[x_j=x^u_j].
```

In particular each tuple has a promised mate with the fixed first message by taking its own target at any sample. The reply $`\beta`$ is thus charged even though replies on other pairs could be free.

## Let the third field depend on the whole reply

Take a largest class of tuples with identical $`\beta`$. There are fewer than $`2^{A+1}`$ possible replies at this fixed $`\alpha`$. The cardinality of any class is at most the product of the sizes of its coordinate projections. For some $u$ the projection $`\mathcal V`$ on that coordinate satisfies

```math
 |\mathcal V|\ge 2^{2nh-2\varepsilon n-2-(A+1)/k}
                  \ge 2^{2nh-n/1024}.
```

Every projected pair has an actual tuple lift with these first two messages. Its successor facing that lift is promised, so $`|\gamma|\le C`$ on all these successors. The projection can have arbitrary correlations.

For each fixed data word $x$ work in its guard fibre $`\{r:(x,r)\in\mathcal V\}`$. For a boundary $i$ between zero and $h$, discard a guard word if there is no word in this **original fibre** with the same prefix through $i$ and a different guard at every later row. For each prefix with any bad word, every word of the fibre at that prefix agrees with that bad word at some later row. Hence at most $`(h-i)Q^{h-i-1}`$ words occur there if $`i\lt h`$, with zero loss at $i=h$. Summing over prefixes, boundaries and data words loses at most

```math
                  h(h+1)Q^{2h-1}\le|\mathcal V|/2
```

for all sufficiently large $n$. Use the union of the marked bad sets, always testing in the original fibre. This is [suffix trimming](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/Trim.lean) applied to guards alone.

Now fix one entire guard sequence $`\rho`$ and one **third** message $`\gamma`$ retaining at least

```math
          \frac{|\mathcal V|}{2Q^h 2^{C+1}}
                    \ge 2^{nh-n/1024-C-2}
```

different data words. [Guards.lean](Guards.lean) checks this loss and grouping step. The third message may disclose the marker block, the sample index, the whole guard sequence or any other function of the successor print and the previous fields. A mate needed later may induce a different third field on its own successor. It is used only to **choose a predecessor**.

By the maximum branching argument some prefix of these data words has at its next position $`1\le i\le h`$ at least

```math
                  2^{n-(n/1024+C+2)/h}
```

distinct row values. Choose one row value $`d_*`$ and one of its words. At boundary $i$ take its guard mate as above, retaining the data of that word. Lift this pair to one tuple of the reply class and use its predecessor $`P_\pi`$. Remove $`d_*`$ from the row choices, leaving a set $V$ of size at least $`2^{0.99n}`$ for large $n$ since $`C\le\varepsilon nh`$. For each $`d\in V`$ fix one corresponding retained successor $`S_\pi(d)`$.

All these successors paired with $`P_\pi`$ have both flags true up to but excluding row $i$ of the block, then entry alone, then neither flag ever again. The data differ from $`d_*`$ at the exit, and the guard mate defeats all later entries and exits. They are promised red pairs. Thus $`P_\pi`$ sends a common, charged fourth message $`\zeta`$ after the chosen three fields.

## The same successor against another permutation

Repeat for every permutation in (3). Group them by the record

```math
       (\beta,\gamma,\zeta,D^u,\rho,i,
          \text{both active data sequences strictly before }i).
```

The earlier prefix, $e,h,J$ and $`\alpha`$ are common. It suffices to store **one marker block**, even if the other sampled blocks, sample labels and tuple lifts vary with the permutation. The record is for counting only. There are fewer than

```math
                       h\,2^{A+C+Z+3+4nh}
```

records, allowing every message length up to its stated cap.

Fix a representative $`\pi`$ of one record and use its $V$ and $`S_\pi(d)`$ throughout. For any $`\tau`$ in that record, pair these same successors with $`P_\tau`$. The marker inputs to the four lists are unchanged through the cap. Earlier comparisons still pass, including the permutation tests, because **both** earlier data sequences agree with those used for $`\tau`$. At $i$, suppose $`d\circ\pi\ne d\circ\tau`$. Entry now fails. Exit also fails, since the two targets there have the form $`z,z\circ\tau`$ and the actual data are $`d,d\circ\pi`$. Every later active guard disagrees by the common $`\rho`$ and the mate chosen for $`\tau`$. All remaining flags vanish by the cap. This is a promised blue pair with exactly the same successor input as for the red pair.

The first field is fixed. The reply is the recorded one for $`P_\tau`$. The third field is unchanged on this successor at that reply, so the recorded fourth field also applies. The private decoder cannot give opposite answers. We conclude

```math
           d\circ\pi=d\circ\tau\quad\text{for every }d\in V .
```

No conclusion about the answer is needed on a cross pair where these vectors agree. This protects all free off-promise answers.

## Count the record multiplicities

Group the $n$ bit positions by identical columns on $V$. If there are $v$ groups then $`2^v\ge |V|`$, so $`v\ge0.99n`$. Within this record every permutation maps each position to the same column group. Record the inverse permutation on all but one representative of each group. This determines the permutation, since every unassigned position must map to its group's remaining representative. There are at most $`n^{n-v}\le n^{0.01n}`$ permutations in the record. [Record.lean](Record.lean) verifies the arbitrary four-field decoder collision and the multiplicity bound using the [earlier column lemma](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/Columns.lean).

Combining with (3) yields

```math
     \log(n!)-ne-2\varepsilon n-1
       \le \log h+A+C+Z+3+4nh+0.01n\log n.
```

Use $`\log(n!)\ge n\log n-O(n)`$ by integration, $`e,h,k\le p\le(\log n)/64`$ and the two hypotheses of (2). The coefficient remaining for $Z$ is at least $`1-0.01-(5+2\varepsilon)/64-o(1)\gt1/2`$. This proves (2).

## Optimize

Suppose $`Z\lt n\log n/2`$. If $`A\gt\varepsilon np`$, then $`(n+A)(n+C)\ge\varepsilon n^2p`$. Otherwise take the smallest power of two $k$ at least $`\max\{1,A/(\varepsilon n)\}`$. Then $`k\le p`$ and $`k\le2\max\{1,A/(\varepsilon n)\}`$. Now (2) forces $`C\gt\varepsilon np/k`$, so

```math
                      (n+A)C\ge \varepsilon^2 n^2p/2 .
```

This proves (1) and the strengthened bound on the third field when $A$ is small. In particular the last reply must already have linear print length if both earlier budgets are below the square-root order.
