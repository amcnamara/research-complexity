# Fractional covers can underestimate the cost of an exact chain

**EQUIVALENCE · [cover obligation](../../../../../../OBLIGATIONS.md) · counterexample.** In the [fixed-length model](../../../../../../BASELINE.md#contract), the proposed bound $`O(a+b+\sqrt{wb})`$ fails. Even with $a=0$, the optimum can grow as $`b\sqrt{w}`$. The example needs only one bit of output. See the [prior argument and controls](comparison.md) and [verification record](result.md).

The supplier picks one position per row. The reader can exclude up to $d$ positions in a requested row. Two different tables agree at most $d$ times. The reader can therefore hide every agreement between them. A supplier message that leaves more than $d$ positions possible in that row forces the observer to distinguish **all** the tables, even though each individual comparison needs just one unexcluded entry.

## Task and result

Write $`[k]=\{1,\ldots,k\}`$ and use base-two logs. Fix integers $`d\ge 2`$, $`n\ge d^2`$, and set

```math
t=2(d+1),\qquad m=n^2,\qquad L=n^{d+1}.
```

Use a public family $`\mathcal V\subseteq[m]^n`$ of exactly $L$ words, any two distinct words agreeing in at most $d$ positions. Call these words tables.

* The supplier sees $`x\in[n]^t`$.
* The observer sees $`y=(u,V)\in[t]\times\mathcal V`$.
* The reader sees $`z=(v,S,G)`$, with $`v\in[t]`$, $`S\subseteq[n]`$, $`|S|\le d`$ and $`G\in\mathcal V`$.

The legal triples are exactly those satisfying both conditions

```math
\begin{aligned}
P(x,z)&\iff x_v\notin S,\\[0pt]
Q(y,z)&\iff u=v\ \land \left(V=G\ \lor\ \forall i\notin S,\ V_i\ne G_i\right).
\end{aligned}
```

Return the bit $`[V=G]`$. Every question has a legal observer input, including $`(v,G)`$. For a fixed question the legal supplier and observer inputs form a product. Local work and codebooks are free. All messages are deterministic, fixed binary length, with zero error on every legal triple.

Write $w$ for the minimum fractional weight and $r$ for the minimum number of complete rectangles covering $P$. Each fractional weight is nonnegative and each pair in $P$ needs coverage at least one. Let $`b_*`$ be the minimum separate cost from $`(x,y)`$ to the reader. Then

```math
\begin{aligned}
a&=0,\qquad \log n\le b_*\le b=\lceil 3\log n\rceil,\\[0pt]
td&\le w\le 4td,\qquad t\,d(d+1)/2\le r\le tn,\\[0pt]
\min_{\text{exact chains}}\max(p,q)&=\lceil\log L\rceil=\lceil(d+1)\log n\rceil.
\end{aligned}
```

For $`n=2^d`$ and $`d\ge4`$ the optimum is $`d(d+1)`$ while the proposed expression is $`O(d^{3/2})`$. Even $`n=d^2`$ gives order $`d\log d`$ versus $`O(d\sqrt{\log d})`$, with $`w=\Theta(d^2)`$ and $`r=\Theta(d^3)`$ in this latter case. These comparisons hold with the displayed code or the optimal separate lengths.

## Tables and separate codes

Take any maximal family of words with the required agreement bound. Each chosen word covers at most $`\binom{n}{d+1}m^{n-d-1}`$ words agreeing with it in at least $`d+1`$ positions, including itself. Choose the positions and fill the rest arbitrarily. Maximality makes these sets cover all $`m^n`$ words. The family thus contains at least

```math
\frac{m^{d+1}}{\binom{n}{d+1}}\ \ge\ (m/n)^{d+1}=L
```

words. Retain any $L$. This is the elementary greedy distance packing argument.

The first separate decoder compares $V$ and $G$ without seeing $x$. For the second, send $`(i,V_i)`$ where $`i=x_u`$. This takes $`\lceil\log(nm)\rceil=b`$ bits. The reader returns $`[V_i=G_i]`$. Both promises are needed to ensure that $i$ lies outside the exclusion set and equality there decides equality of the tables.

## Lower bound against every supplier partition

Take any chain $`D(B(A(x),y),z)`$. For a first message $c$, write $`F_c=A^{-1}(c)`$ and $`I_{c,u}=\{x_u:x\in F_c\}`$. We prove the dichotomy

```math
n^t\le 2^p d^t\qquad\text{or}\qquad L\le 2^q. \qquad (1)
```

If every projection has at most $d$ elements, each fiber is contained in the product of its projections and has size at most $`d^t`$. Summing over the at most $`2^p`$ messages proves the first inequality.

Otherwise fix **one** $c,u$ with $`|I_{c,u}|\gt d`$. For any distinct $`V,W\in\mathcal V`$, put

```math
S=\{i:V_i=W_i\},\qquad z=(u,S,V).
```

The same question accepts both $`(u,V)`$ and $`(u,W)`$ under $Q$, with opposite required answers. Since $`|S|\le d`$, some $`x\in F_c`$ has $`x_u\notin S`$. This single supplier works for both triples. Thus $`B(c,(u,V))\ne B(c,(u,W))`$. The question and supplier may depend on the pair, but the row and first message are fixed. This proves injectivity on all $L$ tables and the second inequality in (1). Nothing assumes a special observer encoding or a separate decoder for each fiber.

Now $`(n/d)^t\ge n^{t/2}=L`$. Either branch costs at least $`\lceil\log L\rceil`$ bits at one boundary. Conversely, take $p=0$ and send the index of $V$. The reader compares it with $G$. This attains the lower bound.

To see the lower bound on $`b_*`$, take any second separate code and run it on $`d+1`$ public constant supplier words with distinct symbols. With $p=0$, the observer can send all these codes. The reader chooses a symbol outside $S$ using $z$ alone. Since the answer is independent of the supplier and $Q$ is unchanged, this works. Equation (1) forces $`(d+1)b_*\ge\log L`$.

## What each cover costs

For each row $v$, choose a random subset $R$ of $`[n]`$ by including each symbol independently with probability $`1/(2d)`$. The rectangle

```math
\{x:x_v\in R\}\times\{(v,S,G):R\cap S=\varnothing\}
```

is complete in $P$. For every pair with this row in $P$, inclusion of $`x_v`$ is independent of avoiding $S$, which has probability at least $`1-|S|/(2d)\ge1/2`$. Give each rectangle $`4d`$ times its probability, merging repeats and dropping empty rectangles. Every pair has weight at least one. This finite fractional cover costs at most $`4td`$. The protocol uses no random bits.

For the lower bounds fix the default symbol $n$ and a table $`G_0`$. Restrict to suppliers with one nondefault symbol $i$ at row $u$ and questions $`(v,\{n\}\cup T,G_0)`$ with $T$ a set of at most $`d-1`$ nondefault symbols. The resulting matrix has $t$ diagonal blocks, each with incidence $`i\notin T`$. Off those blocks all entries vanish. A complete rectangle can hit just one block. Inside each block restrict to $d$ symbols and take as questions the complements of singletons within those symbols. This gives an identity of order $d$. Any rectangle hits at most one of the $`td`$ selected diagonal pairs, proving $`w\ge td`$.

An integral cover costs at most $`tn`$ by taking $`R=\{i\}`$ for each row and symbol. To lower-bound the **minimum** integral cover, discard rectangles missing the restricted matrix. In each block let $`F_i`$ be the set of rectangle indices containing supplier $i$ on their left. For any $T$ as above omitting $i$, a rectangle covering $`(i,T)`$ must exclude all suppliers in $T$. Hence $`F_i`$ is not contained in the union of any $`d-1`$ or fewer other sets. This is the classical cover-free family condition.

For completeness, $N$ sets with no set covered by at most $k$ others require at least $`\min\{N,(k+1)(k+2)/2\}`$ ground points. The empty family needs none. For $k=0$ each set is nonempty. If every set has a point private to it, there are at least $N$ points. Otherwise a set without a private point has at least $`k+1`$ points, since each point can be covered by one other set. Delete this set and its points. The remaining sets satisfy the condition for $`k-1`$, since any covering union could have been supplemented by the deleted set. Induction gives the bound. Apply it with $`N=n-1`$, $`k=d-1`$ in each block and use $`n-1\ge d(d+1)/2`$.

The cover gap concerns the legality matrix alone. Equation (1) independently charges actual communication. The construction imposes this observation order and exact worst-case correctness. It gives no lower bound if the observer can see the question early or has an error allowance, and makes no claim about unrestricted computation.
