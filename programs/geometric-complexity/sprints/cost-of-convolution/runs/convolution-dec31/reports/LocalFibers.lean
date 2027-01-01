import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith

/-! Scalar and affine identities for the common sparse mixtures.
The basis selection, interior and dimension claims are hand arguments. -/
namespace LocalFibers

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- The compensating point works for all versions of the small mixture
with the same visible output. -/
theorem compensate (c x q s y : E) (t e : ℝ)
    (h : (1-e) • y = c + e • (q-s)) :
    (1-t) • (x+q) + t • ((1-e) • (y+q) + e • s) =
    (1-t) • x + t • c + q := by
  rw [smul_add (1-e) y q, h]
  module

omit [Module ℝ E] in
/-- A balanced change of four entries preserves both marginals, hence
the output of the sum map. -/
theorem corners (x x' q q' : E) :
    (x+q) - (x'+q) - (x+q') + (x'+q') = 0 := by module

theorem positive_weight (w a v : ℝ) (hw : 0 < w) (ha : 0 < a)
    (hb : a * |v| ≤ w / 2) : 0 < w + a * v := by
  linarith [mul_le_mul_of_nonneg_left (neg_le_abs v) ha.le]

theorem normalized (l d t e a v : ℝ) (hd : 0 < d) (ht : 0 < t) :
    l * (t * e * a * v) / (t*d) = l * (e*a*v) / d := by
  rw [div_eq_div_iff (mul_ne_zero ht.ne' hd.ne') hd.ne']
  ring

/-- In the simplex control one missing coordinate inhibits all auxiliary
slack, irrespective of how the lift over that output was chosen. -/
theorem missing (part total : ℝ) (hp : 0 ≤ part) (hs : part ≤ total)
    (hm : total ≤ 0) : part = 0 := by linarith

#print axioms compensate
#print axioms corners
#print axioms positive_weight
#print axioms normalized
#print axioms missing
end LocalFibers
