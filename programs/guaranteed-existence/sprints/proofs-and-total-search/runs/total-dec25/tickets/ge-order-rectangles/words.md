# A linear threshold for observing the winning side

**Candidate lemma.** On an $m$ by $m$ Boolean matrix, $m\ge1$, look only at matrices ordered as follows. Place the $m$ distinct row labels and $m$ distinct column labels in a line, with the **last** vertex winning. A cell is one if its row comes later than its column. Such a matrix has no alternating rectangle. Let $f$ be the indicator of an all-one row. Equivalently $f$ says the last label is a row, since a last column gives an all-zero column.

There is a signed functional $`\Lambda_m`$ on these matrices with
```math
\Lambda_m(f)=1,\qquad
\Lambda_m(g)=0\quad\text{if the cells read by }g
\text{ are covered by fewer than }m\text{ vertices}.
\qquad (1)
```
Here a cover is a set of rows and columns containing at least one endpoint of each read cell. The second assertion allows **any** function of all cells in the covered rows and columns, even additional knowledge of the order of the covering labels in the construction. There is one common functional. The norm bound used below is
```math
\|\Lambda_m\|_1\le (324m^2)^m .
\qquad (2)
```
The norm is the total variation, the sum of absolute weights. In particular a representation of $f$ on these inputs as a sum of functions of covered cells requires some summand with cover size $m$. Reading all rows suffices. The same lower threshold applies when the summands can differ arbitrarily in the sets of cells read.

## A basis on words

Work over the reals in the vector space with basis all words on $X,Y$, including the empty word $1$. Give it the commutative shuffle product. This sums all interleavings preserving the internal orders of the factors, counting different choices of positions even for equal letters. Write $x=X$, $y=Y$ as elements of this algebra and use lower case for their shuffle powers. Thus $`x^p y^q`$ is $p!q!$ times the sum of all words of bidegree $(p,q)$, counting the copies of each letter.

For a word polynomial $F$, write $`\int F\,dx`$ for appending the letter $X$ to each word, and likewise for $Y$. Let $dF$ split off the last letter, with $d1=0$. Thus $d$ gives two polynomial coefficients, one for $dx$ and one for $dy$. We have
```math
d(FG)=F\,dG+G\,dF,\qquad
\int dF=F-F(0),
```
where $F(0)$ denotes the empty coefficient. For the first equality classify the last letter of a shuffle by its factor. The operations are formal and require no regularity assumption.

For a list of forms let $I()=1$ and define $`I(\omega_1,\ldots,\omega_j)`$ by integrating the product of $`I(\omega_1,\ldots,\omega_{j-1})`$ with the last form. The forms of bidegree $(p,q)$ used here are
```math
A_{p,q}=x^{p-1}y^q dx\quad(p\ge1),\qquad
B_{p,q}=x^p y^{q-1}dy\quad(q\ge1).
```
Give $A$ cost $p$ and $B$ cost $q$. For $p,q\ge1$ keep one preferred form $`E_{p,q}`$ of lower cost, choosing $A$ in a tie. For a zero coordinate keep neither. The following elements form a basis,
```math
x^a y^b I(E_{p_1,q_1},\ldots,E_{p_t,q_t}),
\qquad a,b\ge0,\quad t\ge0,\quad p_i,q_i\ge1 .
\qquad (3)
```
Moreover, reducing a list of arbitrary forms with a prefactor $`x^a y^b`$ to this basis never increases the total cost of the list. The prefactor has cost zero.

To prove the reduction, at a nonpreferred form use
```math
d(x^p y^q)=pA_{p,q}+qB_{p,q},
```
omitting terms with zero coefficient. Solve for the nonpreferred form, whose cost is $`\max(p,q)`$. The opposite form if present is preferred. The remaining exact differential $dP$, with $`P=x^p y^q`$, is eliminated by parts. In the interior use
```math
I(\ldots,\omega,dP,\eta,\ldots)
= I(\ldots,\omega,P\eta,\ldots)-
  I(\ldots,P\omega,\eta,\ldots).
\qquad (4)
```
At the first position the negative term is absent since $P(0)=0$. At the last position place $P$ in the outside prefactor in the positive term. This follows by applying the product rule to $P$ times the integral of the preceding list, then continuing with the remaining list. Multiplying an adjacent form by $P$ increases its cost by either $p$ or $q$. This proves the cost assertion term by term.

