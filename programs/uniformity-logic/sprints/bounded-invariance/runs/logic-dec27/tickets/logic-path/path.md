# Encoding a digraph disagreement by the order of a path

PATH · bounded invariance · Hand proof for the [extension](../../../../../../BASELINE.md#extension-for-the-first-investigation) and a smaller size map. The baseline and [finite control](../../../../../../control.py) used here are at `4715a565a10821401f82bd710a507757afc1e583`. This work is separate from independent review of the opening predicate statement.

## Result

Let $E$ be a deterministic clocked polynomial-time bit evaluator on the row-major binary matrices of labelled digraphs, loops allowed. A disagreement through unary $n$ means that for some $1\le u\le n$, some such matrix $G$ and a permutation $p$ of its vertices, $E(G)\ne E(G^p)$, where $`G^p_{ij}=G_{p(i),p(j)}`$. Empty and one-vertex structures cannot disagree.

Write $`N_u=2^{u^2}`$ and $`K(C)=\min\{k\ge0:k!\ge C\}`$. One computable compiler, independent of $n$, gives an evaluator on digraphs that is zero off directed paths. For every $n\ge1$ the following are equivalent.

1. The source has a disagreement through $n$.
2. A path through $`V(n)=2+K(N_n)`$ vertices has two labellings with different target answers.
3. Such a difference occurs by exchanging labels 1 and 2 at the first two path positions, leaving the suffix unchanged.

The graph-only code uses at most $u$ calls of $E$ on a legal positive-prefix path. A second version uses two calls and recovers the entire input pair with $`V(n)=2+K(N_n n!)`$. Both bounds are asymptotic to $`n^2/(2\log_2 n)`$. For example at $n=3$ the two bounds are 8 and 9 vertices, versus 86 in the launch extension. These are vertex counts. The target adjacency matrix still has $`V(n)^2`$ entries.

## Checking the original extension

In the [launch construction](../../../../../../BASELINE.md) take $r=2$. Reject odd $m$ and set $u=m/2$ for positive even $m$. Ignore the $2u$ bits of $x$. Read $G$ and a matrix $P$ from consecutive $u^2$-bit blocks of $y$, leaving $2u^2$ ignored bits. Require **one 1 in every row and every column** of $P$. The column of each row's 1 specifies $p(i)$. Row checks alone admit two rows `10`, and column checks alone admit rows `11` and `00`. Compare $E(G)$ with $E(G^p)$, using the same map on both coordinates.

The path size $2(1+m+m^2)$ strictly increases. Thus a legal true answer through $2(1+2n+4n^2)$ gives a permutation disagreement with $u\le n$. Conversely write the two blocks for any disagreement and any ignored bits using successive pairs of names, with flag 1. Swapping the first two names changes just the flag. Invalid sizes, matrices and nonpaths give zero. At the exact size for $u$, if $`D_u`$ counts disagreeing ordered pairs $(G,p)$, the accepting fraction is $`D_u/2^{1+2u^2}`$. Each vector of comparison bits has the same multiplicity by independent position swaps. There are $`2^{2u+2u^2}`$ choices of ignored bits per pair.

## Using the full permutation of a suffix

First check a single directed spanning path with no other arcs, and require its first labels to read `1,2`. One may follow successors starting at 1, require exactly $v-1$ distinct arcs, out-degree at most one, no repeated vertex and full coverage. A cycle disconnected from the source fails coverage. The remaining $k=v-2$ labels are a permutation of `3,...,v`. Use zero-based lexicographic rank. At a step with $d$ unused names, each possible next name heads a block of $(d-1)!$ permutations. Add the size of the preceding blocks and recurse. Quotient and remainder invert this procedure. Every rank below $k!$ occurs exactly once.

Choose one of the following counts $`C_u`$ once at compilation. Infer $u$ from $`v=2+K(C_u)`$. Reject gaps and ranks at least $`C_u`$.

* **Pair.** Take $`C_u=N_u u!`$. Divide the rank by $u!$. The quotient is the graph as a padded $u^2$-bit integer. Unrank the remainder on $u$ names to get $p$. Return the bit of disagreement on that pair.
* **Graph.** Take $`C_u=N_u`$. The rank is the padded graph. Compare its answer with each simultaneous row and column exchange of consecutive names. Return 1 iff some answer differs. To see sufficiency, factor any permutation into adjacent exchanges by sorting. A change between the two endpoints forces a change at one step. Its starting graph, possibly a relabelling of the original, has its own rank in the code. Necessity holds because each comparison is a legal relabelling.

**Size check.** In both cases $`u\lt K(C_u)\le u^2+u`$, since $`u!\le u^u\lt 2^{u^2}`$ and the $u^2$ factors after $u!$ are each at least two. For $`k=K(C_u)`$ minimality gives

```math
k! \lt k C_u \le (u^2+u) C_u \lt 2^{2u+1} C_u \le C_{u+1}.
```

Thus sizes never collide and a legal size through $V(n)$ identifies exactly one $u\le n$. A disagreement of path outputs includes a true answer and therefore a source disagreement. Conversely any source disagreement supplies a true path by the chosen code. The first swap forces rejection. The fraction of accepting labellings is $`D_u/v!`$ in the pair code. In the graph code replace $`D_u`$ by the number of matrices with at least one differing adjacent neighbour.

**Clock.** On $v$ vertices try $1\le u\le v$ and compute the thresholds by integer arithmetic. Even using full factorials through $v^2+v$ takes polynomial time with $`O(v^2\log(v+1))`$-bit integers. Ranking, graph validation and permutation also have fixed polynomial bit costs. Compose with at most $`\max(2,v)`$ simulations on inputs of at most $v^2$ bits using a monotone majorant of the supplied clock. This gives an effective polynomial clock, including any fixed polynomial simulation overhead. Constructing $1^{V(n)}$ costs polynomial time in unary $n$. Neither the machine nor its clock contains the bound. Finally $`\log_2 C_u=u^2+O(u\log u)`$. Summing logs, or comparing with their integral, gives $`\log_2 k!=k\log_2 k+O(k)`$. The overshoot is below $`\log_2 k`$ bits. Substitution of $`(1\pm\epsilon)u^2/(2\log_2 u)`$ for $k$ brackets the threshold for each fixed $0\lt\epsilon\lt1$ and all sufficiently large $u$.

## Reverse inspection and limits

For arbitrary difference on paths, wrap any path evaluator by a path test returning zero elsewhere. Isomorphisms preserve this test, so the digraph inspector at the same unary size is exact. If the input question specifies only the exchange `1,2` at the start, instead return zero unless the path starts `1,2`, and there return the disagreement of the original evaluator with its swapped copy. A positive answer always has a zero mate. This wrapper matters for general inputs. Just masking nonpaths would count a difference confined to other positions. Both wrappers have effective clocks. Complement the bits for the invariance polarity. One inspector polynomial per fixed description transfers either way without computing its exponent. This argument concerns clocked programs and makes no independent claim about logical syntax.

At one exact size a decoder required to recover every one of $C$ distinct records from **one** path starting `1,2` needs $(v-2)!\ge C$, as the suffix is the only choice. The two codes meet that bound for their respective record sets. If several lengths through $V$ are allowed, the capacity becomes $`\sum_{v=2}^V(v-2)!`$. If only the order of labels 1 and 2 is fixed and their positions are free, the count at one size is $v!/2$. There is no lower bound here on a compiler that can merge records, perform additional evaluations or inspect the description. Even a one-bit decision can be hardwired by threshold separately for each fixed program. The uniform task denies that nonuniform choice.

## Evidence and antecedents

Run `python3 -B encoding.py` here. [The control](encoding.py) uses the launch decoder on both constant paddings and both flag orientations. It checks all 530 graphs and 3,106 graph–permutation pairs on one through three vertices, including closure under adjacent moves versus the full orbit. It accepts 9 permutation matrices and rejects 521 others. It checks all suffix ranks and swapped mates at these sizes, gap sizes through 13, malformed paths and strict growth through 32. These finite tests supplement the proof.

[Chen and Flum, author copy of the 2010 paper](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf), Theorems 3 and 7 and Remark 9, already use bounded order invariance and encode relations by orders on additional elements. [Chen, Flum and Müller, pp. 6–7 of the author PDF](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=6) encode assignments in pair orientations with unary predicates carrying data. [Two Variables and Two-Dimensional Structures](https://arxiv.org/abs/2610.20937) also uses adjacent swaps in another logic. Permutation ranking is classical, see [Myrvold and Ruskey 2001, p. 281](https://webhome.cs.uvic.ca/~ruskey/Publications/RankPerm/MyrvoldRuskey.pdf). The calculation here puts all data on one directed path type per size and accounts for the fixed exchange and the inverse size map. No external theorem is required for the reduction. Priority remains open.
