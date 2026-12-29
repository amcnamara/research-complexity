# Separating the two hidden pools of a failed adaptive coupling

**PRODUCT · circuit · candidate.** This argument deals with a complication in adaptive comparisons. One question can reveal an arbitrary bit on just one word, while a different question can be answered on both words. Later choices can depend on all these answers. Counting every history as a separate leaf of an ordinary Boolean formula loses the distinction. Here the exponential factor only involves the number of arbitrary one-sided bits. Matching both replies to ordinary questions may be repeated much more often.

## Abstract comparison

Use a finite hidden domain $`\Omega`$ and a sign $`\chi`$ with values $`\pm1`$ under law $`\lambda`$. Write $`\lambda_+,\lambda_-`$ for the two conditionals and suppose both signs occur. On input $z$ let the two possible physical presentations be $`x(z),y(z)`$. The first law uses $`x(z)`$ on $`\chi=1`$, the second $`y(z)`$ on $`\chi=-1`$.

Use a class of complex functions of modulus at most one, called atoms here, closed under multiplication and including one. A budget $B$ for a function means an expansion as a finite linear combination of atoms with sum of absolute coefficients at most $B$. Budgets add under addition, multiply under multiplication, and bound the absolute value. Assume

```math
 |\mathbb E_\lambda \chi A|\le\delta\le 1/2
 \qquad\text{for every atom }A. \qquad (6)
```

Consider a finite tree with the following nodes. The hidden inputs on the two sides are generally different.

* A public query has a common two-bit record $`b(z)`$ on a hypothetical **single** hidden input. The four indicators of its values have budget $`Q\ge1`$. To retain a pair, require equality of these records on the two inputs, then continue on the common record. One use will take $`b(z)=(H(x(z)),H(y(z)))`$, with $`H(x(z))\le H(y(z))`$. Matching this record is sufficient for ordered replies. It allows continuation on the actual two replies. A mismatch need not violate their order, so working with record equality here is stronger.
* A private question reads an arbitrary bit on one side and continues on that answer. It imposes no rejection condition. This includes a measurement with an arbitrary reply on one side and a fixed reply on the other whenever its pair is automatically ordered.
* Termination keeps the pair. Choices can use the entire previous transcript. Let $`r,k`$ bound the respective numbers of public and private questions on each path. The protocol is fixed before choosing the coupling.

For every positive odd integer $b$, put

```math
 U=(1+r+k)2^{k/2},\quad m=\lceil256U\rceil,\qquad
 R_b=[4(5Q^2)^{2m}]^b .
```

There is **one coupling for that entire tree** with probability of not being retained at most

```math
 2^{1-b}+4(R_b+1)\delta . \qquad (7)
```

The matrix below is only used to prove an inequality on finite distributions. It never supplies extra inputs or computational operations to a circuit.

## From a failed matching to a tree on one variable

