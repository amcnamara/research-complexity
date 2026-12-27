# A bounded counterexample on one path

## Statement

Let $r$ be a fixed positive integer and $B(x,y)$ a deterministic polynomial-time predicate supplied with a clock, for bit strings of lengths $m$ and $m^r$ with $m\ge 1$. One can effectively build a fixed polynomial-time bit program on labelled digraphs, zero off directed paths, such that for every $n\ge 1$ a path of at most $2(1+n+n^r)$ vertices has two labellings with different answers iff $B$ has an accepting pair for some $m\le n$. In the positive case swapping just labels 1 and 2 at the first two path positions can witness the difference. At size $2(1+m+m^r)$ the acceptance fraction among uniform path labellings is the number of accepting pairs divided by $2^{1+m+m^r}$. No density or time lower bound is asserted.

## Argument

Use vertex names $1,\dots,v$ and the adjacency matrix. Test that the relation is exactly the arcs from each vertex to the next in one directed path. Check the in- and out-degrees and traverse from the unique source, requiring the walk to visit every vertex once. Reject all other inputs. This gives the canonical sequence of vertices in path order with their current numerical names.

Reject unless $v=2(1+m+m^r)$ for some positive $m$. This sequence is strictly increasing. Pair successive positions in that sequence of vertices. For each pair read 1 when the names increase and 0 otherwise. The first bit is $a$, the next $m$ bits form $x$, and the remainder form $y$. Return $a\land B(x,y)$. The clock of this program is computable from $r$ and the clock for $B$. A polynomial bound for each fixed pair of descriptions suffices.

Any prescribed bits can be written by assigning the names $2i-1,2i$ in one order or the other to pair $i$. For an accepting witness take $a=1$, then exchange the names 1 and 2. In the other direction, any difference includes a true answer. Its size and its decoded strings give the promised bounded witness. For uniform random names, the independent involutions exchanging the two positions of each pair act freely, one labelling for each comparison vector in each orbit. This proves the fraction. Exchanging the first two **positions** always toggles the flag, whereas a swap of the two smallest **names** need not touch that pair on an arbitrary labelling.

## Why the quantifiers matter

For one accepting pair at a given size, even the probability that a uniform labelling accepts is exponentially small in the number of vertices. The example with $B$ recognizing only all-zero strings has this property and a trivial bounded-existence test. This rules out a direct sampling inference.

A fixed predicate either never has a witness or has a smallest witness length. Hardwiring that threshold solves its bounded test. A putative inspector must work on **all** descriptions, with polynomial time on the unary bound for each fixed description. No procedure computing the polynomial from that description is assumed.

## Extension for the first investigation

For any clocked bit evaluator $E$ on labelled digraphs, a disagreement at size $u$ has a certificate consisting of an adjacency matrix and one permutation. In the construction above set $r=2$, $m=2u$. Ignore $x$, reject odd $m$, use $u^2$ bits of $y$ for the graph and $u^2$ for a permutation matrix, validate that matrix and ignore the remaining bits. Compare the two evaluations. Hence a path inspector through $2(1+2n+4n^2)$ would inspect all digraphs through $n$. Conversely a digraph inspector applies to the compiler's programs as they are identically zero on nonpaths. For general path inputs restrict an evaluator by an explicit path test. This extension has its own review obligation. The uniform descriptive-logic bridge also requires the appropriate evaluator and clock translations.

The antecedent for encoding a witness using pair order is [Chen and Flum’s finite-soundness construction](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=6). The launch calculation isolates the path restriction, size accounting and density. Novelty is open. Neither direction proves a complexity separation.

[Finite controls](control.py) · [Obligations](OBLIGATIONS.md) · [Precedents](LITERATURE.md)
