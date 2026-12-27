# The linear number of continuation tests is sometimes needed

**ESCAPE · limit on a specified conversion.** In [the two-copy proof](pair.md#the-two-copies-and-the-one-new-column), the finished tests are $`A_y(w)=F_0(w,y,1)`$ for false $y$ and $`B_x(w)=F_1(x,w,0)`$ for true $x$, using fixed words from the original window. The cover uses at most $n$ such tests. Suppose a conversion can use their values, even choosing the tests adaptively, but has no other access to $w$. Allow arbitrary computation on the replies and full knowledge of the supplied circuit and question. Every deterministic exact conversion of this type sometimes needs at least
```math
n-O(\log_2 n)
```
test values. This holds for every sufficiently large $n$ at a central window of **any** width $`1\le d\le\lfloor\sqrt n\rfloor`$. The supplied circuit has one NOT and size $`O(n^5)`$ and computes the two-copy answer on **all** words. The example concerns the number of such completed tests. It gives no lower bound charging all their gates separately when sharing is possible.

## Put an adversarial matrix in a redundant computation

Use $`f(w)=w_1`$, a one-column-per-bit binary span predicate with target one in dimension one, first column one and all other columns zero. Set
```math
u=\lfloor(n-d+1)/2\rfloor,\qquad h=u+d-1.
```
Write $`X,Y`$ for the true and false inputs of weights in $`[u,h]`$ and $`X_0,Y_0`$ for the respective sets at weights $u$ and $h$. They have sizes $`\binom{n-1}{u-1}`$ and $`\binom{n-1}{h}`$.

Use a monotone producer $`g(x,y)`$ which is zero below combined weight $`u+h`$, one above it, and realizes a Boolean matrix $D$ on $`X_0\times Y_0`$. Construction and cost follow below. Use the following two monotone continuations.
```math
\begin{aligned}
F_0(x,y,z)&=x_1\land (y_1\lor(z\land g(x,y))),\\[0pt]
F_1(x,y,z)&=x_1\land (y_1\lor z\lor g(x,y)).
\end{aligned}
```
In the physical circuit compute $`F_0\lor(F_1\land\neg g)`$, sharing $g$. Because $`F_0\le F_1`$, these really are the two cuts. For either value of $g$ the answer equals $`x_1\land(y_1\lor z)`$, as required.

Consider the path answering zero to every $`A_y`$ and one to every $`B_x`$.

* Every true $w$ has $`B_x(w)=1`$. For $`w\in X_0`$, $`A_y(w)=0`$ if $`|y|\lt h`$ and equals $`D(w,y)`$ otherwise.
* Every false $w$ has $`A_y(w)=0`$. For $`w\in Y_0`$, $`B_x(w)=1`$ if $`|x|\gt u`$ and equals $`D(x,w)`$ otherwise.

Thus after $t$ tests of each kind, or fewer, both answers are possible if any $t$ selected columns have a common all-zero row and any $t$ selected rows have a common all-one column. The argument applies to queries selected using previous replies since the indicated path determines the queried lists. It even survives a choice of whether to continue based on those replies.

## Existence at polynomial size

Take $`t=\lfloor n-12\log_2 n\rfloor`$, $`l=n^2`$, and $`K=2n^3`$. A family of unbiased matrix entries independent on every set of at most $K$ positions suffices. For any fixed $t$ columns let $Z$ count rows where all those entries vanish. Its indicators are independent up to order $`2l`$ since $`2lt\le K`$. Each has mean $`p=2^{-t}`$. Let $`\mu=p|X_0|`$.

Both endpoint sets have at least $`2^n/n^2`$ members eventually. Indeed the largest binomial coefficient of order $`n-1`$ is at least $`2^{n-1}/n`$. In moving up to $`\sqrt n+2`$ steps from a central index, each successive ratio is at least $`1-8/\sqrt n`$ for sufficiently large $n$, by the adjacent coefficient formula. The product is bounded away from zero. Hence $`\mu\ge n^{10}`$, and similarly for the opposite test.

Expand the $`2l`$-th moment of $`Z-\mu`$. A term with a singleton index vanishes by independence and centering. For a term with $`j\le l`$ different indices the absolute expectation is at most $`p^j`$, since each centered factor in power at least two has absolute moment at most its variance $`p(1-p)`$. There are at most $`|X_0|^j j^{2l}`$ terms with $j$ indices. Thus
```math
\Pr[Z=0]\le\frac{\mathbb E[(Z-\mu)^{2l}]}{\mu^{2l}}
\le l\left(\frac{l^2}{\mu}\right)^l\le n^2 n^{-6n^2}.
```
For any fixed $t$ rows repeat the argument for an all-one column. There are at most $`2^{1+n^2}`$ choices altogether. The union bound is strictly below one for large $n$. The two properties follow, including shorter lists by extension. This forces more than $t$ queries on the given path even if the two kinds of tests can be combined by an arbitrary function.

## A monotone producer for the matrix

For completeness use a field of order $`2^{2n}`$ with a polynomial basis over the binary field. In a splitting field the roots of $`X^{2^{2n}}-X`$ are distinct and closed under field operations. They give the desired field. There is an element of degree $`2n`$ because the union of the root sets of $`X^{2^j}-X`$ over $`1\le j\lt2n`$ has fewer than $`2^{2n}`$ elements, and any element of smaller degree $j$ would lie in one such set. Its powers up to degree $`2n-1`$ give a basis.

Identify the $`2n`$ input bits $`(x,y)`$ with one field element. Choose an ordinary polynomial of degree below $K$ with independent uniformly random field coefficients. Read one fixed coordinate of its value as the table entry. Values on up to $K$ distinct inputs are uniform and independent, since interpolation on those distinct elements is onto and evaluation is linear in the coefficients. Fix one successful list of coefficients. By successive multiplication and addition, $`O(K n^2)=O(n^5)`$ Boolean gates suffice. Each multiplication uses binary coefficient products, binary additions and reduction against the fixed degree-$`2n`$ relation from the highest degree down. Each of the $`O(n)`$ reduction steps uses $`O(n)`$ operations. All constants and input wires are shared as desired.

To use only monotone gates, implement both signs of each intermediate by De Morgan's rules, expressing binary addition by its fixed two-input Boolean table. On the layer of weight $`u+h`$ each input complement is a monotone threshold for at least $`u+h`$ ones among the other bits. All these thresholds cost $`O(n^3)`$ gates by prefix tables. Let $`D'`$ be the resulting monotone calculation and $`T_b`$ the threshold at combined weight $b$. Use
```math
g=T_{u+h+1}\lor(T_{u+h}\land D').
```
This is the required producer with zero internal NOTs. There is no randomization or error in the resulting circuit.

The original span question needs only its first input wire. A different conversion could use that wire, simplify the implementation, or exploit internal computations. The lower count only applies when access to the variable word is through the two stated families of responses.
