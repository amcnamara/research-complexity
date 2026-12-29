# A converse with a known source

The physical use bound can be separated from another question about small circuits. Here is an equivalence **when the target names are fixed**, followed by a necessary condition for the full projection model. In the more general model the instance can select which bit a row reads. All graphs below are finite. No time bound on a route in a graph enters the criterion.

## Two specifications at the same width

Write $`s(n)=n\log_2(n+1)`$. Consider the following assertions.

1. On the whole ordered print of every source-valid binary-local pair there is a polynomial-time uniform literal projection of width $O(s(m))$ with **constant target argument names**, at most three physical reads per vertex coordinate in total and binary locality. It preserves zero and the exact nonzero endpoints, with readable labels, first bits and directions. Extra components without endpoints are allowed.
2. There is a polynomial-time uniform family of Boolean circuits of size $O(s(n))$ with fan-in at most two specifying partial bijections on $O(s(n))$ bits. External inputs are $n$ data bits and $2n$ binary addresses in that array. At each word the circuits give two open flags and the proposed neighbours. Open steps are inverse in both directions. For every array and address list the only endpoints are the all-zero source and one sink, and $2n$ specified bits of that sink are the simultaneous lookup answers in order. They may alternatively be obtained by circuits within the same cost.

A partial bijection here is a directed graph with at most one edge entering and one leaving each word, supplied by the two local descriptions of its ports. A closed flag makes that proposal irrelevant. The size includes all tests of the flags and both directions. Statement 2 permits unrelated cycles and isolates, arbitrary sharing and circuits depending only on length. In particular an arbitrary **unambiguous verification** of the lookup outputs lacks a known-source graph as part of its specification.

**Theorem.** Statements 1 and 2 are equivalent. In the direction to 1 the projection uses each old print bit **once forward, zero times backward**. It replaces each old edge by a directed path, and apart from the blank loop any added cycles come from copied internal graphs. The label is the first $m$ coordinates at the embedded old vertices. The total printed cost is $`O(m\log^2(m+1))`$. If the graphs in 2 consist of one path and isolates, the extra cycles from them vanish. If all their source paths at one length have the same length and that length is computable in polynomial time from the width, the construction can also give equal stretch to all edges.

The same implication to 1 holds at any polynomial gate and bit bound $T(n)$ for 2 with $`T(n)\ge s(n)`$, giving width $O(T(m))$ and print $`O(T(m)\log(T(m)+1))`$. In all cases the input addresses can repeat arbitrarily.

## From projection to simultaneous answers

Use a synthetic graph with two flags $a,b$, a data block of $n$ bits and a result block of $2n$ bits. Reserve a constant blue coordinate and pad by zeros. Arrange the data at positions $`h,\ldots,h+n-1`$ where $h$ is the least power of two at least $n$. Padding to $4h+4$ suffices, with bit zero reserved for colour. Write $X$ for the external array and $A$ for the address list. On the variable blocks of a word $(a,b,x,z)$ use

```math
 S=(1,a,X,(x_{A_i})_i), \qquad P=(b,0,bX,0).
```

These are legal local rows. The address codes for the reads are a fixed prefix and the binary bits of $`A_i`$. A second name if needed can be a fixed lower dummy. The bits of $X$ are individual truth entries. In particular the old print uses just literals and constants of the external inputs. The only mutual edges are

```math
 0\longrightarrow u=(1,0,X,0)
 \longrightarrow v=(1,1,X,(X_{A_i})_i).
```

Indeed $`P(S(\cdot))`$ is either zero or $u$ according to $a$. Both listed tails have the indicated neighbours. The flags distinguish all three words even when $X$ vanishes. The construction satisfies all zero conditions, and the sole nonzero endpoint is a blue sink. It needs no promise on collisions.

Apply 1. With fixed names and constant-size truth and arity data, one target row costs a bounded number of gates, including handling any ignored positions. Two evaluations in each order check both incidences by whole-word equality. Reading the sink label gives the desired answers. This costs $O(s(n))$ including all flags and both moves. The source is known. Any extra cycles are immaterial. If the projection gives only a subdivision and isolates plus a fixed identifiable extra loop, deleting that loop gives the path-and-isolates version.

## From simultaneous answers to the two copies of each edge

Fix an old print $D$ and old label $x$. First construct a local description $`J_x`$ with source zero and just one other endpoint, a sink $`t_x`$. The word length and both circuits are $O(s(m))$. The sink supplies

```math
 S(x),\quad P(x),\quad P(S(x)),\quad S(P(x)).
```

