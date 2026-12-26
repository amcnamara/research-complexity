# Corrected threshold cells and deletion of one NOT

**COMPOSITION · candidate statement for independent review.** This claims an equivalence of universal bounds. The truth of either bound remains open.

## Two universal assertions

Use exact nonuniform circuits for one increasing Boolean output on the full cube, over all input lengths. Every binary AND, binary OR and unary NOT costs one gate, including input complements and all gates used to compute thresholds. Raw inputs, constants, wires and fan-out are free. Depth and sharing are unrestricted. Let $`S_0`$ denote the least size with no NOTs under arbitrary redesign.

Take any size-$`s`$ circuit with one NOT. Let $G$ feed the NOT and let $A,B$ be the positive outputs when **all** uses of its output are frozen to zero and one respectively. Thus $`A\le B`$ and

```math
f=A\lor(B\land\neg G),\qquad S=\{x:A(x)=0,\ B(x)=1\}.
```

1. **Deletion.** One polynomial in $`s+1`$ bounds $`S_0(f)`$ for all such sources.
2. **Cells.** One polynomial in $`s+1`$ bounds all the following resources simultaneously for every such source. Choose positive masks $`P_1,\ldots,P_a`$ and $`Q_1,\ldots,Q_b`$ of joint binary size $V$, with $`a,b\ge1`$. Each true word in $S$ passes some $`P_i`$ and each false word there fails some $`Q_j`$. For each $`i,j`$, choose a nonnegative integer weighted threshold $`T_{ij}`$ on the raw bits, with total weight at most $L$, accepting ties. In $`S\cap\{P_i=1,Q_j=0\}`$ require both conditions below.
   * Each word with $`G=1,T_{ij}=0`$ contains a listed word $z$ with $`G(z)=1`$.
   * Each word with $`G=0,T_{ij}=1`$ is contained in a listed word $w$ with $`G(w)=0`$.

   Containment refers to supports. Allow $K$ words in the two lists combined per cell. Bound $`a,b,V,L,K`$. All choices may depend arbitrarily on the entire supplied circuit, including internal wires. Charge a positive mask circuit for every gate it uses, once jointly. No algorithm for making the choices is required.

**Claim.** Assertions 1 and 2 are equivalent. The equivalence persists if thresholds in assertion 2 may use arbitrary real coefficients of either sign with no weight bound. It also persists if the lists are required to be empty.

## Quantitative claim

For any increasing bit $f$ on $n$ inputs, replace each bit by a distinct block of $`32\times32`$ independent bits. Take OR of the 32 row ANDs in each block. Call this map $D$ and put $`F=f\circ D`$.

Suppose a positive outer circuit of size $c$ on the raw block bits and $q$ additional signals computes $F$. The signals may be any increasing bits $`H_j`$ of the full raw block cube. Each admits the following description, with $`B_{j,0},B_{j,1}`$ positive circuits of size at most $`u_j`$ each.

```math
H_j(y)=B_{j,T_j(y)}(y),\qquad
T_j(y)=[\langle w_j,y\rangle\ge t_j].
```

Tests are real affine comparisons with signs and ties as shown. They read the raw block bits. The signals are parallel, with no inputs from one another. The two branches need no order relation. The model for this implication gives the tests for free. Charge a separate bound per signal even when their branches share gates. Then

```math
S_0(f)\le c+2\sum_{j=1}^q(u_j+2). \qquad (1)
```

In particular take the one-NOT source above for $f$, discard ignored raw inputs, and use the same source after the block substitution, now of size at most $`s'=s+1023n`$, where $`n\le s+1`$. If this substituted source admits cells with the resources in assertion 2, then even with free signed tests

```math
S_0(f)\le 2s'+ab-1 +2ab\big((K+1)s'+V+3\big). \qquad (2)
```

Thus a universal cell construction has to overcome the full deletion problem. This statement concerns actual cells on the supplied source. It leaves open the unrestricted comparison of worst positive size for one NOT with that for a NOT on raw majority.
