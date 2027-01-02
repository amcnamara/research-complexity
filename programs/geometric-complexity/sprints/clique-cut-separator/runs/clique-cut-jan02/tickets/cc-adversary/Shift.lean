import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Shift

/-- Three shorter cross distances after averaging and charging the shift.
    The same coarse constant covers Hamming distance and squared distances. -/
theorem path (x y z w e : ℝ)
    (h : x ≤ 3 * (y + z + w)) (he : 0 ≤ e)
    (hy : 2 * e ≤ y) (hz : 2 * e ≤ z) (hw : 2 * e ≤ w) :
    x - e ≤ 6 * ((y - e) + (z - e) + (w - e)) := by
  linarith

/-- Choose the row of largest mass as index zero. Either of the two other
    columns with smaller mass gives the forbidden three-edge path. -/
theorem diagonal (s₀ s₁ s₂ t₁ t₂ ρ : ℝ) (y : Fin 3 → Fin 3 → ℝ)
    (h₁ : s₁ ≤ s₀) (h₂ : s₂ ≤ s₀)
    (ha : 0 ≤ s₁) (hb : 0 ≤ s₂) (hc : 0 ≤ t₁) (hd : 0 ≤ t₂)
    (hρ : ρ ≤ 1) (hn : ∀ i j, 0 ≤ y i j)
    (p₁ : y 1 1 ≤ 6 * (y 1 2 + y 0 2 + y 0 1))
    (p₂ : y 2 2 ≤ 6 * (y 2 1 + y 0 1 + y 0 2))
    (d₁ : s₁*t₁*y 1 1 = 18 + ρ) (d₂ : s₂*t₂*y 2 2 = 18 + ρ)
    (a : s₁*t₂*y 1 2 ≤ ρ) (b : s₂*t₁*y 2 1 ≤ ρ)
    (c : s₀*t₁*y 0 1 ≤ ρ) (d : s₀*t₂*y 0 2 ≤ ρ) : False := by
  rcases le_total t₁ t₂ with ht | ht
  · have m := mul_le_mul_of_nonneg_left ht ha
    have n := mul_le_mul_of_nonneg_right h₁ hc
    have k := m.trans (mul_le_mul_of_nonneg_right h₁ hd)
    linarith only [hρ, d₁, a, c, d, mul_le_mul_of_nonneg_left p₁ (mul_nonneg ha hc),
      mul_le_mul_of_nonneg_right m (hn 1 2), mul_le_mul_of_nonneg_right n (hn 0 1),
      mul_le_mul_of_nonneg_right k (hn 0 2)]
  · have m := mul_le_mul_of_nonneg_left ht hb
    have n := mul_le_mul_of_nonneg_right h₂ hd
    have k := m.trans (mul_le_mul_of_nonneg_right h₂ hc)
    linarith only [hρ, d₂, b, c, d, mul_le_mul_of_nonneg_left p₂ (mul_nonneg hb hd),
      mul_le_mul_of_nonneg_right m (hn 2 1), mul_le_mul_of_nonneg_right n (hn 0 2),
      mul_le_mul_of_nonneg_right k (hn 0 1)]

/-- Cost of making a bounded signed factor into two nonnegative products. -/
theorem absorb (η u v : ℝ) (h : -η ≤ u) (i : u ≤ η) (j : -1 ≤ v) (k : v ≤ 1) :
    0 ≤ η+u ∧ 0 ≤ η-u ∧ 0 ≤ 1+v ∧ 0 ≤ 1-v ∧
    η-u*v = ((η-u)*(1+v) + (η+u)*(1-v))/2 := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  ring

/-- Relative stability at polynomial inputs implies an absolute error budget. -/
theorem budget (target base β n d c : ℝ) (hb : 0 ≤ β) (hc : β ≤ 1/2)
    (h : (1-β)*base ≤ target) (ht : target ≤ n) (hn : 0 ≤ n)
    (hd : 0 ≤ d) (hs : 4*d*β*n ≤ c) :
    d*(base-target) ≤ c/2 := by
  have h₁ : base ≤ 2*n := by
    by_contra! hbad
    nlinarith
  have h₂ : base-target ≤ β*(2*n) := by
    linarith [mul_le_mul_of_nonneg_left h₁ hb]
  linarith [mul_le_mul_of_nonneg_left h₂ hd]

#print axioms path
#print axioms diagonal
#print axioms absorb
#print axioms budget
end Shift
