# Two promised families with different costs at zero and positive error

Use the [full printed length and Fourier normalization](upper.md). In the [scalar model](face.md) write $`C_{K,m}(\eta)`$ for either price on the full promise at locality $K$. We obtain, for every fixed $`K\ge2`$,

```math
\begin{aligned}
\liminf_{m\to\infty}\frac{\log_2 C_{K,m}(0)}{N}
    &\ge \frac{K-1}{2(K+1)},\\[0pt]
\liminf_{m\to\infty}\frac{\log_2 C_{K,m}(\eta)}{N}
    &\ge \frac{K-1}{4K}\qquad (0\lt\eta\lt1/2).
\end{aligned}
\qquad (1)
```

Each construction varies only binary names, independently. Every point of each face has source zero and exactly one other endpoint. Both colours occur. All other components are isolated. On each face the answer has a uniform linear-size Boolean circuit. No assumption is made about how a separator behaves on mixed descriptions.

## Packing and price

For large $m$ take the largest even $d$ with $`U=2^d\le m/(\log_2 m)^2`$. Thus $`d/\log_2 m\to1`$ and $`U=o(m)`$. Reserve disjoint blocks of names $`jU,\ldots,jU+U-1`$, starting at $j=1$, one per lookup position within a bank. We need only a constant number depending on $K$. They fit away from coordinate one, the colour. All remaining names are allocated in a fixed order. With one addressed read in each of several distinct blocks, only the low $d$ bits of each name vary, independently, and order can be fixed even under sorting. Other coordinate names, truth tables, arities and padding bits stay fixed. Unused output coordinates in both maps are constant zero, forcing zero there on both ends of any mutual edge.

A bank holds copies of the fixed array $`c(a)=\bigoplus_{i=1}^{d/2}a_{2i-1}a_{2i}`$ for $d$-bit offsets $a$. XOR of $k$ independent reads of such entries is exactly a quadratic $f$ from [the face calculation](face.md) on $kd$ bits. Put $`t=2^{kd/2}`$. Its sign $`s=(-1)^f`$ has constant-magnitude normalized Fourier coefficients $1/t$ with positive constant coefficient. Hence

```math
W([f=0])=(t+1)/2 .
\qquad (2)
```

This follows by writing $`[f=0]=(1+s)/2`$. The norm $W$ multiplies on disjoint variables because their coefficients tensor. Pullback to the free bits of a printed face preserves admissibility of every affine system, including ones coupling the two maps. For zero error, (2) and multiplication give a lower bound even with a free offset after subtracting the single constant Fourier coefficient. That coefficient is at most one for a Boolean function.

## Exact answers using both maps

Put $`g=K-1`$. A vertex has two tag bits (colour first), two banks $X,Y$ of $K$ blocks each, a payload $D$ in $H$ groups of $g$ bits and two flag bits $`a_i,b_i`$ per group. Use

```math
H=\left\lfloor\frac{m-2-2KU}{g+2}\right\rfloor,\qquad L=Hg .
```

Write $C$ for a filled bank, with every block equal to the array $c$. The two functions $F,G$ each output $L$ bits. For each bit, XOR one addressed bit from each of the $K$ blocks of the argument bank. Use independent offsets for every read in every record on both maps. Thus $`F(0)=G(0)=0`$. For one flag vector define

```math
\Phi(D,a)_i=[D_i\ne0]\land \neg a_i ,
```

where $`D_i`$ is a payload group. With tag $`(r,p)`$ write the maps as follows. Each row displays the entire output in order, with zeros of the indicated sizes.

```math
\begin{array}{c|c|cc|c|cc}
 &\text{tag}&X'&Y'&D'&a'&b'\\[0pt]
\hline S,\ p=0&01&C&0&F(X)&\Phi(D,a)& b\\[0pt]
S,\ p=1&10&0&C&F(X)&\Phi(D,a)& b\\[0pt]
\hline P,\ r=0&00&0&0&G(Y)&a&\Phi(D,b)\\[0pt]
P,\ r=1&01&C&0&G(Y)&a&\Phi(D,b)
\end{array}
```

The payload rows ignore the mode and use exactly $K$ inputs. Each flag row is independent of the tag. It uses at most $`g+1=K`$ inputs, counting its own old flag. Bank and tag outputs use at most one input. The arrays are fixed at construction time, with a constant or a one-bit table at each array position. No large lookup gate is required.

**All edges.** The only possible mutual tag pairs are $`00\to01`$ and $`01\to10`$. For either pair write $x$ for tail and $y$ for head. Copying the first flags back through $P$ gives $`a_x=\Phi(D_x,a_x)`$. Copying the second flags forward through $S$ gives $`b_y=\Phi(D_y,b_y)`$. Any nonzero group requires a bit equal to its own complement. Thus both payloads and all flags vanish.

