import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PathQuantum

/-- One original word with true mass p, empirical mass a, candidate mass q.
The hypothesis on the observed score s allows an arbitrary tie at a = 0. -/
theorem score (p a q s : ℝ) (lo : 0 ≤ s) (hi : s ≤ 1)
    (mass : a*s = min a q) :
    |p*s - min p q| ≤ |p-a| := by
  have decomp : p*s - min p q = (p-a)*s + min a q - min p q := by
    rw [← mass]
    ring
  rw [decomp, abs_le]
  rcases le_total a p with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    have mono : min a q ≤ min p q := min_le_min h le_rfl
    have lip : min p q ≤ min a q + (p-a) := by
      rcases le_total a q with e | e
      · rw [min_eq_left e]
        linarith [min_le_left p q]
      · rw [min_eq_right e]
        linarith [min_le_right p q]
    constructor <;> nlinarith
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    have mono : min p q ≤ min a q := min_le_min h le_rfl
    have lip : min a q ≤ min p q + (a-p) := by
      rcases le_total p q with e | e
      · rw [min_eq_left e]
        linarith [min_le_left a q]
      · rw [min_eq_right e]
        linarith [min_le_right a q]
    constructor <;> nlinarith

/-- Trace one, determinant on the two group means. -/
theorem second (x rho small large : ℝ)
    (hx : 1/4 ≤ x) (hy : x ≤ 3/4)
    (hr : 0 ≤ rho) (hu : rho ≤ 1)
    (hs : 0 ≤ small) (hl : large ≤ 1)
    (det : small*large = x*(1-x)*(1-(1-2*rho/5)^2)) :
    3*rho/40 ≤ small := by
  have h : 3/16 ≤ x*(1-x) := by nlinarith
  have e : 2*rho/5 ≤ 1-(1-2*rho/5)^2 := by nlinarith
  have m := mul_le_mul_of_nonneg_left e (show 0 ≤ x*(1-x) by linarith)
  nlinarith [mul_le_mul_of_nonneg_right h hr]

#print axioms score
#print axioms second
end PathQuantum
