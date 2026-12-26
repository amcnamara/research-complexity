import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Local identities for a positive bilinear map in signed coordinates. -/

namespace PositiveJoin

/-- The nominal value controls all three coefficients on a feasible box. -/
theorem corners (s a b c : ℝ)
    (pp : 0 ≤ s + a + b + c)
    (pm : 0 ≤ s + a - b - c)
    (mp : 0 ≤ s - a + b - c)
    (mm : 0 ≤ s - a - b + c) :
    |a| ≤ s ∧ |b| ≤ s ∧ |c| ≤ s := by
  simp only [abs_le]
  constructor
  · constructor <;> linarith
  constructor <;> constructor <;> linarith

/-- The expansion of one row after substituting the scaled errors. -/
theorem expansion (s f a b c h A L : ℝ) (hf : 0 < f) (hh : 0 < h)
    (ha : 0 < A) (hl : 0 < L) :
    A * (1 - (s - h/(L*A)*a - h/(L*A)*b + (h/(L*A))^2*c)/f) / h =
      A*(1-s/f)/h + a/(L*f) + b/(L*f) - h*c/(L^2*A*f) := by
  field_simp
  ring

theorem linear_cost (w x : ℝ) :
    w*x + w/2 * (x-1)^2 = w/2 + w/2*x^2 := by ring

theorem mixed_cost (w x y : ℝ) :
    w*x*y + w/2 * (x-y)^2 = w/2 * (x^2 + y^2) := by ring

/-- The example on two square cones is nonnegative on all inputs.
The four extreme choices suffice since the maps are affine per side. -/
theorem square_example (a b x y u v : ℝ)
    (hx : |x| ≤ a) (hy : |y| ≤ a) (hu : |u| ≤ b) (hv : |v| ≤ b) :
    0 ≤ 2*a*b + x*(u+v) + y*(u-v) := by
  have ha := le_trans (abs_nonneg x) hx
  have h : |u+v| + |u-v| ≤ 2*b := by
    rw [abs_le] at hu hv
    cases le_total 0 (u+v) with
    | inl hp =>
      rw [abs_of_nonneg hp]
      rcases le_total 0 (u-v) with hn|hn
      · rw [abs_of_nonneg hn]; linarith
      · rw [abs_of_nonpos hn]; linarith
    | inr hp =>
      rw [abs_of_nonpos hp]
      rcases le_total 0 (u-v) with hn|hn
      · rw [abs_of_nonneg hn]; linarith
      · rw [abs_of_nonpos hn]; linarith
  have left : -(x*(u+v)) ≤ a*|u+v| := by
    apply le_trans (neg_le_abs _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_right hx (abs_nonneg _)
  have right : -(y*(u-v)) ≤ a*|u-v| := by
    apply le_trans (neg_le_abs _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_right hy (abs_nonneg _)
  linarith [mul_le_mul_of_nonneg_left h ha]

#print axioms corners
#print axioms expansion
#print axioms linear_cost
#print axioms mixed_cost
#print axioms square_example
end PositiveJoin
