# Which signed tests control the crossed supports?

Use the [arbitrary-guard square theorem](splice.md) and its notation. A measurement is local to **one** accepting rectangle and sees a subproof on one side and its filled one-hole context on the other. It can have real entries of either sign. No weight on a generated proof counts as a gate saving. Here are two sufficient substitutes for (2), and a limit on the second. All decisions remain exact.

## Few distinct scores, even with high multiplicity

On each rectangle take a matrix $Y$ of ordinary rank at most $r$. In each row suppose the scores on entries with $`G=1`$ take at most $j$ distinct values. Require that no entry with $`A=0`$ in this row has one of these values. The list may depend on the row. There is no condition on how many times a value occurs, on the number of scores at misses or on which set is larger.

On row $p$ replace each score $z$ by $`\prod_{a\in H_p}(z-a)`$, where $`H_p`$ is the set of high scores in that row. An empty product is one. This gives (2) with rank at most $`\binom{r+j}{j}`$. Indeed factor $Y$ as a product through $r$ coordinates. Each resulting row is a polynomial of degree at most $j$ in the column vector, evaluated at every column. All rows use the same possible monomials.

Consequently for the linear lift of size $S$, polynomial $R,r$ and $`j=o(S/\log(S+2))`$ suffice for extraction at large sizes. This uses $`\binom{r+j}j\le (1+r)^j`$ by padding a sorted multiset. Conversely on the [fixed linear example](controls.md#a-paid-source-and-a-sharp-multiplicity-bound) every such separation by polynomial rank and polynomial $R$ must use $`\Omega(N/\log N)`$ distinct high scores in some row. The sum of the indicated rectangles in the grouped high-entry cover there meets that order, since it is zero at misses and takes values from one through its multiplicity on high entries.

This is the polynomial method of [Alon, Lemma 2.3](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=2) with coefficients allowed to vary by row. Compare [Cioabă and Tait, Theorem 2.3](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/d/5653/files/2017/02/13DM_KBiclique-16ra5sh.pdf#page=4) for a fixed list of multiplicities on undirected bicliques. The application here is to distinguishing the two kinds of **accepted** support.

## Absolute error on each entry

Instead require a real score of rank $r$ of magnitude at least one at $`A=0`$ and at most $`\epsilon`$ at $`G=1`$ within each rectangle. On a forced square of order $m$ this gives

```math
 r\ \ge\ \frac{m}{1+(m-1)\epsilon^2}. \qquad (4)
```

Divide each row of the square by its diagonal value. For the resulting matrix $B$, let $P$ project orthogonally onto its column space. Then $`PB=B`$, and Cauchy–Schwarz for the Frobenius inner product gives

```math
 m^2=\langle P,B\rangle^2\le \mathrm{rank}(B)\,\|B\|_F^2
 \le r\big(m+m(m-1)\epsilon^2\big).
```

This version does not require symmetry. Compare [Alon, Lemma 2.2](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=2). The same calculation gives $`m\le r(1+C)`$ if the squared magnitudes at high entries in a row sum to at most $C$ times the squared magnitude at each missed entry of that row.

In particular $`r\epsilon^2\le 1/2`$ forces $`m\le 2r`$. Thus a universal certificate with the ticket's polynomial costs, polynomial $r$ and this error condition implies polynomial removal. This includes polynomial rank and error smaller than every inverse polynomial in the source size. A positive redesign has no misses and can use score zero. These are extra conditions. The hypothesis on Boolean covers does not include (4)'s error guarantee.

## Polynomial estimates at any fixed inverse power can coexist with exponential exact rank

Keep the specific linear source and redesign of [the edge-label control](controls.md#a-paid-source-and-a-sharp-multiplicity-bound). For $`0\lt\epsilon\lt1`$ one can cover acceptance by a single rectangle at each nonempty node and give signed rectangle sums, simultaneously at **all** gates, equal to one at the misses and of magnitude at most $`\epsilon`$ at high entries. Over all gates together one price is

```math
\begin{aligned}
 \text{terms}&=O(N\log(N+1)/\epsilon^2),\\[0pt]
 \text{absolute coefficient sum}&=O(N),\\[0pt]
 \text{binary gates to compute all rectangle sides}
 &=O(N^2\log(N+1)/\epsilon^2).
\end{aligned}
```

The bits specifying a proof side are the chosen letter indicators for its blocks, including the selector if present. The side gates see these **proof choices**, with their position in the fixed producer, and receive no advice about the other side. The bounds even allow paying for each side separately in binary positive gates on these indicators. They do not supply a procedure to select an enabled proof on a raw input.

**Producer.** Use a balanced binary tree of vertex blocks and one selector block. In each block form $a$ as the OR of all letters and $b$ as the OR of useful letters, namely those reporting any one, or the selector $`u_1`$. On merging children use

```math
 a=a_La_R,\qquad b=(b_La_R)\lor(a_Lb_R).
```

The root $b$ computes $`D(u_1\lor W)`$. Count the two shared bits once per node and all their binary gates, for $`O(N)`$ in total. Accept every proof. Each proof takes exactly one letter per block. At each physical gate with a nonempty matrix the inside blocks form a fixed set, including at a product of the displayed recurrence or inside a block OR. Every context supplies exactly the complementary blocks. Multiple proofs for the same selection have no effect on these tests.

**Local test.** Each side separately checks the absence of a selector-one letter and agreement of the edge bits on its internal edges. A failure sets its side to zero. On surviving pairs the desired low indicator is equality of the two strings on the $k$ crossing edges. This follows from $`G=A=Q\lor u_1`$ on accepted supports. For $`k=0`$ take the product of the two local checks.

Otherwise choose a list of $`l=O((k+1)/\epsilon^2)`$ subsets of the crossing edges. For each subset, each side emits the sign of the parity of its reports on that subset, multiplied by its local check. Average the $l$ products of signs. Equal strings give one. For unequal strings the product before local checks is a uniform sign for a uniform random subset, by toggling a differing edge. For independent choices the chance of absolute mean above $`\epsilon`$ is at most $`2\exp(-l\epsilon^2/2)`$ by the exponential moment bound $`\cosh(t)\le\exp(t^2/2)`$. A union bound over the fewer than $`2^k`$ nonzero difference patterns gives a fixed list valid on the entire matrix. Choose lists independently for each physical gate, once and for all. There is no randomness at evaluation.

A sign with a validity check is the difference of two indicator functions. Each product uses at most four signed rectangles with coefficients $`\pm1/l`$. Both report values come from ORs of the appropriate one-hot letters. Two-state parity updates, internal agreements and their conjunction need at most $`O(N)`$ binary gates per side per term, with no complementary inputs. Each gate has $k$ at most four times its inside block count. At a fixed level of the balanced tree the sum of those counts, including the constant number of gates per node, is $`O(N)`$. Summing over levels proves the prices. The hardwired subsets and denominators also have polynomial bit descriptions at fixed inverse-polynomial precision.

The exact correction still costs $`2^{\Omega(N)}`$ in rank even after changing the producer and language for this redesign. Thus a statement with some polynomial rank and a fixed inverse-polynomial error, with unrelated exponents, cannot by itself yield polynomial **exact correction rank on a supplied redesign**. The positive decision in this example is linear. [Finite tests](scores.py) use all 31 nonempty choices of inside blocks for a four-cycle with one selector, checking all 15,841 split words admitting a useful letter, including 2,112 nonzero errors of magnitude at most $`1/7`$.
