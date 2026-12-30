# Statements for independent review

Use a finite scalar acyclic graph of real affine gates with biases and binary maxima with arbitrary sharing, skip inputs and signs. Count each physical maximum once. The graph is fixed for all prices. Fix an orientation of each slot difference, first minus second. A compatible mask takes the winning slot at a strict comparison and an arbitrary convex combination of its slots at a tie, shared across every use. With the entire mask fixed, a label's influence is the formal output coefficient of a unit perturbation just after its maximum. Formal gradients are input gradients under that mask, taking each slot difference before its maximum. A terminal is a particular maximum with strictly negative influence. Use structural directed paths in the original graph.

## A. Simultaneous reversing ancestors

Let $p(x)$ consist of the singles and unordered distinct pair products on $n$ bits and let $`C_n`$ be their convex hull. Fix constants $`a\ge1`$, $`0\lt c\lt 1`$, $`0\lt\delta\lt1`$. Suppose the graph computes exact support on all real prices with $`G\le n^a`$ maxima.

Choose any two distinct words. If they differ at only one bit, XOR each other bit with it first. Permute and complement to put them in the form $`(1,0,\alpha),(0,1,\beta)`$. Write bits in these coordinates as $(s,t,x)$. The transformations are affine on the singles and pairs. Pull back prices omitting constants. Take the score
```math
 -st-s\,d_H(x,\alpha)-t\,d_H(x,\beta)
```
where $`d_H`$ is Hamming distance. Fix an assignment on the first $j$ bits of $x$ with $`S=n-2-j\ge cn`$. To choose a center add a sufficiently small positive multiple of minus the distance to that assignment on those bits, adjusted by multiples of $s,t$ to vanish at both endpoints. Thus precisely both endpoints and all base words $(0,0,x)$ with the assignment tie. Let $W$ be the endpoint equality hyperplane. Fix any open neighborhood of the center. A label reverses if its slot difference takes both strict signs in the neighborhood at prices exposing exactly the two endpoints. Sign witnesses may depend on the label.

Is the following true for all sufficiently large $n$, with constants uniform given $`a,c,\delta`$? Except for an $`\exp(-\Omega(n/\log n))`$ fraction of the $`2^S`$ assigned base words, each has a probe on $W$ in the neighborhood with that word the unique maximizer. On some open ball about this probe with the same winner, for **every** price and **every** one compatible mask there are simultaneously

* $`\Omega(n/\log^2 n)`$ distinct terminals,
* for **each** such terminal, $`\Omega(n^{2-\delta})`$ distinct reversing proper ancestors with linearly independent formal slot-difference gradients at the given price and mask.

Require for each such ancestor one path to that terminal including $`\Omega(n/\log n)`$ reversing labels strictly before the ancestor and $`\Omega(n/\log n)`$ strictly between ancestor and terminal. Each counted label, including each terminal, must tie at the center. The terminals need not reverse. Other gates may occur on the paths. No change of price or mask between terminals is allowed. Ancestors for different terminals may overlap. The path coefficients after summation need not be nonzero. On an open full-dimensional comparison cell the gradients should be ordinary gradients.

## B. One representative path per terminal

For arbitrarily large $n$, is there a full-dimensional linear projection of a bipartite perfect matching polytope in $`\Theta(n^2)`$ prices that is a join of an edge and a box, with an exact graph within a constant factor of minimum, such that the following hold? Use center zero, that edge, and the same definitions of probe and reversal as in A.

* Every box vertex has a probe in every neighborhood of the center. Throughout some ball there, under every mask, there are $`\Theta(n/\log^2 n)`$ terminals each with $`\Omega(n^2)`$ independent reversing proper ancestors and both path lengths of A.
* At **every** probe uniquely exposing any box vertex there is a compatible mask with the following bound. However one chooses at most one path ending at each negative terminal, their union uses $`O(n/\log n)`$ distinct maxima.

## C. Total perturbation coefficients

For a given graph with $G$ physical maxima, can one give an equivalent expression of cost at most $4G$, retaining its computed values, for which at **every** price there exists one compatible mask with the following property? Every negative terminal is tied, has zero formal slot-difference gradient and has at most one earlier maximum from which a post-maximum perturbation has nonzero total coefficient in the terminal's slot difference. No size minimality is required.
