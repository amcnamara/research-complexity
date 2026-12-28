import Std

namespace AllVotes

/-- The first two moments of the number of marked sites in closed
one-balls, after removing the contribution at the marks themselves.
The sum of twice the marked valence and the distance-two count is t. -/
theorem density (n a b c t : Nat)
    (pairBounds : t ≤ 4*a + 3*b + 5*c)
    (injection : c ≤ b)
    (moments : 12*(a+b+c) + a + c ≤ 4*n + t) :
    17*(a+b+c) ≤ 8*n := by omega

/-- Above the layer threshold, m is the sum of orders of the large
components, w their negative votes, and k the number of exceptional
degree-two sites. The other live components have nonnegative scores. -/
theorem componentSum (m w k r : Nat)
    (packing : 17*r ≤ 8*m)
    (localization : w ≤ r + 31*k)
    (balanced : m ≤ 2*w + 2) :
    m ≤ 17*(2+62*k) := by omega

/-- A near-balance on a single component forces the sharp sign
for the alternative with a bounded number of degree-two sites. -/
theorem single (n w k r : Nat)
    (packing : 17*r ≤ 8*n)
    (localization : w ≤ r + 31*k)
    (large : 17*(2+62*k) < n) :
    2*w+2 < n := by omega

/-- Multiplying the three disjoint terms b/17, d/3 and o by 51
clears denominators in the weighted bound for a region. -/
theorem region (b d o w h r t : Nat)
    (packing : 17*r ≤ 8*b)
    (tiny : 3*t ≤ d)
    (dissent : w ≤ r + t + h) :
    102*w + 3*b + 17*d + 51*o ≤ 51*(b+d+o) + 102*h := by omega

theorem regionSum (b d o w z : Nat)
    (weight : 102*w + 3*b + 17*d + 51*o ≤ 51*(b+d+o) + 102*z)
    (balanced : b+d+o ≤ 2*w + 2) :
    b+d+o ≤ 17*(2+2*z) := by omega

/-- The all-Q charge. p counts triple senders, z deficient sites and
d reserved sites. e is the possible further dissent from NP-GS, PQ-GS. -/
theorem charge (n m p z d w e : Nat)
    (receipts : 4*m + p + z + d ≤ 2*n)
    (nearby : m ≤ p + 42*z)
    (reserved : d ≤ z)
    (votes : 3*w ≤ 3*m + d + 3*e) :
    n + 510*w ≤ 255*n + 510*e := by omega

#print axioms charge
#print axioms region
#print axioms regionSum
#print axioms density
#print axioms componentSum
#print axioms single
end AllVotes
