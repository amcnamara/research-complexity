# The order of the extra torsion determines the cycle type

**Corollary for a single selected loop with weight $+1$.** Fix $`q\gt8`$ and the number of sheets. Two covers give the same order of the extra summand in [equation (1)](selection.md) if and only if their permutations along the loop have the same cycle type. Thus the order already distinguishes the full cycle type, including for nonregular actions. The order in question is equivalently the ratio of the sizes of the torsion subgroups of the two first homology groups. This comparison does not identify the whole action.

## The block determinant

A cycle of length $m$ gives a block $`I+q(2I-P-P^{\mathsf T})`$ with $P$ the cyclic shift. Write $`D_m`$ for its determinant. Put

```math
s=\frac{\sqrt{1+4q}+1}{2},\qquad
t=\frac{\sqrt{1+4q}-1}{2},\qquad
s-t=1,\quad st=q.
```

The eigenvalue at an $m$-th root of unity $`\zeta`$ is $`(s-t\zeta)(s-t\zeta^{-1})`$. Hence

```math
D_m=(s^m-t^m)^2,\qquad
|\mathrm{coker}(I+q\Delta(P_L))|=\prod_{m\ge1}D_m^{c_m},
```

where $`c_m`$ counts cycles of length $m$. In particular $`D_1=1`$ and $`D_2=1+4q`$, counting both directions on the transposition. For $`m\ge3`$ the block is also the reduced Laplacian of a wheel with a single spoke per rim vertex and $q$ parallel edges per rim step. The determinant formula by itself is a familiar cyclic calculation.

## A new prime at the large indices

We show that the positive integers $`D_m`$ for $`m\ge2`$ are multiplicatively independent. The needed established input is [Voutier, *Primitive divisors of Lucas and Lehmer sequences*, Lemma 1, p. 4 of v1](https://arxiv.org/pdf/1201.6659v1#page=4). In the notation there, if $`m\gt4`$, $`m\ne6`$ and the absolute homogeneous cyclotomic value exceeds $m$, then the $m$-th term has a primitive prime divisor. This includes $m=12$, whose separate exceptional absolute values are $1,2,3,6$.

Here $s,t$ are algebraic integers, $`(s+t)^2=1+4q`$ is coprime to $st=q$, and $`s/t\gt1`$. Use the Lehmer sequence in [the definition on p. 1](https://arxiv.org/pdf/1201.6659v1#page=1). For odd $m$ its term is $`s^m-t^m`$, and for even $m$ the term is $`(s^m-t^m)/(s^2-t^2)`$. Thus $`D_m`$ is its square, with an extra factor $1+4q$ for even $m$. A primitive prime avoids both that factor and all earlier terms from index three. If $s+t$ is integral one can equally use the Lucas sequence $`s^m-t^m`$, whose primitive prime avoids all earlier nontrivial terms. In either case this prime divides $`D_m`$ and none of the earlier $`D_j`$.

For the size test, each primitive $m$-th root satisfies

```math
|s-t\zeta|^2=1+q|1-\zeta|^2.
```

Multiplying gives $`|\Phi_m(s,t)|\gt q^{\varphi(m)/2}|\Phi_m(1,1)|\ge 3^{\varphi(m)}`$, since the ordinary cyclotomic polynomial at one is a nonzero integer here. For $`m\ge3`$, $`k=\varphi(m)\ge2`$ and $`k^2\ge m/2`$. Indeed each exact prime power $`p^a`$ contributes $`p^{a-2}(p-1)^2`$ to $`k^2/m`$, at least one except for a single factor $1/2$ at $`2^1`$. Finally $`3^k\gt2k^2`$ by induction from $k=2$. This proves the size test.

In a finite multiplicative relation with integer exponents, a largest index at least seven is therefore impossible by its primitive prime. The possible failure of a new prime at index six requires separate treatment.

## The six-cycle exception

Set $a=4q+1$, $b=3q+1$, $c=q+1$, $u=2q+1$ and $`v=5q^2+5q+1`$. Expanding the small determinants gives

```math
D_2=a,\qquad D_3=b^2,\qquad D_4=au^2,\qquad D_5=v^2,\qquad D_6=ab^2c^2.
```

A primitive prime for index five avoids $`D_2,D_3,D_4`$ and also $c$, since $v=5qc+1$. This removes index five from the relation. The integer $u$ is coprime to $a,b,c$, removing index four. It remains to check multiplicative independence of $a,b,c$. We have

```math
\gcd(a,b)=1,\qquad \gcd(a,c)\mid3,\qquad \gcd(b,c)\mid2.
```

If $c$ has a prime greater than three, that prime removes $c$, leaving the coprime pair. Otherwise write $`c=2^i3^j\ge10`$. We verify that each of $a,b$ still has a prime absent from the other two.

* For $j=0$, $a$ is coprime to $c$. For $`j\ge1`$ the only shared prime possible is three. If $`j\ge2`$, $`a/3=4\cdot2^i3^{j-1}-1`$ is greater than one and prime to three. If $j=1$, then $`a/3=2^{i+2}-1`$ is seven modulo eight, impossible for a power of three.
* For $i=0$, $b$ is coprime to $c$. For $`i\ge1`$ the only shared prime possible is two. If $`i\ge2`$, $`b/2=3^{j+1}2^{i-1}-1`$ is odd and greater than one. If $i=1$, then $`j\ge2`$. Were $`3^{j+1}-1`$ a power of two, $j+1$ would be even by reduction modulo four. Its factorization into $`3^{(j+1)/2}-1`$ and $`3^{(j+1)/2}+1`$ would give two even powers of two differing by two. They would have to be two and four, forcing $j=1$.

So the exponents of $a,b$ must vanish and then so must that of $c$. This proves independence. For example $q=15$ gives $c=16$ and $b=46$, so a demand for a new prime at index six would fail even in the allowed range.

Consequently equality of orders forces equality of every $`c_m`$ with $`m\ge2`$. The known degree supplies $`c_1`$. Neither regularity nor a choice of labels was used. The corollary concerns the positive measurement and uses no analogue for a signed sum of several contacts.
