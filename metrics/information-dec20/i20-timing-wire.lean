import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace TimingWire
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Keep the projected vector subnormalized. The discarded mass is
    computed on the true state x, even if y already contains errors. -/
theorem project (x y : E) (P : E →ₗ[ℝ] E)
    (orth : ∀ a b, @inner ℝ E _ (a - P a) (P b) = 0)
    (contr : ∀ a, ‖P a‖ ≤ ‖a‖) :
    ‖x - P y‖ ^ 2 ≤ ‖x - P x‖ ^ 2 + ‖x - y‖ ^ 2 := by
  have h := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
    (x - P x) (P (x - y)) (orth x (x - y))
  have heq : x - P x + P (x - y) = x - P y := by
    rw [map_sub, ← add_sub_assoc, sub_add_cancel]
  rw [heq, ← sq, ← sq, ← sq] at h
  rw [h]
  exact add_le_add_left (pow_le_pow_left₀ (norm_nonneg _) (contr _) 2) _

/-- The four vectors are the four signed endpoint responses, one per
    input pair. The rows on the left are unnormalized Walsh transforms. -/
theorem walsh (a b c d : E) (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1)
    (hc : ‖c‖ ≤ 1) (hd : ‖d‖ ≤ 1) :
    ‖(a+b)+(c+d)‖^2 + ‖(a+b)-(c+d)‖^2 +
    ‖(a-b)+(c-d)‖^2 + ‖(a-b)-(c-d)‖^2 ≤ 16 := by
  have h (x : E) (hx : ‖x‖ ≤ 1) : ‖x‖ * ‖x‖ ≤ 1 := by
    nlinarith [norm_nonneg x]
  simp only [sq]
  linarith [parallelogram_law_with_norm ℝ (a+b) (c+d),
    parallelogram_law_with_norm ℝ (a-b) (c-d),
    parallelogram_law_with_norm ℝ a b, parallelogram_law_with_norm ℝ c d,
    h a ha, h b hb, h c hc, h d hd]

#print axioms project
#print axioms walsh
end TimingWire
