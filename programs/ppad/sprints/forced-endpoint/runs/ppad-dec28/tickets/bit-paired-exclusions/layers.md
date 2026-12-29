# Using several random layers without advice

The [previous printer](../bit-name-exclusions/printer.md) at `08640bbcb545680505fe123c19ff1e2015314e63` lets one detect a common set at the end of a two-link path. We use more layers and sample whole paths of up to two links. The sizes grow by a small power of the dimension per layer. Their number is bounded at fixed parameters.

Fix integers $`w\ge1,\ a\ge0`$ and set $M=m^a$. Use $`n=2^b,\ m=n^d=2^\ell,\ k=m-n`$ with integer $`d\gt1/\epsilon`$, $`0\lt\epsilon\lt1`$. The background positions are identified with absolute printed names $`n+1,\ldots,m`$. Each position has a successor and a predecessor record, each with three distinct ordered input names and an eight-bit table zero at zero. Write

```math
\tau=10000d,\qquad h=\lfloor b/10000\rfloor,\qquad z=2^h,\qquad P=\tau(a+12).
```

Thus $`z^\tau\le m\lt2^\tau z^\tau`$. Statements are eventual at fixed parameters. Probabilities refer to uniform enumeration. All fields below are binary extension fields with fixed polynomial bases. Logs in this file are base two. In the printer parameters $P$ denotes an integer moment parameter, separate from the predecessor map.

## Anchors and catalogs

