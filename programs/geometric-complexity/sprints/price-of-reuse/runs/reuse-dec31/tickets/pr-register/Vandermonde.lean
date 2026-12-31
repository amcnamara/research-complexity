import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact payment identities for a positive matrix with a right inverse.
The perturbed columns use one direction in its kernel for every component. -/
namespace RegisterVandermonde
open Finset

variable {I Y : Type*} [Fintype I] [Fintype Y] [DecidableEq Y]

def signal (L : I → Y → ℝ) (f : Y → ℝ) (u : I → ℝ) (i : I) : ℝ :=
  (∑ j, L i j * f j) + u i

/-- A gated direct reading is paid on the positive slots alone. -/
theorem direct (M : I → ℝ) (L : I → Y → ℝ) (f : Y → ℝ) (u : I → ℝ) (p : Y) (J : ℝ)
    (hsum : ∑ i, M i = 1)
    (hinv : ∀ j, ∑ i, M i * L i j = if j = p then 1 else 0)
    (hker : ∑ i, M i * u i = 0) :
    (∑ i, M i * (J + signal L f u i)) = J + f p := by
  unfold signal
  simp_rw [mul_add, sum_add_distrib]
  rw [← sum_mul, hsum, one_mul, hker, add_zero]
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [← sum_mul, hinv]
  simp

/-- On another starting mask the two signs pay just the anchor mismatch. -/
theorem balanced (M u : I → ℝ) (J : ℝ) (hsum : ∑ i, M i = 1) :
    (∑ i, (M i/2*(J+u i) + M i/2*(J-u i))) = J := by
  have h (i : I) : M i/2*(J+u i) + M i/2*(J-u i) = M i * J := by ring
  simp_rw [h, ← sum_mul, hsum, one_mul]

omit [Fintype Y] [DecidableEq Y] in
/-- Separation of signal and noise, followed by injectivity of their
concatenated coordinates, rules out common erasures. -/
theorem preserve {B : Type*} [Fintype B] (x : B → ℝ)
    (L : I → Y → ℝ) (noise : I → B → ℝ) (c : I → ℝ)
    (trans : ∀ a : ℝ, ∀ f : I → ℝ,
      (∀ b, a * x b + ∑ i, f i * noise i b = 0) →
      a = 0 ∧ ∀ b, ∑ i, f i * noise i b = 0)
    (joint : ∀ f : I → ℝ, (∀ j, ∑ i, f i * L i j = 0) →
      (∀ b, ∑ i, f i * noise i b = 0) → ∀ i, f i = 0)
    (j₀ : Y)
    (hz : ∀ j b, ∑ i, c i * (L i j * x b + noise i b) = 0) :
    ∀ i, c i = 0 := by
  have h (j : Y) : (∑ i, c i * L i j) = 0 ∧
      ∀ b, ∑ i, c i * noise i b = 0 := by
    apply trans
    intro b
    rw [sum_mul, ← sum_add_distrib]
    simp_rw [mul_assoc, ← mul_add]
    exact hz j b
  exact joint c (fun j => (h j).1) (h j₀).2

/-- Stacked readings keep every paid positive position at full scale. -/
theorem full_weight (w s : ℝ) (hw : 0 < w) (h : (1-s)*w = 0) : s = 1 := by
  rcases mul_eq_zero.mp h with he|he
  · linarith
  · exact (ne_of_gt hw he).elim

#print axioms direct
#print axioms balanced
#print axioms preserve
#print axioms full_weight
end RegisterVandermonde
