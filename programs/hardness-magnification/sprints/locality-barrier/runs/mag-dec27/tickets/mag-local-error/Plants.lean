import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The uniform-prefix comparison used after parity simulation. -/
namespace ManyPlants
open Finset
variable {I : Type} [DecidableEq I]

def delta (f : Finset I → ℝ) (T : Finset I) : ℝ :=
  ∑ U ∈ T.powerset, (-1 : ℝ) ^ U.card * f U

/-- A prefix test cancels whenever at least one planted position is unseen. -/
theorem cancel (f : Finset I → ℝ) (S T : Finset I)
    (locality : ∀ U V, U ∩ S = V ∩ S → f U = f V)
    (miss : ¬ T ⊆ S) : delta f T = 0 := by
  obtain ⟨i, hi, out⟩ := not_subset.mp miss
  unfold delta
  rw [← insert_erase hi, sum_powerset_insert (not_mem_erase i T), ← sum_add_distrib]
  refine sum_eq_zero fun U hu => ?_
  have n : i ∉ U := not_mem_mono (mem_powerset.mp hu) (not_mem_erase i T)
  have eq : insert i U ∩ S = U ∩ S := by
    ext j
    by_cases h : j = i
    · subst j
      simp [out]
    · simp [h]
  rw [card_insert_of_not_mem n, pow_succ, locality _ _ eq]
  simp

/-- Summation over all plant locations. Divide by the total number of
t-sets for the expectation in the uniform-prefix step. -/
theorem prefix_bound (f : Finset I → ℝ) (B S : Finset I) (t : ℕ)
    (sub : S ⊆ B) (bd : ∀ U, |f U| ≤ 1)
    (locality : ∀ U V, U ∩ S = V ∩ S → f U = f V) :
    |∑ T ∈ powersetCard t B, delta f T| ≤ (S.card.choose t : ℝ) * 2^t := by
  have incl : powersetCard t S ⊆ powersetCard t B := by
    intro T ht
    exact mem_powersetCard.mpr ⟨(mem_powersetCard.mp ht).1.trans sub, (mem_powersetCard.mp ht).2⟩
  rw [← sum_subset incl (fun T ht hn => cancel f S T locality
    (fun h => hn (mem_powersetCard.mpr ⟨h, (mem_powersetCard.mp ht).2⟩)))]
  calc
    _ ≤ ∑ T ∈ powersetCard t S, |delta f T| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _T ∈ powersetCard t S, (2 : ℝ)^t := by
      refine sum_le_sum fun T ht => ?_
      unfold delta
      refine (abs_sum_le_sum_abs _ _).trans ?_
      calc
        _ ≤ ∑ _U ∈ T.powerset, (1 : ℝ) := by
          refine sum_le_sum fun U _ => ?_
          simpa [abs_mul] using bd U
        _ = _ := by simp [card_powerset, (mem_powersetCard.mp ht).2]
    _ = _ := by simp [card_powersetCard]

/-- The score at the empty subset is paid for either by the alternating
sum or by the allowed error on other layers. The value for U is the
average score for its layer, not the score on a particular switch input. -/
theorem transfer (T : Finset I) (score : Finset I → ℝ) (cost err : ℝ)
    (base : 1 ≤ score ∅) (small : ∀ U ∈ T.powerset, U ≠ ∅ → |score U| ≤ err)
    (bound : |delta score T| ≤ cost) :
    1 ≤ cost + ((2 : ℝ)^T.card - 1) * err := by
  let g := fun U : Finset I => (-1 : ℝ)^U.card * score U
  have empty : (∅ : Finset I) ∈ T.powerset := mem_powerset.mpr (empty_subset _)
  have split : delta score T = score ∅ + ∑ U ∈ T.powerset.erase ∅, g U := by
    unfold delta
    rw [← add_sum_erase _ _ empty]
    simp [g]
  have low : -((2 : ℝ)^T.card - 1) * err ≤ ∑ U ∈ T.powerset.erase ∅, g U := by
    calc
      _ = ∑ _U ∈ T.powerset.erase ∅, -err := by
        rw [sum_const, nsmul_eq_mul, card_erase_of_mem empty, Nat.cast_sub (card_pos.mpr ⟨_,empty⟩)]
        simp [card_powerset, neg_sub]
        ring
      _ ≤ _ := by
        refine sum_le_sum fun U hu => neg_le_of_abs_le ?_
        obtain ⟨ne, mem⟩ := mem_erase.mp hu
        simpa [g, abs_mul] using small U mem ne
  rw [split] at bound
  linarith [le_of_abs_le bound]

end ManyPlants
#print axioms ManyPlants.cancel
#print axioms ManyPlants.prefix_bound
#print axioms ManyPlants.transfer
