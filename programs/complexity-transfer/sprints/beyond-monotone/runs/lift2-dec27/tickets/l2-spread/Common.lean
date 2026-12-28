import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Int

namespace Common
open Finset

/-- Apply the marker interchange separately at each tested group. -/
theorem exchange {α : Type} (Ω : Finset α) (flip : α → α)
    (rev : Function.Involutive flip) (inside : ∀ x ∈ Ω, flip x ∈ Ω)
    (active sweep : α → ℤ) (eq : ∀ x ∈ Ω, active x = sweep (flip x)) :
    ∑ x ∈ Ω, active x = ∑ x ∈ Ω, sweep x := by
  apply sum_bij (fun x _ => flip x)
  · exact inside
  · exact fun _ _ _ _ h => rev.injective h
  · exact fun x hx => ⟨flip x, inside x hx, rev x⟩
  · exact eq

/-- A state includes the surviving groups, fixed exterior and fixed scores.
The integer potential has been scaled by a common probability denominator. -/
theorem prune {α : Type} (n w : α → ℕ) (pot : α → ℤ) (ok : α → Prop)
    (t W : ℤ) (pos : 0 < t) (bound : ∀ x, pot x ≤ t * w x)
    (step : ∀ x, ¬ok x → ∃ y, n y < n x ∧ pot x ≤ pot y)
    (a : α) (start : t*W ≤ 4*pot a) :
    ∃ x, ok x ∧ W ≤ 4*(w x : ℤ) := by
  have reach (m : ℕ) (x : α) (size : n x ≤ m) (h : t*W ≤ 4*pot x) :
      ∃ y, ok y ∧ W ≤ 4*(w y : ℤ) := by
    induction m generalizing x with
    | zero =>
      have good : ok x := by
        by_contra bad
        obtain ⟨y, small, _⟩ := step x bad
        omega
      refine ⟨x, good, ?_⟩
      apply le_of_mul_le_mul_left _ pos
      rw [mul_left_comm]
      exact h.trans (mul_le_mul_of_nonneg_left (bound x) (by decide))
    | succ m ih =>
      by_cases good : ok x
      · refine ⟨x, good, ?_⟩
        apply le_of_mul_le_mul_left _ pos
        rw [mul_left_comm]
        exact h.trans (mul_le_mul_of_nonneg_left (bound x) (by decide))
      · obtain ⟨y, small, inc⟩ := step x good
        exact ih y (by omega) (by omega)
  exact reach (n a) a le_rfl start

/-- For each group, mass of correct predictions made without examining
that group is bounded by the mass allowed with all other groups known. -/
theorem skipped (A : Finset ℕ) (w miss : ℕ → ℕ)
    (hit unseen price : ℕ)
    (each : ∀ j ∈ A, miss j ≤ price)
    (paths : unseen * hit ≤ ∑ j ∈ A, w j * miss j) :
    unseen * hit ≤ (∑ j ∈ A, w j) * price := by
  rw [sum_mul]
  exact paths.trans (sum_le_sum (fun j hj => Nat.mul_le_mul_left _ (each j hj)))

#print axioms exchange
#print axioms prune
#print axioms skipped
end Common
