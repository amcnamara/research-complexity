import Mathlib.Data.Nat.Find
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- All probabilities here are counts over a common finite population.
   A change in the output requires a change in some coordinate. -/
namespace TallyGap
open Finset

theorem oneStep {α : Type*} [DecidableEq α] {M b : ℕ}
    (before after : Finset α) (change : ℕ → Finset α)
    (cover : ∀ x ∈ after, x ∈ before ∨ ∃ j < M, x ∈ change j)
    (marginal : ∀ j < M, (change j).card ≤ b) :
    after.card ≤ before.card + M*b := by
  have sub : after ⊆ before ∪ (range M).biUnion change := by
    intro x hx
    rw [mem_union, mem_biUnion]
    simpa only [mem_range] using cover x hx
  apply (card_le_card sub).trans
  apply (card_union_le _ _).trans
  apply Nat.add_le_add_left
  simpa only [card_range] using card_biUnion_le_card_mul (range M) change b
    (fun j hj => marginal j (mem_range.mp hj))

-- No monotonicity or independence hypothesis.
theorem crosses {P n b : ℕ} (v : ℕ → ℕ) (small : 3*b < P)
    (zero : v 0 = 0) (last : v n = P)
    (step : ∀ i < n, v (i+1) ≤ v i + b) :
    ∃ i, 0 < i ∧ i < n ∧ P < 3*v i ∧ 3*v i < 2*P := by
  have rises : ∃ i, P < 3*v i := ⟨n, by omega⟩
  have hit := Nat.find_spec rises
  have le := Nat.find_min' rises (m := n) (by omega)
  cases eq : Nat.find rises with
  | zero => rw [eq] at hit; omega
  | succ j =>
    rw [eq] at hit le
    have prev : ¬ P < 3*v j := Nat.find_min rises (by omega : j < Nat.find rises)
    have inc := step j (by omega)
    refine ⟨j+1, by omega, ?_, hit, by omega⟩
    by_contra h
    have top : j+1 = n := by omega
    rw [top] at inc
    omega

theorem coupled {α : Type*} [DecidableEq α] {M n b P : ℕ}
    (passes : ℕ → Finset α) (change : ℕ → ℕ → Finset α)
    (zero : (passes 0).card = 0) (last : (passes n).card = P)
    (fine : 3*(M*b) < P)
    (cover : ∀ i < n, ∀ x ∈ passes (i+1), x ∈ passes i ∨ ∃ j < M, x ∈ change i j)
    (marginal : ∀ i < n, ∀ j < M, (change i j).card ≤ b) :
    ∃ i, 0 < i ∧ i < n ∧ P < 3*(passes i).card ∧ 3*(passes i).card < 2*P :=
  crosses (fun i => (passes i).card) fine zero last
    (fun i hi => oneStep _ _ (change i) (cover i hi) (marginal i hi))

#print axioms oneStep
#print axioms crosses
#print axioms coupled
end TallyGap
