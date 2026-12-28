# Any surviving family needs high degree inside the field

Here is a semantic test for **one** common negative at the first level. Unlike a test on how many gates a decoder removes, this depends only on the words computed. It permits different suppliers and completely different circuit graphs. It applies with every seed and payload.

## The forced degree

Use the [guarded notation](restriction.md#model-and-source) and distance bound $bRB$. Restrict the input address by setting just the leading bit of $Z$ to zero. This gives the whole field on $n-1$ coordinates in the prefix, including $y=1$ and both halves. For a word $Y$ write $`Y_F`$ for this Boolean restriction. Degree means multilinear polynomial degree over the binary field, taking zero to have degree zero. Define

```math
 d_0=2\log q+t+2,\qquad
 d_1=n-1-\lfloor\log(bRB)\rfloor .
```

At every [level](../tape2-prefix-donors/levels.md) $`2\le J\le K`$, a covered all-negative requires **at least** $K-K/J$ columns on which **every** matching positive reference has

```math
 \deg Y_F\ge d_1=d+O_{\epsilon,b}(1)\gt 6d_0 .
 \qquad (19)
```

At least $J-1$ distinct such positive prefixes are required. If the candidate has the original field, all $K$ columns and at least $J$ distinct positive prefixes require (19). If the candidate changes the field, it too has degree at least $`d_1`$. This statement about degrees is compatible with the near-saturation requirement (5) on **each** of the suppliers.

First, the original $`v_F`$ has degree at most $`d_0`$. Fix the $`\log q`$ low argument bits $x$. With $x$ fixed, evaluation at it is linear in the remaining coefficient bits. Thus the seed lookup is a function of only $`\log q`$ linear forms, of degree at most $`\log q`$. Select the argument with equality tests of degree $`\log q`$ and sum over the possible arguments. The restrictions to $y=0$ and to $`\neg z\lor X_A`$ add at most $1$ and $t+1$ to the degree. This permits an arbitrary seed.

Second, any nonzero multilinear Boolean polynomial on $h'$ variables of degree $j$ has weight at least $`2^{h'-j}`$. This is [Reed–Muller distance](https://arxiv.org/pdf/2002.03317#page=5), also immediate by choosing a maximum monomial. Fix the other variables arbitrarily. Its top coefficient remains one, so there must be at least one nonzero answer for every such fixing. Apply this to $`Y_F+v_F`$ for any nearby word differing anywhere in the field. Its weight is at most $bRB$, so its degree is at least $`d_1`$. For the parameters here,

```math
 d_1-6d_0=(1-8\mu)n-O_{\mu,\epsilon,b}(\log n)\gt0 .
```

Indeed $`\log R=4k+5`$, $`\log B=\mu n+O(\log n)`$ and $`t=2k\le\mu n/8`$. Thus even a single changed field entry forces the full degree conclusion.

Finally, across the proposed references **all** nonfield prefix bits agree with the candidate by the exposed messages. At most one distinct reference prefix can therefore have the original field. It can serve at most $r=K/J$ indices on a common negative, by [the pointwise bound](../tape2-prefix-donors/levels.md#why-reusing-the-same-positive-prefix-fails). All others must meet (19), and each serves at most $r$. When the candidate itself retains the original field, equality there too would contradict the labels on the identical suffix. This proves the claim.

## What this rules out even with adaptive recoding

Consider a finite deterministic computation of the field bit by questions with Boolean or vector answers and constant leaf labels. The computation can be chosen separately for each proposed supplier. Once earlier answers are fixed, require that the indicator of **each possible next answer** be a polynomial in the original field address of degree at most $w$ for that question. Call this the cost of the question here. This is solely a test of algebraic degree. There is no change to the MCSP gate convention or the tape model.

The indicator of a transcript has degree at most the sum of its question costs. Summing the indicators of the leaves labelled one bounds output degree by the maximum path sum, by disjointness. At any particular changed point more is true. Multiply its leaf indicator by the difference between its leaf label and $`v_F`$. This is nonzero, has weight at most $bRB$, and has degree at most the path sum plus $`d_0`$. Hence **every** path through an edit must cost at least $`d_1-d_0`$, and at least one path must cost at least $`d_1`$.

Consequences on every column forced by (19) include the following.

* Any query to an arbitrary table at $a+8$ affine address bits has cost at most $`a+8\le d_0`$ eventually. It may even return an arbitrary vector at that address. The indicator of each answer is a Boolean function of those same bits. This covers any completion of the protected partial function. An arbitrary guarded **field** formula with affine input substitutions also costs at most $`d_0`$, even with a new seed and mask. If substitution coordinates have degree at most $h'$ instead, multiply these estimates by $h'$.
* Thus six such affine queries suffice on **none** of these columns, even if chosen adaptively and followed by arbitrary processing of their answers. A single substitution of degree at most six into the guarded field formula fails as well. One may add questions of total cost $o(n)$ along every path and the exclusions still hold. Every changed point takes at least six affine queries in this model with that extra allowance. At least one path needs seven. Arbitrary branching on raw address bits counts for its own degree cost. A test for an exceptional $Z$ using all its bits can exceed the budget by itself.
* Any affine subspace through a changed point on which $`Y_F`$ is constant has codimension at least $`d_1-d_0`$ inside the field domain. Its indicator is the product of the specified affine tests, so the same product proof applies. Also, applying (19) on a fixed unmasked slice of [the simultaneous test](slices.md#a-simultaneous-test-on-the-unmasked-core), with $d+2+a$ variables and an edit count $`m'\gt0`$, gives degree at least $`d+2+a-\lfloor\log m'\rfloor`$ on its field whenever this exceeds $`2\log q+1`$. At $J=2$ the two cheaper cores in that test therefore each need degree at least $d-O(1)$ in their field.

For the question with intact adjustment, a single hard compact restriction is always available, and suppliers have only $`O_\mu(n^{\log_2 3})`$ gates beyond its minimum. Simply reading compact tables a few times through low-degree addresses cannot supply the required behavior. A circuit could still use a high-degree selector or a different implementation of the same protected data with substantial internal sharing. Degree of order $n$ is compatible with a gate count below $S$. This reasoning gives no universal impossibility or lower bound on the verdict time.
