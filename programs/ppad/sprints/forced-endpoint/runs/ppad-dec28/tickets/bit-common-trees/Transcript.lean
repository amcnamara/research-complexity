import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Finset.Max

/- A linear transcript on the two data words and the active-edge mask.
   The application takes the two-element field. -/
namespace Transcript
open Module

abbrev Word (F : Type) (k : ℕ) := Fin k → F
variable {F : Type} [Field F] {k t : ℕ}

noncomputable section
open scoped Classical

def supp (z : Word F k) : Finset (Fin k) := Finset.univ.filter (fun i => z i ≠ 0)

def keep (z : Word F k) : Word F k →ₗ[F] Word F k where
  toFun u := fun i => if z i = 0 then 0 else u i
  map_add' u v := by ext i; by_cases h : z i = 0 <;> simp [h]
  map_smul' a u := by ext i; by_cases h : z i = 0 <;> simp [h]

/-- A heaviest feasible mask cannot be extended disjointly. -/
theorem disjoint_zero (z v : Word F k) (h : ∀ i, z i ≠ 0 → v i = 0)
    (hmax : (supp (z+v)).card ≤ (supp z).card) : v = 0 := by
  have sub : supp z ⊆ supp (z+v) := by
    intro i hi
    have hn := (Finset.mem_filter.mp hi).2
    simp [supp, h i hn, hn]
  have eq := Finset.eq_of_subset_of_card_le sub hmax
  funext i
  by_cases hi : z i = 0
  · by_contra hn
    have hm : i ∈ supp (z+v) := by simpa [supp, hi] using hn
    rw [← eq] at hm
    simp [supp, hi] at hm
  · exact h i hi

/-- All pairs of words in the displayed affine square have the same transcript.
    Equality on the active coordinates is exactly its diagonal. -/
theorem square [Fintype F] (A B C : Word F k →ₗ[F] Word F t) :
    ∃ (z w : Word F k) (U : Submodule F (Word F k)),
      (Fintype.card F) ^ (k - 2*t) ≤ Nat.card U ∧
      ∀ u ∈ U, ∀ v ∈ U, C z + A (w+u) + B (w+v) = 0 ∧
        ((∀ i, z i ≠ 0 → (w+u) i = (w+v) i) ↔ u = v) := by
  let pairs := (Finset.univ : Finset (Word F k × Word F k)).filter
    (fun p => C p.1 + (A+B) p.2 = 0)
  have ne : pairs.Nonempty := ⟨(0,0), by simp [pairs]⟩
  obtain ⟨⟨z,w⟩,good,best⟩ := pairs.exists_max_image (fun p => (supp p.1).card) ne
  have hw : C z + (A+B) w = 0 := (Finset.mem_filter.mp good).2
  let In := keep z
  let Out := LinearMap.id (R := F) (M := Word F k) - In
  let L := (C.comp Out + (A+B).comp In).prod (A.comp In)
  let U := LinearMap.ker L
  have size : k - 2*t ≤ finrank F U := by
    have dim := L.finrank_range_add_finrank_ker
    have bd := (LinearMap.range L).finrank_le
    rw [finrank_prod, finrank_pi, Fintype.card_fin] at bd
    rw [finrank_pi, Fintype.card_fin] at dim
    dsimp only [U]
    omega
  have spec (u : Word F k) (hu : u ∈ U) :
      A u = 0 ∧ B u = 0 ∧ ∀ i, z i = 0 → u i = 0 := by
    have h : (C (Out u) + (A+B) (In u), A (In u)) = (0, 0) := hu
    have h1 : C (Out u) + (A+B) (In u) = 0 := congrArg Prod.fst h
    have h2 : A (In u) = 0 := congrArg Prod.snd h
    have feas : (z + Out u, w + In u) ∈ pairs := by
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_univ _, ?_⟩
      change C (z + Out u) + (A+B) (w + In u) = 0
      rw [map_add, map_add, add_add_add_comm, hw, h1, zero_add]
    have h0 : Out u = 0 := by
      apply disjoint_zero z (Out u) _ (best _ feas)
      intro i hi
      simp [Out, In, keep, hi]
    have hin : In u = u := (sub_eq_zero.mp (show u - In u = 0 from h0)).symm
    rw [hin] at h2
    rw [h0, map_zero, zero_add, hin, LinearMap.add_apply, h2, zero_add] at h1
    refine ⟨h2,h1,?_⟩
    intro i hi
    have e := congrFun hin.symm i
    simpa [In, keep, hi] using e
  refine ⟨z,w,U,?_,?_⟩
  · rw [Module.natCard_eq_pow_finrank (K := F), Nat.card_eq_fintype_card]
    exact Nat.pow_le_pow_right (Fintype.card_pos) size
  intro u hu v hv
  obtain ⟨au,_,su⟩ := spec u hu
  obtain ⟨_,bv,sv⟩ := spec v hv
  constructor
  · rw [map_add, map_add, au, bv, add_zero, add_zero, add_assoc]
    exact hw
  · constructor
    · intro he
      funext i
      by_cases hi : z i = 0
      · rw [su i hi, sv i hi]
      · exact add_left_cancel (show w i + u i = w i + v i from he i hi)
    · rintro rfl i _
      rfl

#print axioms disjoint_zero
#print axioms square
end
end Transcript