Use the four lookups of the arguments in this order, applying the old constant-size truth tables to the answers. Choose address zero for unused slots. For a new lookup attach the preceding completed sink or tuple of sinks and its original inputs to the entire fresh graph. Check that the stored sinks really are sinks of the preceding stages on their specified inputs. On failure keep the entire copy isolated. Join the preceding last sink to the new zero source. Concretely the words have a stage tag, all earlier sinks and one current word, with all later fields zero. At the join, writing the next source just appends a zero field, and the reverse move drops that field. Original start and finish have their original free ports. The only valid tuple of earlier sinks is forced by induction. Every earlier input and every validity test can be recovered by a constant number of the given circuits. This proves the assertion even in the presence of unrelated cycles. For the moment this includes the case $x=0$.

Define a hub for each old word. At $`x\ne0`$ it stores $`(x,t_x)`$ and at zero it stores $(0,0)$. A circuit checks validity at a nonzero hub by the sink predicate. Read the open flags there by comparing the two indicated compositions with $x$. At zero set the outgoing flag to one and incoming to zero. The outgoing neighbour label there is $S(0)$, obtained from the print at linear cost. The hub layout puts $x$ first and makes the zero hub all zero. For writing a hub from a terminal, suppress its sink field just at zero.

There are two further kinds of words with separate tags and canonical padding.

* For every **verified outgoing** hub of $x$ put one forward copy of $`J_y`$ where $y=S(x)$. Carry the full hub of $x$ unchanged as context. Attach its zero source just after that hub.
* For every **verified incoming** hub of $y$ put one reversed copy of $`J_x`$ where $x=P(y)$. Carry the full hub of $y$ unchanged as context. Attach its original zero source just before that hub.

Check the context, including its specified port, on both proposals. All other contexts and all bad paddings are isolated. Inside a copy take the given directions or their reversals. The original source and sink predicates identify the two free ends. On an old edge $`x\to y`$, join the two remaining ends by

```math
          (\text{forward},H(x),t_y)
          \longrightarrow
          (\text{reverse},H(y),t_x).
```

The left word supplies both sink fields to write the right word except possibly $`t_0`$ if $x=0$. We resolve this exception below. In the other direction $y$ is never zero since no old edge enters zero. Each verified outgoing context determines exactly one verified incoming context and conversely by reciprocity of the old pair. Thus the displayed join needs no guesses. Reading a context's neighbour uses the stored answers, including at the far end of a reversed copy.

### Removing the exception at zero

Use a special $`J_0`$ consisting of the two fixed words zero and one joined by a single edge, with all other words isolated. Its sink is now known. Its outputs are unused, since the zero hub takes both flags and its one needed neighbour separately. This variant can give unequal path lengths. For the equal-length assertion, replace the two-word path by an interval of integers with edges between consecutive integers, of length four times the given common length plus three. That is the length of the four joined stages elsewhere. Its last integer is known and fits in the available bits after constant-factor padding. Comparisons and the two moves cost linear size in that bit length.

With either choice, the join in the zero case creates the known special sink on the right and suppresses it in the zero hub on the left. The two assignments are inverse. Distinct old edges use disjoint copies because every open port occurs once. Each hub-to-hub segment has, before any further compilation, length

```math
                 3+\ell_y+\ell_x,
```

where $`\ell_u`$ is the distance from zero to $`t_u`$ in $`J_u`$. A finite partial bijection with one source and one sink necessarily has a path from that source to that sink. A first repeat would violate the source or the unique incoming port. Every other component is a cycle or an isolate. [Join.lean](Join.lean) checks the hub ports and balance of every other word at the abstract link level. It assumes the component balance law after attaching the two free ports. The encoding, context checks, inverse laws and resource bounds are hand proofs. Attaching the path endpoints as prescribed therefore adds no other endpoints. A loop at an old label becomes a cycle, an isolated hub remains isolated and opposite colours can coexist without any test of the promise.

## Compiling the circuits and all their reverses

The new partial bijection has circuits of size $O(s(m))$ and word width of the same order. Its step out of zero writes a **fixed** forward tag with zero context and zero inner word. The forward proposal at zero can be written without consulting $S(0)$. To convert closed ports to total proposals reserve two more dead words using a tag. At these two words the forward proposal is identity and the backward proposal swaps them. Point every closed proposal outside the pair into the pair, except the closed backward proposal at zero which points to zero. No pair involving a dead word can be reciprocal. No other edge is introduced because the forward proposal at zero is distinct. The two proposals now obey all the original source conditions.

Apply [the physical compiler](upper.md) to these **circuits**. To be explicit, in its first step replace each evaluation of a printed old proposal by a copy of the just described fixed circuit, with $D$ supplied as data. Split the $`N\land D_i`$ inputs once per circuit with bounded-fan-out buffers. Mask the output by $N$ as before. Entry-zero recovery uses constants because the first step out of zero is fixed. The word width, circuit size, prefix clock length, number of copies of each flag across all registers, and total gates for every inverse and every failure test are $O(s(m))$. There are constantly many circuit evaluations, and the original input word is used to enable the parameters throughout. Thus the zero tests, shift offsets, delayed refreshes, power-of-two activity allocation and physical tree charges in that proof apply with the new word width in place of the original number of roots. All names in the final rows are fixed. Use one positive truth position at each forward tree root and constant padding. This gives the counts in the theorem, also with $T$ substituted for $s$. The two added stages of physical subdivision have common stretch at fixed length. They preserve the first $m$ bits and introduce just isolates and the blank loop.

