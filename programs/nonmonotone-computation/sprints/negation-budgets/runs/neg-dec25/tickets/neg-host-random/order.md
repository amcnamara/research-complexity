# A common distribution and the cost of resets

The [full-domain simulation](sample.md) uses sublinear raw access. Some access is necessary even for randomized redesign in this interface. I give **one finite input distribution** under which constant advantage requires $`\Omega_c((\log N)^2)`$ raw edge bits. This order is tight for the family of inputs used by the distribution. The upper bound on the whole host remains larger.

## Paired changes

Use the actual [six-state sequence](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/excess.md#a-sequence-on-actual-edges) on the fixed large allocation, with no discarded sites. Recall the parameters. There are $`a_0=\lfloor(2^{L-c}-1)/(2A)\rfloor`$ additional seed blocks, torus side $`z=\Theta(N^{1/6})`$ in the six-state part, $`m_0=2\lfloor z/4\rfloor`$ changeable positions per row and $`k=z-m_0`$ switch positions at the end. Pair the changeable positions consecutively in each row. There are

```math
n=a_0 z m_0/2=\Theta_c(N)
```

pairs. Use one $k$-bit word $v$ in every tail. For each subset $S$ of the pairs let $`X_v(S)`$ have **both** sites of each pair in $S$ changed and every other site unchanged. For $`i\notin S`$ let $`Z_v(S,i)`$ be the middle state with only the first site of $i$ also changed.

Here are the properties used, including why arbitrary order is allowed.

* Each site removes two local edges and adds two others. The change replaces an isolated pair of odd paths and a connection between two small even pairs by attachments of one odd path to each of two distinct large tracks. No site changes any edge used by another. All small components stay even, the weight is fixed and all graphs are forests. Each track starts with even order. Thus $`F(X_v(S))=1`$ and $`F(Z_v(S,i))=0`$ because every row except the changing row has made an even number of changes.
* In the order $`X_v(S),Z_v(S,i),X_v(S\cup\{i\})`$, the large components only grow and retain every old edge. Every large-set witness persists, and the status of two previously witnessed large sets as merged or separate is unchanged. The excess increases. Therefore all the specified large-component signals, including the off-band comparisons, are nondecreasing. All small odd, weight, rank and cycle data are constant. This statement holds on every such triple, even if the next pair is in another row.
* At any fixed state of the sites, the union for different words joins both tracks in every row. The intersection leaves an isolated odd suffix after the last differing switch. These facts are independent of where the changes occurred. Hence a fixed projection of rank $r$ can be non-default for at most $`2^r`$ words by the [functional count](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/mask.md#fixed-projection-library). A neighborhood site of radius $w$ using either side meets at most $`2^{w+1}`$ words by the [tail bridge and cycle count](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/excess.md#choosing-one-word-for-the-entire-sequence).

Choose $v$ uniformly, a permutation of the $n$ pairs uniformly, and a position of that permutation uniformly, all independently. Take the prefix $S$ strictly before that position and call the next pair $i$. Return $`X_v(S)`$ or $`Z_v(S,i)`$ with equal probabilities. No circuit or raw list enters this definition.

## A deterministic draw against this distribution

Fix any draw. Set $`Q=2^p-1`$ and write $u$ for its raw edge allowance. For the projection and neighborhood library of **this draw**, put

```math
\delta=2^{-k}\left(\sum_j 2^{r_j}+\sum_j2^{w_j+1}\right).
```

The two sums run over the respective kinds of tests. The charge is joint over all cuts, with identical answers counted just once. Replace these final library outputs by their defaults. The chance this changes the answer is at most $`\delta`$, by conditioning just on the state of the sites. This uses no union bound over permutations or subsets. In a polynomial-size draw exposing one wire per distinct result, logarithmic ranks and radii make $`\delta`$ negligible uniformly. The full-state implementation also has $`2^{r_j}`$ bounded by the available wires, by the [distinct state argument](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/levels.md#from-capacity-to-gates-and-the-boundary-of-the-proof). The bound with explicit $`\delta`$ applies independently of wire costs. A fixed subset of raw positions used across all cuts is counted once. Separate per-cut lists are charged by their union.

Call a pair touched if either of its two changes involves an exposed raw edge. Let $m$ be the number touched. Then $`m\le\min(n,u)`$. Fix $v$. On every untouched triple the supplied data in the modified circuit are ordered. Write $`r(S)\in[0,Q]`$ for its input transcript rank at $`X_v(S)`$. The modified circuit, if correct at **both** the initial and middle states of the triple, must have

```math
r(S\cup\{i\})-r(S)\ge 1.
```

Indeed the first changed NOT input must increase when the output falls on comparable observations. The following increase to the final state cannot bring the transcript down. Even on failures the rank difference on an untouched triple is nonnegative. This uses the actual output of the modified circuit, which need not be an increasing function on edge inputs. The first-change argument applies to arbitrary DAGs on the observations.

A touched pair may lose order and reset **all** $Q$ units. Even a single falling raw edge can start the reset. For example, copy that bit to the inputs of all the NOTs. Their input word then goes from all ones to all zeros on that step. Bounding the loss by one per sampled bit is invalid. Simply cutting the permutation into $m+1$ pieces permits $(m+1)Q$ total gain. The following bound uses the same rank table for all permutations.

## Summing the gains over all orders

Let $`S_j`$ be the first $j$ pairs of the permutation and $G$ the set of untouched pairs. Put $g=n-m$. For an edge of the permutation write $`I_j`$ for the indicator that the $j$th pair belongs to $G$, using positions from one. The expected sum of the gains on untouched moves is

```math
\begin{aligned}
P&=\mathbb E\sum_{j=1}^n I_j(r(S_j)-r(S_{j-1}))\\[0pt]
&=\frac gn (r([n])-r(\varnothing))+
\sum_{j=1}^{n-1}\mathbb E[r(S_j)C_j],\\[0pt]
C_j&=\frac{|S_j\cap G|}{j}-\frac{|G\setminus S_j|}{n-j}
=\frac{mj-nH_j}{j(n-j)},\qquad H_j=|S_j\setminus G|.
\end{aligned}
```

Indeed the coefficient at an interior prefix is the preceding indicator minus the next. Condition on that subset. The two positions are uniform inside and outside it respectively. This is valid even when the transcript depends on the entire pattern of sampled edges.

The count $`H_j`$ has mean $mj/n$ and variance $`j(n-j)m(n-m)/(n^2(n-1))`$ for $`n\gt1`$. Sum the $m$ indicators of membership in a uniform $j$-subset, with pair probability $j(j-1)/(n(n-1))$ for different indicators. Hence $`C_j`$ has mean zero and second moment at most $m/(j(n-j))$. Subtract $Q/2$ from the rank in each interior expectation and use Cauchy–Schwarz. Thus

```math
P\le Q+\frac{Q\sqrt m}{2}\sum_{j=1}^{n-1}\frac{1}{\sqrt{j(n-j)}}
\le Q(1+2\sqrt m).
\qquad (1)
```

For the last bound, on the first half replace $n-j$ by $n/2$ and use $`\sum_{j=1}^l j^{-1/2}\le 2\sqrt l`$. Reflect for the other half. Empty sums handle $n=1$.

Each touched pair contributes at most one simultaneous success. An untouched pair contributes at most its rank gain. A binary choice with at most one correct endpoint gives success at most half. Including the library loss, the success of this draw is bounded by

```math
\frac12+\frac{m+Q(1+2\sqrt m)}{2n}+\delta .
\qquad (2)
```

Average (2) over any law independent of the input. A pointwise lower bound of $2/3$ also holds on the test distribution. Since $`Q=\Theta_c(n/\log N)`$, a uniformly negligible $`\delta`$ forces $`u=\Omega_c((\log N)^2)`$. The same conclusion holds for the **mean** number of distinct exposed edges under a negligible mean library charge, by concavity of the square root. The theorem allows the raw subsets, all tests and the entire downstream computation to vary from draw to draw.

## Tightness on these inputs

Put $s=2n$ for the number of sites and $t$ for the count of activated sites. On these inputs the answer is one exactly when $t$ is even. The large-membership bit of a fixed vertex in the left path of state two at each site is a positive activity bit. It belongs to a small pair before the change and to a large track afterwards. The actual raw edge for $`L_2R_2`$ at that site is precisely its complementary bit. This is where an extra observation permits a reset.

Sample $`l=\lceil16s^2/B^2\rceil`$ sites independently and uniformly with replacement. Supply those raw edges, charging at most $l$ distinct inputs across **all** cuts. Let $C$ count high sampled edges. Estimate $s-t$ by $`y=\lfloor s C/l\rfloor`$. For every fixed pattern, $s C/l$ has mean $s-t$ and variance at most $`s^2/(4l)`$. The probability of error at least $B/4$ is at most $1/4$. On the remaining event,

```math
0\le j=t+y+B/2-s\lt B.
```

All thresholds of $y$ are positive counts on the sampled bits. All thresholds of $t$ use the supplied large bits. Decode the displayed offset by $p$ NOTs on the thresholds of their sum. For the flag $j$, test all even $z$ from zero to $s$ by

```math
[t\ge z]\land[y+B/2+z\ge s+j].
```

Only $z=t$ can satisfy both at the correct flag. OR over even candidates and active flags. The extra gate charge is $`O((s+l+B+1)^2)`$ by unary counting and an OR over the $B(s+1)$ pairs. This uses one law and one list per draw. It succeeds at each input of the family with probability at least $3/4$, using $`O_c((\log N)^2)`$ raw bits. In particular no stronger asymptotic lower bound on raw access can come from these inputs alone. This promise circuit can give arbitrary answers on other graphs.

## Checks

[Order.lean](Order.lean) checks the pair charge, the numerator after conditioning, summation by parts on a permutation, centering and recovery in the control. The five Lean 4.19.0 axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The conditional expectation and variance arguments, graph application and circuit costs are hand proofs. [order.py](order.py) computes the coefficients directly by enumerating orders for $n=1,2,3$, checks all 52,830 combinations of touched set and rank table with three levels, including 12,005 monotone on the untouched steps, and checks the control for 276 counts with 14,728 exact binomial comparisons. From this directory run

```sh
python3 -B order.py
file="$PWD/Order.lean"
cd "$(git rev-parse --show-toplevel)/lean"
lean "$file"
```
