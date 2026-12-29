import Std

/- All counts refer to printed slots. Multiply overhead inequalities
   by two to keep the accounting integral. -/
namespace Packed.Cost

/-- One source position contributes three occurrences in total.
    a of its r occurrences are outside the fixed reader list.
    The other map contains 3-r. -/
theorem item (r a : Nat) (cap : r ≤ 3) (ha : a ≤ r) :
    2*r ≤ 2*(r-a) + (if a = 1 then (r-a)+(3-r) else 0) +
                        (if a ≥ 2 then 6 else 0) := by
  split <;> split <;> omega

/-- d weak names in one reader, t slots assigned by children, v the
    regular assigned and parent slots. A complete block pays excess e.
    Any row outside a block loses at least one name of capacity
    when d is nonzero. -/
theorem row (d t v w e : Nat)
    (binary : d ≤ 2) (raw : t ≤ 2*w*d)
    (parent : v + w*d ≤ t + 2*w)
    (alternative : v ≤ 2*w + e ∨ d = 0 ∨ t + w ≤ 2*w*d) :
    2*t + v ≤ 2*w + 4*w*d + e := by
  have cases : d = 0 ∨ d = 1 ∨ d = 2 := by omega
  rcases cases with h | h | h <;> subst d <;> simp at * <;> omega

/-- A source position with two or three copies in a map needs
    one or two paid copies when at most one is outside. -/
theorem ordinary (r a : Nat) (ha : a ≤ r) (cap : r ≤ 3) :
    r ≤ 1 + (r - a) + (if a ≥ 2 then 2 else 0) := by
  split <;> omega

/-- M = m*w, K = s*k. The errors can be different on the two sides. -/
theorem both (M K nR nJ uR uJ err0 err1 err2 : Nat)
    (source : 6*K ≤ nR+nJ+err0)
    (slotsR : nR + uR = 2*M) (slotsJ : nJ + uJ = 2*M)
    (packed : 2*nR ≤ 2*M+4*uJ+err1)
    (simple : nJ ≤ 2*K+2*uR+err2) :
    32*K ≤ 18*M + 6*err0 + err1 + 2*err2 := by
  omega

theorem bothSuffixes (M K nR nJ uR uJ err0 err1 err2 : Nat)
    (source : 6*K ≤ nR+nJ+err0)
    (slotsR : nR + uR = 2*M) (slotsJ : nJ + uJ = 2*M)
    (left : 2*nR ≤ 2*M+4*uJ+err1)
    (right : 2*nJ ≤ 2*M+4*uR+err2) :
    36*K ≤ 20*M + 6*err0 + err1 + err2 := by
  omega

#print axioms item
#print axioms row
#print axioms ordinary
#print axioms both
#print axioms bothSuffixes
end Packed.Cost