Each branch either shortens the list by one or changes a nonpreferred form to a preferred one. A shortening affects at most one neighbor. Thus the length plus the number of nonpreferred forms decreases strictly. A plain word of length $N$ is already a list with each letter $dx$ or $dy$ of cost one. It follows that (3) spans and that each such word expands with absolute coefficient sum at most $`3^{2N}`$. Each step has at most three terms and each scalar has absolute value at most one by the choice of the nonpreferred form.

For independence count the displayed expressions by bidegree. The two endpoint powers give the first factor and the ordered list of positive pairs gives the second,
```math
\frac{1}{(1-u)(1-v)}
\frac{1}{1-uv/((1-u)(1-v))}
=\frac{1}{1-u-v}.
```
This is precisely the dimension series of all words. The spanning argument respects bidegree, so each expression has a unique coefficient.

## What a set of marked vertices can see

For a function $g$ of the labeled input let $[g]$ be the sum of the words of bidegree $(m,m)$ weighted by the mean of $g$ over the $`(m!)^2`$ bijections of the labels of each type to the corresponding positions. A word gives the order of colors, with $X$ for rows and $Y$ for columns. We show that if $g$ reads cells covered by $h$ marked vertices then $[g]$ uses only basis elements of cost at most $h$.

Fix the order of all marked labels. Each unmarked row sees just the marked columns. Thus fix for it a gap between successive marked columns, allowing both end gaps. Similarly fix for each unmarked column a gap between marked rows. These records determine all the relevant cells. It suffices to prove the claim for the sum of words counting all labeled realizations of one such record.

Start with the list of letters $dx,dy$ for the marked labels in order. Each unmarked row must occur before its right endpoint and must **not** occur before its left endpoint. Here the infinite right end always passes and the initial left end is omitted. Expand this difference independently for each unmarked label, with the corresponding convention for columns. In each resulting signed term every unmarked label has only a deadline, at an opposite marked letter or at the end. For an unmarked row with deadline at a marked column multiply that column's $dy$ by $x$. For an unmarked column with deadline at a marked row multiply its $dx$ by $y$. For unrestricted labels use the outside powers of $x$ and $y$.

This integral counts precisely those placements. At each mark the shuffle with the newly due letters inserts them anywhere before the mark. For the outside powers the new letters may go anywhere. Each labeled realization has a unique sequence of interleavings by removing letters in reverse deadline order, with multiplicities for equal colors already included in the powers. All the interior forms have cost one, of type $`x^i dy`$ or $`y^j dx`$. The reduction of (3) therefore gives cost at most $h$. Taking linear combinations and dividing by $`(m!)^2`$ proves the assertion.

## The separating coefficient

On the ordered inputs, the words ending in $X$ give
```math
[f]=\frac{1}{(m-1)!\,m!}\int x^{m-1}y^m\,dx
=\frac{I(E_{m,m})}{(m-1)!\,m!}.
\qquad (5)
```
The equality uses exactly the tie convention. Define $`\Lambda_m(g)`$ as $`(m-1)!\,m!`$ times the coefficient of this single interior form with no outside powers in $[g]$. Its cost is $m$. Equation (1) follows, including annihilation of constants. In particular the weight of an ordered input is obtained by expanding its word, extracting the coefficient, scaling as in (5) and dividing by $`(m!)^2`$. Summing weights of equal matrices gives the stated functional on matrices.

The at most $`4^m`$ words each cost at most $`3^{4m}`$ in absolute sum by the reduction. Scaling by $`(m-1)!\,m!\le m^{2m}`$ and averaging over labelings proves (2). This construction uses signed weights on acyclic inputs alone. It imposes no condition on how the summands are defined off those inputs.

### Two controls

* On the square, all $m$ rows do determine $f$. If the order **within one color** were also free to the observer, the last row in that order could be tested against every column at cost one. In (1) we allow the order among the marked labels only.
* The assignment $`x_{ij}=1`$ exactly when row $i$ comes later than column $j$ can have several all-one rows. Permitting extra comparisons between rows would destroy the stated observation model. In a tournament only one vertex can beat all others. That difference is why a single balanced tournament correction cannot be assumed to implement the matrix comparison cheaply.
