import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Placement

/-- Remaining successes x in a finite exchangeable sample of size m. -/
theorem orderedPair (x m : ℚ) (hm : 2 ≤ m) :
    (m - 2) * (x * (m - x) / (m * (m - 1))) ≤ m * (1 / 4) := by
  rw [← mul_div_assoc, div_le_iff₀ (by nlinarith : 0 < m * (m - 1))]
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (sq_nonneg (m - 2*x)), sq_nonneg m]

/-- z i is mass after i specified pairs, divided by the target probability. -/
theorem twice (r : ℕ) (hr : 0 < r) (z : ℕ → ℚ)
    (step : ∀ i < r, (4*(r:ℚ)-2*i-2) * z (i+1) ≤ (4*(r:ℚ)-2*i) * z i) :
    z r ≤ 2 * z 0 := by
  have all (i : ℕ) (hi : i ≤ r) : (4*(r:ℚ)-2*i) * z i ≤ 4*(r:ℚ) * z 0 := by
    induction i with
    | zero => simp
    | succ i ih =>
      have h := step i hi
      push_cast
      linarith [ih (Nat.le_of_succ_le hi)]
  have hpos : (0:ℚ) < r := by exact_mod_cast hr
  exact le_of_mul_le_mul_left (by linarith [all r (le_refl r)]) (show 0 < 2*(r:ℚ) by linarith)

/-- Remove a possible draw of the new centre, retaining the other b-1 factors.
    A is the product of those common ratios. No division by an actual count. -/
theorem shift (x y b A : ℚ) (hy : y ≠ 0) (hr : y - b ≠ 0) :
    A * (x - b) / (y - b) - A * x / y =
      b * (x - y) * A / (y * (y - b)) := by
  field_simp
  ring

/-- After excluding the centre, append one opposite draw. -/
theorem append (A x y : ℚ) (hy : y ≠ 0) :
    A * x / y - A = (x - y) * A / y := by
  field_simp
  ring

/-- Upper bound on mass charged when the shifted ratios are summed over child answers. -/
theorem charge (b h j g u v : ℚ) (hb : 0 ≤ b) (h2 : 9 * b ≤ 1)
    (hh : 1/3 ≤ h) (hj : 1/3 ≤ j) (hg : 0 ≤ g)
    (hu : u ≤ 2*g) (hv : v ≤ 6*g) :
    b * u / (2 * (h+b) * h) + v / (2 * j) ≤ 10 * g := by
  have first : b * u / (2 * (h+b) * h) ≤ g := by
    rw [div_le_iff₀ (by nlinarith : 0 < 2 * (h+b) * h)]
    have h0 : 2 * (h+b) * h ≥ 2 / 9 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left hu hb, mul_le_mul_of_nonneg_right h2 hg,
      mul_le_mul_of_nonneg_left h0 hg]
  have second : v / (2*j) ≤ 9*g := by
    rw [div_le_iff₀ (by linarith : 0 < 2*j)]
    nlinarith [mul_le_mul_of_nonneg_right hj hg]
  linarith

#print axioms orderedPair
#print axioms twice
#print axioms shift
#print axioms append
#print axioms charge
end Placement
