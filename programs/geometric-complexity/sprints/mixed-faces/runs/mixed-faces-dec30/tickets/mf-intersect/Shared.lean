import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset Module
namespace FiberShared

variable {K E ι : Type*} [Field K] [AddCommGroup E] [Module K E]
    [FiniteDimensional K E]

/-- Intersect inside the actual common space. Ascending from the empty
family charges at most the sum of the individual codimensions. -/
theorem intersection (C : Submodule K E) (V : ι → Submodule K E) (s : Finset ι) :
    (∑ j ∈ s, finrank K ↥(C ⊓ V j)) + finrank K C ≤
      s.card * finrank K C + finrank K ↥(C ⊓ s.inf V) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp
    exact Submodule.finrank_mono (le_inf le_rfl le_top)
  | @insert i s hi ih =>
    rw [sum_insert hi, card_insert_of_not_mem hi, Nat.add_mul, Nat.one_mul, inf_insert]
    let U := C ⊓ V i
    let W := C ⊓ s.inf V
    have h := Submodule.finrank_sup_add_finrank_inf_eq U W
    have h' : U ⊔ W ≤ C := sup_le inf_le_left inf_le_left
    have mono := Submodule.finrank_mono h'
    have eq : U ⊓ W = C ⊓ (V i ⊓ s.inf V) := by
      dsimp [U, W]
      rw [inf_inf_inf_comm, inf_idem]
    rw [eq] at h
    dsimp [U, W] at h mono
    omega

/-- Rank compatibility for many column sets in the same test. H bounds
the number of chosen slots, L counts the others used by each set. -/
theorem shared (C : Submodule K E) (V P : ι → Submodule K E) (s : Finset ι)
    (H : ℕ) (L : ι → ℕ) (hs : s.Nonempty) (hc : finrank K C ≤ H)
    (hp : ∀ j ∈ s, finrank K (P j) ≤ L j)
    (read : ∀ j ∈ s, V j ≤ C ⊔ P j) :
    (∑ j ∈ s, finrank K (V j)) ≤
       (∑ j ∈ s, L j) + (s.card - 1)*H + finrank K ↥(s.inf V) := by
  have each : ∀ j ∈ s, finrank K (V j) ≤ L j + finrank K ↥(C ⊓ V j) := by
    intro j hj
    have mono := Submodule.finrank_mono (sup_le (le_sup_left : C ≤ C ⊔ P j) (read j hj))
    have e := Submodule.finrank_sup_add_finrank_inf_eq C (V j)
    have f := Submodule.finrank_sup_add_finrank_inf_eq C (P j)
    have pr := hp j hj
    omega
  have total := sum_le_sum each
  rw [sum_add_distrib] at total
  have base := intersection C V s
  have final := Submodule.finrank_mono (inf_le_right : C ⊓ s.inf V ≤ s.inf V)
  have an := Nat.mul_le_mul_left (s.card - 1) hc
  have eq : (s.card - 1)*finrank K C + finrank K C = s.card * finrank K C := by
    rw [← Nat.succ_mul, show (s.card - 1).succ = s.card by have := card_pos.mpr hs; omega]
  omega

#print axioms FiberShared.shared
end FiberShared
