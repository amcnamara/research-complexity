import Std

namespace Radius

/-- The required number of holes in an induced set of size t. -/
def holes (q t : Int) := max (t-q) (2*t-3*q)

theorem first (b r q : Int) (h : b = q+r+1) (enough : b ≤ 2*q) :
    holes q b = r+1 := by unfold holes; omega

/-- Delete a vertex of maximum missing degree. We need just the
    thresholds for having a vertex of degree at least one and two. -/
theorem step (q t m degree : Int) (qt : q+1 < t) (nonneg : 0 ≤ degree)
    (one : 0 < m → 1 ≤ degree) (two : t < 2*m → 2 ≤ degree)
    (smaller : holes q (t-1) ≤ m-degree) :
    holes q t ≤ m := by
  unfold holes at *
  omega

theorem threshold (b r u N a : Int) (r0 : 0 ≤ r) (par : 2*b-1 ≤ u) :
    (N-a < holes (b-r-1) u ↔ N-holes (b-1) u-a < 3*r) := by
  unfold holes
  omega

/-- Enough singleton color classes to make k-b+1 disjoint merges. -/
theorem singletonPairs (b k n s : Nat)
    (bound : n ≤ 2*b-2) (pos : 1 ≤ b)
    (sum : s + 2*(k-s) ≤ n) : 2*(k+1-b) ≤ s := by omega

theorem downBand (A Z j T : Int) (j_le : j ≤ Z)
    (h : T-Z < 3*(A-Z)) : T-j < 3*(A-j) := by omega

/-- As the data weight increases by one the upper-cone slack grows by
    one and the clique threshold grows by b+r. -/
theorem upperStep (oldThreshold b r a : Nat) (bpos : 2 ≤ b)
    (h : a < oldThreshold) : a+1 < oldThreshold + (b+r) := by omega

#print axioms first
#print axioms step
#print axioms threshold
#print axioms singletonPairs
#print axioms downBand
#print axioms upperStep
end Radius
