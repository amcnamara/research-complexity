# How many physical gates escape the descriptions

A single bad assertion might have been a cheap exception. Here is a stronger charge for [the Boolean obstruction](descriptions.md). Fix any $`0\lt\theta\lt1`$ and description depth. Choose $`\alpha`$ sufficiently small for both, still a positive constant independent of the degree and the saving. Keep the same library size and $`k=\lceil n^{2\alpha}\rceil`$ flips. For all but a $`2^{-\Omega(n^{2\alpha})}`$ fraction of positive centers, the following holds **for every** correct binary computation on the layer. For a gate $g$ write $`e_g`$ for its least disagreement probability on the negative probes around this center with any member of the fixed library. One can include the two constants. Then simultaneously for all $`\delta`$ in the indicated range,

```math
 \delta_0=n^{-1+\theta},\quad 2\delta_0\le\delta\le1/4
 \quad\Longrightarrow\quad
 \#\{g:e_g\gt\delta-\delta_0\}\ \ge\ 1/\delta-3.                 \qquad (20)
```

The gates counted can be taken from one connected part of the circuit with its top gate removed. On a positive circuit this applies within **any** chosen successful trace at the center. The library precedes the choice of center, but it can be chosen after circuit minimization. A fixed polynomial number of individual descriptions, or polynomially many menus of size at most $`2^{n^\alpha/2}`$, fit jointly. The library does not change as $`\delta`$ changes.

## Smaller error in the concentration

We detail the parameter change to [(12) and (13)](descriptions.md#stability-of-the-replacements). Take $`\alpha\lt\theta/100`$ also satisfying $`4\alpha(D-1)\lt\theta/16`$ and the same bounded independence restriction $`5\alpha B_D+6\alpha\lt1`$. Then $`p\ge n^{-\theta/16}`$ is available. At sensitivity at least $`n^{\theta/4}`$, the expected retained count is at least $`n^{3\theta/16}`$. Take decision tree depth threshold $`\lfloor n^{\theta/8}\rfloor`$. The uniform tail is at most $`2\exp(-\lfloor n^{\theta/8}\rfloor)`$. For the same $`q=\lceil n^{3\alpha}\rceil`$, the average probability of all $q$ changes being sensitive under uniform inputs is at most

```math
 n^{(-1+\theta/4)q}+2\exp(-\lfloor n^{\theta/8}\rfloor).
```

At sensitivity at least $`n^{\theta/2}`$ the conditional probability over the $q$ positions is at least $`(n^{-1+\theta/2}/2)^q`$. After adding the same $`2^{-n^{6\alpha}}`$ approximation error and dividing, the tail on each shifted center law is at most $`n^{-\theta q/8}`$ for large $n$. The union over descriptions and short shifts still succeeds. With the same replacement error all the probe concentrations in (10) are now within

```math
 n^{-1}+k n^{\theta/2}/(n-k)\le\delta_0 .
```

## Count distinct incoming wires

At a surviving center use $`p_g`$ from [the probe comparison](descriptions.md#why-the-probes-suffice). Every gate with $`\delta\lt p_g\lt1-\delta`$ has $`e_g\gt\delta-\delta_0`$ by the triangle inequality to the description's best constant. Raw bits have $`p_g\le k/n\le\delta_0`$.

Start at the **first** gate with $`p_g\ge1-\delta`$ in topological order. Include it, then follow inputs backwards, stopping whenever $`p_g\le\delta`$. Count just the distinct included gates above this stopping threshold. All but the first are in the open middle range by the choice of starting gate. In the trace version retain the chosen true inputs as in the probe comparison.

If $r$ middle gates were included, the $`r+1`$ included gates have at most $`2(r+1)`$ incoming slots. At least $r$ slots are used internally, since each included gate except the top one feeds at least one other included gate. Thus at most $`r+2`$ slots are supplied from the stopped boundary. A probe changing the top gate must change some stopped bit. In a true trace, failure implies failure of at least one retained input, which gives the same implication. There is no multiplication by the number of paths through the intervening gates. A union bound gives $`1-\delta\le(r+2)\delta`$, proving (20).

At $`\delta=2\delta_0`$ the consequence is $`\Omega(n^{1-\theta})`$ different gates with error above $`n^{-1+\theta}`$, even if all other gates have free descriptions. At $`\delta=1/4`$ there is a constant-error obstruction. The earlier first crossing gives the better constant $`1/3-\delta_0`$ for one gate. This is a lower bound on the **number of exceptions to a representation**, valid after arbitrary physical sharing including the preprocessing used in a branch. The computation is free to have many more such gates within $`P^8`$. They need not themselves be NOTs.
