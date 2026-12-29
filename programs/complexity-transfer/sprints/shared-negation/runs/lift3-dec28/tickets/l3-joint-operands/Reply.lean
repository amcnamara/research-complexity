import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.LinearCombination

/-! One known joint label suffices. Subtraction specializes to XOR in
the binary application. Each test may have different summands. -/
namespace JointReply
open Module
variable {K V W L : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [AddCommGroup L] [Module K L]

theorem adjust (F : V →ₗ[K] W) (H : V →ₗ[K] L) (e : Dual K V)
    (good : ∀ x, F x = 0 → H x = 0 → x = 0) :
    ∃ u : Dual K L, ∀ x y, F x = F y → e x - u (H x) = e y - u (H y) := by
  let h := H.comp (LinearMap.ker F).subtype
  have inj : LinearMap.ker h = ⊥ := by
    apply bot_unique
    intro x hx
    rw [Submodule.mem_bot]
    exact Subtype.ext (good x x.property (LinearMap.mem_ker.mp hx))
  obtain ⟨l,hl⟩ := h.exists_leftInverse_of_injective inj
  refine ⟨(e.comp (LinearMap.ker F).subtype).comp l, ?_⟩
  intro x y eq
  have hd : x-y ∈ LinearMap.ker F := by
    rw [LinearMap.mem_ker, map_sub, eq, sub_self]
  let w : LinearMap.ker F := ⟨x-y, hd⟩
  have left : l (h w) = w := by rw [← LinearMap.comp_apply, hl]; rfl
  have hw : ((e.comp (LinearMap.ker F).subtype).comp l) (H (x-y)) = e (x-y) := by
    change e (l (h w) : LinearMap.ker F).val = _
    rw [left]
  rw [map_sub, map_sub, map_sub] at hw
  linear_combination -hw

variable {I : Type*} [Fintype I]

/-- Only upper bounds on possible flags are needed for the test.
Each u can exhibit its own witnesses for every summand. -/
theorem scalar_sound (F : V →ₗ[K] W) (H : V →ₗ[K] L) (e : Dual K V)
    (good : ∀ x, F x = 0 → H x = 0 → x = 0) (R : I → W)
    (v : V) (joint : F v = ∑ i, R i) (bit : K)
    (tests : ∀ u : Dual K L, ∃ w : I → V, (∀ i, F (w i) = R i) ∧
      bit - u (H v) = ∑ i, (e (w i) - u (H (w i)))) :
    bit = e v := by
  obtain ⟨u,kill⟩ := adjust F H e good
  obtain ⟨w,valid,hw⟩ := tests u
  have full : F (∑ i, w i) = F v := by simp only [map_sum, valid, joint]
  have eq := kill _ _ full
  simp only [map_sum, ← Finset.sum_sub_distrib] at eq
  have e' := congrArg (fun x ↦ x + u (H v)) (hw.trans eq)
  simpa using e'

/-- The leading name is kept separate and can be zero. -/
theorem scalar_exact (F : V →ₗ[K] W) (H : V →ₗ[K] L) (e : Dual K V)
    (onto : Function.Surjective F) (R : I → W) (head : W)
    (v : V) (joint : F v = head + ∑ i, R i) :
    ∃ z : V, ∃ w : I → V, F z = head ∧ (∀ i, F (w i) = R i) ∧
      ∀ u : Dual K L, e v - u (H v) =
        (e z - u (H z)) + ∑ i, (e (w i) - u (H (w i))) := by
  choose w h using fun i ↦ onto (R i)
  refine ⟨v - ∑ i, w i, w, ?_, h, ?_⟩
  · rw [map_sub, joint, map_sum]
    simp only [h, add_sub_cancel_right]
  · intro u
    simp only [map_sub, map_sum, Finset.sum_sub_distrib]
    abel

#print axioms adjust
#print axioms scalar_sound
#print axioms scalar_exact
end JointReply
