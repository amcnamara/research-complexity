# A private comparison at each time

## Domain and prices

Use the [mutual-edge model](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/CONTROL.md). Each side holds its entire explicit map on $m$-bit vertices, successor $S$ or predecessor $P$. An edge goes from $x$ to $S(x)$ precisely when $P(S(x))=x$. A loop has both incidences. The source conditions are $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. On the unique domain there is exactly one nonzero vertex with just one incidence, and the required bit is its first coordinate. All other pairs have free answers.

Each of the $`2m`$ rows uses two arity bits, two one-based names of width $`\lceil\log_2(m+1)\rceil`$ and four table bits with unused fields padded with zeros. Thus the total print length is

```math
          N=2m(6+2\lceil\log_2(m+1)\rceil).
```

Only names vary in this construction. Every row reads at most two distinct coordinates, with arbitrary reuse across rows. All logarithms are binary.

## The private inputs

For sufficiently large $m$ let $p$ be the largest power of two at most $`(\log m)/64`$. Put $L=p+2$ and let $n$ be the largest multiple of $`2^p`$ such that

```math
             8n+L+2^L+3\le m.
```

Then $`n=(1/8+o(1))m`$, $`p=\Theta(\log m)`$, $`p\le(\log(16n))/64`$ and $`np=\Theta(N)`$. Small tests may use the layout with other positive parameters, $`n\ge2`$.

The successor holder has two binary arrays $D,X$ with $p$ rows of $n$ bits each, numbered from one. Write $D_0=0$. The lower bound will use balanced $D$, meaning every possible column occurs equally often. The print itself works for all arrays.

The predecessor holder has two lists $F,G$ of $n$ pairs of distinct positions in $`[n]`$, and a cap $`1\le J\le p`$. Each list acts on an $n$-bit row by taking the XOR of the indicated two positions for each output bit. Form the indicators

```math
 E_j = [j\le J]\,[F(D_j)=D_{j-1}]\,[G(D_j)=X_j],\qquad
                 1\le j\le p.
```

We will realize **exactly** the adjacent edges with flags $`1,1,E_1,\ldots,E_p`$ at successive times from zero through $L$. The same names in $F,G$ operate at every time. Both lists may be chosen jointly and any repetitions across rows are allowed.

## The public part of both maps

Adapt the [earlier subset clock](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/check.py) to $L$ steps. Primes denote coordinates at the head of a proposed mutual edge. The clock coordinates $`t_1,\ldots,t_L`$ satisfy the following proposal equations.

```math
 \begin{aligned}
 S:\quad &t'_1=1,\quad t'_2=t_1,\quad
             t'_i=t_{i-1}\land t_{i-2}\quad(3\le i\le L),\\[0pt]
 P:\quad &t_i=t'_{i+1}\quad(i\lt L),\qquad t_L=0 .
 \end{aligned}
```

Mutuality forces $`t_i=t_i\land t_{i-1}`$ for $`2\le i\lt L`$ and forces the last bit to zero. Hence the tail is a string of $r$ ones followed by zeros, $`0\le r\lt L`$, and the head is the corresponding string at $r+1$. All such clock pairs work.

Use one control coordinate $`H_A`$ for every subset $`A\subseteq[1,L]`$, with intended value $`[r\in A]`$ at time $r$. The empty subset has constant zero rows. The first physical coordinate is the subset of odd times at least three. For singleton $`\{i\}`$ the successor row is $`\neg t_1`$ if $i=1$ and $`t_{i-1}\land\neg t_i`$ otherwise. The predecessor row is $`t'_{i+1}\land\neg t'_{i+2}`$, taking missing bits as zero and simplifying.

For a larger subset split off its least singleton. In the successor row OR the controls for these two pieces shifted down by one, using $`\neg t_1`$ directly for a singleton shifted to zero. In the predecessor row OR the two controls shifted up by one, discarding times above $L$. Both shifted controls have smaller cardinality. Induction therefore forces all subset values on **both** ends of every mutual edge. The argument ranges over the full cube, including states which cannot be reached from zero. All predecessor clock and control rows vanish at zero.

## Payload and rejection of spurious edges

Use two banks $U,V$ of $n$ bits. The canonical payload is

```math
          U(j+1)=X_j,\qquad V(j+2)=D_j\qquad(1\le j\le p),
```

and zero at all unspecified times in each bank. For each payload bit $u$ let $A$ be its set of times with value one. The successor row copies $`H_{A-1}`$, shifting times down by one. This works since neither bank uses time one. The predecessor rows are $`V=F(V')`$ and $`U=G(V')`$. They are allowed to propose a payload entirely unrelated to the tail masks.

To verify it with binary rows, allocate three coordinates $a,b,c$ per payload bit. Set

```math
 \begin{aligned}
 S:\quad &(a',b',c')=(u\oplus H_A,\ 0,\ b\land\neg c),\\[0pt]
 P:\quad &(a,b,c)=(0,\ a',\ c').
 \end{aligned}
```

On a mutual pair, $`c=b\land\neg c`$ forces $b=c=0$, hence $`u=H_A`$. All six auxiliary bits are forced zero. Conversely a correct payload permits precisely that assignment. This avoids adding the comparison as a third input to either XOR row.

Use two more bits with $`(b',c')=(0,b\land\neg c)`$ and $`(b,c)=(t'_{J+3},c')`$. Use a permanent zero padding coordinate for $`t'_{L+1}`$, so even this row has a fixed arity and table. These bits admit exactly the zero assignment when the head time is at most $J+2$, and none otherwise. All padding rows on both sides are constant zero. The two banks and their auxiliary bits take $`8n`$ coordinates together. [Guard.lean](Guard.lean) checks both local equivalences.

## Exact edge list and free answers

The only possible states incident to mutual edges are now the canonical states at times zero through $L$, with zero auxiliary and padding bits. The head payload is already correct. In the first two transitions the predecessor sees zero markers and returns two zero banks as required. At time $j+1$ the head markers are $D_j$, the tail markers are $D_{j-1}$ and the tail data are $X_j$. This gives exactly the flags claimed above. The all-zero state is the canonical start, $P(0)=0$ and the first distinct head is mutual.

With sentinels $E_0=1$ and $`E_{p+1}=0`$, the nonzero endpoints are precisely the times $`2+i`$ for which $`E_i\ne E_{i+1}`$. Their first bits are $`i\bmod2`$. Thus the promise holds precisely when the tests are a prefix of ones followed by zeros, allowing either part to be empty. A prefix of length $i$ forces its parity. A later pass after a failure can give both colours. For instance take $p=n=2$, both lists repeating the only pair, $J=2$, both marker rows zero, $`X_1\ne0`$ and $X_2=0$. The flags after the first two edges are $0,1$, with endpoint times $2,3,4$. No reply on this pair is prescribed.

The [finite checks](wiring.py) exhaust all clock tails and auxiliary slots on the small layout. They also realize two samples with one common prefix and independently chosen target words through a **single** predecessor print.
