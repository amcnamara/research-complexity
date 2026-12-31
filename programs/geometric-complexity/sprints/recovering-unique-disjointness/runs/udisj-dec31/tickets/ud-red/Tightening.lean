import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace UDisjTightening

/-- One of the two complementary mass coordinates has enough variation
    above its minimum at this column. -/
theorem oneCopy (f lo hi delta : ℝ) (h : 2 * delta ≤ hi - lo) :
    delta ≤ f - lo ∨ delta ≤ (1 - f) - (1 - hi) := by
  by_cases hp : delta ≤ f - lo
  · exact .inl hp
  · right
    linarith

/-- In the reverse induction each new lower bound on a pair of loads is
    covered even for adverse choices on all later gates. -/
theorem available (c W d K m m₀ current minima : ℝ)
    (hd : 0 ≤ d) (hc : 0 ≤ K + 2*d)
    (scale : c = 2 * W * (K + 2 * d))
    (range : 1 ≤ 2 * W * (m - m₀))
    (hm : m ≤ 1) (hm₀ : m₀ ≤ 1)
    (hs : m * (c - d) ≤ current) (hv : minima ≤ m₀ * (c + d)) :
    K ≤ current - minima := by
  rw [scale] at hs hv
  have h := mul_le_mul_of_nonneg_right range hc
  have h₁ := mul_le_mul_of_nonneg_right hm hd
  have h₂ := mul_le_mul_of_nonneg_right hm₀ hd
  linarith only [h, h₁, h₂, hs, hv]

/-- One opposing comparison is enough for the two feasible gains. -/
theorem incompatible (s t a b eps K tau gain₁ gain₂ : ℝ)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hk : K ≤ s + t)
    (he : 0 ≤ eps) (ha : eps ≤ a) (hb : eps ≤ b)
    (h₁ : s * a ≤ gain₁) (h₂ : t * b ≤ gain₂)
    (h : 2 * tau < K * eps) :
    tau < gain₁ ∨ tau < gain₂ := by
  have h₃ := mul_le_mul_of_nonneg_right hk he
  have h₄ := mul_le_mul_of_nonneg_left ha hs
  have h₅ := mul_le_mul_of_nonneg_left hb ht
  by_cases hg : tau < gain₁
  · exact .inl hg
  · exact .inr (by linarith)

/-- Approximate simultaneous routing cannot put a reversed pair at unit
    separation into the same positions in both sorted lists. -/
theorem reversed (x y a b err : ℝ)
    (gap : y + 1 ≤ x) (ord : a ≤ b) (hx : x ≤ a + err) (hy : b ≤ y + err)
    (small : 2 * err < 1) : False := by linarith

/-- In the product replacement all lower bounds at one gate saturate. -/
theorem freeze (p q r s : ℝ) (hp : p ≤ r) (hq : q ≤ s)
    (same : r + s = p + q) : r = p ∧ s = q := by
  constructor <;> linarith

#print axioms oneCopy
#print axioms available
#print axioms incompatible
#print axioms reversed
#print axioms freeze

end UDisjTightening
