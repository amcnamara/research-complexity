import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TaggedPrior

/-- Intersect the interval for a tag with the shared blank constraint. -/
theorem split {a b d t : ℝ} (hab : a ≤ b) (h : 0 ≤ d)
    (upper : t ≤ b) (lower : a ≤ t+d) :
    a ≤ max a t ∧ max a t ≤ b ∧ 0 ≤ max a t - t ∧ max a t - t ≤ d := by
  refine ⟨le_max_left _ _, max_le hab upper, sub_nonneg.mpr (le_max_right _ _), ?_⟩
  have hm : max a t ≤ t + d := max_le lower (by linarith)
  linarith

theorem mixed {u w h0 h1 a : ℝ} (lo : 0 ≤ w) (hi : w ≤ 1)
    (p : a < h0) (q : a < h1) (r : u ≤ a) :
    u < w*h0 + (1-w)*h1 := by
  rcases hi.eq_or_lt with e | e
  · rw [e]
    linarith
  · nlinarith [mul_nonneg lo (sub_nonneg.mpr p.le),
      mul_pos (sub_pos.mpr e) (sub_pos.mpr q)]

theorem lower {wire seed extra price : ℝ}
    (h : price ≤ wire + seed + extra)
    (p : 0.609 < price) (w : wire < 0.294) (c : extra < 0.020) :
    0.29 < seed := by linarith

#print axioms split
#print axioms mixed
#print axioms lower
end TaggedPrior
