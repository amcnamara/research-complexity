# Allowing errors at every unobserved gate

Use [the new law](law.md), with $`T'\subseteq Z`$ and a single $`x\in E\setminus Z`$ as in [the clean comparison](guards.md). Only the **specified signals** must be computed correctly in ordinary evaluation on $D$ and retain their values at every freezing prefix on $`D\setminus Z`$. The new DAG can realize these functions anywhere. It can choose all hidden signals, share them without limit, let them have hits and discard the old design entirely. The lower bound uses the prefix test only at $x$, in just one order.

There are $`K=(1/3-o(1))N`$ signals whose joint ordinary optimum is $`2K`$ and whose optimum with this preservation test is exactly $`3K`$. They can also occur inside a single rooted AND tree of size $`3K-1`$. Even allowing the designer to build a new circuit with independent taps, prescribing these signals and their conjunction as the ordinary root needs at least $`4K-1`$ gates with preservation of the taps. This remains a lower bound when requiring preservation of the root too. These are signal requirements on full input prints. The rooted example computes a conjunction of input positions, a different specification from the forced colour.

## A projection inside the promise

For large $w$ let $`r=w-\lceil\log_2 w\rceil-2`$ and $`q=2^r`$. Reserve the first $`3q`$ coordinates, including colour. Set $`S_0=1`$ and all other reserved records on both sides to nullary zero. At every remaining coordinate take AND for **each** of $S$ and $P$, with the two names independently in the aligned blocks $`[q,2q)`$ and $`[2q,3q)`$ respectively. These names are distinct and both arguments essential. The successor vanishes at every coordinate either block names. Therefore $`P(S(z))=0`$ for every vertex $z$, $`P(0)=0`$ and $`S(0)=e_0`$. All prints give just the edge to $`e_0`$. No promise recognition is used.

The low $r$ bits of each of the four names per remaining coordinate vary independently. Every other bit of the print is fixed. Of $`4(m-3q)r=(1-o(1))N`$ free positions take disjoint triples leaving at most two unused, fixed to zero. This defines $K$. On the **whole** domain prescribe the AND of each triple as one monitored function. The projection certifies independence and necessity of the positions. It need not contain $x$ or avoid $Z$.

## How many guarded signals can carry the outputs?

Let $g$ count all physical guards in the redesigned DAG and $t$ all other binaries. Guard status is determined by the signed terminal ports, independent of the row under observation. Consider the last binary of one monitored signal, possibly followed by NOTs. Such a gate exists since a signed terminal cannot give a triple on the projection. A hit at this binary at $x$ changes the monitored signal at that step. All trailing NOTs are still unfrozen and pass the change. Hence this binary has no hit there.

If it is a guard, the monitored function is a signed component of the $g$ ordinary guard values. Otherwise neither of its ports can trace through NOTs to a plain binary, by the override on $E$. Each port traces to a guard or to a terminal. Two terminals are insufficient by the projection. This leaves the vector of all guard values, with **at most one extra raw bit** for this output. Fixed positions need no extra bit. When there is a variable extra bit, one of its values forces a constant output regardless of the vector, because this last gate is a signed AND or OR.

That raw bit must belong to the output's own triple. Otherwise fix it to the forcing value, then set the triple all zero or all one. The required outputs disagree. Consequently we can simultaneously set each used extra bit to one, removing at most one bit of each triple. Every one of the $`2^K`$ vectors of monitored values is still realized by suitable choices for the remaining variables. All these outputs are now functions of the same vector of $g$ bits. This forces $`g\ge K`$, even if the guard values themselves use arbitrary hidden circuitry.

[Monitored.lean](Monitored.lean) proves this from the stated factorization, forcing and ordinary correctness. It recovers which triple owns each extra bit, then chooses assignments for an injection from output vectors into shared vectors. No disjointness of the guard cones is assumed.

## Adding the ordinary computation

Contract every guard in ordinary evaluation as in [the injection proof](guards.md#charging-and-removing-guards). Retain the joint cones of the monitored outputs. Every one of the $`3K`$ varying input positions is essential. There are at most $K$ weak components since every retained vertex reaches an output. If $b$ binary gates and $v$ NOTs remain, at least $`3K+b+v-K`$ edges are needed, with at most $`2b+v`$ input ports available. Hence $`t\ge b\ge2K`$. Together the two charges give $`t+g\ge3K`$. One AND, its one OR-with-zero guard and a last AND per triple suffice, with no hits off $`T'`$. Omitting the guards attains the ordinary cost.

When also computing the conjunction of all triples as the ordinary root, its own cone after contraction already needs $`3K-1`$ binary gates. Add the same $K$ guards. The original tree takes $`2K`$ gates for the triples and $`K-1`$ to combine them. Thus the additive gap is linear even for taps from a rooted circuit and arbitrary redesign with dirty hidden gates.

## Where this argument fails for the forced output

One monitored output alone forces at most one bit by the vector count. The projection supplies independent ordinary **signal** values while the required colour there is constant. A separator can discard every prescribed triple. There is no reason from this test to retain even one, regardless of mixed answers. Also, testing just the final state could miss a local change at the last binary that repairs an earlier change. The prefix condition is used exactly at that step.
