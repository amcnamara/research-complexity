import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Row-constant inputs. The sublist on winning rows computes OR.
A second inclusion-exclusion identity gives the block normalization. -/

namespace Rows
open Finset

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]

theorem orDifference (h : Nonempty I) :
    (∑ S ∈ (univ : Finset I).powerset, (-1:ℝ)^S.card *
      (if S = ∅ then 0 else 1)) = -1 := by
  have hp := Fintype.card_pos_iff.mpr h
  have he := prod_one_add (f := fun _ : I => (-1:ℝ)) univ
  simp only [prod_const, add_neg_cancel, card_univ, zero_pow hp.ne'] at he
  calc
    _ = ∑ S ∈ (univ : Finset I).powerset,
        ((-1:ℝ)^S.card - if S = ∅ then 1 else 0) := by
      refine sum_congr rfl fun S _ => ?_
      by_cases t : S = ∅ <;> simp [t]
    _ = -1 := by rw [sum_sub_distrib, ← he]; simp

theorem cancel (f : Finset I → ℝ) (i : I)
    (same : ∀ S, f (insert i S) = f S) :
    ∑ S ∈ univ.powerset, (-1:ℝ)^S.card * f S = 0 := by
  rw [← insert_erase (mem_univ i), sum_powerset_insert (by simp),
    ← sum_add_distrib]
  refine sum_eq_zero fun S hs => ?_
  have hi : i ∉ S := fun hx => (mem_erase.mp (mem_powerset.mp hs hx)).1 rfl
  rw [card_insert_of_not_mem hi, same, pow_succ]
  ring

theorem touches (h : Nonempty I) (mask : J → Finset (I × I))
    (f : J → Finset I → ℝ) (c : J → ℝ)
    (locality : ∀ j i, i ∉ (mask j).image Prod.fst → ∀ S, f j (insert i S) = f j S)
    (identity : ∀ S, ∑ j, c j * f j S = if S = ∅ then 0 else 1) :
    ∃ j, (mask j).image Prod.fst = univ := by
  by_contra! miss
  have ht : ∀ j, ∑ S ∈ univ.powerset, (-1:ℝ)^S.card * f j S = 0 := by
    intro j
    have hsub : ¬ univ ⊆ (mask j).image Prod.fst :=
      fun hh => miss j (Subset.antisymm (subset_univ _) hh)
    obtain ⟨i, _, hi⟩ := not_subset.mp hsub
    exact cancel _ i (locality j i hi)
  have ha := orDifference h
  simp_rw [← identity, mul_sum] at ha
  rw [sum_comm] at ha
  have hz : (∑ j, ∑ S ∈ univ.powerset, (-1:ℝ)^S.card * (c j * f j S)) = 0 := by
    refine sum_eq_zero fun j _ => ?_
    calc
      _ = ∑ S ∈ univ.powerset, c j * ((-1:ℝ)^S.card * f j S) :=
        sum_congr rfl fun _ _ => by ring
      _ = 0 := by rw [← mul_sum, ht, mul_zero]
  rw [hz] at ha
  norm_num at ha

theorem size (M : Finset (I × I)) (i : I) (complete : ∀ j, (i,j) ∈ M)
    (allRows : M.image Prod.fst = univ) : 2 * Fintype.card I ≤ M.card + 1 := by
  let R := (univ : Finset I).image (fun j => (i,j))
  have hs : R ⊆ M := by
    intro x hx
    obtain ⟨j, _, rfl⟩ := mem_image.mp hx
    exact complete j
  have hr : R.card = Fintype.card I := by
    exact (card_image_of_injective _ (fun u v e => (Prod.mk.inj e).2)).trans card_univ
  have cover : univ.erase i ⊆ (M \ R).image Prod.fst := by
    intro v hv
    have ha : v ∈ M.image Prod.fst := by rw [allRows]; exact mem_univ _
    obtain ⟨x, hx, he⟩ := mem_image.mp ha
    refine mem_image.mpr ⟨x, mem_sdiff.mpr ⟨hx, ?_⟩, he⟩
    intro h
    obtain ⟨j, _, h⟩ := mem_image.mp h
    exact (mem_erase.mp hv).1 (he.symm.trans (congrArg Prod.fst h.symm))
  have hh := (card_le_card cover).trans card_image_le
  rw [card_sdiff hs, hr, card_erase_of_mem (mem_univ i), card_univ] at hh
  have hsm := card_le_card hs
  rw [hr] at hsm
  omega

theorem normalization (g : Finset I → ℝ)
    (required : ∀ S, g S = if S = univ then 1 else 0) :
    ∑ S ∈ univ.powerset, (-1:ℝ)^(S.card+1) * g S =
      (-1:ℝ)^(Fintype.card I+1) := by
  simp [required, mul_ite]

#print axioms orDifference
#print axioms cancel
#print axioms touches
#print axioms size
#print axioms normalization

end Rows
