# Fewer coin inputs in the same circuit

The [one-NOT construction](internal.md) needs positive tests $`U\subseteq B`$ of sizes $L$ and $`2L`$ among $`H=3L+1`$ equally likely coin words. A third positive test $W$ must satisfy

```math
F(x)=1\quad\Longleftrightarrow\quad \exists z\notin B,\ W(x,z)=1. \qquad (5)
```

Only existence matters. This section gives two replacements for the paired representation. Both leave (2) unchanged. All costs below charge the entire DAG, including every test on the random inputs.

## Linear size with any constant excess rate

For each fixed $`\epsilon\gt0`$ one may use at most $`(1+\epsilon)n+O_\epsilon(1)`$ fair bits at gate cost $`O_\epsilon(s+n+1)`$. Again discard irrelevant coordinates first for linear cost in $`s+1`$ alone.

Choose a large even constant $k$ and let $`d=\lfloor\log_2\binom{k}{k/2}\rfloor`$. Then $`d\ge k-\log_2(k+1)-1`$ since the largest binomial coefficient is at least the average. Take $k$ large enough that $`k/d\le1+\epsilon`$. Break the data into $`\lceil n/d\rceil`$ blocks, padding the last. Each string on $d$ positions can be encoded by a different weight-$`k/2`$ word on $k$ bits. Map any unused such words to the all-zero string. Both signs of every decoded bit can be implemented by positive DNFs on that layer at cost depending only on $k$. Each layer word is isolated there by the AND of its present coordinates.

Use $k$ coins per block and two more coins in the low word. Let $M$ count all possible low words. Define a positive test $J$ accepting if either extra bit is one or any block is above weight $`k/2`$. Let $D$ count the low words where $`J=0`$, so $`D\le M/4`$. Now take the same two prefix bits and formulas (3) as before, with the new $J$ and $`R=(M+2)/3-D`$. Again $`0\le R\le S`$ and the counts are unchanged. Require prefix bit $b$, weight at least $`k/2`$ in every block, and the source and domination tests on the decoded bits as in (4). Outside $B$ the prefix is $01$ and each block is on its layer. This proves (5). The number of low bits is even, and rounding, extra bits and prefix cost only a constant depending on $`\epsilon`$.

## A middle word naming a whole chain

For even $`n\ge6`$ there is also a construction using **exactly** $`n+2`$ fair bits at cost

```math
O\left(n^2+(s+1)\log(n+1)\right). \qquad (6)
```

