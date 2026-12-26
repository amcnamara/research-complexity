import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.SDiff
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Cutoff

variable {V : Type*} [DecidableEq V]

/-- If each erased coordinate costs at most b, erasing d of them costs at most db.
Only the subcube below X is relevant. -/
theorem telescope (k : Finset V → ℕ) (X R : Finset V) (b : ℕ)
    (step : ∀ i ∈ R, ∀ Y ⊆ X, k (Y.erase i) ≤ k Y + b) :
    k (X \ R) ≤ k X + R.card * b := by
  induction R using Finset.induction_on with
  | empty => simp
  | @insert i S ne ih =>
    have old := ih (fun j hj => step j (Finset.mem_insert_of_mem hj))
    have new := step i (Finset.mem_insert_self i S) (X \ S) Finset.sdiff_subset
    rw [Finset.sdiff_insert, Finset.card_insert_of_not_mem ne, Nat.add_mul, Nat.one_mul]
    omega

/-- All but fewer than d of the positions must allow a large individual jump. -/
theorem few_smooth (k : Finset V → ℕ) (X E : Finset V) (d b : ℕ)
    (gap : ∀ R ⊆ X, R.card = d → k X + d*b < k (X \ R))
    (inside : E ⊆ X)
    (step : ∀ i ∈ E, ∀ Y ⊆ X, k (Y.erase i) ≤ k Y + b) : E.card < d := by
  by_contra! big
  obtain ⟨R, hr⟩ := Finset.powersetCard_nonempty.mpr big
  obtain ⟨le, eq⟩ := Finset.mem_powersetCard.mp hr
  have small := telescope k X R b (fun i hi => step i (le hi))
  rw [eq] at small
  exact (Nat.not_le.mpr (gap R (le.trans inside) eq)) small

/-- At the first diagonal the incidence budget fixes a strict endpoint loss. -/
theorem deficit {α : Type*} (A : Finset α) (s w : α → ℕ)
    (e M c start finish : ℕ) (limit : ∀ i ∈ A, s i ≤ c)
    (mass : ∑ i ∈ A, s i * w i = e * M)
    (balance : finish + ∑ i ∈ A, w i = start + M) :
    c * finish + e * M ≤ c * (start + M) := by
  have h : ∑ i ∈ A, s i * w i ≤ ∑ i ∈ A, c * w i :=
    Finset.sum_le_sum (fun i hi => Nat.mul_le_mul_right (w i) (limit i hi))
  rw [mass, ← Finset.mul_sum] at h
  rw [← balance, Nat.mul_add]
  exact Nat.add_le_add_left h _

#print axioms telescope
#print axioms few_smooth
#print axioms deficit
end Cutoff
