# Exposing any of many other owners' hard inputs

The following layout makes a physical matching flag of one block available for individual use in a certificate of another. Each flag has **one** occurrence. There is no separate copy for the borrower to read. The point of the layout is to retain access even if only a small constant fraction of the blocks are used and the important flags form an arbitrarily chosen linear set in each.

## The edges and the permissible requests

Take $`d=4^r`$ and index owners by vectors $`b\in(\mathbb Z/4)^r`$. All additions of symbols below are modulo four. Divide $`e\le d`$ flag indices into $r$ slots of at most $`L=\lceil d/r\rceil`$ indices each. Use one center vertex per vector $x$, plus a dummy center. For each index $t$ in slot $i$ give it four possible leaf vertices, numbered by the four symbols. The neighborhood of $x$ in the **variable** edges at this index consists of the leaf numbered $`x_i`$ only. All other center-leaf pairs are one, including all pairs from the dummy. Write
```math
c(b,0)=b+2\mathbf 1,\qquad c(b,i)_s= \begin{cases} b_i & s=i,\\ b_s+2 & s\ne i \end{cases} \quad (1\le i\le r).
```
At index $t$ in slot $i$, the edge from $`c(b,i)`$ to leaf $`b_i`$ reads $`x_{b,t}`$, the flag of $b$ at $t$. The symbol $x$ with two subscripts denotes a bit here. For fixed $i$ the center map is a bijection. These are exactly $`de`$ distinct edges.

A certificate of $b$ includes the $`r+1`$ centers $`C_b=\{c(b,i):0\le i\le r\}`$. It can read any desired subset of its flags by using the corresponding leaves numbered $`b_i`$. Only the intended center reads a bit at each selected leaf. In ordinary mode add the dummy center.

In mixed mode one extra read $`x_{a,t}`$ from slot $j$ is allowed if
```math
b_j=a_j\pm1,\qquad b_i\ne a_i+2\quad(i\ne j). \qquad (1)
```
Use $`c(a,j)`$ instead of the dummy, and also take leaf $`a_j`$ at $t$. This center sees none of the main reads since all its symbols differ from the corresponding symbols of $b$. None of $`C_b`$ reads the extra leaf since $`a_j`$ differs from both $`b_j`$ and $`b_j+2`$. Thus even if both owners read the same index, just the two requested bits are tested there. One binary part per leaf chooses it or a constant off option. These choices can be constrained by a certificate circuit.

## Enforcing the centers within linear vertex count

This needs care. Giving each owner a private list of centers would use too many vertices. Also, omitting a control part must not allow a clique to compensate by using many extra centers.

Give a real center $x$ the color
```math
\left((x_i\bmod 2)_{i=1}^r,\  \bigoplus_{i:\,x_i\in\{2,3\}} i\right)
```
where the last operation is bitwise exclusive OR of the **one-based** indices, with empty value zero. The dummy has its own color. Set same-color pairs to zero and different-color pairs to one. There are at most $`s=1+2^r 2^{\lceil\log_2(r+1)\rceil}`$ colors. Within $`C_b`$ the second color components consist of the base value and that value toggled by each of $`1,\ldots,r`$. They are distinct. By (1) the extra center in mixed mode has different parity at position $j$. Every desired center list is a clique.

Write $h$ for the word naming the extra center, using the word of all stars for the dummy and ordinary four-symbol words for real centers. For every ordered triple of positions $`i,l,k`$, repetitions allowed, make $`s+1`$ separate independent parts. Each guesses $`b_i,b_l,h_k`$ in at most 80 ways. Compare common symbols across all these parts by constant edges enforcing equality. Also compare to the index wires of the certificate circuit. A center $z$ passes a triple if at least one of the following conditions holds, checked by its pair with the guessed vertex.

* The symbol of $z$ at $k$ equals $`h_k`$, treating the dummy as all stars.
* The center is real. At $i,l$ each of its symbols equals the corresponding symbol of $b$ or that symbol plus two. Among those **distinct** positions at most one agrees with $b$.

If a clique uses at least one part from every triple, its guesses define consistent words. The real centers passing the second condition for every pair of positions are exactly $`C_b`$. Any center outside this list fails that condition for some pair, so it must match $h$ at **all** positions. This gives at most one extra center, even when the index wires elsewhere have not been enforced. Thus the cap is $`r+2`$. If an entire triple is missing, the loss of $`s+1`$ parts outweighs even the crude cap of $s$ centers. Consequently, with $P$ independent parts in total outside the centers, a clique of size $`P+r+2`$ must saturate all parts and use exactly the prescribed centers. The guards cost $`O(r^3 s)=o(d)`$ vertices.

The remaining index constraints use $`O(d)`$ Boolean gates. Given $`b,a,t`$, expand $t$ into a one-hot vector by a binary tree and compute the slot indicators by disjoint ORs. Check (1) and form the word for the extra center, or the dummy in ordinary mode. A vector of desired main flags and the extra index now specify the four on/off bits per index by constant-size comparisons to the appropriate symbols. Comparisons, guesses and gate rows are enforced by parts as in the [certificate construction](https://github.com/amcnamara/research-complexity/blob/6cf1a8d4f8dce8df617f1d23606f57fcee6e16f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-joint/construction.md). No such comparison uses a variable edge. This realizes the access rule with linear total vertices.

## Dense subsets cannot avoid one another

**Lemma.** Let $A$ be any set of at least $`\rho d`$ owners, with $`\rho\gt0`$ fixed. At each $`a\in A`$ specify at least $`\eta d`$ arbitrary flags of $a$ for fixed $`\eta\gt0`$. For all large $r$ there are $`a,b\in A`$ and a specified flag of $a$ that $b$ can read by (1).

On a four-cycle use the transition $Q$ staying put with probability one half and moving to either neighbor with probability one quarter each. Let $R$ always move to a uniform neighbor. On words let $`T=Q^{\otimes r}`$ and let $`T_j`$ replace the $j$-th factor by $R$. The support of a row of $`T_j`$ is exactly (1). Use uniform measure and put $`f=1_A`$, $`\mu=|A|/d`$. Since $`Q=(I+R)/2`$ has eigenvalues $`1,1/2,1/2,0`$, the product is positive semidefinite. Thus
```math
\langle f,Tf\rangle\ge\mu^2,\qquad \sum_j\|(T_j-T)f\|_2^2\le\|f\|_2^2 . \qquad (2)
```
For the second inequality diagonalize in a tensor product of eigenbases. On a basis vector with $u$ nonconstant factors only these $u$ positions contribute, each by a squared multiplier at most $`4^{-(u-1)}`$ since $`R-Q=Q-I`$. For $`u\ge1`$ their sum is at most one. The constant vector contributes zero.

If no requested pair exists, for each $`a\in A`$ at least $`\eta d/L\ge\eta r/2`$ slots satisfy $`T_j f(a)=0`$. The left side of the second inequality in (2) is then at least
```math
\frac{\eta r}{2}\,\mathbb E[f(Tf)^2] \ \ge\ \frac{\eta r}{2}\,\frac{\langle f,Tf\rangle^2}{\mu} \ \ge\ \frac{\eta r}{2}\,\rho^3 .
```
This diverges, a contradiction. In particular access does not require a fixed lower bound, common to all repairs, on the fraction of surviving owners or on the fraction of their flags that matter.