## What follows for variable target names

The two-edge example still applies to **every** projection in the question. Its output gives a known source and a unique sink containing all the answers. It need not give an ordinary linear-size circuit. Here is one consequence that survives, strengthening the unambiguous test in [the restriction lemma](restriction.md).

Take $`n=2^k`$, so the old width is $4n+4$. Suppose the projected width is $O(nk)$. Vary the $nk$ bits of the first $n$ addresses and **also the $n$ bits of the data array** on an independent subcube. Fix the unused addresses to zero. The old row with value $`bX_i`$ uses an entry of $X$ at argument one. Thus the substitution is literal even with these data free. Apply the support lemma to this whole cube and choose a constant threshold so that at most $nk/16$ variables are marked. Marking a data bit does not prevent assigning it any desired **fixed** value later. The support selection is independent of those values.

As in that lemma keep $n/2$ addresses with $`\lfloor k/4\rfloor`$ unmarked positions in the final half, and program the masks in the initial half of each of those addresses. Now pin the entire data array to the extraction table for an arbitrary common Boolean function $H$ on $`\lfloor k/4\rfloor`$ bits. Freeze all other address positions. Every target argument has constantly many free variables. Its possible data sources can be supplied by a bounded-size multiplexer. The four proposal evaluations now give ordinary size $O(nk)$ circuits for a graph with a fixed source and unique answering sink giving

```math
                      (H(u_i))_{i=1}^{n/2}
```

on independent inputs $`u_i`$. This statement is nonuniform. Even the topology may depend on $H$ because the data bits have been pinned inside target names. The bound is uniform in the table. To obtain a single topology for varying $H$ one should use the label test with a free vertex array in the earlier restriction argument, which has a different conclusion about the source.

Thus fixed target wiring has an exact circuit criterion, and arbitrary projected target wiring has at least the indicated consequence. These arguments do not turn an unambiguous verifier into the graph in 2 and do not decide existence at the stated width.

## Boundary of the argument

Sequential use of completed answers has a qualitative precedent in [Buss and Johnson, *Propositional proofs and reductions between NP search problems*, author version, Theorem 6.1 and Corollary 6.2, pp. 31–32](https://www.math.ucsd.edu/~sbuss/ResearchWeb/NPSearch/NPSearch.pdf#page=31), [published in 2012](https://doi.org/10.1016/j.apal.2012.01.015). Their theorem identifies Turing and many-one reducibility to several search problems. The displayed proof handles the iteration problem with stored answers. That class closure does not give the present bit and occurrence counts or identify both ends of a labelled edge. Here the number of adaptive stages is constant and the terminal of each component is unique.

A bare unique accepting predicate is particularly dangerous in this use. Consider the following unsuccessful stronger principle. A graph with a known zero source and one answering sink should expose the unique marked position in an otherwise unknown Boolean array of length $r$, given only evaluation queries. Assume each of its two proposals uses at most $q$ deterministic adaptive queries, including setup if necessary. Require the answer position to be a fixed projection of the sink label. Even allowing arbitrary width and path length we must have $`8q+1\ge r`$.

Indeed run the proposals on a blank array. If needed, truncate their decision trees at the stated budget, using defaults off the singleton promise. At most $4q$ queries see both incidences at zero. If $`r\gt 8q+1`$, an unseen singleton forces zero to be a source even on the blank array. The blank mutual graph is finite with indegrees and outdegrees at most one, so it has some sink. Evaluate its incidences too. Place a singleton outside both transcripts and away from the position read from that sink. It preserves both incidences at both words and gives a wrong answer. The same proof permits charging any final decoding queries separately. This is a control on an attempted generic conversion of a witness checker, without any claim on a printer that sees explicit formulas. It does not apply a query lower bound to the explicit lookup problem.

## Finite checks

Run `python3 -B ports.py` here. At array size two, for all 64 arrays and lists, all words of the two-flag graph give exactly the prescribed two edges. Separately, the test enumerates all 3,072 source-valid pairs of two-bit maps. The component at each nonzero word has a one- or two-edge path, an unrelated loop and any remaining isolates. The component at zero is the special single edge. Across 786,432 words the two total proposals agree on exactly the expected joined edges, including the copied loops, for every possible claimed context certificate. Both hub ports and the two zero conditions are checked. This exercises the circuit interface before physical subdivision. It assumes the supplied component graphs and does not test a fast general lookup family.
