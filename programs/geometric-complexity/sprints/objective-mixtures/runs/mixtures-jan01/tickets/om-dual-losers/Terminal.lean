import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TerminalMixture

/-- A zero allowance activates the entire common capacity. -/
theorem active (a h d K : ℝ) (hz : d = 0)
    (hs : a - K*d ≤ h) (hb : h ≤ a) : h = a := by
  rw [hz, mul_zero, sub_zero] at hs
  exact le_antisymm hb hs

theorem linked (a h u z : ℝ) (he : h = a)
    (h₁ : 0 ≤ u-z) (h₂ : u-z ≤ a-h) : z = u := by linarith

/-- Choosing zero at an inexact finite cell vertex. -/
theorem inactive (a u d K : ℝ) (hu : 0 ≤ u) (hb : u ≤ a)
    (hd : 0 < d) (hk : a/d ≤ K) :
    a-K*d ≤ 0 ∧ 0 ≤ u-0 ∧ u-0 ≤ a-0 := by
  exact ⟨sub_nonpos.mpr ((div_le_iff₀ hd).mp hk), by linarith, by linarith⟩

/-- The homogeneous bit transition on a current scale that might shrink. -/
theorem endpoint (A a u c : ℝ) (h : u = 0 ∨ u = A)
    (hc : 0 ≤ c) (ha : c ≤ a) (h₀ : c ≤ u) (h₁ : a-c ≤ A-u) :
    (u = 0 ∧ c = 0) ∨ (u = A ∧ c = a) := by
  rcases h with h|h
  · left
    exact ⟨h, by linarith⟩
  · right
    exact ⟨h, by linarith⟩

/-- Dividing a true expansion by its last coefficient keeps the inequalities. -/
theorem normalize (C q t u z : ℝ) (hz : 0 < z) (h : C*q*u ≤ t) :
    C*q*(u/z) ≤ t/z ∧ z/z = 1 := by
  rw [← mul_div_assoc, div_self hz.ne']
  exact ⟨div_le_div_of_nonneg_right h hz.le, rfl⟩

/-- Different admissible witnesses can certify different direct words. -/
theorem perWord {X Y : Type*} (a : X → ℝ) (b : X → Y → ℝ)
    (same : ∀ x y, 0 ≤ b x y → 0 ≤ a x)
    (cert : ∀ x, ∃ y, 0 ≤ b x y) : ∀ x, 0 ≤ a x := by
  intro x
  obtain ⟨y, hy⟩ := cert x
  exact same x y hy

/-- Nonnegativity survives transfer of the two contraction estimates. -/
theorem transfer (C H c d p e f : ℝ)
    (hh : 0 ≤ H) (hC : H+1 < C) (hc : 0 < c) (hd : 0 < d) (hp : 1 ≤ |p|)
    (he : (C-1)*|e| ≤ H*c) (hf : (C-1)*|f| ≤ H*d)
    (h : 0 ≤ d*p+f) : 0 < c*p+e := by
  have h₁ := mul_lt_mul_of_pos_right hC hc
  have h₂ := mul_lt_mul_of_pos_right hC hd
  have ha : 0 < C-1 := by linarith
  have e' : |e| < c := lt_of_mul_lt_mul_left (by linarith) ha.le
  have f' : |f| < d := lt_of_mul_lt_mul_left (by linarith) ha.le
  rcases le_total p 0 with hl|hr
  · rw [abs_of_nonpos hl] at hp
    linarith [le_abs_self f, mul_le_mul_of_nonneg_left hp hd.le]
  · rw [abs_of_nonneg hr] at hp
    linarith [neg_le_abs e, mul_le_mul_of_nonneg_left hp hc.le]

#print axioms active
#print axioms linked
#print axioms inactive
#print axioms endpoint
#print axioms normalize
#print axioms perWord
#print axioms transfer
end TerminalMixture
