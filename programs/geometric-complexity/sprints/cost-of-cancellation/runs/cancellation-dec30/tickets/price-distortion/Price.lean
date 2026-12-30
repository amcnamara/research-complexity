import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local inequalities in the finite marked-price transfer.
    The row decomposition and the old counting lemma are external. -/

namespace MarkedPrice

/-- One break lets a selector collect at most half the total field.
    With more breaks even collecting both endpoint fields loses. -/
theorem selector {half breaks loss : ℝ} (h : 0 < half)
    (cases : (breaks = 1 ∧ loss ≤ half) ∨
      (2 ≤ breaks ∧ loss ≤ 2 * half)) :
    half ≤ breaks * (2 * half) - loss := by
  rcases cases with ⟨rfl, hl⟩ | ⟨hb, hl⟩
  · linarith
  · nlinarith

/-- Erasing a broken payload row, counting only incident positive gains. -/
theorem payload {m K breaks loss : ℝ} (pos : 0 < K)
    (hb : 1 ≤ breaks) (hl : loss ≤ 2*K + 4*K*(m-1)) :
    2*K*((m-1)^2+1) ≤ breaks * (2*(m^2+1)*K) - loss := by
  have hk : 0 < 2*(m^2+1)*K := mul_pos (by nlinarith [sq_nonneg m]) pos
  have hmul := mul_le_mul_of_nonneg_right hb hk.le
  linarith

/-- Alternating differences eliminate all contributions except the reciprocal
    mark. a and b are arbitrary within-row contributions, c is the offset. -/
theorem reciprocal {q R a b c : ℝ}
    (scores : (c+a+b) - (c+a+q) - (c+b+q) + c = -2*R) :
    q = R := by
  linarith

#print axioms selector
#print axioms payload
#print axioms reciprocal

end MarkedPrice
