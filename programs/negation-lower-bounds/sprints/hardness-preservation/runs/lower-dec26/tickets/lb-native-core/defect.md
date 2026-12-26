# One universal host and negatives of deficiency one

The [construction](lift.md) can be restricted further. One pair of weights on one sequence of cubic hosts suffices. The no instances can be required to have a matching missing a single row and a single column. Moreover **all** Hall-deficient sets on **either shore** can be required to have sizes close to half the shore. A test for all deficient sets up to, say, a quarter of the shore passes on every one of these no instances.

## Joining the cycles

In (1)–(7) splice the cycles of type $A$ into one alternating cycle with $`29m`$ vertices per shore. Do the same separately for type $B$. Use the consecutive segments of 29 pairs in label order. Only the closing edge of each local cycle changes, going to the next segment instead, with wraparound. All other wiring is identical. Every segment remains a connected path, so the connected sets proving (7) still work. Both long cycles stay connected after a vertex deletion, with a surviving edge between them. The proof of saturation now uses all columns of the long cycle $A$ and all rows of the long cycle $B$. The factor in (3) becomes four. Every weight and degree count is unchanged, and [profile deletion](avoid.md) applies.

Write $`\nu`$ for maximum matching size and $`\delta(G)=h-\nu(G)`$ for deficiency at side $h$. On every projected input, both versions of the construction satisfy
```math
H-\nu(\text{image})=h-\nu(\text{input}). \qquad (9)
```
First, a matching can replace every edge incident with the cycles by internal perfect matchings without losing size. Every removed edge uses at least one vertex among the rows of type $A$ and the columns of type $B$, and their total number equals the number of added edges. This separates the path graph with the old edges from the cycles.

In this remaining graph, for each old vertex $v$ let $`r_v`$ be its old host degree. A matching may use an arbitrary set $F$ of selected old edges at their distinct ports. Put $`b_v=\deg_F(v)`$. At the path of $v$ at most
```math
\min(r_v+1,r_v+2-b_v)=r_v+1-\max(0,b_v-1)
```
internal edges can then be used, by counting each shore. Remove all but one incident edge of $F$ at each vertex with excess, skipping deletions already made. What remains is an old matching of size at least $`|F|-\sum_v\max(0,b_v-1)`$. Thus the remaining graph's matching size is at most $`\sum_v(r_v+1)+\nu(\text{input})`$. This bound is attained by any maximum old matching, using the internal matching of each split path with one port deleted. At an unmatched vertex delete any port for this purpose. Since the path graph has side $`\sum_v(r_v+1)+h`$, (9) follows. The old matching can be empty.

## How deficient sets project

There is a direct correspondence of Hall witnesses too. For a set $S$ of lifted rows write $T$ for the old rows whose **entire** port set lies in $S$. Use $`\Gamma`$ in the old selected graph and $`\Gamma'`$ in the new one. Then
```math
|S|-|\Gamma'(S)|\le |T|-|\Gamma(T)|.
```
In each row path a proper subset of ports has at least its size in link neighbors. Delete an omitted port and use the resulting internal matching to see this. The whole port set gives a deficit of one. Thus the total deficit from those paths is at most $`|T|`$. In each column path, $j$ chosen links see at least $`j+1`$ ports if $`j\gt0`$, since every nonempty run of links has one more port than links. Even if $`j=0`$, a path for a column in $`\Gamma(T)`$ sees an incoming edge from a selected port of $T$. Hence the column paths pay back at least $`|\Gamma(T)|`$. The cycles pay for their own chosen rows by their internal matchings. All three column counts are disjoint.

Conversely, for any $T$ use precisely its full port sets, every link on the column paths of $`\Gamma(T)`$ and every row on the cycles of type $B$. Its neighbors are exactly the links on row paths of $T$, the ports on column paths of $`\Gamma(T)`$ and the columns on the cycles of type $B$. This choice realizes equality, preserves inclusion of the old sets and projects back to $T$. Interchanging the shores and cycle types gives the dual statement.

## Location of every deficient set

Use the spliced construction and a source input of deficiency one. In either graph a matching missing just one row implies a row deficit of at most one. Let $S$ be a deficient set of rows in the new graph. The preceding inequality has to be tight and $T$ is nonempty. In particular its rows from the long cycle $B$ are empty or all. A nonempty proper row subset of the cycle has strictly more internal neighbors, since its column neighborhood contains the chosen indices and their cyclic shift.

