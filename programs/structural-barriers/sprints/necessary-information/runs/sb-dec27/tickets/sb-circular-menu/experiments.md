# Exact checks and attempts to break the transfer

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/control.py`. The [script](control.py) uses the standard library. All probabilities and comparisons are rational. Floating point is used only to display the coefficients of the expansion.

## Threshold certificate

For $`1\le t\le3`$ put $`u=(t-1)/(t+1)`$. Bound $`\ln t`$ by summing $`2u^j/j`$ for odd $`1\le j\le59`$ with upper remainder $`2u^{61}/(61(1-u^2))`$. In the [root equations](scale.md#the-coefficient) compare natural log expressions before dividing by $`\ln3`$. Using the split $`x_0=1.35045038744`$, $`y_0=1.5-x_0`$ at both ends gives

```math
4.0996537743\lt a/2\lt4.0996537744.
```

Both values of $F$ are below their targets at the lower end for $a$ and above at the upper end. Since $F$ decreases with score on this branch, the root sum crosses $`1.5`$ inside. This excludes the [original interval](prediction.md) while retaining the predicted direction.

## Why the third crossing matters

The script checks the two cell identity and bound in [equation (9)](parity.md#a-lower-bound-at-the-selection-time) on the probability grid of sixteenths, with $4909$ positive normalizers. Consider two groups with the same small probability $p$ of odd parity and an outside sign with odd probability $`p\le r\le1/2`$. Before imposing even parity these are independent. After conditioning on it and revealing the outside sign, the error for the first group is

```math
\frac{(1-r)p^2+rp(1-p)}{(1-r)((1-p)^2+p^2)+2rp(1-p)} .
```

This lies between $`rp`$ and $`4rp`$ since the denominator is at least $`1/2`$. With absolute margins $`(10,10,5)`$ favoring even signs, its ratio to the late cost $p$ is $`29525/7145051`$. A bound charging a constant fraction of $p$ uniformly would fail.

There is also a direct choice experiment. Take two independent paths of two crossings, each with independent fair labels for its two differences. The question is the first difference on a uniformly chosen path, announced after all reads. Read each difference once at accuracy $`3/4`$. Choose one path for one extra copy of its first difference. Give both exact path XORs either before that choice or after it. The final estimator knows the XORs in either case. This small control optimizes the placement of that copy and the final decision for the stated first design.

Each path gives two adjusted initial votes, disagreeing with probability $`3/8`$. If they agree one new vote cannot reverse the first decision. On a tie an extra vote reduces risk by $`1/4`$. Early revelation allows choosing a disagreement whenever one exists, of probability $`39/64`$. Late revelation makes the first raw replies uninformative about disagreement, leaving probability $`3/8`$ on the chosen path. Enumeration of all truths and replies gives average errors **$`89/512`$ before** and **$`13/64`$ after**. The final information about the two XORs is identical.

## Testing the path gap rule

Use a four-column circle with two paths of length two. This tests the local rule below the allowed size. Condition on correct potential strong decisions and take two replies per horizontal and one per interior rung. Normalize the anchor and both boundary rungs to zero by XOR with a known word. An additional public uniform mask preserving those data randomizes the true labels for any original word. Undo the masks on answers.

On each path number the horizontal bits from zero, by crossing and then top before bottom. The horizontal mask has even weight, the interior rung is the XOR of the first two bits and the top displacement is the XOR of bits zero and two. The two paths have equal true displacement. Given its value, the two masks are independent uniform among the four possible masks each. Fit each path by least disagreement with ties going to the smallest mask. Enumerate $`8\cdot3^4\cdot2=1296`$ truth and reply count cases per path, including binomial multiplicities. The script checks that some fixed pair has score at most the gap, and on wrong displacement that some pair crossing rows has score at most its negative. Combine the two exact laws conditioned on common true displacement.

With both true masks zero, use counts of ones $`(0,0,2,2,0)`$ and $`(0,0,0,2,1)`$, interior rung last. Fits $12$ and $9$ give two wrong displacements and even row XOR. Their gaps are $4$ and zero. Threshold three alone buys just the second path. The sum threshold four buys both.

| Rule | Lists | Mean fresh paths | Worst site acquisition error |
|---|---:|---:|---:|
| Neither path | 1 | $0$ | $`96751/262144`$ |
| Whole on odd XOR | 2 | $`13559391/16777216`$ | $`5560609/67108864`$ |
| Also buy gaps at most three | 4 | $`15481/8192`$ | $`1360479/1073741824`$ |
| Also buy pairs of sum at most four | 4 | $`256857295/134217728`$ | $`697575/1073741824`$ |

The last rule spends more on average at the same maximum and menu size. This table measures the tested rules. It makes no optimality claim.

## A full ten-ladder protocol

Take $`\eta=1/20`$, $`B=20`$, $`n=10`$, $`m=400`$ and the [circular construction](construction.md) with four paths of length five per ladder. Use $`t=27`$, $`g=59`$, individual gap threshold two and sum threshold three. Cap whole requests at one ladder and other requests at three paths, with one path per group. The empty list covers aborts. The public choices need at most $17$ of the $89$ permitted bits since

```math
11\sum_{j=0}^3\binom{40}j=117711\le2^{17}.
```

The first list costs $`400\cdot27+10(5\cdot59+16)=13910`$ reads. The second costs at most $`(40+3\cdot10)59=4130`$ reads, for a cap of **$`18040`$**. A $52$-bit report fits exactly at the floor. The cover with radius $128$ exists since $`2^{52}\binom{400}{128}\ge401\cdot2^{400}`$. The shift and mask give at most $`128/400`$ compression error per site.

Set $`P(k,u)=\Pr(S_k\le u)`$ and

```math
A(u)=5P(54,u)+4\sum_{j=1}^4(5-j)P(54+j,u).
```

This sums all candidate pair probabilities on one path. The argument of (14) bounds any fit error by $`A(0)`$, a gap at most three by $`A(3)`$ and a wrong displacement at gap at least three by $`A(-3)`$. Use the ideal path experiment and charge any strong error separately.

| Event | Bound | Rounded up |
|---|---|---:|
| Any strong error, including unused votes | $`450P(59,0)`$ | $`0.007890732`$ |
| Two or more odd ladders | $`\binom{10}2(4A(0))^2`$ | $`0.002255600`$ |
| Four or more individual requests | $`\binom{40}4 A(3)^4`$ | $`0.000741808`$ |
| Error inside the queried path in its first fit | $`A(0)`$ | $`0.001769966`$ |
| Wrong remaining displacement in the queried ladder without abort | $`12 A(-3) A(0)`$ | $`0.000006581`$ |

Every individual request implies gap at most three. A surviving displacement error requires a gap at least three and another original wrong displacement on one of the other three paths. The product bounds use independence of disjoint paths in the ideal experiment, even when the requests depend on each other. Summing before rounding gives total error at most **$`0.332664686`$** with compression. Even reducing twenty fair bits modulo $400$ for the shift adds at most $`400/2^{20}`$, keeping the bound below $`1/3`$. This is a feasibility certificate.
