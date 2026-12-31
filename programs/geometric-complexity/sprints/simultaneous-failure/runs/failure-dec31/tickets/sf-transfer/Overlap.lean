import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixedOverlap

/-- Cross hits on the two own-positive cells yield a common rectangle
    even if the added body moves differently on each column. -/
theorem contact (h₁ h₂ k₁ k₂ s₁ s₂ t₁ t₂ : ℝ)
    (a : 0 < h₁) (b : 0 < h₂) (c : 0 < k₁) (d : 0 < k₂)
    (u : 0 ≤ s₁) (v : 0 ≤ s₂) (w : 0 ≤ t₁) (x : 0 ≤ t₂) :
    0 < h₁ + s₁ ∧ 0 < h₂ + s₂ ∧ 0 < k₁ + t₁ ∧ 0 < k₂ + t₂ := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- a,d are the two same-parity cells after a possible complementation. -/
theorem repeated (a b c d : ℝ) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (mixed : 0 < a + d - b - c) : 0 < a ∨ 0 < d := by
  by_contra! h
  linarith [h.1, h.2]

/-- Opposite zeros across a nonnegative square with vanishing interaction. -/
theorem square (a b c d : ℝ) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (mixed : a + d - b - c = 0) (ha : a = 0) (hd : d = 0) :
    b = 0 ∧ c = 0 := by
  constructor <;> linarith

/-- When the old second bit does not interact with the later second bit,
    both choices of the old first bit cannot give zero later slope. -/
theorem forced (base xy : ℝ) (h : xy ≠ 0) :
    base ≠ 0 ∨ base + xy ≠ 0 := by
  by_contra! p
  exact h (by linarith [p.1, p.2])

/-- A free bit with a nonzero interaction forbids a zero square. -/
theorem freeBit (a b c d : ℝ) (h : a + d - b - c ≠ 0)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    0 < a ∨ 0 < b ∨ 0 < c ∨ 0 < d := by
  by_contra! p
  exact h (by linarith [p.1, p.2.1, p.2.2.1, p.2.2.2])

/-- Summing the three triangular rank budgets for one parity. -/
theorem colors (k n b₁ b₂ b₃ : ℕ) (a : b₁ * k ≤ n)
    (b : b₂ * k ≤ n) (c : b₃ * k ≤ n) :
    (b₁ + b₂ + b₃) * k ≤ 3 * n := by
  rw [add_mul, add_mul]
  omega

#print axioms contact
#print axioms repeated
#print axioms square
#print axioms forced
#print axioms freeBit
#print axioms colors
end MixedOverlap
