# Finite control on a shared list

LIFT · [test (10)](rectangles.md) · [standalone exact verification](example.py)

Take $`n=6`$ and write words as twelve-bit integers, the first block in the high six bits, with ones for negative signs. Then $`m=1024`$, $`N=400`$ and every two-block mask budget $`W_g`$ is at least $144$. Use probability units of $`1/(16m)`$.

The first support has $192$ words inside the class having negative counts divisible by four in **both** blocks. Give each word nine units. The remaining heavy words are split into $18$ holes and groups of sizes $359,341,114$. Each group has $64$ labels. Give each of its words one unit in nine distinct labels, cycling through the labels. In the first light cell give $162$ words four units and the rest three. In the second give each three units, and in the third give each one. In each cell distribute the units cyclically among the corresponding group's labels, one unit per occurrence. The total is $`16m`$ and TV is $`162/(16m)=81/8192\lt1/100`$. The script fixes every choice.

Each of the $193$ supports defines a uniform normalized component and its mass gives its weight. Each label is used exactly once. The largest small support has $102$ words, so even ignoring misses all its hit and paired counts are below their budgets. For the first support the script checks all $1024$ allowed masks. At each mask all surviving first words agree in parity on each flipped subblock. Indeed equality of the two counts modulo four implies that the negative count on the flipped coordinates is half the flip size modulo two. The one-parity budgets also suffice by size alone. These original-cube tests hold for any caps and any nonnegative reweighting on the same supports, since each clipped hit costs at most one cap and each clipped pair at most its square.

**Failure of quadratic representation.** Let $`g=195`$ and $`x=1885,y=1910`$. On exchanging the bits of $x,y$ in $g$ we get $`z=1886,w=1909`$. For any one quadratic component or limit, including any weight, the following must hold.

```math
 u(x)u(x^g)u(y)u(y^g)=u(z)u(z^g)u(w)u(w^g).
 \qquad (13)
```

Here the superscript flips the indicated bits. All $79$ constant, linear and square-free quadratic monomial sums agree on the two quadruples. Equivalently, the matrix of the paired weight across the cut has rank at most one. The first support has a positive left product and a zero right product. Checking all ordered input pairs for masks meeting both blocks nontrivially and properly gives $522840$ failures of the first swapped membership out of $1188032$ trials.

This is a finite witness to the difference between the budget and the quadratic equations. The number of labels at this small length is immaterial. An asymptotic test must also meet the **number** of labels, the same global law and a vanishing relative slack.
