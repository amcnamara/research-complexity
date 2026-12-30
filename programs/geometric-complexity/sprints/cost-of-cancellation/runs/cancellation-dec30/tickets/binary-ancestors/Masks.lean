import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- For one price-space test after any preliminary elimination. Each coordinate
   of a mask selects one of two real linear forms. Restricted to a fixed
   kernel, the coordinates where the two choices disagree are forced. -/
open Finset Module

namespace BinaryAncestors

variable {ι X : Type} [Fintype ι] [DecidableEq ι]
  [AddCommGroup X] [Module ℝ X]

def Determines (l : ι → X →ₗ[ℝ] ℝ) (J : Finset ι) : Prop :=
  ∀ x, (∀ i ∈ J, l i x = 0) → ∀ i, l i x = 0

theorem pivots [FiniteDimensional ℝ X] (l : ι → X →ₗ[ℝ] ℝ) :
    ∃ J : Finset ι, J.card ≤ finrank ℝ X ∧ Determines l J := by
  obtain ⟨κ, a, inj, hs, hi⟩ := exists_linearIndependent' ℝ l
  letI := Fintype.ofInjective a inj
  refine ⟨univ.image a, ?_, ?_⟩
  · rw [card_image_of_injective _ inj, card_univ, ← finrank_linearMap_self ℝ ℝ X]
    exact hi.fintype_card_le_finrank
  intro x hx i
  have h : l i ∈ Submodule.span ℝ (Set.range (l ∘ a)) := by
    rw [hs]
    exact Submodule.subset_span ⟨i, rfl⟩
  generalize l i = g at h ⊢
  induction h using Submodule.span_induction with
  | mem f hf =>
    obtain ⟨j, rfl⟩ := hf
    exact hx (a j) (mem_image_of_mem a (mem_univ j))
  | zero => rfl
  | add f g _ _ hf hg => simp [hf, hg]
  | smul c f _ hf => simp [hf]

variable (L : ι → Bool → X →ₗ[ℝ] ℝ)

def Hit (R : ι → Bool) (D : ℕ) : Prop :=
  ∃ x : X, (∀ i, L i (R i) x = 0) ∧
    ∃ T : Finset ι, D ≤ T.card ∧ ∀ i ∈ T, L i true x ≠ L i false x

/-- Count one choice of determining indices and their mask bits. The same
    solution of the first mask works for the entire class. -/
theorem oneClass (F : Finset (ι → Bool)) (J : Finset ι) (D : ℕ)
    (hits : ∀ R ∈ F, Hit L R D)
    (determines : ∀ R ∈ F, Determines (fun i => L i (R i)) J)
    (agree : ∀ R ∈ F, ∀ S ∈ F, ∀ i ∈ J, R i = S i) :
    F.card ≤ 2 ^ (Fintype.card ι - D) := by
  classical
  rcases F.eq_empty_or_nonempty with rfl | ⟨R, hR⟩
  · simp
  obtain ⟨x, hx, T, hT, diff⟩ := hits R hR
  have allZero (S) (hS : S ∈ F) : ∀ i, L i (S i) x = 0 := by
    apply determines S hS x
    intro i hi
    change L i (S i) x = 0
    rw [agree S hS R hR i hi]
    exact hx i
  let readBits := fun (S : ι → Bool) (i : ↥(Tᶜ)) => S i
  have hinj : Set.InjOn readBits (↑F : Set (ι → Bool)) := by
    intro S hS Q hQ heq
    funext i
    by_cases hi : i ∈ T
    · have hs := allZero S hS i
      have hq := allZero Q hQ i
      cases a : S i <;> cases b : Q i <;> first
        | rfl
        | rw [a] at hs; rw [b] at hq; exact (diff i hi (hs.trans hq.symm)).elim
        | rw [a] at hs; rw [b] at hq; exact (diff i hi (hq.trans hs.symm)).elim
    · exact congrFun heq ⟨i, mem_compl.mpr hi⟩
  have h := card_le_card_of_injOn readBits (fun S _ => mem_univ _) hinj
  rw [card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_coe, card_compl] at h
  exact h.trans (Nat.pow_le_pow_right (by decide) (Nat.sub_le_sub_left hT _))

/-- All hitting masks, with no basis or kernel witness supplied by the user. -/
theorem countMasks [FiniteDimensional ℝ X] (F : Finset (ι → Bool)) (D : ℕ)
    (hits : ∀ R ∈ F, Hit L R D) :
    F.card ≤ (∑ J ∈ (univ : Finset ι).powerset.filter
      (fun J => J.card ≤ finrank ℝ X), 2 ^ J.card) * 2 ^ (Fintype.card ι - D) := by
  classical
  let tests := (univ : Finset ι).powerset.filter (fun J => J.card ≤ finrank ℝ X)
  let group := fun J => F.filter (fun R => Determines (fun i => L i (R i)) J)
  have cover : F ⊆ tests.biUnion group := by
    intro R hR
    obtain ⟨J, size, det⟩ := pivots (fun i => L i (R i))
    exact mem_biUnion.mpr ⟨J, mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), size⟩,
      mem_filter.mpr ⟨hR, det⟩⟩
  apply (card_le_card cover).trans
  apply card_biUnion_le.trans
  rw [sum_mul]
  refine sum_le_sum fun J _ => ?_
  let bits := fun (R : ι → Bool) (i : ↥J) => R i
  have fibers := sum_card_fiberwise_eq_card_filter (group J) univ bits
  rw [filter_true_of_mem (fun _ _ => mem_univ _)] at fibers
  rw [← fibers]
  calc
    _ ≤ ∑ _ : (↥J → Bool), 2 ^ (Fintype.card ι - D) := by
      refine sum_le_sum fun y _ => oneClass L _ J D ?_ ?_ ?_
      · intro R hR
        exact hits R (mem_filter.mp (mem_filter.mp hR).1).1
      · intro R hR
        exact (mem_filter.mp (mem_filter.mp hR).1).2
      · intro R hR S hS i hi
        exact congrFun ((mem_filter.mp hR).2.trans (mem_filter.mp hS).2.symm) ⟨i, hi⟩
    _ = _ := by simp [Fintype.card_fun]

#print axioms pivots
#print axioms oneClass
#print axioms countMasks

end BinaryAncestors
