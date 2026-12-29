# Which action dictionary survives a nonzero reading?

The [selected-contact theorem](selection.md) keeps the entire [uniform-slope dictionary](../uniform-slope/transfer.md) at `1d4c576db0041e4fc56123ac29362e1a2c4da77e`. This includes every target $G$ with derived subgroup of exponent dividing $q$. The zero-linking variant of [lifted-linking](../lifted-linking/transfer.md) at `21c26e61f65d1b2c364d557607267a3864726192` obtained an additional guarantee for **all** extensions by groups with no nontrivial perfect subgroups. We give a surviving part and an incompatibility result for that stronger reading of the request.

## An extension guarantee

Let $K$ be the kernel of $`p_*:\pi_1 P\to\pi_1 M`$. Apply [equation (1)](selection.md) to the universal cover of $M$. The pullback is connected with fundamental group $K$. The universal target has zero first homology. Consequently

```math
K_{\mathrm{ab}}\simeq\mathrm{coker}(I+qA),
\qquad K_{\mathrm{ab}}=qK_{\mathrm{ab}}.
```

The second equality follows because each sheet generator is equal modulo the relations to $-q$ times its image under $A$. This works on direct sums, including infinite sheet sets. In particular every homomorphic image of this abelianization also has surjective multiplication by $q$.

Let $`E\to G`$ be an extension with kernel a finite solvable group $V$ whose prime divisors all divide $q$. Every homomorphism $`\pi_1 P\to E`$ sends $K$ into $V$ by descent to $G$. If the image of $K$ is nontrivial, it is solvable and its abelianization is nontrivial. This abelianization is killed by some power of $q$, contradicting surjectivity of multiplication by $q$. Thus every such action descends uniquely. The same argument applies when every nontrivial subgroup of $V$ has a nontrivial abelian quotient killed by some power of $q$.

## An obstruction independent of the construction

Take $`M=S^1\times S^2`$ and $L$ the first factor at a vertex of the second, using a triangulated product with at least three circle edges. In the double cover $M'$ of the first factor the sheet permutation along $L$ is the transposition. The requested positive measurement gives

```math
I+q\Delta(P_L)=
\begin{pmatrix}1+2q&-2q\\[0pt]-2q&1+2q\end{pmatrix},
\qquad H_1(P')\simeq\mathbb Z\oplus\mathbb Z/(1+4q).
```

Indeed the matrix has entries with gcd one and determinant $1+4q$. Write $`V_0=\mathbb Z/(1+4q)`$ and consider

```math
E=V_0^2\rtimes C_2
```

with the transposition action on coordinates. Its kernel over $`C_2`$ is abelian. Any surjective comparison on fundamental groups giving this pulled homology has extra based actions into $E$.

To see this, take a character $`\chi:\pi_1 P'\to V_0`$ nonzero on the new torsion. It cannot come from $`\pi_1 M'`$ because $`H_1(M')`$ is free. Write $`\Pi=\pi_1 P`$ acting on the right on the two sheets, $`H=\pi_1 P'`$ the stabilizer of sheet one, and $`t_i`$ representatives carrying sheet one to $i$, with $`t_1=1`$. Label the arrow of $`x\in\Pi`$ from $i$ to $ix$ by

```math
c_i(x)=\chi(t_i x t_{ix}^{-1}).
```

The argument lies in $H$. Cancelling the middle representatives gives $`c_i(xy)=c_i(x)+c_{ix}(y)`$, exactly the multiplication law for these labels and sheet permutations in $E$. The first label on $H$ is $`\chi`$. If the resulting action descended through $`p_*`$, the corresponding first label on the stabilizer downstairs would be a character pulling back to $`\chi`$, a contradiction. Pullback of homomorphisms is injective by surjectivity of $`p_*`$. With finite target and finitely generated groups the strict inclusion even separates the counts.

Thus the stronger extension guarantee of the zero rule cannot in general coexist with the requested measurement. The standard dictionary and the extension guarantee above are unaffected. In particular the example's kernel order is prime to $q$.
