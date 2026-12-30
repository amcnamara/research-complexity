import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset

/- A signed extraction certificate for the family of partial derivatives.
   miss i j indexes positions skipped as records by order j in test i. -/
namespace RankCuts
open Finset
noncomputable section

variable {X I V : Type} [Fintype X] [DecidableEq X] [DecidableEq I]

theorem sieve (M : Finset X) :
    (∑ S ∈ (univ : Finset X).powerset,
       (-1 : ℝ) ^ S.card * (if S ⊆ M then (1 : ℝ) else 0)) =
       if M = ∅ then 1 else 0 := by
  simp only [mul_ite, mul_one, mul_zero, ← sum_filter]
  have hp : ((univ : Finset X).powerset.filter (fun S => S ⊆ M)) = M.powerset := by
    ext S
    simp
  rw [hp]
  have h := prod_one_add (f := fun _ : X => (-1 : ℝ)) M
  simp only [prod_const, add_neg_cancel] at h
  rw [← h]
  by_cases hm : M = ∅
  · simp [hm]
  · simp [hm, zero_pow (card_ne_zero.mpr (nonempty_iff_ne_empty.mpr hm))]

variable (H : I → V → ℝ) (z bonus : I → Finset X → V) (miss : I → I → Finset X)
  (diagonal : ∀ i j, miss i j = ∅ ↔ i = j)
  (test : ∀ i j S, H j (bonus i S) - H j (z i S) =
    if S ⊆ miss i j then 1 else 0)

include diagonal test in
theorem extract (i j : I) :
    (∑ S ∈ (univ : Finset X).powerset, (-1 : ℝ) ^ S.card *
       (H j (bonus i S) - H j (z i S))) = if i = j then 1 else 0 := by
  simp only [test, sieve, diagonal]

include diagonal test in
theorem independent [Fintype I] (c : I → ℝ)
    (vanish : ∀ v, ∑ j, c j * H j v = 0) (i : I) : c i = 0 := by
  calc
    c i = ∑ j, c j * (if i = j then 1 else 0) := by simp
    _ = ∑ j, c j * (∑ S ∈ (univ : Finset X).powerset, (-1 : ℝ) ^ S.card *
       (H j (bonus i S) - H j (z i S))) := by
         simp only [extract H z bonus miss diagonal test]
    _ = 0 := by
      simp only [mul_sum]
      rw [sum_comm]
      apply sum_eq_zero
      intro S _
      simp only [mul_left_comm (c _) ((-1 : ℝ) ^ S.card), ← mul_sum, mul_sub,
        sum_sub_distrib, vanish, sub_self, mul_zero]

include diagonal test in
theorem record_bound [Fintype I] (g : ℕ) (code : I → Fin g → Fin 3)
    (same : ∀ i j, code i = code j → H i = H j) :
    Fintype.card I ≤ 3 ^ g := by
  have hinj : Function.Injective code := by
    intro i j hij
    have h := extract H z bonus miss diagonal test i j
    rw [← same i j hij, extract H z bonus miss diagonal test i i, if_pos rfl] at h
    by_contra ne
    rw [if_neg ne] at h
    exact one_ne_zero h
  simpa using Fintype.card_le_of_injective code hinj

#print axioms sieve
#print axioms extract
#print axioms independent
#print axioms record_bound
end
end RankCuts
