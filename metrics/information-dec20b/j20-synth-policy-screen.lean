import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PolicyScreen

-- Grid direction within mesh, normalized target support at least one.
theorem grid (h hx g gx c : ℝ) (h1 : 1 ≤ h)
    (c0 : 0 ≤ c) (hu : h ≤ hx + c) (hw : hx = gx)
    (hl : gx ≤ g + c) :
    (1 - 2*c)*h ≤ g := by
  nlinarith only [hu, hw, hl, mul_le_mul_of_nonneg_left h1 c0]

theorem survival (a : ℝ) (h1 : a ≤ 1) (j : ℕ) :
    1 - (j:ℝ)*a ≤ (1-a)^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr h1)
    have h' := mul_nonneg (Nat.cast_nonneg (α := ℝ) j) (sq_nonneg a)
    linarith

theorem budget (a : ℝ) (h1 : a ≤ 1)
    (n : ℕ) (h : 2*(n:ℝ)*a ≤ 1) :
    1 ≤ 2*(1-a)^n := by
  linarith [survival a h1 n]

#print axioms grid
#print axioms survival
#print axioms budget
end PolicyScreen
