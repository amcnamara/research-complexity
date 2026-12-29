import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! Transfer of the nonzero event from counts with few distinct values. -/
namespace Variation
open Finset
open scoped Classical
noncomputable section

def residual (V : Finset ℕ) (z : ℕ) : ℝ := ∏ v ∈ V, (1 - (z:ℝ) / v)^2
def low (V : Finset ℕ) (z : ℕ) : ℝ := 1 - residual V z
def high (V : Finset ℕ) (z : ℕ) : ℝ := 1 + (z - (1:ℝ))*residual V z
def hit (z : ℕ) : ℝ := if z = 0 then 0 else 1

theorem bounds (V : Finset ℕ) (z : ℕ) : low V z ≤ hit z ∧ hit z ≤ high V z := by
  by_cases hz : z = 0
  · simp [low, high, hit, residual, hz]
  have pos : 1 ≤ (z:ℝ) := by exact_mod_cast (Nat.one_le_iff_ne_zero.mpr hz)
  have h : 0 ≤ residual V z := prod_nonneg fun _ _ => sq_nonneg _
  simp only [low, high, hit, if_neg hz]
  exact ⟨sub_le_self _ h, le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr pos) h)⟩

theorem exactAt (V : Finset ℕ) (z : ℕ) (h : z = 0 ∨ z ∈ V) :
    low V z = hit z ∧ hit z = high V z := by
  by_cases hz : z = 0
  · simp [low, high, hit, residual, hz]
  have z0 : (z:ℝ) ≠ 0 := by exact_mod_cast hz
  have eq : residual V z = 0 := prod_eq_zero (h.resolve_left hz) (by simp [div_self z0])
  simp [low, high, hit, hz, eq]

variable {X Y : Type} [Fintype X] [Fintype Y]
theorem transfer (V : Finset ℕ) (x : X → ℕ) (y : Y → ℕ)
    (p : X → ℝ) (q : Y → ℝ) (pos : ∀ j, 0 ≤ q j)
    (red : ∀ i, x i = 0 ∨ x i ∈ V)
    (L : (∑ i, p i * low V (x i)) = ∑ j, q j * low V (y j))
    (U : (∑ i, p i * high V (x i)) = ∑ j, q j * high V (y j)) :
    (∑ i, p i * hit (x i)) = ∑ j, q j * hit (y j) := by
  have a (i : X) := (exactAt V (x i) (red i)).1
  have b (i : X) := (exactAt V (x i) (red i)).2.symm
  simp_rw [a] at L
  simp_rw [b] at U
  apply le_antisymm
  · rw [L]
    exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (bounds V (y j)).1 (pos j)
  rw [U]
  exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (bounds V (y j)).2 (pos j)

theorem charge (C D M n γ : ℝ) (c : 0 < C) (num : n * C ≤ M)
    (reg : γ * M ≤ 4 * D * C + M / 3) (gap : 1/3 ≤ γ) :
    n * (γ - 1/3) ≤ 4*D := by
  apply le_of_mul_le_mul_right _ c
  linarith only [reg, mul_le_mul_of_nonneg_right num (sub_nonneg.mpr gap)]

#print axioms bounds
#print axioms exactAt
#print axioms transfer
#print axioms charge
end
end Variation
