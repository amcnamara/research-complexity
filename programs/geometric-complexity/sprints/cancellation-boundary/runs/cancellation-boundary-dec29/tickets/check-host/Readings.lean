import Mathlib.GroupTheory.Perm.Cycle.Type
import Mathlib.GroupTheory.QuotientGroup.Basic

/- One exterior group, arbitrary simultaneous based marks. A reading is the
   raw count on every mark for a single transitive action. The geometric
   inputs are the two quotient presentations and the common marked words. -/

namespace HostCheck

open Equiv Equiv.Perm

abbrev Sheets := Fin 5
abbrev S := Perm Sheets

theorem exponent (σ : S) : σ ^ 60 = 1 := by
  rw [← orderOf_dvd_iff_pow_eq_one, ← lcm_cycleType, Multiset.lcm_dvd]
  intro n hn
  have hu : n ≤ 5 :=
    (le_card_support_of_mem_cycleType hn).trans
      (σ.support.card_le_univ.trans_eq (Fintype.card_fin 5))
  have hl := two_le_of_mem_cycleType hn
  have cases : n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 := by omega
  rcases cases with rfl | rfl | rfl | rfl <;> decide

variable {X I : Type*} [Group X]

def transitive (ρ : X →* S) : Prop :=
  ∀ i j : Sheets, ∃ x : X, ρ x i = j

def readings (w : I → X) : Set (I → ℕ) :=
  {v | ∃ ρ : X →* S, transitive ρ ∧ ∀ i, (ρ (w i)).support.card = v i}

abbrev Filled (r : X) := X ⧸ Subgroup.normalClosure ({r} : Set X)

def project (r : X) : X →* Filled r := QuotientGroup.mk' _

theorem viaExterior (r : X) (w : I → X) (v : I → ℕ) :
    v ∈ readings (project r ∘ w) ↔
    ∃ ρ : X →* S, ρ r = 1 ∧ transitive ρ ∧ ∀ i, (ρ (w i)).support.card = v i := by
  constructor
  · rintro ⟨ψ, ht, h⟩
    refine ⟨ψ.comp (project r), ?_, ?_, h⟩
    · have hr : project r r = 1 :=
        (QuotientGroup.eq_one_iff r).mpr (Subgroup.subset_normalClosure (Set.mem_singleton r))
      rw [MonoidHom.comp_apply, hr, map_one]
    · intro i j
      obtain ⟨y, hy⟩ := ht i j
      have onto : Function.Surjective (project r) := QuotientGroup.mk'_surjective _
      obtain ⟨x, rfl⟩ := onto y
      exact ⟨x, hy⟩
  · rintro ⟨ρ, hr, ht, h⟩
    have sub : Subgroup.normalClosure ({r} : Set X) ≤ ρ.ker :=
      Subgroup.normalClosure_le_normal
        (Set.singleton_subset_iff.mpr (MonoidHom.mem_ker.mpr hr))
    refine ⟨QuotientGroup.lift _ ρ sub, ?_, ?_⟩
    · intro i j
      obtain ⟨x, hx⟩ := ht i j
      exact ⟨project r x, hx⟩
    · exact h

theorem sameVectors (μ l : X) (w : I → X) :
    readings (project (μ * l ^ 60) ∘ w) = readings (project μ ∘ w) := by
  ext v
  rw [viaExterior, viaExterior]
  simp only [map_mul, map_pow, exponent, mul_one]

#print axioms exponent
#print axioms viaExterior
#print axioms sameVectors

end HostCheck