In the first pair, the banks are blank on $x$ and $`(C,0)`$ on $y$. The required zero payloads are automatic since $`F(0)=G(0)=0`$. There is precisely the edge from zero to $`u=(01,C,0,0,0,0)`$, and $P(0)=0$.

In the second pair, the banks are forced to $`(C,0)`$ on $x$ and $`(0,C)`$ on $y$. This edge exists precisely when $`F(C)=G(C)=0`$, and then goes from $u$ to $`v=(10,0,C,0,0,0)`$. If either test fails, $u$ is the sink. If both pass, $v$ is the sink. [Flags.lean](Flags.lean) verifies the source, the full characterization of mutual tails and the last edge given zero readouts on a blank bank and the group detector property.

The bit is consequently the product of $2L$ independent zero indicators from (2) with $k=K$. This face has $`R=2LKd`$ free printed bits, with $`R/N\to (K-1)/(K+1)`$. Its exact mass with either convention is at least

```math
\left(\frac{2^{Kd/2}+1}{2}\right)^{2L}-1
    \ge 2^{R/2-2L}-1 .
```

This proves the first inequality in (1). The same function is a conjunction of local results on disjoint name blocks, each computed by AND on each consecutive pair followed by XOR and negation. It takes $O(R)$ gates. Its fixed-positive-error mass on this face alone is subexponential in $N$. Apply the count polynomial from [the upper bound](upper.md) to the $2L$ tests, with degree $`O_\eta(\sqrt L)`$. Each resulting product uses that many blocks of $Kd$ bits. Its total Fourier support is at most $`2^{O_{K,\eta}(\sqrt m\log(m+1))}`$, counting the choices of blocks and their frequencies. This yields the same subexponential order as an upper bound for mass by Cauchy and boundedness. The approximate lower bound below needs a different family.

## Fixed positive error using a wide read layer

Use one bank with $K$ blocks. For an integer width $h$ form a sequence of cells, each with one progress bit plus a data vector.

1. The initial cell has $KU$ data bits. Its successor outputs are constant progress one and the filled bank.
2. The read cell has $h$ data bits. The successor copies the initial input progress $p$ to the new progress. For each data bit it writes

```math
X_{1,a_1}\oplus\cdots\oplus X_{K,a_K},
```

where $`X_{j,a_j}`$ is the addressed input bit in the initial bank. Choose fresh independent offsets in every record. This uses $K$ inputs. A blank input bank gives zero regardless of the addresses, so there is no need to read progress in this output.

3. Follow with reduction cells until width one. In each, the successor copies the preceding input progress. In the preceding input data vector form consecutive groups of $K$ bits, allowing a shorter nonempty last group. Write the XOR of each group. This uses at most $K$ inputs per output since a zero vector automatically gives a zero vector. Use the final value coordinate as the first bit of the vertex.

The predecessor retains an input cell when the next progress bit is one and otherwise writes zeros, including at the end. Each predecessor output has locality at most two.

**All edges.** In $`P(S(x))=x`$ the last cell must vanish. Each other cell is retained on the basis of its own original progress bit. If this bit is zero the entire cell vanishes. If it is one, the previous cell must be active unless this is the initial cell. The resulting proper prefix of active cells is forced in order, including the initial bank. Conversely, on every such prefix the successor advances exactly one cell and leaves all later cells zero, since their preceding cells are zero. The predecessor returns the old prefix. This proves that only the prefix edges are mutual. The zero word meets all source conditions and the sole other endpoint has the XOR of every selected array value.

**Size.** Take the largest $h$ that fits. With $`b=\lceil\log_K h\rceil`$ reduction cells, repeated ceiling division gives the total number of coordinates

```math
1+KU+(b+1)+\sum_{i=0}^b\left\lceil\frac{h}{K^i}\right\rceil
 =KU+\frac{K}{K-1}h+O_K(\log(h+1)).
```

The expression fits at $h$ and exceeds $m$ at $`h+1`$, hence $`h/m\to(K-1)/K`$. The exposed $`R=hKd`$ bits give exactly the quadratic face on $R$ bits, with $`R/N\to (K-1)/(2K)`$. The [free price formula](face.md) yields a lower bound $`(1-2\eta)2^{R/2-1}`$ for all large sizes, proving the second inequality in (1). Again $O(R)$ ordinary Boolean gates suffice on this entire promised face. Both constructions print their descriptions deterministically in polynomial time and change no table or arity as the free bits vary.
