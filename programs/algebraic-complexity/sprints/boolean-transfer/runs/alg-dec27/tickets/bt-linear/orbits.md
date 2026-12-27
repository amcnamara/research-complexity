# Translation symmetry forces an XOR circuit

**Scope.** Let $A$ be a binary $m$ by $N$ matrix. For all ordered pairs of $N$-bit words consider

```math
 D_\delta(x,y)=H(x,y)-\delta H(Ax,Ay),\qquad \delta\gt0. \qquad (1)
```

Here $H$ is ordinary Hamming distance and matrix-vector multiplication is over the binary field. Width is the number of nonnegative real outer products. Write $`C_\oplus(A)`$ for the fewest two-input XOR gates for the labeled outputs, with zero, selection and reuse free. The zero map is allowed.

Call a list of nonnegative functions on the cube **closed under translations** if translating any nonzero function by $`x\mapsto x+z`$ gives a positive multiple of a function on the list. Repetitions need not have matching multiplicities. In particular this condition on the row factors holds if simultaneous translations of the two words permute the summands of (1) up to rescaling the two sides inversely. The matrix itself is invariant regardless of any factor symmetry.

**Claim.** Let $r_{\rm tr}$ minimize width over positive $\delta$ when the row factors are closed under translations. Then

```math
 C_\oplus(A)\le r_{\rm tr}\le 2N+4C_\oplus(A). \qquad (2)
```

The lower bound holds for each $\delta$ separately, and works also with the column factors instead by transposition. The upper bound even has simultaneous permutations. For a random square map the minimum with this symmetry is $`\Theta(N^2/\log N)`$ with high probability. Only **one** output copy is charged when the same mask is generated several times. The weight of repeated copies does affect the allowed shift.

## Local nonnegativity implies generation

Here is a more general test. On a binary vector space $U$ consider a function

```math
 \sum_{i=1}^N d_{a_i}(x)-\delta\sum_{j=1}^m d_{b_j}(x)
 =\sum_{\ell=1}^r f_\ell(x),\qquad f_\ell\ge0. \qquad (3)
```

The masks $a_i,b_j$ are linear functionals on $U$ and $`d_s(x)=[s(x)=1]=(1-\chi_s(x))/2`$, with $`\chi_s(x)=(-1)^{s(x)}`$. Suppose the Walsh support of $f_\ell$ lies in the subspace $`V_\ell\subseteq U^*`$.

Start a set $K$ with zero and the input masks $a_i$. Whenever $s,t$ are both in $K$ and belong to a common $V_\ell$, add $s+t$ to $K$. Continue until no new mask enters. Every new mask uses just one two-input XOR, and all additions lie in the union of the $V_\ell$. At termination $K\cap V_\ell$ is a subspace for every $\ell$. The set $K$ need not be a subspace globally.

On real functions on $U$ define the linear functional $\Phi$ by

```math
 \Phi(\chi_s)=[s\in K].
```

This is defined on a basis by orthogonality of the Walsh characters. On the span of the characters from $V_\ell$ it is just averaging over the annihilator of $K\cap V_\ell$. Indeed this average is one on the intersection, and zero on every other character from $V_\ell$ by pairing words that differ by an element of the annihilator on which the character is negative. Such an element exists by extending a basis. Hence $`\Phi(f_\ell)\ge0`$ for every term, even though $\Phi$ can have negative weights on the whole cube. It annihilates all input disagreements and gives $1/2$ on any output disagreement whose mask is missing. Applying it to (3) forces every $b_j$ into $K$. Positivity of the shift is the only quantitative requirement.

Consequently the output masks can be computed from the input masks with at most

```math
 \left|\left(\bigcup_\ell V_\ell\right)
 \setminus\{0,a_1,\ldots,a_N\}\right|
```

XOR gates. This works with any strictly positive prices on the outputs and any nonnegative prices on the inputs.

## Why a translation orbit pays for the whole local space

Let $U$ be any subspace of the input cube. Restrict the two words in (1) to $U$ and let $a_i,b_j$ be the restrictions to $U$ of the input and output masks. In the column $y=0$ each summand of a factorization of width $r$ becomes $`f_\ell(x)=u_\ell(x)v_\ell(0)`$. For a nonzero row function $u_\ell$ restricted to $U$ define its period subspace

```math
 P_\ell=\{z\in U:u_\ell(x+z)=u_\ell(x)\text{ for all }x\in U\}.
```

Its Walsh support lies in $`V_\ell=P_\ell^\perp`$ by translation invariance under $P_\ell$. There are exactly $`|U|/|P_\ell|=|V_\ell|`$ distinct translates on $U$, even up to positive rescaling, since the nonzero total mass is the same for all translates. They all have the same period subspace. If the restricted row list is closed under translations of $U$, choose one representative per orbit of normalized functions, discarding zero rows. The sum of these orbit sizes is at most $r$. Thus (3) gives a circuit with at most $r$ gates for the restricted output masks from the restricted inputs. This also works if the original row list is closed under $U$ before restriction. Taking $U$ equal to the whole cube proves the first inequality of (2).

## Converse with a price for reuse

Take any circuit of $G$ XOR gates. At every wire value $i$ write $d_i$ for its bit disagreement between the two traces. Assign demand one to each output position, adding demands when several positions select the same value. Traverse gates backwards, passing the entire accumulated demand at a gate to **each** parent with multiplicity. Write $p_i$ for the resulting demands and $`T=\max(1,\max_{i\ \mathrm{input}}p_i)`$. An identically zero source can always be dropped since its disagreement vanishes. For all $`0\lt\delta\le1/T`$,

```math
 D_\delta=\sum_{i\ \mathrm{input}}(1-\delta p_i)d_i+
 \delta\sum_{g=u\oplus v}p_g(d_u+d_v-d_g). \qquad (4)
```