Use [the parent's fixed anchors](../bit-name-exclusions/printer.md#fixed-anchors) with this smaller $h$. For slot number $j$ within a record and index $v$ and selector $x$ in the field of size $z$, take the first $`\ell`$ bits of the successive blocks $`v,xv,x^2v,\ldots`$ and add the string for $n+j$ bitwise modulo two. The first two blocks are unaffected by translation. They identify $v,x$ when $`v\ne0`$, and then the name is greater than $n$. At zero the name is $n+j$. The three slot unions are disjoint. Include these unions and position $m$ in $H$, with $`p=|H|=3(1+z(z-1))+1`$. No input name will equal $m$. Its separate leading bit is printed as zero.

Take catalog sizes starting with $`r_T=m/z^6`$ and dividing successively by $z^8$ while the result is at least $z^8$. Number the sizes in increasing order, so $`z^8\le r_1\lt z^{16}`$ and $`T=O_d(1)`$. Put $`s_i=zr_i`$. In particular $`r_{T-1}=m/z^{14}`$. Use independent coefficients in different catalogs. Within catalog $i$ evaluate two independent binary-field polynomials of degree below $`D_0=6P+1`$ at the first $`r_i`$ distinct labels in binary order in the field of size $m$. By interpolation any $`D_0`$ evaluations are independent uniform pairs. Each pair $`(\alpha,\beta)`$ defines an entry

```math
A=\{\alpha\iota(v)+\beta:v\in\{0,1\}^h\}
```

where $`\iota`$ appends zeros to give $`\ell`$ bits. An entry is usable if $`\alpha\ne0`$ and all labels are in $`\Omega=\{n+1,\ldots,m-1\}\setminus H`$. Treat an unusable entry as empty. Write $`D_i`$ for the union of usable entries in catalog $i$. Overlaps within and between catalogs are allowed.

For each catalog use exactly [the three checks](../bit-name-exclusions/printer.md#a-catalog-of-affine-subspaces) with $r=r_i$. Require at least $9r/10$ usable entries, each intersecting at most $r/10$ other usable entries. For each nonzero low-bit linear mask at most $3r/z$ usable entries may have it identically zero on their linear parts. Skip a catalog tuple if any check fails.

The [parent moment calculation](../bit-name-exclusions/exclusions.md#the-catalog-checks) gives failure probability $`O((1+r)r^{-P}+m(z/r)^P)`$ for each. Indeed the chance of unusability is at most $`1/m+(n+1+p)z/m=o(1)`$. Given one entry, the conditional mean count intersecting it is at most $`rz^2/m\le z^{-4}`$ with at least $2P$-wise independence. The unfiltered chance of killing a fixed nonzero mask is $1/z$ by field duality. Apply the centered moment bound in [that calculation](../bit-name-exclusions/exclusions.md#moment-estimate) at scales $r,r,r/z$ respectively. Since $`r\ge z^8`$, the overall discarded fraction is $`o(m^{-a-5})`$. All estimates using independent entries below precede this filtering.

## Choosing a record

Give a position in $H$ level zero. Otherwise give it the **least** index $i$ of a catalog containing it, or $T+1$ if none does. The following choices are made separately in each of the $2k$ records.

* Levels zero and one use the fixed anchor maps, taking three independent $h$-bit selectors from the first $3h$ bits of a uniform record selector.
* At level $`i+1\ge2`$ use catalog $i$. Enumerate its ordered triples of indices with pairwise disjoint usable entries. Reduce the unsigned record selector modulo their count $g_i$ and use the resulting triple with the index maps of those entries.

Use $`e=4\ell`$ bits for each record selector. At $r=r_i$ each usable index has at least $`r^2/4`$ choices of partners in any prescribed slot. Two prescribed disjoint entries have at least $r/2$ choices of the remaining index. This follows from the intersection check. In particular $`r^3/5\le g_i\le r^3`$. Modulo reduction of $2^e$ gives any triple probability between $`1/(2g_i)`$ and $`2/g_i`$. The chance of a specified usable entry in a slot lies between $`1/(8r)`$ and $10/r$. For two specified disjoint entries in two slots it lies between $`1/(4r^2)`$ and $`10/r^2`$. Names are distinct inside every record and each is affine in its own $h$ index bits.

Set the successor tables of $H$ identically zero. The other noninitial truth entries are free. Both maps at $H$ read only $H$. Every positive level reads only lower levels. For a mutual tail $u$ the successor on $H$ vanishes and then the predecessor on $H$ forces $`u_H=0`$. Inductively the same is true at every level. Thus for every parameter setting the only edge is the zero loop. Given $s$ positions one can include $H$ and close the positions under both maps' printed references using at most

```math
p+s\sum_{i=0}^{T+1}6^i
```

positions. The closed block alone still has only its zero loop. The constant may be very large but is independent of length.

## Independence and truth supply

Use the following integer choices for the rank analysis and moments.

```math
\begin{aligned}
l&=\lceil\log_2(16M)\rceil,\quad L=l\ (w=1),\quad L=2^w l\ (w\ge2),\\[0pt]
B&=wL,\quad R=\lfloor h/2\rfloor,\quad K=8\tau\big(a(1+2^{w+1}w)+2\big),\\[0pt]
Z&=\lfloor B/(R-w+1)\rfloor,\quad C=KZ+2K,\quad G=\max(C,4P).
\end{aligned}
```

For large lengths $`R\ge2w`$ and $`G=O_{a,w,d}(1)`$. Generate the record selectors by enumerating the coefficients of one independent polynomial of degree below $G$ over the field of size $2^e$, evaluated at the first $2k$ distinct labels in binary order. Selectors at up to $G$ records are independent uniform conditional on each retained catalog tuple.

Use the [parent truth-first order](../bit-name-exclusions/printer.md#distinct-prints-and-the-inner-sample). First take the $`7(2k-p)`$ free truth bits in print order, then the $6kh$ name index bits. Put

```math
N'=7(2k-p)+6kh,\quad
t=\lceil\log_2(64N'Mw^L m^{20P+10})\rceil,\quad Q=2^t .
```

For each monic irreducible binary polynomial $f$ of degree $t$ and nonzero binary functional $y$ on the quotient field, use $`y(X^j\bmod f)`$ for $`0\le j\lt N'`$. This is the [nonzero inner sample](../bit-variable-names/sample.md#counting-and-bias) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. Its error on each affine region against uniform is at most

```math
\beta_*=4N'/Q\le 1/(16Mw^L m^{20P+10}).
```

Add the $`E_0=2TD_0\ell+Ge`$ outer coefficient bits modulo two to truth entries immediately following the first $2t$ free truth bits. This translation keeps the bound. The needed supply $`2t+E_0\le7(2k-p)`$ holds eventually. The first $2t$ bits identify the inner seed. Two distinct degree-$`t`$ polynomials would make one nonzero functional vanish on the basis given by the multiples of the other polynomial by monomials of degree below $t$. With the polynomial known, the first $t$ bits determine the functional. The translated truth entries then distinguish every outer coefficient choice, including choices that give repeated name encodings.

Let $A$ count accepted catalog coefficient tuples, $`I_t`$ the irreducibles. The exact number of distinct backgrounds is

```math
J=A\,2^{Ge}(Q-1)I_t,\qquad
A=(1-o(m^{-a-5}))m^{2TD_0},\qquad Q/(2t)\le I_t\le Q/t.
```

Every product at a fixed core is distinct by projecting onto the background. No trial succeeds or fails based on the core, the sets to be avoided or any supplied certificate.
