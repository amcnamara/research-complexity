import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.BigOperators.Pi

namespace MixedMenu
open Finset Module Submodule

variable {I J : Type} [Fintype I] [Fintype J]
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V] [Module.Finite K V]

/-- Every value of a linear map is attained on a vector supported on at most
the dimension of its codomain many input coordinates. -/
theorem sparse (F : (I → K) →ₗ[K] V) (v : I → K) :
    ∃ w : I → K, ∃ s : Finset I, s.card ≤ finrank K V ∧
      (∀ i ∉ s, w i = 0) ∧ F w = F v := by
  classical
  let unit (i j : I) : K := if i = j then 1 else 0
  let cols := fun i => F (unit i)
  obtain ⟨U, a, ha, hspan, hind⟩ := exists_linearIndependent' K cols
  letI : Fintype U := Fintype.ofInjective a ha
  have hv : F v ∈ span K (Set.range (cols ∘ a)) := by
    rw [hspan]
    apply (mem_span_range_iff_exists_fun K).mpr
    refine ⟨v, ?_⟩
    exact (by
      have h := congrArg F (pi_eq_sum_univ v)
      rw [map_sum] at h
      simp only [map_smul] at h
      exact h.symm)
  obtain ⟨c, hc⟩ := (mem_span_range_iff_exists_fun K).mp hv
  refine ⟨∑ i, c i • unit (a i), univ.image a, ?_, ?_, ?_⟩
  · rw [card_image_of_injective _ ha, card_univ]
    exact hind.fintype_card_le_finrank
  · intro j hj
    rw [sum_apply]
    apply sum_eq_zero
    intro i hi
    have hn : a i ≠ j := fun h => hj (mem_image.mpr ⟨i, hi, h⟩)
    simp [unit, hn]
  · rw [map_sum]
    simp only [map_smul]
    exact hc

/-- Choose J as an independent list of the restricted affine rows. If the
target linear form is outside their span, a short move preserves every
answer and changes the target. -/
theorem shortMove (A : J → (I → K) →ₗ[K] K) (b : (I → K) →ₗ[K] K)
    (hout : b ∉ span K (Set.range A)) :
    ∃ w : I → K, ∃ s : Finset I, s.card ≤ Fintype.card J + 1 ∧
      (∀ i ∉ s, w i = 0) ∧ (∀ j, A j w = 0) ∧ b w ≠ 0 := by
  classical
  have h : ¬ (⨅ j, LinearMap.ker (A j)) ≤ LinearMap.ker b :=
    fun hle => hout (mem_span_of_iInf_ker_le_ker hle)
  obtain ⟨v, hv, hb⟩ := Set.not_subset.mp h
  let F := (LinearMap.pi A).prod b
  obtain ⟨w, s, hs, hw, he⟩ := sparse F v
  refine ⟨w, s, ?_, hw, ?_, ?_⟩
  · simpa only [Module.finrank_prod, Module.finrank_fintype_fun_eq_card,
      Module.finrank_self] using hs
  · intro j
    have hj : A j w = A j v := congrFun (congrArg Prod.fst he) j
    rw [hj]
    exact (Submodule.mem_iInf _).mp hv j
  · have eq : b w = b v := congrArg Prod.snd he
    rw [eq]
    exact hb

/-- Over the binary field, the move acts on every point of the answer fibre
by one involution. Fixed offsets in the replies and in the label are immaterial. -/
theorem toggle (A : J → (I → ZMod 2) →ₗ[ZMod 2] ZMod 2)
    (b : (I → ZMod 2) →ₗ[ZMod 2] ZMod 2)
    (hout : b ∉ span (ZMod 2) (Set.range A)) :
    ∃ f : (I → ZMod 2) → I → ZMod 2, Function.Involutive f ∧
      ∃ s : Finset I, s.card ≤ Fintype.card J + 1 ∧
      ∀ x, (∀ i ∉ s, f x i = x i) ∧ (∀ j, A j (f x) = A j x) ∧ b (f x) ≠ b x := by
  obtain ⟨w, s, hs, support, hw, hb⟩ := shortMove (K := ZMod 2) (I := I) (J := J) A b hout
  refine ⟨fun x => x + w, ?_, s, hs, ?_⟩
  · intro x
    change x + w + w = x
    have zero : w + w = 0 := by
      funext i
      exact (show ∀ a : ZMod 2, a + a = 0 by decide) (w i)
    rw [add_assoc, zero, add_zero]
  · intro x
    simp only [Pi.add_apply, map_add]
    exact ⟨fun i hi => by rw [support i hi, add_zero],
      fun j => by rw [hw j, add_zero], fun h => hb (add_left_cancel (h.trans (add_zero _).symm))⟩

/-- X is uniform, Y includes the uniform second half and the restriction seed.
For each of the W masks the exceptional event covers at most B choices of Y.
For any Y, at most a 1 / |W| fraction of X meets this path's affine answers. -/
theorem maskCharge {X Y W : Type} [Fintype X] [Fintype W] [Nonempty W] [DecidableEq Y]
    (A : Y → Finset X) (E : W → Finset Y) (B : ℕ)
    (fiber : ∀ y, (A y).card * Fintype.card W ≤ Fintype.card X)
    (rare : ∀ w, (E w).card ≤ B) :
    (∑ y ∈ univ.biUnion E, (A y).card) ≤ B * Fintype.card X := by
  have hc : (univ.biUnion E).card ≤ Fintype.card W * B := by
    rw [← card_univ]
    exact card_biUnion_le_card_mul _ _ _ (fun w _ => rare w)
  apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos (α := W))
  rw [sum_mul]
  calc
    _ ≤ ∑ _y ∈ univ.biUnion E, Fintype.card X :=
      sum_le_sum (fun y _ => fiber y)
    _ = (univ.biUnion E).card * Fintype.card X := by simp
    _ ≤ Fintype.card W * B * Fintype.card X := Nat.mul_le_mul_right _ hc
    _ = B * Fintype.card X * Fintype.card W := by rw [mul_assoc, mul_comm]

#print axioms toggle
#print axioms maskCharge
#print axioms sparse
#print axioms shortMove
end MixedMenu
