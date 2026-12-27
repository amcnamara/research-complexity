import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Translate a list by one end of a diameter. For each retained set, group
survivors by their restriction to the diameter. Within each group a difference
from any survivor is a kernel support contained in the retained set. -/

namespace LeadingReview

open Finset
variable {I : Type} [DecidableEq I]

def change (A B : Finset I) := (A \ B) ∪ (B \ A)

theorem outside (X D : Finset I) (h₀ : X.card ≤ D.card)
    (h₁ : (change X D).card ≤ D.card) : 2 * (X \ D).card ≤ D.card := by
  have h : Disjoint (X \ D) (D \ X) :=
    Finset.disjoint_left.mpr fun _ hx hy => (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).1
  rw [change, card_union_of_disjoint h] at h₁
  have a := card_sdiff_add_card_inter X D
  have b := card_sdiff_add_card_inter D X
  rw [inter_comm D X] at b
  omega

theorem survivors (L K : Finset (Finset I)) (D S : Finset I)
    (kernel : ∀ A ∈ L, ∀ B ∈ L, change A B ∈ K) :
    (L.filter fun X => X \ D ⊆ S).card ≤
      2 ^ D.card * (K.filter fun X => X ⊆ S).card := by
  classical
  let U := L.filter fun X => X \ D ⊆ S
  let rep := fun J : Finset I =>
    if h : ∃ X ∈ U, X ∩ D = J then h.choose else ∅
  have spec (X) (hx : X ∈ U) :
      rep (X ∩ D) ∈ U ∧ rep (X ∩ D) ∩ D = X ∩ D := by
    have h : ∃ Y ∈ U, Y ∩ D = X ∩ D := ⟨X, hx, rfl⟩
    unfold rep
    rw [dif_pos h]
    exact h.choose_spec
  rw [← card_powerset, ← card_product]
  apply card_le_card_of_injOn (fun X => (X ∩ D, change X (rep (X ∩ D))))
  · intro X hx
    obtain ⟨hy, he⟩ := spec X hx
    obtain ⟨hX, sx⟩ := mem_filter.mp hx
    obtain ⟨hY, sy⟩ := mem_filter.mp hy
    refine mem_product.mpr ⟨mem_powerset.mpr inter_subset_right,
      mem_filter.mpr ⟨kernel _ hX _ hY, ?_⟩⟩
    intro i hi
    rcases mem_union.mp hi with h | h
    · obtain ⟨h1, h2⟩ := mem_sdiff.mp h
      refine sx (mem_sdiff.mpr ⟨h1, fun hd => h2 ?_⟩)
      exact (mem_inter.mp (he.symm ▸ (mem_inter.mpr ⟨h1, hd⟩) :
        i ∈ rep (X ∩ D) ∩ D)).1
    · obtain ⟨h1, h2⟩ := mem_sdiff.mp h
      refine sy (mem_sdiff.mpr ⟨h1, fun hd => h2 ?_⟩)
      have hh : i ∈ rep (X ∩ D) ∩ D := mem_inter.mpr ⟨h1, hd⟩
      rw [he] at hh
      exact (mem_inter.mp hh).1
  · intro X _ Y _ eq
    obtain ⟨e, h⟩ := Prod.mk.inj eq
    rw [e] at h
    ext i
    have mem := Finset.ext_iff.mp h i
    by_cases hi : i ∈ rep (Y ∩ D)
    · apply not_iff_not.mp
      simpa [change, hi] using mem
    · simpa [change, hi] using mem

private theorem swap_sum (L pool : Finset (Finset I)) (w : Finset I → ℝ)
    (r : Finset I → Finset I) :
    ∑ X ∈ L, ∑ S ∈ pool with r X ⊆ S, w S =
      ∑ S ∈ pool, ((L.filter fun X => r X ⊆ S).card : ℝ) * w S := by
  simp_rw [Finset.sum_filter]
  rw [Finset.sum_comm]
  refine sum_congr rfl fun S _ => ?_
  rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]

