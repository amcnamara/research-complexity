import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureShared

open Finset Module

section
variable {𝕜 E F : Type*} [Field 𝕜] [AddCommGroup E] [Module 𝕜 E]
  [AddCommGroup F] [Module 𝕜 F] [FiniteDimensional 𝕜 E]

/-- Of a space of independent common coordinates at most e can vanish
    on the kernel if the whole spaces already span the image up to e. -/
theorem restrict_kernel (f : E →ₗ[𝕜] F) (A B K : Submodule 𝕜 E) (e : ℕ)
    (ha : A ≤ LinearMap.ker f) (hb : B ≤ LinearMap.ker f)
    (large : finrank 𝕜 E ≤ finrank 𝕜 ((A ⊔ B) ⊔ K : Submodule 𝕜 E) + e) :
    finrank 𝕜 (LinearMap.range f) ≤ finrank 𝕜 (K.map f) + e := by
  have h₁ := Submodule.finrank_mono (show (A ⊔ B) ⊔ K ≤ LinearMap.ker f ⊔ K from
    sup_le_sup_right (sup_le ha hb) K)
  have h₂ := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.ker f) K
  have h₃ := f.finrank_range_add_finrank_ker
  have h₄ := (f.domRestrict K).finrank_range_add_finrank_ker
  have he : (LinearMap.ker (f.domRestrict K)).map K.subtype =
      (LinearMap.ker f ⊓ K : Submodule 𝕜 E) := by
    ext x
    constructor
    · rintro ⟨y,hy,rfl⟩
      exact ⟨hy, y.property⟩
    · rintro ⟨hx,hk⟩
      exact ⟨⟨x,hk⟩, hx, rfl⟩
  rw [LinearMap.range_domRestrict, ← Submodule.finrank_map_subtype_eq K, he] at h₄
  omega

end

section
variable {A I : Type*} [Fintype A] [DecidableEq A] [DecidableEq I]

def owners (J : A → Finset I) (e : I) : Finset A := univ.filter (fun c => e ∈ J c)

/-- Count incidences between available shifts and surviving indices. -/
theorem double_sum (J : A → Finset I) (C : Finset A) (S : Finset I) :
    ∑ c ∈ C, (S ∩ J c).card = ∑ e ∈ S, (C ∩ owners J e).card := by
  have h (c : A) : (S ∩ J c).card = ∑ e ∈ S, if e ∈ J c then 1 else 0 := by
    simp [← sum_filter, filter_mem_eq_inter]
  have g (e : I) : (C ∩ owners J e).card = ∑ c ∈ C, if e ∈ J c then 1 else 0 := by
    have eq : C ∩ owners J e = C.filter (fun c => e ∈ J c) := by
      ext z
      simp [owners]
    simp [eq, ← sum_filter]
  simp_rw [h, g]
  exact sum_comm

/-- As long as less than half the guaranteed original multiplicity has
    been spent, extend by a distinct shift retaining the stated fraction. -/
theorem continue_set (J : A → Finset I) (used : Finset A) (S : Finset I) (u : ℕ)
    (many : ∀ e ∈ S, 2*u ≤ (owners J e).card)
    (few : used.card ≤ u) (room : used.card < Fintype.card A) :
    ∃ c ∉ used, S.card * u ≤ Fintype.card A * (S ∩ J c).card := by
  let C := univ \ used
  have bound : S.card * u ≤ ∑ c ∈ C, (S ∩ J c).card := by
    rw [double_sum]
    calc
      _ = ∑ _e ∈ S, u := by simp
      _ ≤ _ := by
        apply sum_le_sum
        intro e he
        have h : C ∩ owners J e = owners J e \ used := by
          ext c
          simp [C, and_comm]
        rw [h]
        have h₀ : (owners J e).card ≤ (owners J e \ used).card + used.card := card_le_card_sdiff_add_card
        have hs := many e he
        omega
  have hn : C.Nonempty := by
    apply card_pos.mp
    have hb : (univ : Finset A).card ≤ C.card + used.card := card_le_card_sdiff_add_card
    rw [card_univ] at hb
    omega
  obtain ⟨c, hc, hmax⟩ := exists_max_image C (fun i => (S ∩ J i).card) hn
  refine ⟨c, (mem_sdiff.mp hc).2, bound.trans ?_⟩
  calc
    _ ≤ ∑ _i ∈ C, (S ∩ J c).card := sum_le_sum (fun i hi => hmax i hi)
    _ = C.card * (S ∩ J c).card := by simp
    _ ≤ _ := Nat.mul_le_mul_right _ (card_le_univ _)

end

#print axioms restrict_kernel
#print axioms double_sum
#print axioms continue_set
end MixtureShared