Use a partition of the Boolean cube into saturated symmetric chains. Each chain changes a single zero to a one at each step. Its first and last weights add to $n$. Thus every chain has exactly one word of weight $`n/2`$. The [de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk construction](https://pure.tue.nl/ws/files/4373475/597494.pdf#page=2) suffices. We specify the partition and its gate cost here.

Start with the empty word. When a bit is appended, split the product of an old chain $`v_0,\ldots,v_l`$ with the new bit into

```math
(v_0,0),\ldots,(v_l,0),(v_l,1)
\quad\text{and}\quad
(v_0,1),\ldots,(v_{l-1},1).
```

Discard an empty second chain. These sequences partition the product, are saturated and increase the sum of the two endpoint weights by one. In each chain some coordinates are fixed. The others are free in their original order, with an initial segment of ones followed by zeros. In the first new chain append the new position to the free list. In the second fix the last old free position to zero and the new one to one. The second case occurs exactly when the new bit is one and some old free bit is zero.

Given any member of a chain, these rules recover all its members with $`O(n^2)`$ ordinary gates. Scan the prefixes, maintaining indicators for fixed ones and free positions. At each extension a backward sweep finds the last free position, and an OR detects any free zero. This costs $`O(n)`$ per stage. Count free positions in all prefixes by a unary threshold table updated by one input bit at a time. In member $j$ a free position is one exactly when its prefix count is at most $j$. This also produces copies of the final word for indices beyond the chain length. Materialize the $`n+1`$ words for $`0\le j\le n`$ in $`O(n^2)`$ gates in total.

On this ordered list find the first word $y$ accepted by the given source, or report none. This is possible by monotonicity of $F$. Use a balanced binary search with a sentinel after the list. At one depth there is exactly one active interval. Select the corresponding pivot word with interval flags, use **one copy of the source at that depth**, then update all flags. There are $`O(n)`$ pivots across the full search tree, so the selection and final readout cost $`O(n^2)`$. Source evaluations cost $`O((s+1)\log(n+1))`$.

So far the computation uses only the proposed chain name. On its fixed layer we can supply both signs of every input bit by positive gates. In a word of weight $`n/2`$ the complement of one bit tests whether all other positions together have at least $`n/2`$ ones. To obtain all complements in $`O(n^2)`$ gates, precompute all prefix and suffix thresholds by the same unary update. For each omitted position OR over all splits of $`n/2`$ between its two sides. Evaluate both signs of every subsequent ordinary gate. This makes the chain search entirely positive at a constant-factor cost. Only the final test uses the actual data, demanding that a first accepted word exists and $`y\le x`$, as in (4). None of these intermediate signals has to be accurate outside the chosen layer.

### Fitting the chain names into the right fraction of coins

The low word $z$ now has $n$ bits and $`M=2^n`$. Use two more bits $a,b$ as before. Order the low words first by weight, then by increasing binary value. Let $`Q_t`$ denote membership among the words after skipping the first $t$ in this order. This is positive and costs $`O(n^2)`$. Take the boundary weight $j$ and boundary binary value $c$. Test weight above $j$ OR weight at least $j$ AND binary value at least $c$. Constants cover the extreme cases.

Let $D$ be the number of words of weight at most $`n/2`$. Put

```math
D=\frac{M+\binom n{n/2}}{2},\qquad
K=\frac{4M+2}{3}-2D,\qquad S=\frac{2M+1}{3}.
```

We have $`0\le K\le D\le M`$ and $`K\le S`$. Indeed $`\binom n{n/2}/M`$ starts at $`20/64`$ for $`n=6`$ and decreases when $n$ grows by two, by the ratio $`(n+1)/(n+2)`$. Use

```math
B=Q_D\lor(a\land Q_K)\lor(a\land b),\qquad
U=(a\land b)\lor(a\land Q_S).
```

The numbers of low words outside $B$ at prefixes $00,01,10,11$ are respectively $`D,D,K,0`$. Thus $`|B|=2L`$, $`|U|=L`$ and $`U\subseteq B`$. For $W$ require $b$, weight at least $`n/2`$ and the final test from the chain search. Outside $B$ this forces prefix $01$ and the exact middle weight. If $`F(x)=1`$, the middle word of its chain yields a first accepted word below or equal to $x$. Conversely every accepted word below $x$ certifies $`F(x)=1`$. This proves (5) and (6). The middle layer can have vanishing relative mass because only one word is needed.

### Bit and gate tradeoff

For any even $`6\le r\le n`$ one can use only $`r+2`$ fair bits with size

```math
O\left(2^{n-r}\big(n^2+(s+1)\log(n+1)\big)\right). \qquad (7)
```

Use the chain construction on $r$ coordinates. For each fixed pattern on the remaining positions search for the first accepted completion along that chain with the pattern fixed. OR the tests, requiring the fixed ones to be present in $x$ as well. This again satisfies (5). In particular one can omit any fixed multiple of $`\log n`$ data positions at a polynomial factor in $n$. The exponent of $s$ remains one. Short lengths can use (3)–(4).

### A restricted optimum

Suppose a construction uses (5) with $`|B|=2L`$, $`2^h=3L+1`$ and for each coin word outside $B$ its accepting set in $x$ is empty or a **single principal upper set** $`\{x:x\ge y\}`$. This holds in (6). On the threshold at $`n/2`$, each minimal true input must then be the generator $y$ for some coin word. One may extend each such word to a maximal word outside $B$, since $W$ is positive in coins. Different minimal inputs still require different maximal words. The latter form an antichain of size at least $`\binom n{n/2}`$.

An antichain on $h$ bits has at most $`\binom h{\lfloor h/2\rfloor}`$ elements. Indeed a uniform maximal chain obtained by a random permutation meets it at most once, and meets each specified weight-$`j`$ element with probability $`1/\binom h j`$. Thus $`h\ge n`$. At $`h=n`$, equality for even $n$ would force **all** middle words outside $B$. That downset would have more than half the cube, exceeding $`(2^h+2)/3`$ for $`n\ge6`$. Since $h$ is even, $`h\ge n+2`$ as claimed.

This proves optimality only for the stated correction method. The threshold itself has an easy positive circuit. For unrestricted circuits the [earlier bit lower bound (10)](../neg-share-dyadic/coins.md#how-many-bits-as-a-function-of-the-input-length) at `beb89e357aac099794c7f572a173fb3024c848a6` gives order $`n/\log n`$ in the worst case for linear gate overhead times any fixed polynomial in $n$, using the sparse matching premise.
