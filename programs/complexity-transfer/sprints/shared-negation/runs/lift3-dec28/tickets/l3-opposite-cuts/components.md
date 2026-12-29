# A single chain and a gate bound independent of the number of taps

The [one-sided bounds](mixing.md) can be combined. First we give a placement where the costs of both sides and of the hard tasks add along **one chain**. Then we prove a gate bound even with arbitrarily many mixed signals reaching the decoder. The second result only needs the original placement.

## Joining the chains

On [the original cube](placement.md), start with the data tasks at bottom and the second side zero. Increase the $n$ free first-side bits in an order giving at least their mean number $`H_x`$ of changes of the free vector in (5). At the endpoint the pairs are still nonmatching. Keeping them fixed, apply [the descending argument](cuts.md#unrestricted-producers-and-all-orders-of-fresh-tasks) at top, with arbitrary fresh task order. Insert the final successful tuple of donors above bottom and traverse the descending path in reverse. The insertion also changes the record because the answer changes. Thus $`H\ge h+1+H_x`$.

To add both sides, reserve two consecutive core vertices between the pair sites and the tree copying to the data tasks. In [step 2 of the routing](placement.md#fit-both-controls-and-a-linear-number-of-pairs) use the first two vertices out of the tree for this purpose. At each permit zero and permit a copy of one through that vertex only under a new permission. Pin all unused incidences. This costs at most two candidate pairs, changes no regional test and keeps the layout in [the same full decision class](branches.md#exactness-without-the-layout). The value inside the left arm of (1) becomes

```math
      \bigvee_{i=1}^m(x_i\land y_i)\ \lor\space
         \left(x_0\land y_0\land\bigwedge_{j=1}^h H_j\right).
```

The two controls can again be chosen at the extrema. In the orientation count set both new bits to zero. There is still a common selection, and each pairwise union is positive. Thus if $`Q\lt2^d`$ the unhit orientation keeps every protected output constant through all further releases, including both new bits. The scalar control for the covering queries can now terminate at either closed copy.

At top of the data tasks we have intersection on $N=n+1$ pairs, including pair zero. Take free functions $`F_x,F_y`$ of the record on this **whole** cube, each depending just on its own side. Apply (5) on the $n$ ordinary pairs, once with $`(x_0,y_0)=(1,0)`$ and first side $x$, once with $`(x_0,y_0)=(0,1)`$ and first side $y$. Denote the two normalized information prices there by $`B_x,B_y`$, and the two mean changes by $`H_x,H_y`$. The extra protocols may be different.

Now set $`x_0=y_0=1`$ for the actual chain, keeping all ordinary pairs at zero initially. Go from data bottom to successful donors and then to top as before. Increase $x$, then $y$, each in an order attaining its mean or better. The observed free functions on their respective portions are exactly those from the two experiments, since the opposite coordinate of pair zero and all opposite ordinary coordinates can be varied freely without changing that function. The actual decision is positive after the first step. Consequently

```math
        H\ge h+1+H_x+H_y\ge h+1+2n-B_x-B_y .
        \qquad (11)
```

Here $H$ is the maximum on the enlarged product. Dropping the first step loses just one and gives a chain entirely of positives. For the required $h$ changes the order can even be chosen after inspecting the record at each descending step. No choice of the fresh donors needs to be valid on the other two experiments.

## Count mixed components

Work on either full intersection cube, with $N=n$ for [the original](mixing.md) and $N=n+1$ above. Freeze all constants and protected outputs there. Stop at the cut, before the decoder. Use the same $H$ or just its restriction to this cube for the gate bounds below. Let $g$ count all distinct binary mixed gates as [defined earlier](mixing.md#count-physical-gates-that-mix-the-sides). An ordered cut record determines the raw tapped bits, including the actual ancestor NOT inputs. Conversely one can recover all the ordered digits from these bits. Call the raw list $W$. It suffices to prove any height requirement on $W$. We grant arbitrary computation after this list.

Separate the mixed gates, including mixed NOTs, into connected components of their induced undirected graph of wires. Discard gates serving no tap. For component $i$ let $`a_i,b_i`$ count incoming wires carrying pure first-side and second-side data respectively. Count occurrences, even when two carry exactly the same bit. Both counts are positive, since a first mixed gate must combine the sides. The entire part of $W$ at these gates is a function of those $`a_i+b_i`$ bits. A tap of an input wire is classified by the wire's producer.

If the component has $`g_i`$ binary gates and $`u_i`$ unary ones, its internal wires number at least $`g_i+u_i-1`$, out of $`2g_i+u_i`$ input slots. Thus $`g_i\ge a_i+b_i-1`$. This counts shared subcomputations once. For a first application, let $`t_x,t_y`$ count pure taps on the two sides and $t$ the number of mixed components. Taps of a NOT and its input require just the input. Every component supplies at least one mixed tap. The $`t_x`$ bits and all pure left inputs to components must distinguish every first-side input, because the opposite side can now simulate the full decision on every column. Likewise for the other side. For $r$ ordinary marks and $u$ NOTs containing their ancestors and all recorded NOTs we obtain

```math
 2N\le t_x+t_y+\sum_i(a_i+b_i)\le g+t_x+t_y+t\le g+r+u .
 \qquad (12)
```

This explains the [counting limitation](scaling.md#quantifiers-at-the-cap) for bounded taps. The next result does not subtract even a single tap. It is useful, for example, with arbitrarily many correlated positive signals and a much smaller number of joint changes than signals.

## Sample whole columns to cover the small components

For every integer $`q\ge1`$, put $`K=32\cdot 2^q`$. Set $`0\lt\eta\lt1/2`$. Then

```math
 2N(1-8\eta^2)-\frac{K H}{\eta}
   \ \le\ \sum_i\bigl(a_i\phi(b_i)+b_i\phi(a_i)\bigr)
   \ \le\ \left(1+\frac{1}{2q+1}\right)g ,
 \qquad (13)
```

where $`\phi(z)=1/4`$ for $`z\le q`$ and $`\phi(z)=1`$ otherwise. This uses deterministic exact computation and no restrictions on the pure preprocessing or the number of mixed taps. The samples are for proving a bound on one fixed circuit.

Use the bias interval $`I=[1/2-\eta,1/2+\eta]`$. Independently draw $K$ columns as follows. For each draw take a fresh uniform $p$ on $I$, then $N$ independent bits of bias $p$, then complement them to form the column. Keep this list $S$ **fixed throughout the whole experiment with the first-side chain**. Use

```math
                   F_S(x)=(W(x,y):y\in S)
```

as a mathematical label. The number of its changes on any increasing chain of $x$ is at most $K H$, by applying the actual bound to each column separately. No such label is supplied to the circuit.

For a separate first-side draw $X$ at a fixed bias $p$ the [edge calculation (7)](mixing.md#counting-edges) applied to this label gives

```math
 \mathcal H(X\mid F_S(X))
    \ge N h_2(p)-\sum_j I_j(p;F_S) .
```

Here $`I_j`$ is the probability of a label change on toggling coordinate $j$. The total integral of the sum over the whole unit interval is at most $K H$. Hence averaging over $p$ uniform in $I$, for every fixed $S$, the left side averages at least $`N(1-8\eta^2)-K H/(2\eta)`$. Entropies in this argument are calculated at the stated fixed bias and list before any averaging.

### An additional record on the diagonal

On $`(x,\bar x)`$ encode the following record in addition to $`F_S(x)`$.

1. For every $`b_i\gt q`$ include the full $`a_i`$-bit first-side signature entering component $i$.
2. For every $`b_i\le q`$ flag if the second-side signature there on $`\bar x`$ never occurred among the sampled columns. Only on a miss include the $`a_i`$-bit first-side signature as well.

The combined record determines $x$. Suppose two rows $x,x'$ have the same record. On $`(x',\bar x)`$ all pure taps agree with those on $`(x,\bar x)`$, by the sampled label for the first side and identical second inputs. Each component with its first-side signature recorded also agrees. For any other component take a sampled column realizing its second-side signature on $`\bar x`$. At this column the tapped bits of this component agree between $x$ and $x'$ by the labels. At fixed first-side data the component sees exactly the same incoming bits on $`\bar x`$ as at that column. This proves agreement on every mixed tap too. Thus the cross answer is zero. Reverse the two rows to obtain the other zero. Intersection forces $x=x'$. This proof only uses the additional record on the diagonal. It need not be a protocol on general pairs. [Sample.lean](Sample.lean) checks this recovery and injection, the distinctness count for missed signatures and the last component arithmetic below.

Consequently the conditional entropy above is at most the entropy of the additional record, bounded by the sum of the component entropies. For $`b_i\gt q`$ charge $`a_i`$ bits. Otherwise let $`\delta_i`$ be the miss probability averaged over the list and the independent draw of the diagonal row with a uniform bias in $I$. By exchangeability among $K+1$ identically distributed columns,

```math
                  \delta_i\le\frac{2^{b_i}}{K+1}\le\frac1{32}.
```

Indeed a missed signature is a singleton in that list and there are at most $`2^{b_i}`$ singleton positions. This argument allows arbitrary correlations between different components. By concavity of binary entropy, the average entropy cost for this component is at most $`h_2(\delta_i)+\delta_i a_i\le a_i/4`$. To see this last inequality, $`h_2`$ is increasing up to $1/2$, and $`h_2(1/32)\le(5+2)/32`$ by $`-\ln(1-z)\le z/(1-z)`$ and $`1/\ln 2\le2`$. Use $`a_i\ge1`$.

This proves the first-side lower bound against $`\sum_i a_i\phi(b_i)`$. Repeat with sides reversed, allowing entirely different samples. Addition proves the first inequality of (13). If both input counts are at most $q$, the combined charge is $`(a_i+b_i)/4\le a_i+b_i-1`$. If only one is at most $q$, at least three quarters of the larger count is saved, hence at least one. If neither is, $`a_i+b_i-1\ge2q+1`$. The second inequality follows component by component.

## Sizes and scope

For $H=o(N)$ let $`D=\log_2(N/H)`$, take $`q=\lfloor D-4\log_2 D\rfloor`$ eventually and $`\eta=1/q`$. Necessarily $`H\ge1`$ by the two signs. In (13) we have $`K H/\eta=O(N/D^3)`$, giving

```math
               g\ge 2N-(1+o(1))\frac{N}{\log_2(N/H)} .
               \qquad (14)
```

In particular at $`H=O(P/\ell)`$ the loss is at most $(1+o(1))N/L$ for $`N=\Theta(P)`$. At a fixed fractional deficit from $2N$ the height must be $`\Omega(N)`$, with no bound on $r$. For $`0\lt\epsilon\le1`$ and $`g\le(2-\epsilon)N`$, one may take $`q=\lceil4/\epsilon\rceil`$ and $`\eta=\sqrt{\epsilon}/8`$ to obtain $`H\ge \epsilon^{3/2}N/(16K)`$. Choosing a deficit of $C N/L$ for fixed $`C\gt2`$ suffices to force more than order $`P/\sqrt\ell`$ changes by (14), since a bounded multiple of that height would give $`D\ge L/2-O(1)`$. Likewise $`C\gt1`$ forces $`\omega(P/\ell)`$. These implications hold also along subsequences at any fixed polynomial degree, conditional on the indicated gate shortage.

On the intersection cube the $N$ conjunctions and binary OR tree cost $2N-1$ mixed binary gates with just one tap and height one. More generally output separate unions on $j$ disjoint nonempty blocks. The mixed cost is $2N-j$ with height exactly $j$ and a free OR at the decoder for this count. Its binary gates of course still count toward the full price. Thus the leading constant in (14) is sharp for this local test. The size of the best possible error term is open. For bounded $r$ and logarithmic $u$, (12) is stronger. Even (12) allows an ordinary linear expense far below the available eighth power. The conclusions exclude a shortage of mixing together with low variation on this test. They give no lower improvement on the unrestricted NOT count.
