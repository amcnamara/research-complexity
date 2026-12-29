# One endpoint to three at the same locality

UNIQUE · [Promise obligation](../../../../../../OBLIGATIONS.md) · Candidate strengthening of [the first construction](proof.md) · [Lean](Lift.lean)

**Claim.** For each fixed $`K\ge2`$, the exact one-endpoint bit reduces to the exact three-endpoint bit at **that same** $K$. The map is deterministic, uniform, preserves the answer on both sides and costs linear printed length. In fact, without knowing $t$, it sends $`D_t(K)`$ to $`D_{3t}(\max(K,2))`$. The width is $15m+4$. The [earlier map](proof.md) uses fewer bits but allows $K+2$ inputs per output.

The obstruction in the earlier map was a choice between an old output and a copied bit. That choice could raise the input count of a gate already using $K$ inputs. Here every tag uses the **same** old tables. We place each added edge above the known first edge of the original graph. Two additional vertex fields let us colour the new ends independently of that edge.

## Printed maps

Let $`s=0^m`$, $y=S(s)$, $`p=y_1`$. Use [the endpoint circuit](proof.md) $C$ on $w$ with $g=9m-1$ gates. Write $`F_w`$ for parallel gate update and $T(w)$ for its unique fixed trace with output $`T(w)_g=C(w)`$. In particular $C(s)=0$.

Before a final change of coordinates, a vertex has fields $`(c,l,x,r,M)`$. The first bit $c$ is the colour. The three words $l,x,r$ have length $m$. Write $`M=(a,w,z,e,h,q,f,d)`$ where $a,e,f,d$ are bits, $w,h,q$ are $m$-bit words and $z$ has length $g$. Use bitwise operations with a scalar mask applied to each coordinate. Define

```math
\begin{aligned}
U_x(M)&=(a,\ a\land w,\ F_w(z),\ w_1\oplus(a\land p),\\[0pt]
      &\qquad a\land x,\ h\land\neg q,\ a\land\neg z_g,\ f\land\neg d),\\[0pt]
S'(c,l,x,r,M)&=(r_1\oplus e,\ x,\ S(x),\ S(r),\ U_x(M)),\\[0pt]
P'(c,l,x,r,M)&=(l_1\oplus w_1,\ P(l),\ P(x),\ S(l),\ M).
\end{aligned}
```

Here $p$ is a **printed constant**. All fields on the right are old fields. In particular the final flag reads $f,d$ and the colour reads $`r_1,e`$. Substituting the expressions defining the next fields would invalidate the locality calculation.

## Exactly which edges survive?

For a proposed tail, the three word fields of $`P'S'`$ are $`(P(x),P(S(x)),S(x))`$. Thus any mutual edge lies over a mutual old edge $`x\to S(x)`$ with canonical $l=P(x)$ and $r=S(x)$. The head has the corresponding canonical triple at $S(x)$. The memory is identical at both ends and must satisfy $`U_x(M)=M`$. Its only possibilities are as follows.

* At $a=0$, we have $w=s$, $z=T(s)$, and all remaining memory bits zero. Call this $`M_0`$. The backward colour at the tail is $`x_1`$ and the forward colour at the head is $`S(x)_1`$. Thus we obtain the original edge on the canonical vertices $`B(x)=(x_1,P(x),x,S(x),M_0)`$.
* At $a=1$, the equation $`q=h\land\neg q`$ forces $h=q=s$, hence $x=s$. Similarly $`d=f\land\neg d`$ forces $f=d=0$. Thus $z=T(w)$ with $C(w)=1$ and $`e=w_1\oplus p`$. This gives one memory $`M_w`$ for each other endpoint $w$. The backward colour at the tail is $`s_1\oplus w_1=w_1`$. The forward colour at the head is $`p\oplus e=w_1`$. Hence the only possible new edge for $w$ is

```math
(w_1,P(s),s,S(s),M_w)\ \longrightarrow\ (w_1,P(y),y,S(y),M_w).
```

Conversely substitution verifies every listed edge, using $P(y)=s$ for the second type. Since $`y\ne s`$, each added edge has two distinct ends. Different $w$ give disjoint components and the tag separates them from all base vertices. No other vertex is incident to an edge. Old endpoints retain their colour and type, with exactly one new source and one new sink of the same colour per old answer. A new answer decodes to $x$ on the base and to $w$ on the added edges. This also covers old loops, isolates, disconnected paths and mixed colours.

## Source and cost

We have $P'(B(s))=B(s)$ since $P(s)=s$ and the fourth backward field is $S(l)$. The base includes the mutual edge from $B(s)$ to $B(y)$. Conjugate both maps by XOR with $B(s)$, computable from the description and $T(s)$. This makes the source all zero and changes no first bit. XOR by constants only reorders table entries or complements outputs.

The three word fields and $w,h,q$ take $6m$ bits in total, the transcript $9m-1$, and $c,a,e,f,d$ five more. Every output reads either one old table's support, one gate's support, or at most two bits. In particular the stored masks ensure the failed-test flips never need three inputs. This gives $`K'=\max(K,2)`$ even after conjugation. Print $2(15m+4)$ coordinates with at most $K'$ names and $`2^{K'}`$ table bits apiece. In the fixed-width encoding the cost is $`O_K(m\log(m+1))=O_K(N)`$. Constructing these tables and the single trace $T(s)$ takes polynomial time, with no enumeration of answers or promise check.

At fixed $K\ge2$, precomposition takes **any** exact polynomial-time separator for three to a separator for the one-endpoint promise, retaining free completions off promise. Syntax and source checks can return a default answer on invalid inputs. A nonuniform polynomial-size separator family transfers the same way. Thus a lower bound at one would also hold at three. Neither a lower bound nor the converse reduction follows here. The earlier failure of arbitrary coordinate projections at three persists, since the new source and sink can agree in colour while differing in other fields.

## Verification

[Lift.lean](Lift.lean) gives the full mutual-edge equivalence `Lift.edges` and the source predecessor identity `Lift.source` before translation. The former assumes $P(S(s))=s$ and the exact fixed-trace equivalence supplied by [Multiplicity.fixed](Multiplicity.lean). Use $`\iota=\mathrm{Fin}(m)`$ and the first index, $`Z=\mathrm{List}(\mathrm{Bool})`$, the circuit update and trace, and the head as output, since Lean puts the newest gate first. Lean also type-checked this instantiation of `Lift.edges` with `Multiplicity.fixed` on the concatenated files. The physical bit widths, circuit interpretation, conjugation and complexity bounds above are hand proofs. There is no independent review or priority claim. The [first note](proof.md) records the comparison with earlier fixed-point checks. The redundant fields here remove the extra selector inputs.

```sh
file="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-multiplicity/Lift.lean"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

With Lean 4.19.0, `#print axioms` lists `propext` and `Quot.sound` for `Lift.edges` and only `propext` for `Lift.source`.
