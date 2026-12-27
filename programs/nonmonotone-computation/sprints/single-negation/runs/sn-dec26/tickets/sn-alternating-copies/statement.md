# One copy from an alternating composition

**COMPOSITION · statement for independent review.** Use exact nonuniform circuits with free inputs, constants, wires, fan-out and depth. Count each physical binary AND, binary OR and unary NOT once, including input negations. A positive circuit uses no NOT. Write $`S_0(f)`$ for minimum positive cost with unrestricted redesign.

## Model

Let $f$ be a nonconstant increasing Boolean function on the full $n$-cube. On $`r^2`$ independent words of length $n$, for any integer $`r\ge2`$, let

```math
F(X)=\bigvee_{i=1}^r\bigwedge_{j=1}^r f(x_{ij}) .
```

Identify bit strings with sets of one positions. A bar complements all positions in the indicated domain. Suppose two positive banks $P,Q$ on the raw inputs each have $m$ outputs. Every output may depend on every block. There are two positive circuits $U,V$ on $m$ labels. Bound the joint gate cost of the four circuits by $c$. For nonnegative integers $a,b,d$ assume

```math
a+b+1+d=m,\qquad Q(\bar X)\subseteq\overline{P(X)}\quad\text{for all }X .
\qquad (1)
```

A short left proof is a set $I$ of at most $a$ distinct labels with $`U(I)=1`$. A short right proof is a set $J$ of at most $b$ distinct labels with $`V(J)=1`$.

* Every short left proof intersects every short right proof, including pairs away from the image.
* At each true $X$ some short left proof lies in $`P(X)`$.
* At each false $X$ some short right proof lies in $`Q(\bar X)`$.

## Claim

For every such system,

```math
S_0(f)\le 2c+2^d .
\qquad (2)
```

In fact the same conclusion holds with $F$ replaced by $`f(x)\lor(f(y)\land f(z))`$ on three independent words and the banks on those words. No circuit to classify label words is supplied. The cost bound concerns existence separately at each input length.

In particular, take $`0\le d\le\lceil\log_2m\rceil`$ and $`r=1+\lceil\sqrt{d+1}\rceil`$. Even if a separate circuit of price $s$ using at most one NOT for $f$ is supplied, the bound uses only the proof system. It gives $`S_0(f)\le2c+2m`$, a fixed linear bound in $`r^2n+s+m+c+1`$. The existence of such systems at low cost for arbitrary one-NOT functions is outside the claim.
