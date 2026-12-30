import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ResidualFlags

def bit (u : Bool) : ℤ := if u then 1 else 0

def penalty (u s w : Bool) : ℤ :=
  bit u * bit s + bit w - 2 * bit u * bit w

/-- The inequality imposing a common left bit on both active branches. -/
theorem gate (u s w : Bool) (hle : bit w ≤ bit s) :
    0 ≤ penalty u s w ∧ (penalty u s w = 0 ↔ (s = true → u = w)) := by
  revert hle
  cases u <;> cases s <;> cases w <;> decide

/-- A single linear correction works separately for every label.
Only the mixed difference needs a common coefficient. -/
theorem price (a b c d : ℝ) (q : ℝ) (hq : d - c - b + a = q)
    (x t : Bool) :
    (if t then (if x then d else c) else (if x then b else a)) =
      a * (if t then 0 else 1) + c * (if t then 1 else 0) +
      (b - a) * (if x then 1 else 0) +
      q * (if t then 1 else 0) * (if x then 1 else 0) := by
  cases x <;> cases t <;> simp
  linarith

/-- The remaining right marginal is common once all mass with either tag
has a prescribed right pattern. -/
theorem remainder (a b a₀ a₁ b₀ b₁ : ℝ)
    (same : a+a₀+a₁ = b+b₀+b₁) (tag₀ : a₀ = b₀) (tag₁ : a₁ = b₁) :
    a = b := by
  linarith

/-- Substitution through the same residual factors for every column. -/
theorem restore {I J V : Type*} [Fintype I] [Fintype J]
    (L : I → V → ℝ) (U : J → V → ℝ)
    (a : I → ℝ) (b : J → ℝ) (w : I → J → ℝ) (f : V → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ j, 0 ≤ b j) (hw : ∀ i j, 0 ≤ w i j)
    (paid : ∀ i v, L i v = ∑ j, w i j * U j v)
    (old : ∀ v, f v = (∑ i, a i * L i v) + ∑ j, b j * U j v) :
    ∃ c : J → ℝ, (∀ j, 0 ≤ c j) ∧ ∀ v, f v = ∑ j, c j * U j v := by
  refine ⟨fun j => (∑ i, a i * w i j) + b j, ?_, ?_⟩
  · exact fun j => add_nonneg (Finset.sum_nonneg fun i _ =>
      mul_nonneg (ha i) (hw i j)) (hb j)
  · intro v
    rw [old]
    simp only [paid, Finset.mul_sum, add_mul, Finset.sum_add_distrib,
      Finset.sum_mul, mul_assoc]
    rw [Finset.sum_comm (f := fun i j => a i * (w i j * U j v))]

#print axioms gate
#print axioms price
#print axioms remainder
#print axioms restore
end ResidualFlags
