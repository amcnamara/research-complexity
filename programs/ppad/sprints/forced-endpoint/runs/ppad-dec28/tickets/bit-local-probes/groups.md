# If sparse simultaneous errors are dropped, logarithmic probes can suffice

The [linear necessity proof](matching.md) cannot follow from smaller-length transfer and cheap individual hits alone. Here is a separate equivariant, label-independent rule with at most $`w+1`$ other rows per output. It uses exact NOT and has an $`O(m)`$-gate individual hit at each row. It obeys

```math
C_{N_0}\le H_N^{\rm path}\le\min\{C_N,9C_{N_0}+O(m^3)\},
\quad m=8m_0,\quad w=\log_2 m. \qquad (7)
```

Take sufficiently large powers of two in the [same print and cost model](local.md#domain-and-comparison). This rule gives up simultaneous sparsity. It makes no assertion about a constant-factor upper comparison of $`C_N`$ to $`H_N^{\rm path}`$ at the larger length. The [main law](sharp.md) retains that comparison.

## A component with a unique order

Take the undirected dependency graph on coordinates, joining an output to each used name in either proposal. Ignore loops for connectivity. Look for a component excluding colour with exactly $`d+1=7m_0`$ coordinates in the following form. Such a component is unique by size. Every predecessor record there is nullary zero. The successors along an order $`i_1,\ldots,i_{d+1}`$ are

* for $`1\le j\le d`$, XOR or OR on the ordered pair $`(i_j,i_{j+1})`$,
* for $`j=d+1`$, the unary self-copy.

The second slots give the directed path and specify its unique order, without reference to numerical names. At each of the first $d$ records only the last truth bit distinguishes XOR from OR. Every used argument is essential. Arbitrary renaming transports the order and these raw positions.

No core record on the complement reads the component. In product coordinates the added successor is some $F$ with $`F(0)=0`$, and the added predecessor is zero. A mutual tail and then its head must have added part zero. Conversely all core edges lift with added part zero. Thus changing any of the $d$ truth bits preserves the entire mutual graph, source and promise. This remains true for mixed rows. No gate needs to recognize the promise.

## Closed groups made from these rows

Adapt the [exact-NOT masks](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/permute.md#tags-and-the-gate-operation). Set $`a=\lceil\log_2 d\rceil`$, $`K=2^a`$ and $`r=a+2`$. For each fixed remainder of the print, make one group of $r$ words using the indicated $d$ truth positions as columns. In decreasing order of bit significance the first row is the target. Use masks

```math
 A_1=2K-1,\qquad A_j=j-1\quad(2\le j\le d).
```

The target has all zeroes. Each auxiliary has a one in the first position. The remaining columns include every single-bit pattern on the low $a$ bits, and hence also distinguish those rows and the additional auxiliary whose remaining bits are all zero. Different groups are disjoint, since the component and its order are determined by the names alone on these prints. All nonlisted rows are exterior.

At a gate use just the queried row's group, or only itself if exterior. Exterior binary gates complement their pointwise ordinary value. On a group, the default binary operation returns the constant mask for the ordinary result at the target. Put $`B_1=A_1`$ and $`B_j=K+j-2`$ for $`2\le j\lt d`$. On the unordered operand pair $`B_{j-1},A_j`$ AND emits $`B_j`$ for $`2\le j\lt d`$, and all ones for $`j=d`$. All complements from NOT are exact. The prescription acts on arbitrary columns. It commutes with renaming, since all group positions are defined from the transported oriented component. These are fixed closed groups of size at most $`w+2`$, so $`|B_x|\le w+1`$ with the local row excluded. Component recognition, writing the $r$ addresses and computing a single bit take polynomial work, for instance by cubic-time graph reachability and $`O(rN)`$ work printing the group. Per operand there are at most $r$ queries.

A chain of $`d-1`$ ANDs on the raw positions hits any selected target. OR of the initial position with zero hits all its auxiliaries, and a binary gate on constants hits every exterior row. In particular the matching prints with unary copies from [the lower bound](matching.md#the-fixed-rows-of-a-matching) are exterior. One gate hits them all. This violates precisely the sparsity premise needed there.

## Counting physical gates and projecting

At a target the only possible binary error is the final AND transition. The raw and proper intermediate masks are distinct except for $`B_1=A_1`$. All are nonconstant and have top bit zero. Their complements have top bit one. At all positions outside these $d$ truth bits raw columns are constant on the group. Therefore a wire carrying a raw mask up to sign must be that raw terminal up to NOTs. A wire carrying a proper intermediate up to sign must arise from the specified AND on the shorter chain and the indicated singleton, up to NOTs. This follows by inspection of all outputs, including resets to constant masks.

For fixed physical gate syntax, following the productive references backwards recovers the ordered positions with just one ambiguity. For $`j\ge3`$ the singleton and the shorter chain are distinguishable by syntax after stripping NOTs. For $`j=2`$ there are two possible orders of the raw pair. Thus a final offending gate identifies at most two orders of the first $d$ coordinates across all possible target core prints. The argument does not charge the unfolded tree. Every physical gate has a single fixed pair of parent references.

Restrict the smaller instance to the first $`m_0`$ coordinates, zero-extend old names and vary the path over all permutations of the remaining coordinates. Use XOR everywhere on the path. Each is a target, with its component precisely the added block. The last coordinate is determined by the first $d$ and the fixed block. Each physical gate therefore spoils at most two of the $`(7m_0)!`$ copies. If $`2s\lt(7m_0)!`$ there is a single entirely clean copy. The ordinary answer of a passing DAG is correct on that copy by the directed criterion. Hardwiring this projection costs nothing. Otherwise $`s\ge(7m_0)!/2\gt 3N_0 2^{N_0}\ge C_{N_0}`$ for large $`m_0`$, by the point-indicator bound. This proves the lower inequality with no order or completion assumption beyond the original test.

For the other inequality, an ordinary separator at length $N$ suffices. Alternatively, use an ordinary answer that extracts the complement of the large component, orders its coordinates numerically with colour first, rewrites the used names as ranks, and feeds the projected print to a minimum smaller separator. This answer need only be correct at targets. It is pure record manipulation. An adjacency matrix and transitive closure with binary AND and OR cost $`O(m^3)`$ physical gates. Thresholds on component sizes and prefix counts for the complement can use binary additions. Retrieve each record by equality of its rank with the desired coordinate, using multiplexers. Rewrite each name by selecting the prefix count of smaller retained coordinates at that name, zeroing unused slots. These operations cost $`O(m^2 w)`$ additional gates using shared ranks, each count formed separately in $`O(mw)`$. Off targets every output is allowed in this intermediate computation.

Add one OR with zero at every last successor truth position and one binary gate on constants. These gates together hit all auxiliaries and exterior rows. Apply the [physical replay with all orders](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/replay.md#the-two-cuts) to this list with the projected ordinary answer. A list of size $s$ with a local error wherever the ordinary answer is wrong costs at most $`9s+4`$ as a rooted directed witness. This proves (7). No ordering of the witness itself, or rewriting of arbitrary raw columns into single raw bits under relabelling, was assumed.

The component above replaces separate permutation fields by the intrinsic order of an actual dependency path on a restricted orbit. An exterior print needs no such order. The comparison uses this special region and large simultaneous error sets elsewhere. It does not refute (4) or the quadratic bound for a common probe set under sparse simultaneous errors.
