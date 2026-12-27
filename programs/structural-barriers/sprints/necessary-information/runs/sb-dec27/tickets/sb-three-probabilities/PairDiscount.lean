import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Numerical steps for comparing the two averaged experiments via pairs. -/
namespace PairDiscount

/-- Supporting plane for log moments at (2,1,1), comparing also at 0. -/
theorem four (a b c u v w l z target : ℝ)
    (ha : 3 ≤ a) (hb : 3 ≤ b) (hc : 3 ≤ c)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (origin : z ≥ l - 2*u - v - w)
    (plane : target ≥ l + (a-2)*u + (b-1)*v + (c-1)*w) :
    target ≥ 3/2*l - 1/2*z := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) hu,
    mul_nonneg (sub_nonneg.mpr hb) hv, mul_nonneg (sub_nonneg.mpr hc) hw]

/-- A contraction of powers at the two scaled binomial arguments. -/
theorem difference (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (order : y ≤ x) (small : x+y ≤ 1) (n : ℕ) :
    x^(n+1) - y^(n+1) ≤ x-y := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h : y^(n+1) ≤ y := by
      rw [pow_succ]
      nlinarith [mul_le_mul_of_nonneg_right
        (pow_le_one₀ hy (show y ≤ 1 by linarith) (n := n)) hy]
    calc
      _ = x*(x^(n+1)-y^(n+1)) + (x-y)*y^(n+1) := by ring
      _ ≤ x*(x-y) + (x-y)*y := add_le_add (mul_le_mul_of_nonneg_left ih hx)
        (mul_le_mul_of_nonneg_left h (sub_nonneg.mpr order))
      _ ≤ x-y := by nlinarith [mul_le_mul_of_nonneg_left small (sub_nonneg.mpr order)]

#print axioms four
#print axioms difference
end PairDiscount
