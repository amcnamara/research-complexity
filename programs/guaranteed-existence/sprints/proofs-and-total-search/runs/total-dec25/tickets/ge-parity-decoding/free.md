# When the pointers use no extra rows

In the [same model](proof.md), if $`q=0`$ then

```math
t-2\le r .
```

The one-edge comparison with $`r=t`$ is within two rows. This sharper bound uses a restriction on which answers can be valid at a reporting vertex. It gives no positive lower bound for two sites. The [three-vertex example](proof.md#a-decoder-can-genuinely-change-the-answer) shows why the local restriction needs a size condition.

## A restriction on the answer at a real endpoint

Fix an input $x$ and a nondistinguished endpoint with observation tag $w$. Let $u,v$ be the observation tags of its **named** predecessor and successor, respectively. Use $w$ for a null name, whose reciprocal test always returns zero. The names are fixed whenever $`R(w)`$ stays fixed. Write $f,g$ for the incoming and outgoing reciprocal tests with these names frozen. They depend only on $`R(u)`$ and $`R(v)`$ respectively. The two tests differ at $x$.

Suppose the decoder reads a set $S$ of at most $`t-3`$ rows at $x$ and answers $d$. Holding $`R(w)`$ and those rows fixed holds the answer fixed. At **every** such input where $d$ fails, the two tests must be equal. We prove $`d\in\{w,u,v\}`$.

Suppose otherwise. Choose a site $k$ where $d$ differs from $w$, and distinct $`i,j\notin S\cup\{k\}`$. Say a tag survives deletion of $i$ if it still differs from $d$ off $i$. The tag $w$ survives either deletion. Each of $u,v$ survives at least one of them.

First suppose, exchanging the two rows if necessary, that $u$ survives deletion of $i$ and $v$ survives deletion of $j$. Change just input row $i$ by a translation $y$ preserving the full residuals at $w,u$ and making $d$ invalid there. This is possible because the puncture of $d$ differs from the other two, so an affine map can vanish at their punctures and take any specified value at its puncture. For invalidity set the resulting residual to zero if $`d_i=0`$ and to $01$ otherwise. Make the analogous translation $z$ in row $j$ preserving $w,v$.

At $`x+y,x+z,x+y+z`$ the answer is still $d$ and it is invalid. At the sum both bad rows persist. The preserved tests give

```math
f(x)=f(x+y)=g(x+y)=g(x+y+z)=f(x+y+z)=f(x+z)=g(x+z)=g(x).
```

The equalities at each perturbed input use correctness at **both** signs of imbalance. This contradicts the original endpoint.

Otherwise both neighboring tags survive only the same deletion, say deletion of $i$. Then both agree with $d$ everywhere off $j$. In row $i$ choose an affine change vanishing at $u,v$ and making $d$ invalid. The value of this change at $w$ can be canceled by adding a second affine function of a single bit at $k$ where $w$ differs from $d$. That bit is common to $d,u,v$, so the correction vanishes at all three. Now the changed row preserves all three observations $w,u,v$ and both reciprocal tests while invalidating the unchanged answer. This is again impossible. The argument allows repeated labels, repeated tags, self-loops and nulls.

## Applying the restriction without simulating the decoder

Assume $`t\ge r+3`$. Supply the pointers with the [parent's fictitious observations](../ge-parity-pointers/proof.md#zero-rows-cannot-suffice-globally). For a tag $a$ set $`s_i=[a_i\ne0]`$. Its first residual is zero exactly when $`s_2=1`$, its second exactly when $`s_1=0`$, using $01$ for nonzero values. Set all remaining residuals to zero. Validity would require $`s_1=s_2`$ and $`s_2=1-s_1`$, which is impossible.

For each vertex separately, consider the three tags at the vertex and its two named neighbors on these observations. Their values can be realized on one real input. In each row repetitions of punctures agree and any three distinct binary points are affinely independent. The two choices and both reciprocal tests are reproduced on this input because the pointers probe no rows. All three tags are invalid there.

In particular the distinguished vertex is a proper source in the fictitious graph. If any other vertex is unbalanced, run its decoder on the real input realizing its three observations. The restriction forces the answer to be one of the three invalid tags, contradicting correctness. The fictitious finite graph would therefore have total imbalance $`-1`$, which is impossible. There is no need to define a decoder on fictitious inputs.

The local argument is formalized in [Nearby.lean](Nearby.lean) and the application to mutual pointers in [FreePointers.lean](FreePointers.lean).
