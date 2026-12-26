import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.Rat
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! Realize inclusion moments on Boolean atoms, including zero on forbidden
upward-closed families. The atoms are indexed by the set of bits that are one. -/
namespace UnaryDiagonal
open Finset
variable {ι : Type*} [DecidableEq ι]

def atom (U : Finset ι) (m : Finset ι → ℚ) (R : Finset ι) : ℚ :=
  ∑ T ∈ U.powerset, if R ⊆ T then (-1 : ℚ) ^ (T \ R).card * m T else 0

theorem forbidden (U R : Finset ι) (m : Finset ι → ℚ)
    (h : ∀ T ⊆ U, R ⊆ T → m T = 0) : atom U m R = 0 := by
  apply sum_eq_zero
  intro T ht
  split
  · rename_i hr
    rw [h T (mem_powerset.mp ht) hr, mul_zero]
  · rfl

theorem interval (U A T : Finset ι) (ht : T ⊆ U) (ha : A ⊆ T) :
    (∑ R ∈ U.powerset with A ⊆ R, if R ⊆ T then (-1 : ℚ) ^ (T \ R).card else 0)
      = if T = A then 1 else 0 := by
  rw [← sum_filter]
  calc
    _ = ∑ B ∈ (T \ A).powerset, (-1 : ℚ) ^ B.card := by
      refine sum_bij' (fun R _ => T \ R) (fun B _ => T \ B) ?_ ?_ ?_ ?_ ?_
      · intro R hr
        exact mem_powerset.mpr (sdiff_subset_sdiff (Subset.refl T)
          (mem_filter.mp (mem_filter.mp hr).1).2)
      · intro B hb
        have hb' := mem_powerset.mp hb
        have hA : A ⊆ T \ B := fun i hi =>
          mem_sdiff.mpr ⟨ha hi, fun h => (mem_sdiff.mp (hb' h)).2 hi⟩
        exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_powerset.mpr
          (sdiff_subset.trans ht), hA⟩, sdiff_subset⟩
      · intro R hr
        exact Finset.sdiff_sdiff_eq_self (mem_filter.mp hr).2
      · intro B hb
        exact Finset.sdiff_sdiff_eq_self ((mem_powerset.mp hb).trans sdiff_subset)
      · intro R _
        rfl
    _ = ∏ _i ∈ T \ A, ((1 : ℚ) - 1) := by
      simpa only [prod_const_one, mul_one] using
        (prod_sub (fun _ : ι => (1 : ℚ)) (fun _ => 1) (T \ A)).symm
    _ = _ := by
      split
      · rename_i e
        simp [e]
      · rename_i ne
        have hne : (T \ A).card ≠ 0 := by
          intro h
          exact ne (Subset.antisymm (sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp h)) ha)
        rw [prod_const, sub_self, zero_pow hne]

theorem inclusion (U A : Finset ι) (m : Finset ι → ℚ) (ha : A ⊆ U) :
    (∑ R ∈ U.powerset with A ⊆ R, atom U m R) = m A := by
  unfold atom
  rw [sum_comm]
  calc
    _ = ∑ T ∈ U.powerset, if T = A then m A else 0 := by
      apply sum_congr rfl
      intro T ht
      by_cases sub : A ⊆ T
      · have distribute (P : Prop) [Decidable P] (x y : ℚ) :
            (if P then x*y else 0) = (if P then x else 0)*y := by
          split <;> simp
        simp_rw [distribute, ← sum_mul]
        rw [interval U A T (mem_powerset.mp ht) sub]
        split
        · rename_i he
          simp [he]
        · exact zero_mul _
      · rw [if_neg (show T ≠ A by intro h; exact sub (h ▸ Subset.rfl))]
        apply sum_eq_zero
        intro R hr
        exact if_neg (fun h => sub ((mem_filter.mp hr).2.trans h))
    _ = _ := by simp [ha]

theorem massOne (U : Finset ι) (m : Finset ι → ℚ) (h : m ∅ = 1) :
    (∑ R ∈ U.powerset, atom U m R) = 1 := by
  simpa [h] using inclusion U ∅ m (empty_subset _)

#print axioms interval
#print axioms inclusion
#print axioms massOne
#print axioms forbidden
end UnaryDiagonal