Indeed, the coefficient received from children cancels precisely the part of the demand due to those children. Only the original output charges survive. The gate slack is $2d_ud_v$, a sum of four nonnegative terms by splitting the row into the four bit pairs and requiring the opposite pair on the column. Each input needs two oriented terms. Since each bit is linear, simultaneous translation permutes each set of orientations. This proves (2). In particular every factor on each side in this construction is a function of at most two parities. Unfolding paths gives $`T\le\max(1,m2^G)`$. The demands can overcharge when paths cancel over the binary field.

## A consequence for arbitrary factors

Even without any symmetry, write $`D_\delta=\sum_\ell u_\ell v_\ell^\top`$. Average each summand over $`(x,y)=(w+z,w)`$ with $w$ uniform. The resulting $f_\ell(z)$ is nonnegative and

```math
 \widehat f_\ell(s)=\widehat u_\ell(s)\widehat v_\ell(s)
```

by the change of variables from $w,z$ to $w,w+z$. The left side of (3) is unchanged. Thus the same lower bound on the size of the union of local spaces applies with $V_\ell$ the binary span of the **common** Fourier masks of its two factors. If all these dimensions are at most $b$, then

```math
 C_\oplus(A)\le r2^b . \qquad (5)
```

There is no need for a common choice of masks across terms. In particular width with at most two common independent masks per term has the same order as XOR size up to the additive input cost in (2). A single term with a large common span can make (5) weak. This is why averaging the matrix does not prove a general width lower bound.

A variant uses just the sets $S_\ell$ of common masks. Start at the same $K$ and add a new mask in $`S_\ell\cap\mathrm{span}(K\cap S_\ell)`$ until stable. At stability the annihilator of $`\mathrm{span}(K\cap S_\ell)`$ gives the prescribed values of $\Phi$ on $S_\ell$, so the proof still works. Each added mask costs at most $`\dim(\mathrm{span}(S_\ell))`$ binary XORs using a basis from known masks. In particular

```math
 C_\oplus(A)\le\sum_\ell |S_\ell|\dim(\mathrm{span}(S_\ell)).
```

## How much symmetry must break?

For a uniform binary $m$ by $N$ map, fix integers $1\le h\le N$ and $r\ge0$. The probability that **some** $h$-dimensional subspace $U$ admits a factorization of (1) of width at most $r$ at some positive shift with the restricted row list closed under translations of $U$ is at most

```math
 2^{h(N-h)+h-mh}(N+r+1)^{2r+m}. \qquad (6)
```

For fixed $U$ the $m$ output restrictions are uniform independent masks on $U$. The restricted inputs are fixed. Count circuits by padding to $r$ gates and naming two predecessors per gate and one source per output from at most $N+r+1$ options. The number of choices of $U$ is at most $`2^{Nh}/(2^{h-1})^h`$ by counting ordered bases. This already takes a union over all maps of inputs to the internal functions, all real coefficients, all shifts, and all choices of the subgroup via the extracted circuits.

For $m=N$ this has three implications.

1. Taking $h=N$ and $`r=\lfloor N^2/(16\log_2 N)\rfloor`$ gives failure probability for the lower bound $`2^{-\Omega(N^2)}`$. The same count of small circuits applies in (5). The matching symmetric order follows by grouping input bits into blocks of $`\lfloor\log_2 N\rfloor`$ bits. Compute all subset parities in each block with at most $N$ gates per block, then assemble each output with at most one XOR per block. Use (4).
2. For fixed $c$, a width at most $cN$ with even one-sided symmetry requires $`h=O_c(\sqrt{N\log N})`$ with high probability. Indeed the exponent in (6) in base two is $`-h^2+h+O_c(N\log N)`$. Summing over all larger $h$ still gives vanishing probability for a sufficiently large constant. For width $`O(N\log N)`$ the corresponding dimension bound is $`O(\sqrt N\log N)`$.
3. Every factorization of width $r$ has $`r2^b=\Omega(N^2/\log N)`$ for the maximum common span dimension $b$, with high probability over the matrix. Thus a putative linear bound must permit $`b\ge\log_2 N-\log_2\log_2 N-O(1)`$. The obstruction applies to dense maps with distinct masks since a random square map has these properties with high probability by binomial concentration and a union bound.

## Evidence and scope

[Exact checks](orbits.py) replay the local functional on 2,091 input and subspace families in three dimensions, test the correlation identity on every pair of indicators in two dimensions, and check the circuit construction on four entire four-bit squares. [Lean](Orbits.lean) checks the local and summed nonnegativity implications given agreement on the supported characters and the values on the disagreement functions. The Walsh, orbit, closure, circuit and counting arguments are hand proofs.

Compare [Braun and Pokutta, v1, Theorem 5.1](https://arxiv.org/pdf/1206.6318v1#page=9) for signed tests valid on stabilizer classes of symmetric extensions. [Fawzi, Saunderson and Parrilo, v3, Theorem 2](https://arxiv.org/pdf/1312.6662v3#page=7) use a larger symmetry group for the parity polytope. Their [finite abelian group result, v1, Theorem 1](https://arxiv.org/pdf/1503.01207v1#page=3) concerns sparse sums of squares. The local closure here extracts binary XOR gates from nonnegative terms for the all-pair distance comparison. The random-circuit count and block upper bound are classical, see [Find and coauthors, discussion before Fact 1](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920253#page=5). The price propagation is related to [the earlier threshold calculation](https://github.com/amcnamara/research-complexity/blob/c02bde197bd325017b1338379dfc80d38e179f1c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#budgets-along-the-circuit). No result here gives an unrestricted superlinear lower bound. Independent verification and priority remain open.
