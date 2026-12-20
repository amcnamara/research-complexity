import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace JoinCheck

/-- Compare in units of the true joint mass after projecting the quotient.
Even a badly underestimated denominator needs no second inverse bound. -/
theorem stability {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (J D H : E) (z w r : ℝ) (hz : 0 ≤ z)
    (hH : ‖H‖ ≤ r) (hD : ‖D‖ ≤ r)
    (proj : ‖w • (D-H)‖ ≤ ‖J - w • H‖) :
    z * ‖D-H‖ ≤ ‖J - z • H‖ + 3*r*|z-w| := by
  have tr : z * ‖D-H‖ ≤ |z-w| * ‖D‖ + ‖w • (D-H)‖ + |z-w| * ‖H‖ := by
    have step : z • (D-H) = ((z-w) • D + w • (D-H)) - (z-w) • H := by
      simp only [sub_smul, smul_sub]
      abel
    have q := norm_sub_le ((z-w) • D + w • (D-H)) ((z-w) • H)
    rw [← step, norm_smul, Real.norm_eq_abs, abs_of_nonneg hz,
      norm_smul (z-w) H, Real.norm_eq_abs] at q
    have p := norm_add_le ((z-w) • D) (w • (D-H))
    rw [norm_smul (z-w) D, Real.norm_eq_abs] at p
    linarith
  have tri : ‖J - w • H‖ ≤ ‖J-z • H‖ + |z-w| * ‖H‖ := by
    have a := norm_add_le (J - z • H) ((z-w) • H)
    rw [norm_smul, Real.norm_eq_abs] at a
    rw [show J - z • H + (z-w) • H = J - w • H by rw [sub_smul]; abel] at a
    exact a
  linarith [mul_le_mul_of_nonneg_left hD (abs_nonneg (z-w)),
    mul_le_mul_of_nonneg_left hH (abs_nonneg (z-w))]

#print axioms stability
end JoinCheck
