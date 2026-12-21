import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PolytopeResidual

/-- Negative trace after twirling forces the flipped Pauli mixture above half. -/
theorem advantage (a b : ℝ) (ha : 0 < a) (h : a+3*b < 0) :
    1/2 < (1+3*(-b/a))/4 := by
  have ht : 1/3 < -b/a := by
    apply (lt_div_iff₀ ha).mpr
    linarith
  linarith

/-- The coefficient upper bound follows from positivity on an eigenstate. -/
theorem probability (t : ℝ) (ht : t ≤ 1) :
    (1+3*t)/4 ≤ 1 ∧ 0 ≤ (1-t)/4 := by constructor <;> linarith

/-- The identity branch single-handedly exceeds the product-overlap bound. -/
theorem violation (w o r : ℝ) (h : o < w) (hr : 0 ≤ r) :
    o < w + r := by linarith

/-- A row of the trine first-moment identity after centering. -/
theorem recover (u v c s : ℝ) (hu : u = (3/2)*c) (hv : v = 0*s) :
    (2/3)*(u+v) = c := by rw [hu, hv]; ring

#print axioms advantage
#print axioms probability
#print axioms violation
#print axioms recover
end PolytopeResidual
