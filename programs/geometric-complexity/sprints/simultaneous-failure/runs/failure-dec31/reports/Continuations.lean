import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Identities on exposed faces in the continuation test. -/
namespace Continuations

theorem square_gap (z v h : ℝ) :
    (2*h-1)*z + v - h*(h-1) + v^2 - z^2 =
      (v+h-z)*(v+z-h+1) := by ring

theorem excess (z q L : ℝ) (h : 0 ≤ L - z^2)
    (heq : L - 2*q*z = -q^2) : z = q := by nlinarith [sq_nonneg (z-q)]

theorem selected (z v h u w w' : ℝ) (hw : w' = v*u)
    (ha : v+h-z = 0 ∧ w-w'-h*u = 0 ∨
          v+z-h+1 = 0 ∧ w+w'-(h-1)*u = 0) : w = z*u := by
  rcases ha with ⟨hx, hy⟩ | ⟨hx, hy⟩
  · have hz : z = v+h := by linarith
    rw [hz]
    linarith
  · have hz : z = h-1-v := by linarith
    rw [hz]
    linarith

theorem two_slacks (z v h u : ℝ) :
    z*u - v*u - h*u = -(v+h-z)*u ∧
    z*u + v*u - (h-1)*u = (v+z-h+1)*u := by
  constructor <;> ring

theorem menu (a b : ℤ) (h : a ≠ b) : 1 - 2*(a-b)^2 < 0 := by
  rcases lt_or_gt_of_ne h with h' | h'
  · have : a-b ≤ -1 := by omega
    nlinarith
  · have : 1 ≤ a-b := by omega
    nlinarith

theorem comparison (v b e x : ℝ) (hv : v = b+e)
    (he : e = x-b) : v-x = 0 := by linarith

theorem packing_sum (a b c P : ℝ) (h : P ≤ 2*(a+b))
    (h' : a+b ≤ c) : P ≤ 2*c := by linarith

theorem wrong_block (total chosen actual : ℝ)
    (ha : actual ≤ chosen) (hs : actual + chosen ≤ total) :
    actual + (total - actual)/2 ≤ 3*total/4 := by linarith

end Continuations
#print axioms Continuations.square_gap
#print axioms Continuations.excess
#print axioms Continuations.selected
#print axioms Continuations.two_slacks
#print axioms Continuations.menu
#print axioms Continuations.comparison
#print axioms Continuations.packing_sum
#print axioms Continuations.wrong_block
