import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-!
Finite subclaims of the shrinking-tolerance comparison.
The pilot input is the first error bound of (3) after weighting by the screen.
The oscillator estimates and the laws of the counts are separate hand arguments.
-/

namespace Tolerance
open Finset

/-- Absorb all pilot errors into the per-site tolerance scale, with rounded pilot size.
Here s = A * u. Only an upper bound on the nonconstant terms is needed. -/
theorem pilot {u A b P T H : ℝ}
    (hu : 0 < u) (hA : 1 ≤ A) (hb : 0 < b) (hb' : b ≤ 1)
    (hP : 0 < P) (hT : 0 < T) (hH : 0 < H)
    (hsize : P * A^2 ≤ H * T * u^2) (hscale : A^5 * T * u ≤ 1) :
    b*u + (1 + A*u/(b*u)) * Real.sqrt (A*u/H) +
        T*(A*u)^3/(b*u) + (A*u)^2/(T*H*(b*u)^3) ≤
      u * (b + 2/(Real.sqrt P * b * A^2) + 1/(b*A^2) + 1/(P*b^3)) := by
  have ha : 0 < A := by linarith
  have h1 : (1 + A*u/(b*u)) * Real.sqrt (A*u/H) ≤
      u * (2/(Real.sqrt P * b * A^2)) := by
    have hs : P * A^7 * u ≤ H * u^2 := by
      calc
        _ = (P * A^2) * (A^5 * u) := by ring
        _ ≤ (H * T * u^2) * (A^5 * u) := by gcongr
        _ = (A^5 * T * u) * (H * u^2) := by ring
        _ ≤ 1 * (H * u^2) := by gcongr
        _ = _ := one_mul _
    have hroot : Real.sqrt (A*u/H) ≤ u/(Real.sqrt P * A^3) := by
      apply le_of_sq_le_sq _ (by positivity)
      rw [Real.sq_sqrt (by positivity), div_pow, mul_pow, Real.sq_sqrt hP.le]
      rw [div_le_div_iff₀ hH (by positivity)]
      nlinarith only [hs]
    have hcoeff : 1 + A*u/(b*u) ≤ 2*A/b := by
      rw [mul_div_mul_right _ _ hu.ne']
      rw [← div_self hb.ne', ← add_div]
      apply (div_le_div_iff_of_pos_right hb).2
      linarith
    calc
      _ ≤ (2*A/b) * (u/(Real.sqrt P * A^3)) := by gcongr
      _ = _ := by field_simp; ring
  have h2 : T*(A*u)^3/(b*u) ≤ u * (1/(b*A^2)) := by
    rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hscale (show 0 ≤ b*u^2 by positivity)]
  have h3 : (A*u)^2/(T*H*(b*u)^3) ≤ u * (1/(P*b^3)) := by
    rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hsize (show 0 ≤ u^2*b^3 by positivity)]
  linarith only [h1, h2, h3]

variable {I Ω : Type*} [Fintype I] [Fintype Ω] [DecidableEq I]

/-- Conditional means of the two fresh counts use shared orthogonal signs. -/
theorem quadratic (w : Ω → ℝ) (s : Ω → I → ℝ)
    (hs : ∀ i j, (∑ a, w a * (s a i * s a j)) = if i = j then 1 else 0)
    (x y : I → ℝ) :
    ∑ a, w a * ((∑ i, s a i * x i) * ∑ j, s a j * y j) = ∑ i, x i * y i := by
  calc
    _ = ∑ a, ∑ i, ∑ j, w a * (s a i * s a j) * (x i * y j) := by
      refine sum_congr rfl fun a _ => ?_
      rw [Finset.sum_mul, Finset.mul_sum]
      refine sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.mul_sum]
      refine sum_congr rfl fun j _ => ?_
      ring
    _ = ∑ i, ∑ j, (∑ a, w a * (s a i * s a j)) * (x i * y j) := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      simp only [Finset.sum_mul]
    _ = _ := by simp [hs, ite_mul]

omit [DecidableEq I] in
/-- Cubic remainder cost of a uniform random label under the site cap. -/
theorem cube (n : ℝ) (p : I → ℝ) (hp : ∀ i, 0 ≤ p i)
    (cap : ∀ i, n * p i ^ 2 ≤ 1) (total : ∑ i, p i = 1) :
    n * ∑ i, p i ^ 3 ≤ 1 := by
  rw [Finset.mul_sum]
  calc
    _ ≤ ∑ i, p i := by
      refine sum_le_sum fun i _ => ?_
      nlinarith only [mul_le_mul_of_nonneg_right (cap i) (hp i)]
    _ = 1 := total

#print axioms Tolerance.pilot
#print axioms Tolerance.quadratic
#print axioms Tolerance.cube

end Tolerance
