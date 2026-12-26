# How many pools are needed?

The [conditional sampling lemma](pools.md) remains useful for large exchanges. For the general **unconditional** cover one can do better. This also identifies a sharp obstruction to applying [the fixed-pool result](exposure.md) by a list alone.

A pool is a set of at most $n$ cells fixed before the input is known. It covers a witness $`\sigma_\pi\subseteq Y(\pi)`$ if it contains $`D_\pi=\sigma_\pi\setminus\pi`$. The positive map $Y$ has $`|Y(x)\setminus x|\le n`$ for every board. We count pools needed to cover all but $`n^{-C}`$ of uniform permutations with a witness. One can choose witnesses at will.

**Claim.** The worst-case log list length, for any fixed $`C\ge6`$, is

```math
\Theta\left(\frac{(\ln n)^2}{\ln\ln n}\right).                        \qquad (9)
```

The upper bound holds for **any** fixed witness choice. The lower bound holds even for short exchanges at one polynomial-cost query, allowing the list to use **any** witness that works. This measures a proof technique. It gives neither a lower bound on the overall repair cost for that particular query nor a procedure using the query to repair matching.

## Upper bound by sampling without pins

Take any family of density $`\alpha\ge n^{-C}`$ carrying chosen witnesses. For a fixed set of $s$ cells, let $Z$ count hits by a permutation. Under the unrestricted uniform law, a prescribed subset of $i$ cells occurs with probability at most $`1/(n)_i\le(e/n)^i`$ for $`i\le n`$, and with probability zero for larger $i$. Use the geometric mean of the largest $i$ factors of $`n!`$ and $`n!\ge(n/e)^n`$. Expanding an exponential moment as a product over the $s$ cells gives

```math
\mathbb E e^{\lambda Z}\le \exp\big(e(e^\lambda-1)s/n\big),
\qquad\lambda\ge0.
```

Take $`\lambda=(\ln\ln n)/2`$. Conditioning on the family multiplies this bound by at most $`1/\alpha`$. By Jensen the mean under the family is at most

```math
\frac{C\ln n+e(e^\lambda-1)s/n}{\lambda}
\le K(1+s/n),\qquad
K=\lceil (2C+2)\ln n/\ln\ln n\rceil
```

