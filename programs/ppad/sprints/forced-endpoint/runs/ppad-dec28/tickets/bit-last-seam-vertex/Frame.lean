import Mathlib.Data.Int.Basic

namespace SeamFrame

-- For points on different rims, orient from lower to upper.
-- A crossing puts the lower point at or below the horizontal cut.
theorem rims (s l u t : ℤ) (hs : 6 ≤ s)
    (hl : -1 ≤ l ∧ l ≤ 3) (hu : -1 ≤ u ∧ u ≤ 3)
    (ht : t = 0 ∨ (t = 1 ∧ 0 ≤ l)) :
    -s ≤ u-l+3*t ∧ u-l+3*t ≤ s := by omega

theorem ignored (a x y : ℤ) (hx : 2*a+2 ≤ x ∧ x ≤ 3*a-1)
    (hy : y ≤ a+2) :
    4*a-6-x ≤ 2*(a-3)-2 ∧ 3*(a-3) < 4*a-6-y := by omega

theorem separate (a x : ℤ) (hx : 2*(a-3)+2 ≤ 4*a-6-x) :
    x ≤ 2*a-2 := by omega

theorem refund (a q l : ℤ) (hl : 12 ≤ l) :
    4*a-1-q ≤ 4*(a-3)-1-(q-l) := by omega

theorem initial (a q b l r s : ℤ) (h : a-4 ≤ b+l)
    (hl : l ≤ b) (hs : s ≤ r) (hr : 12 ≤ l → a-7 ≤ r+s)
    (hb : b+r ≤ q) (hn : 0 ≤ r) :
    a-15 ≤ q ∧ (12 ≤ l → a-5 ≤ q) := by omega

#print axioms rims
#print axioms ignored
#print axioms separate
#print axioms refund
#print axioms initial
end SeamFrame
