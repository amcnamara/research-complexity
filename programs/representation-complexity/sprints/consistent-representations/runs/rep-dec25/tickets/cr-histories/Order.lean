import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointOrder

/-- Two necessary comparisons at a common intermediate price suffice
    to preclude every nonincreasing choice, including after observing the order. -/
theorem incompatible (F I₁ I₂ J₁ J₂ t : ℝ)
    (weak : I₁ < F) (strong : F < I₂)
    (cost₁ : J₁ < t * F + (1-t) * I₁)
    (cost₂ : J₂ < t * F + (1-t) * I₂) :
    ¬ ∃ a b : ℝ, b ≤ a ∧ J₁ ≥ a * F + (1-a) * I₁ ∧
      J₂ ≥ b * F + (1-b) * I₂ := by
  rintro ⟨a, b, h, ha, hb⟩
  rcases le_total t a with h₁ | h₁
  · have hm := mul_nonneg (sub_nonneg.mpr h₁) (sub_nonneg.mpr weak.le)
    linarith only [ha, hm, cost₁]
  · have hm := mul_nonneg (sub_nonneg.mpr (h.trans h₁)) (sub_nonneg.mpr strong.le)
    linarith only [hb, hm, cost₂]

/-- Signed change in one coordinate of the normalized marginal
    for the perturbed duplicate, once the first-order normalizer is zero. -/
theorem correction (p s k l g : ℝ) (hp : 0 < p)
    (hg : g = l + k*s/p) : p * (l-g) = -k*s := by
  rw [hg, sub_add_cancel_left, mul_neg, mul_div_cancel₀ _ hp.ne']
  ring

#print axioms incompatible
#print axioms correction
end JointOrder