eventually. Repeat the [leave-one-out calculation](pools.md#pinning-and-sampling) with $`r=\lfloor n/(4K)\rfloor`$ samples and no pins. Their union $E$ of new cells has expected size at most

```math
n+rK(1+\mathbb E|E|/n),
\quad\text{so}\quad\mathbb E|E|\le5n/3.
```

The expected number of input hits on $E$ for a further sample is at most $`8K/3`$. The expected number of new cells outside $E$ for that sample is at most $`\mathbb E|E|/r\le9K`$ eventually. As before fix $E$, then keep a common hit set and a common set of missed additions of total size at most $`24K`$. This keeps at least $`1/(2(2n^2+1)^{24K})`$ of the family. The [final union argument](pools.md#the-final-union) gives a pool covering this class. Repeat on the residual family while its density is at least $`n^{-C}`$. Even paying a factor $`n^C`$ for the number of rounds beyond the reciprocal class fraction proves the upper bound.

## A query with individually forced shortcuts

Use the diagonal as reference. Let $A$ have $`a=\lfloor n/3\rfloor`$ indices, one distinguished index $s$ among them, and choose pairs of indices $`r_i,c_i`$ for $`i\in A`$ all distinct and outside $A$. Use one call with constant control one. Its data $Y$ are computed as follows.

* Initially take the original board and every diagonal cell.
* In each row $`r_i`$ gate this whole initial row by $`u_i=\bigvee_{j\ne i}x_{ij}`$. For the one distinguished index restrict the OR to a fixed set $S$ of $`\lfloor n/2\rfloor`$ columns excluding $s$.
* Additionally include $`(r_i,c_i)`$ whenever $`x_{ii}=1`$, independently of the row gate.

This takes $`O(n^2)`$ positive binary gates. The number of new diagonal entries is at most $n$ minus the number of original diagonal entries. Each additional shortcut is enabled by a different original diagonal entry. Thus the actual budget holds everywhere, including inputs causing several shortcuts to be present together.

This is an informative reply in the literal sense of distinguishing some tests. At $`L\gt2n`$ the positive replies studied below equal one. On any Hall negative with row $s$ restricted to columns outside $`S\cup\{s\}`$, row $`r_s`$ becomes empty. To ensure the threshold also fails, one may gate **all** query wires by the shared bit

```math
f(x)=x_{ss}\lor\bigvee_{j\in S} x_{sj}.
```

We include this gate in the construction. It preserves the budget, uses $`O(n^2)`$ additional binary gates, and is one on the selected positive inputs. A negative as above gives the empty query and reply zero. Such tests exist at every shape $`k=O(\ln n)`$ with $`k\ge1`$. For uniform shores they have probability at least $`(k/n)3^{-(k-1)}`$ eventually. Thus this is neither a constant nor the control on the two layers.

## A polynomial fraction with a unique witness

Let $`j=\lfloor\ln n/\ln\ln n\rfloor`$ and $`g=\lfloor n/4096\rfloor`$. Here $g$ denotes a gap total, distinct from the threshold predicate. Restrict to permutations fixing a set $`H\subseteq A`$ of exactly $j$ vertices including $s$, and forming a **single** directed cycle on every other vertex. Along that cycle the $`2j`$ marked vertices $`r_i,c_i`$ for $`i\in H`$ must alternate between the two kinds. Require the gaps from each marked $r$ to the next marked $c$ to have at least one intervening vertex, with $g$ such vertices in total. Other gaps can be empty.

This event has probability at least $`n^{-5}`$ for large $n$. The initial fixed points and single cycle have probability

```math
\binom{a-1}{j-1}\frac{(n-j-1)!}{n!}=n^{-3+o(1)} .
```

Indeed $`j!=n^{1+o(1)}`$ and constant factors raised to $j$ are $`n^{o(1)}`$. The order alternates with probability $`2/\binom{2j}j=n^{-o(1)}`$. Given that order, the $`n-3j`$ unmarked vertices occupy a uniform weak composition on the $`2j`$ gaps, by counting the orderings with fixed lengths. The probability of the gap condition is

```math
\frac{\binom{g-1}{j-1}\binom{n-3j-g+j-1}{j-1}}
     {\binom{n-3j+2j-1}{2j-1}}
=n^{-1+o(1)} .
```

For the last estimate, each binomial with top argument $`cn+O(j)`$ for fixed $`c\gt0`$ and bottom argument $`b\le2j`$ equals $`(1+o(1))(cn)^b/b!`$ by the product formula. The factorial ratio contributes at most $`2^{O(j)}j^{O(1)}`$ and at least one. The event leaves $H$ uniform among its allowed choices. Given $H$, the $g$ vertices in the designated gaps form a uniform subset of the $`n-3j`$ unmarked vertices.

On this event the query has a unique matching. Each marked row $`r_i`$ must take its shortcut. At each marked $c$ the loop is then blocked, forcing its original outgoing permutation edge. This propagates along the cycle until the next marked $r$. After each marked $r$ the first unmarked vertex must use its loop since the incoming original edge is unavailable. This propagates until the next marked $c$. The fixed points take their loops. These forced choices fit together because the order alternates. They use exactly $`m=g+j`$ new cells. The positive length of each designated gap ensures that no shortcut was already in the input. In particular $`m\le n/1024`$ eventually.

## Price of one pool

If a fixed pool contains $b$ of the possible shortcuts, it omits at least $b$ diagonal entries. To cover the witness it must contain all $j$ selected shortcuts, at conditional cost at most $`(b/(a-1))^{j-1}`$ by uniformity of $H$ with $s$ fixed. Given any qualifying $H$, at least $`\max(0,b-3j)`$ of the omitted diagonal entries are at unmarked vertices. The uniform gap set must avoid them. Its probability of doing so is at most

```math
\exp\left(-\frac{g\max(0,b-3j)}{n-3j}\right).
```

Since $`g/(n-3j)\ge1/5000`$ eventually, multiplying gives at most $`(O(j)/n)^{j-1}`$ uniformly in $b$. For instance maximize $`b^{j-1}e^{-b/5000}`$ at $`5000(j-1)`$ and absorb the factor $`e^{3j/5000}`$. Consequently the list length to cover even half the conditional event is at least $`\exp(\Omega((\ln n)^2/\ln\ln n))`$. Half the event has mass greater than $`n^{-C}`$ for $`C\ge6`$ eventually. This proves the lower half of (9).

## What is ruled out

This is an obstruction to charging all surviving replies by **covering their actual matching witnesses by fixed pools** and summing a separate error bound for each. It persists if one deletes constant and control-only replies first. For a nonconstant check beyond the outside gate, take an input permutation with at least two trigger fixed points including $s$, and two consecutive marked $c$ vertices on the remaining cycle. The first must take its original edge while the second column is already occupied by a shortcut. The reply is zero even though $`f=1`$.

A more general directed substitution is a genuine escape. On the standard negatives at shapes $`k\ge3`$, every nondistinguished row has at least two neighbors. If $`f=1`$, either all diagonal cells are present in the data, or the distinguished trigger row $s$ has $`x_{ss}=1`$ but no neighbor in $S$. In that second case only row $`r_s`$ can be missing its diagonal. The [ordinary guard (7)](informative.md#guard-a-nearly-present-template) with $`h=1`$ and the diagonal suffices on all these negatives whenever the data are negative. Use $`f\land G_{\rm id}(Y)`$ as a directed substitute. A true original positive always passes. A zero original negative with $`f=1`$ has negative data and at most one missing diagonal cell, so fails. Thus a polynomial directed replacement works in this example. A lower bound relying on pool compression **after arbitrary efficient substitutions** would require a different obstruction.