Take any forbidden rectangle $`A\times B`$ in the sense of [the flow argument (3)](orders.md#the-observation-game), using subsets of the hidden sign pools. At a public question restrict both pools to the same record value in each child. At a private question split only the queried pool. At a terminal at least one pool is empty. Assign that terminal a constant separating the pools, one on the first and zero on the second. Form a tree on one hidden word by making a private question on the first side an OR, one on the second side an AND, and a public question a selector that takes the child of the record on the given word. The resulting function $f$ separates $A$ from $B$ by induction. **The private bits have disappeared.** The labels of the gates and terminal constants can depend on the rectangle. The public queries are evaluated only on a single hidden word in this tree.

We prove that $f$ has a real-valued approximation in $`[0,1]`$ with pointwise error at most $`2^{-b}`$ and budget $`R_b`$. Call it $p$. Write $`\beta=\mathbb E_\lambda\chi`$. Then $`|\beta|\le\delta`$ and

```math
 \mathbb E_{\lambda_+}p-\mathbb E_{\lambda_-}p
 =\frac{2(\mathbb E_\lambda\chi p-\beta\mathbb E_\lambda p)}{1-\beta^2}
 \le 4(R_b+1)\delta .
```

The advantage of $f$ dominates $`\lambda_+(A)+\lambda_-(B)-1`$. The two approximation errors and (3) give (7).

## A matrix for an adaptive selector

Use one row per node of the tree with coordinate vector $`e_v`$ and target $`e_o`$ at the root. Construct a real matrix $A$ depending on the hidden word. The tree has no merged nodes, even when the underlying protocol reuses a rule. All column slots are fixed.

* At a leaf use $`e_v`$ if its label is one and zero otherwise.
* At an AND use one column $`e_v-2^{-1/4}(e_l+e_r)`$ for children $`l,r`$.
* At an OR use two columns $`e_v-2^{1/4}e_j`$ for $`j=l,r`$.
* At a selector use four columns of the form $`[b(z)=j](e_v-e_j)`$, with $`e_j`$ denoting the respective child. Only one is active.

At each hidden word, either $`f=1`$ and $`A u=e_o`$ has a witness with $`\|u\|^2\le U`$, or $`f=0`$ and $`A^{\mathsf T}v=0`$, $`v_o=1`$ have a witness with $`\|v\|^2\le U`$. For a true AND take coefficient one on the parent column and scale both true child witnesses by $`2^{-1/4}`$. For a true OR use one true child scaled by $`2^{1/4}`$. At a false AND give the parent dual value one and take a single false child dual scaled by $`2^{1/4}`$. At a false OR take both false child duals scaled by $`2^{-1/4}`$. Other subtrees can have zero coefficients. The selector simply uses its chosen child. In all four binary cases the squared cost is at most one plus $`\sqrt2`$ times the maximum child cost. At a selector the factor is one. Each leaf costs at most one. Unrolling the bound along a maximizing path proves the claim including a tree consisting of one leaf.

Adjoin the special column $`e_o/(4\sqrt U)`$, obtaining $M$. Let $e$ denote the unit vector of that column in coefficient space. If $`f=1`$, the kernel contains the vector with first entry one at this slot and remaining entries $`-u/(4\sqrt U)`$. Its squared norm is at most $`17/16`$, giving squared overlap of $e$ with the kernel at least $`16/17`$. If $`f=0`$, then $`e=M^{\mathsf T}z`$ for $`z=4\sqrt U\,v`$ with $`\|z\|^2\le16 U^2`$.

## Bounding the approximation cost without a factor for the number of leaves

For a matrix of functions use the maximum row sum of entry budgets. These bounds multiply in matrix products, by expanding each entry and summing before taking the maximum. Both $M$ and $`M^{\mathsf T}`$ have bounds at most $`10Q`$. A node touches at most four of its own columns plus its unique parent column or the special column. Each column touches at most three rows. Every entry has budget at most $`2Q`$. Pointwise, the absolute row and column sums are at most ten independently of $Q$. Thus $`M^{\mathsf T}M`$ has spectrum in $`[0,100]`$. Set

```math
 D=I-M^{\mathsf T}M/128 .
```

This matrix has spectrum in $`[0,1]`$ and row budget at most $`2Q^2`$. Use the polynomials $`V_0=1`$, $`V_1=2x`$, $`V_{j+1}=2xV_j-V_{j-1}`$. For $`0\le x\le1`$ put $`p_m(x)=(V_{m-1}(x)/m)^2`$. With $`x=\cos\theta`$ the recurrence gives $`V_{m-1}(x)=\sin(m\theta)/\sin\theta`$, extended by continuity. From the sine addition rule and $`|\sin(m\theta)|\le1`$,

```math
 0\le p_m(x)\le1,\qquad p_m(1)=1,\qquad
 (1-x)p_m(x)\le1/m^2 .
```

Take $`a=e^{\mathsf T}p_m(D)e`$. In the true case $`a\ge16/17`$. In the false case the largest eigenvalue of $`M p_m(D)M^{\mathsf T}`$ is at most $`128/m^2`$, by singular value decomposition and the last inequality. Thus $`a\le128\cdot16U^2/m^2\le1/16`$. By the recurrence the row budget of $`V_j(D)`$ is at most $`(5Q^2)^j`$, so $a$ has budget at most $`(5Q^2)^{2m}`$.

Finally take the probability of a strict majority in $b$ trials of bias $a$, interpreted as its binomial polynomial. Its value is in $`[0,1]`$. The wrong tail is at most $`2^b(1/16)^{b/2}=2^{-b}`$. Expanding the binomial expression gives budget at most $`R_b`$. This proves the promised approximation. In particular the usable logarithmic budget is $`O(b(1+r+k)2^{k/2}\log(2Q))`$, even if the ordinary choices would require exponentially many nodes to unfold.

The method uses the span-program approach to [formula evaluation](https://theoryofcomputing.org/articles/v008a013/v008a013.pdf) and the approximation argument of [Tal, Theorems 1.1 and 1.2](https://www.ias.edu/sites/default/files/math/csdm/16-17/TalSTOC2017.pdf#page=2). Compare [Kabanets et al., Theorems 1 and 19](https://arxiv.org/pdf/2002.08533) on De Morgan formulas with low-communication leaves. The distinction needed here is the **selector inside the tree**. A public measurement can change which private question is asked or which side sends the next bit. Expanding each selector into ANDs and ORs would charge the entire tree size. The weighted columns, row budgets and polynomial estimates above prove the bound used here directly.