A full path of $T$ supplies an end port attached to a column of $B$. With no rows of $B$ in $S$, this would add a neighbor beyond the tight lower bounds. Thus $S$ contains **every row of** $B$. Dually a deficient set of columns contains every column of $A$.

Every deficient row set has exactly $`|S|-1`$ neighbors by deficiency one. The complement of its neighborhood is a deficient column set of size $`H-|S|+1`$, with all its neighbors outside $S$. Thus on both shores every deficient set obeys
```math
29m\ \le\ |S|\ \le\ H-29m+1,\qquad H=60m+3h\le63m. \qquad (10)
```
In particular the range is inside $`[0.45H,0.55H]`$ for all sufficiently large $m$. There is no promise of expansion from a shore to the opposite shore at these sizes. The **edge** expansion (7) concerns cuts of the whole graph.

At target weight $`W+t`$ with $`0\le t\le m`$, there are $`H/3+t`$ degree-three vertices and $`2H/3-t`$ degree-two vertices on **each** shore. Graphic nullity, counting all spanning components, is exactly $`H/3+t+1`$ since the graph is connected. Thus (6) also translates a weight band to an interval of nullities of exactly the same span. Both endpoints are far above the [absolute small-nullity regime](https://github.com/amcnamara/research-complexity/blob/e59ae9c3fac24cc6c83edc5fe6816f89103a1c5e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md). Even the initial permission propagation there leaves every present edge free. At a vertex each present edge can be chosen, and it can be omitted by choosing a different present edge. All such local permissions persist. This observation concerns the initial checks alone.

## A single sequence of tests

For each $`n\ge1`$ take the **complete** source board of side $`h=2n`$, so $`m=4n^2`$. Form the spliced host $`U_n`$ once, fixing any successful permutations, before any other choices. Its $`M=720n^2+18n`$ independent edge flags are essential on the full cube. We do not require each one to be pivotal within the promise.

Let $`0\le D\le m`$. Suppose one positive circuit of size $S$ on $`U_n`$ achieves the following separation.

* Accept every weight $W$ graph with a perfect matching.
* Reject every weight $`W+D`$ graph of deficiency one satisfying the interval (10) on both shores.

In both bullets require minimum active degree two, connectivity after any one vertex deletion and the edge expansion (7). One may even remove the words specified in (8). There is no other correctness requirement.

Then for **any** bipartite source of side $n$, at **any** starting weight $a$, there is one positive circuit of size at most
```math
nS+n-1 \qquad (11)
```
agreeing with perfect matching throughout the $`D+1`$ consecutive weights starting there, truncated at the number of flags. This includes the full $`n\times n`$ board and the original subcubic case. Ignore starts beyond the number of flags.

Embed the old input in the top left $`n\times n`$ board, using zeros for nonedges. For each $`j=0,\ldots,n-1`$, add $j$ new rows and $j$ new columns universal within this enlarged board. Leave the other $`n-j`$ added pairs as isolated matched pairs. All new entries are fixed. The new weight is the old weight plus
```math
c_j=2nj+j^2+n-j .
```
The new deficiency is $`\max(\delta-j,0)`$ for old deficiency $`\delta`$. Indeed at most $`2j`$ matching edges in the enlarged board can involve new vertices. Conversely take a maximum old matching and use $`\min(\delta,j)`$ new pairs to cover that many previously unmatched old vertices on each shore, matching leftover new pairs internally. The isolated pairs are forced.

Use (6) with start $`a+c_j`$ at each of these fixed substitutions. The new weight still differs from its start by exactly the original offset. For an original yes input **every** copy accepts, because every padded graph has deficiency zero. For an original no input take $`j=\delta-1`$. That padded graph has deficiency one, so its rejecting extreme in (6) has deficiency one by (9) and satisfies (10). Thus at least one copy rejects. AND the $n$ answers. This proves (11) without computing deficiency or testing the promise. Only constants and copied input wires change between uses of the same circuit.

For purposes of a fixed polynomial bound, this specializes the entire logarithmic-width question to **one operating point** per $n$ on $`U_n`$ with $`D=\lfloor c\log_2 M\rfloor`$ for some $`c\gt0`$. Smaller gaps, arbitrary starts and all other hosts are recovered by (11). The reverse direction is restriction of a test on the original minimum-degree promise. This equivalence is about nonuniform gates. No effective choice of the permutations or of the successful optional ordering is assumed.