theorem average_bound (L K pool : Finset (Finset I)) (D : Finset I)
    (w : Finset I → ℝ) (hw : ∀ S ∈ pool, 0 ≤ w S)
    (kernel : ∀ A ∈ L, ∀ B ∈ L, change A B ∈ K)
    (radius : ∀ X ∈ L, X.card ≤ D.card ∧ (change X D).card ≤ D.card)
    (p : ℝ) (survival : ∀ X : Finset I, 2 * X.card ≤ D.card →
      p ≤ ∑ S ∈ pool with X ⊆ S, w S) :
    L.card * p ≤ (2 : ℝ) ^ D.card * ∑ X ∈ K, ∑ S ∈ pool with X ⊆ S, w S := by
  calc
    _ = ∑ _X ∈ L, p := by simp
    _ ≤ ∑ X ∈ L, ∑ S ∈ pool with X \ D ⊆ S, w S :=
      sum_le_sum fun X hx => survival _ (outside X D (radius X hx).1 (radius X hx).2)
    _ ≤ _ := by
      rw [swap_sum L pool w (fun X => X \ D), swap_sum K pool w (fun X => X),
        Finset.mul_sum]
      refine sum_le_sum fun S hS => ?_
      rw [← mul_assoc]
      apply mul_le_mul_of_nonneg_right _ (hw S hS)
      change _ ≤ (2 : ℝ) ^ D.card * ((K.filter fun X => X ⊆ S).card : ℝ)
      exact_mod_cast survivors L K D S kernel

#print axioms outside
#print axioms survivors
#print axioms average_bound

variable [Fintype I]

private def mass (r : ℝ) (S : Finset I) :=
  r ^ S.card * (1 - r) ^ ((univ : Finset I) \ S).card

private theorem retained (r : ℝ) (X : Finset I) :
    ∑ S ∈ (univ : Finset I).powerset with X ⊆ S, mass r S = r ^ X.card := by
  let g := fun i => if i ∈ X then (0 : ℝ) else 1 - r
  have val : (∏ i : I, (r + g i)) = r ^ X.card := by
    have h : ∀ i ∈ (univ : Finset I), i ∉ X → r + g i = 1 := by
      intro i _ hi
      simp [g, hi]
    rw [← prod_subset (f := fun i => r + g i) (subset_univ X) h,
      ← prod_const]
    exact prod_congr rfl (fun i hi => by simp [g, hi])
  rw [← val, prod_add (fun _ => r) g, sum_filter]
  apply sum_congr rfl
  intro S _
  by_cases xs : X ⊆ S
  · have h : ∏ i ∈ univ \ S, g i = ∏ _i ∈ univ \ S, (1 - r) := by
      refine prod_congr rfl fun i hi => ?_
      have ni : i ∉ X := fun h => (mem_sdiff.mp hi).2 (xs h)
      simp [g, ni]
    rw [if_pos xs, h, prod_const, prod_const]
    rfl
  · obtain ⟨i, hi, ni⟩ := Finset.not_subset.mp xs
    have h : ∏ j ∈ univ \ S, g j = 0 :=
      prod_eq_zero (mem_sdiff.mpr ⟨mem_univ i, ni⟩) (by simp [g, hi])
    rw [if_neg xs, h, mul_zero]

/-- The bound for every list, with no distinguished record assumption. -/
theorem diameter_moment (L K : Finset (Finset I)) (D : Finset I)
    (kernel : ∀ A ∈ L, ∀ B ∈ L, change A B ∈ K)
    (radius : ∀ X ∈ L, X.card ≤ D.card ∧ (change X D).card ≤ D.card)
    (r : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1) :
    L.card * r ^ (D.card / 2) ≤ (2 : ℝ) ^ D.card * ∑ X ∈ K, r ^ X.card := by
  have hw (S : Finset I) (_ : S ∈ (univ : Finset I).powerset) : 0 ≤ mass r S :=
    mul_nonneg (pow_nonneg hr _) (pow_nonneg (sub_nonneg.mpr hr') _)
  have lower (X : Finset I) (hx : 2 * X.card ≤ D.card) :
      r ^ (D.card / 2) ≤ ∑ S ∈ (univ : Finset I).powerset with X ⊆ S, mass r S := by
    rw [retained]
    exact pow_le_pow_of_le_one hr hr' (by omega)
  simpa only [retained] using
    average_bound L K _ D (mass r) hw kernel radius _ lower

#print axioms diameter_moment


end LeadingReview
