# How much does a hidden choice save?

Relax the [single completion rule](proof.md). Supply $t\ge1$ slots. Each has an unsigned word and a band name with at most $d\ge1$ allowed weights. On every input at least one slot must meet the original three conditions. Which slot works can be chosen for free after seeing all the data. The **answer** must still be exactly right everywhere. Every slot wire and the answer share one circuit, equivalently the same rank with the polynomial accounting of the first note. A slot used at a point must have a one-hot name there. Unused slots can even fall outside their bands. There need be no wire saying which slot is used.

For the benchmark K3 at all sufficiently large lengths and HC on its native lengths the following are equivalent for prescribed polynomially bounded positive integers $t,d$.

* There is a polynomial representation with a growing NOT saving and this relaxed interface.
* There is a polynomial **scalar** representation with a growing NOT saving, and $`td\to\infty`$.

Both directions use exact nonuniform size and the same family, under the same hypothetical ordinary polynomial bound. This is a statement about the extra wires. In particular, permitting a fixed number of attempts with bounded widths cannot rescue the conversion. A growing number of attempts cannot supply the missing scalar upper bound by this argument.

The [decision-tree strengthening](codes.md) gives a larger lower bound when no single input witnesses the full bit-query depth.

## A chain chosen from the actual completions

For any increasing $f$ suppose $v$ is a yes input at which deleting any one of $M$ designated present coordinates gives a no. For every $y\le v$ with $f(y)=1$, all those bits must be present by monotonicity. Any selection of valid slots, with $K$ common ranks, satisfies

```math
M+1\le Ktd. \qquad (1)
```

Start at $v$ with just those $M$ coordinates erased. At a proper intermediate word $x$ choose any valid slot. It contains a no word $b\ge x$. Since $`v\nleq b`$, choose one coordinate present in $v$ and missing from $b$. Set it high in $x$. This adds one of the erased coordinates. Continue to $v$, choosing a valid slot there too.

Record the triple of rank, slot and position of the weight in that slot's named band on each of the $M+1$ inputs. On a repeated triple, the actual one-hot names agree since the slot bits increase between comparable points of equal rank. The unsigned words are comparable and have the same weight, hence are identical. But the earlier word missed the bit added on the next step. The later input either requires a no word containing that bit or requires a yes word. Both are impossible. Counting distinct triples proves (1).

This proof only uses equality of the selected word on comparable points with the same triple. It allows a different menu at each connected component of a rank under comparability. It also works with variable capacities $`d_{i,j}`$ for the band size of slot $j$ at rank $i$, replacing $Ktd$ by their sum. For instance, using a non-one-hot code in $b$ output bits can create up to $b+1$ distinct comparable names per slot on this chain. Counting the Hamming weight of the code in the triple gives the weaker $`M+1\le Kt(b+1)d`$ in that case, assuming a fixed interpretation of each code. If the circuit exposes a one-hot **winning slot**, mask all words and labels by it and take their unions. This costs only positive gates, at most twice the total number of slot bits for equal format, and recovers the stronger one-word bound.

Use the clique on exactly the vertices in the [AND restriction](proof.md#consequences-on-the-same-lengths) for $v$, retaining the same pinned bits in K3. Its $M$ clique edges are individually critical in the full cube. Thus $M$ is linear in $n$ in each row. Restricting a **circuit** while assuming its witnesses stay in the restricted face would have been an unjustified step. Inequality (1) uses no such closure. Dropping the slot outputs gives the scalar implication. Since a growing saving needs $K=o(n)$, necessity follows.

## Simultaneous positive cuts for the converse

Suppose scalar rank $r$ has $L$ values and a joint positive circuit of size $S$ for all cuts of $2r+f$. Partition weights zero through $n$ into $`B=\lceil(n+1)/(td)\rceil`$ consecutive blocks of size at most $td$. Let $b(x)$ be the zero-based block index. Within each block, name at most $t$ consecutive bands of at most $d$ weights covering it. Repeat names to fill unused slots. In each slot supply $y=x$ and the name prescribed by the block. One band contains the weight. This construction uses only the **existence** of a valid slot. There is no claim that a supplied branch can be identified cheaply.

Use the single new rank

```math
R=r+b,\qquad 0\le R\lt L+B-1 .
```

All nontrivial thresholds of $b$ come from a positive prefix count in $`O(n^2)`$ gates. The score $2R+f$ is the sum of $2r+f$ and $2b$. For each threshold $k$ OR, over $0\le j\lt B$, the terms

```math
[b\ge j]\land[2r+f\ge k-2j] .
```

Use constants at the extremes. This tests the sum by taking $j=b$ for sufficiency and using $j\le b$ for soundness. It supplies all even and answer cuts. For a bit of the block code specifying $b=j$ at rank $i$ the odd cut is exactly

```math
[R\ge i+1]\ \lor\big([b\ge j]\land [r\ge i-j]\big).
```

The conjunction forces $R\ge i$, and at equality both comparisons must be tight. The names are positive unions of these codes. The word cuts are $`[R\ge i+1]\lor([R\ge i]\land x_k)`$ for coordinate $k$ and are shared. The rank and answer plus all auxiliary cuts cost $`S+O(n^2+(L+B)(B+tn+tB))`$ gates using a separate block indicator in each slot and free wiring of repeated names. The receiver can expose the block indicators first and form any repeated name by OR. The extra gates for that relabelling are at most $tB$. The [selector charge](proof.md#what-has-to-share-the-rank) applies with $K=L+B-1$ and at most $1+t(n+B)$ requested bits including duplicates. In particular $L=o(n)$ and $`td\to\infty`$ suffice with a fixed polynomial exponent. If all slots must soundly evaluate a branch at every point this converse need not apply.

## The constant in (1) is attained

Consider AND on $n$ bits, so $M=n$. Put the coordinates in order followed by one extra position for the yes answer. Split them into groups of at most $td$ consecutive positions and each group into $t$ slots of at most $d$ consecutive positions, allowing empty slots. Take as rank the index of the first group with a zero bit, treating the extra position as a permanent zero. Its thresholds are positive prefix ANDs. Thus there are exactly $`\lceil(n+1)/(td)\rceil`$ attainable ranks.

In the selected group a slot copies the original bits of its real positions and sets all other coordinates to one. Name the possible no weights for its real positions, from $n-b$ through $n-1$ for $b$ real positions. Include $n$ when the extra position belongs to it. Give an empty slot the singleton name $`\{n\}`$. When the answer is no, a slot containing a zero has an upper completion with the correct answer in its band. When the answer is yes, the extra position gives the required word. Some unused slots can return all ones outside their named bands. Even the AND of all these words' AND values gives the right answer in this construction, since the first failing group contains a zero on every no input.

At a fixed rank, each slot bit is a wire or a constant, the name is fixed and the answer is the input AND. Use the clipped odd cuts from [the one-slot example](proof.md#sharpness-and-boundary) with shared prefix tests. This reaches equality up to integer rounding with polynomial total size and the exact minimum NOT count $`\lceil\log_2\lceil(n+1)/(td)\rceil\rceil`$. Large families of branches without a common visible choice therefore require separate analysis.
