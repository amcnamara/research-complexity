# A ceiling for private weights and sparse exceptions

**Candidate for the positive product.** Keep the same full product of private bits, arbitrary field $K$ and legal rectangle rank $`H(T)`$ of [the decoded test](toggles.md), with all auxiliary block indices retained. Here $T$ may depend on the two private inputs separately.

Partition the $N$ sites into $D$ and $R$. On sites of $D$ the blocks depend only on the products. For each site of $R$ assume that one designated pair among $`00,01,10,11`$ makes the block zero, whatever happens elsewhere. Different sites can forbid different pairs. The other inputs at sites in $R$ can be used jointly and arbitrarily. Then

```math
\mathrm{rank}_K T\ \le\ C' (1+|R|)(1+|D|) H(T) \qquad (1)
```

for an absolute constant. In particular no witness of the following form yields an exponential term lower bound on the bare pyramid, even with arbitrary scalar weights and matrix coefficients.

```math
T(a,b)=Q((a_i b_i)_i)\prod_i m_i(a_i,b_i).
```

Indeed put every site with a zero weight into $R$. For a weight table with nonzero entries $`u,v,s,t`$ in row order, use row factors $`(u,s)`$, column factors $`(1,v/u)`$ and decoded factor $1$ at product zero and $`tu/(sv)`$ at product one. These invertible scalings preserve both ranks, and the remaining factor is absorbed in $Q$.

## A contraction

At a site in $R$ let erasure mean zeroing out every block with local pair $`11`$. This cannot increase rank, including on any subrectangle. A forbidden $`11`$ needs no change. With $`01`$ forbidden we can just delete the columns for Bob bit one. With $`10`$ forbidden use rows instead. With $`00`$ forbidden the claim is

```math
\mathrm{rank}\begin{pmatrix}0&B\\C&0\end{pmatrix} \le\mathrm{rank}\begin{pmatrix}0&B\\C&F\end{pmatrix}.
```

Take an inner inverse $G$ with $`BGB=B`$, obtained by splitting the image of $B$ and lifting a basis. Right multiplication by the block diagonal of $`I,GB`$ leaves the top right block unchanged and puts $`FGB`$ in the bottom right. Subtract $`FG`$ times the upper block row from the lower. This gives the claimed contraction in all characteristics. Erasing a different site never spoils a zero.

## Peeling the exceptional sites

Process $R$ from bottom to top, with $M$ the matrix just before a given erasure at $v$. Charge the rank of the piece on $`11`$ at $v$, denoted $`B_v`$ after dropping zero rows and columns. It suffices to charge each piece once and the final remaining matrix, by telescoping and subadditivity.

Retain as decoded variables just the sites of $D$ strictly below $v$ that are geometrically descended from it. Treat all other free private bits as additional row and column indices of $`B_v`$. Write $U$ for this set of retained sites. In the coefficient representation of [the toggle argument](toggles.md#from-monomials-to-configurations) the rank of $`B_v`$ is the sum of the ranks $`r(S)`$ of its signed coefficients for $`S\subseteq U`$. Apply that argument on $U$ itself, with all missing sites permanently empty. The following two facts justify this use.

* Legal toggles check only children still in $U$. The same variance proof applies verbatim. Removing sites cannot increase the cone sizes or the expected number reached after two steps. For any site in $U$, each actual child outside $U$ belongs to $R$ and was already erased.
* Anchor the cut estimate at sets missing **all** the children of $v$ in $U$. The anchor has probability at least $`1/4`$. An indicator of mean at most $`7/8`$ is bounded in mean by eight times its variance. Otherwise its intersection with this anchor has probability greater than $`1/8`$. The threshold summation gives the same rank inequality with a changed absolute constant. This includes empty $U$.

The sum of ranks at the anchor is the rank on setting those immediate decoded children to product zero. It is attained by fixing their Alice bits to zero. All other immediate children are already erased. On the support, each such child also has product zero. Split each of the latter requirements into the disjoint cases Alice zero or Alice one and Bob zero. There are at most four rectangles, each valid for the physical label $v$. The prior erasures contract on each rectangle, so the anchor charge is at most $`4H(T)`$.

For each toggle site $`u\in U`$, its total rank difference is bounded by the rank with $u$ fixed to product one and its remaining decoded children set to zero, by equation (2) of the toggle proof. Split the already erased children in exactly the same way. The resulting rectangles carry label $u$. Thus each total is bounded by $`4H(T)`$ as well. This proves

```math
\mathrm{rank}\,B_v \le C'' (1+|U|) H(T).
```

After the last erasure apply the same argument with $`U=D`$. If the apex is decoded, use the ordinary anchor. Otherwise the matrix is supported on the apex failure and splitting its zero product gives rank at most $`2H(T)`$. This proves (1). If every site belongs to $R$, direct summation gives the tighter bound $`(2+4J+n)H(T)`$, since $U$ is always empty and each bottom charge needs just one rectangle.

## Exceptions that can vary with the input

Suppose instead that on each nonzero pair at most $k$ of the forbidden pairs in $R$ occur. Keep the decoded assumption on $D$. Then the right side of (1) can be multiplied by

```math
\sum_{j=0}^k 2^j\binom{|R|}{j}. \qquad (2)
```

Split the matrix according to the **exact** set $E$ of exceptions. Each piece now obeys (1), since at sites of $E$ it is supported on a single local pair. By inclusion-exclusion a piece is a signed sum of restrictions requiring at least the exceptions in $F$ for $`F\supseteq E`$. These are rectangles, with terms for $`|F|>k`$ identically zero. Intersecting with any legal rectangle cannot increase its rank. Sum the charges over $E$, so that $F$ occurs $`2^{|F|}`$ times. This proves (2), including over characteristic two. In particular $`k=o(n/\log n)`$ permits at most a subexponential rank ratio in the side, even with no decoded sites at all.

[Lean](ZeroCorner.lean) proves the inner inverse and the block rank contraction. [The finite checks](weighted.py) include the missing corner, nonzero weight normalization and inclusion-exclusion. The conditioning argument and application to rank ratios are by hand. Arbitrary private matrices with unrestricted local support can fall outside this class. These estimates give no procedure to decompose the all-ones matrix into legal terms.
