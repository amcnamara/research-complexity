# Sparse approximations and a limit of the mask test

[Exact transfer](fourier.md) · [All formulas](masks.md)

## Per-vertex errors

Keep the affine parameters of (6). Suppose at each vertex the row indicator agrees outside an $`\epsilon`$ fraction of $E$ with a field-valued function using at most $P$ frequencies, for $`P\ge1`$. Use uniform counting measure on distinct words after selecting the rows. The exceptional sets may differ at **every** vertex. If

```math
 3\epsilon (P+1)^3 \lt 1 ,
```

there is an exact graph of the same size on $E$ using at most $1+sP$ frequencies in total, including zero. Therefore (6) applies with $`M\le1+sP`$. Even exceptional events with large Fourier support can be ignored when their removal meets this condition. There is no factor $s$ in the required accuracy.

Here is a proof. A nonzero function on $E$ using at most $m$ frequencies must be nonzero on at least $`|E|/m`$ points. In fact all translates lie in a space of dimension at most $m$. Choose a basis for their span among the translates. The supports of the basis functions must cover $E$ because the supports of all the translates do. This is the finite support uncertainty argument, compare [Evra, Kowalski and Lubotzky, Proposition 3.1 and proof](https://arxiv.org/pdf/1703.01080#page=6) for complex coefficients. The argument here only needs the indicated characters over the chosen field.

Use the approximating functions $`f_v`$. Each $`f_v^2-f_v`$ vanishes except on at most an $`\epsilon`$ fraction, and has at most $`(P+1)^2`$ frequencies. Thus it vanishes identically. In a field this makes every $`f_v`$ Boolean. The root is identically one by applying the same argument to its difference from one.

For each internal node and **each fixed column of that node**, write $g,l$ for the child approximations, taking zero whenever that child lacks the column. The function

```math
 f_v(1-g)(1-l)
```

has at most $`P(P+1)^2`$ frequencies. It vanishes except on at most a $`3\epsilon`$ fraction by the original cover. It therefore vanishes everywhere. At a sink and fixed column, multiply $`f_v`$ by the indicator that a particular literal is true. This last indicator is a constant or a function of one address bit and has at most two frequencies. The product vanishes off at most an $`\epsilon`$ fraction, hence identically. This works for each literal, even if the original sink was empty. Keeping the columns and taking the new row indicators now gives all requirements. There was no union bound over columns or histories.

In particular, under full exponential hardness and a polynomial graph on the affine side with linear projection order, some vertex cannot be approximated with at most $`P=2^{\gamma N}`$ frequencies even at error $`1/(4(P+1)^3)`$ for sufficiently small fixed $`\gamma\gt0`$, rounding $P$ down. Indeed (6) would otherwise give log size at most $`O(\log N+\gamma N/\delta)`$ with an absolute implied constant when $`K=\lfloor\delta N\rfloor`$.

## A full dictionary and a failed shortcut

If the indicator of even one singleton occurs, its Fourier support is the entire character group. Then every set of $h+1$ positions is a marked representative. The mask construction in (6) must erase at least $N-h$ positions. This can be unnecessarily costly. For instance the even parity subspace of length $`N\ge5`$ has $K=N-1$. Erasing just one address permits every word to extend to a row. By the argument of [the fixed mask test](masks.md) two copies and one split suffice, using a completion of the unmasked positions for every row. The singleton indicator itself can be approximated by zero with error $`2^{1-N}`$.

Simply omitting the mask from the cancellation proof is unsound. Take even parity on five positions, $K=4$, $h=1$, the full dictionary, no erasures and $x=0$. Let a sink require the first address to equal one. Its row indicator is $`f=(1-\chi_{e_1})/2`$. Testing it with the character of the second coordinate gives

```math
 L_x(\chi_{e_2} f)=
 \tfrac12\big(\sigma(e_2)-\sigma(e_1+e_2)\big)=\tfrac12 .
```

The pair has no representative of size one. Visibility would therefore allow the all-zero word. On the table $(0,1)$ at the first position this wrongly keeps a sink for the negative unit clause. The test also fits an actual graph for the two opposite unit clauses by splitting Alice on the first bit and Bob on the selected value, with optional further row splits to expose a singleton. This example concerns the transfer rule. The unit graph itself is cheap on all rows.

Thus neither exact dictionary size nor the failure of (6) on a particular graph proves a separation. To extend the obstruction one would need to handle dense row spectra without the short-representative rule, or show that enough of the graph admits a different representation.
