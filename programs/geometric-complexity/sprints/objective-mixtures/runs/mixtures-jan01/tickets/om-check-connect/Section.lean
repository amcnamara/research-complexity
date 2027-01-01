import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A single lift respecting the paid coordinates, before varying the matching.
   X maps into the edge space E. D will be the supported part M_D. -/
namespace ConnectReview
open Module LinearMap Submodule

variable {X M E R : Type*} [AddCommGroup X] [Module ℝ X]
  [AddCommGroup M] [Module ℝ M] [AddCommGroup E] [Module ℝ E]
  [AddCommGroup R] [Module ℝ R]

private theorem liftOnPreimage (P : M →ₗ[ℝ] E) (i : X →ₗ[ℝ] E) :
    ∃ b : X →ₗ[ℝ] M, ∀ x, i x ∈ range P → P (b x) = i x := by
  let Z := (range P).comap i
  let j : Z →ₗ[ℝ] range P := (i ∘ₗ Z.subtype).codRestrict (range P) (fun z => z.property)
  obtain ⟨u, hu⟩ := projective_lifting_property P.rangeRestrict j
    (range_eq_top.mp (range_rangeRestrict P))
  obtain ⟨b, hb⟩ := u.exists_extend
  refine ⟨b, fun x hx => ?_⟩
  let z : Z := ⟨x, hx⟩
  have h : b x = u z := DFunLike.congr_fun hb z
  rw [h]
  exact congrArg Subtype.val (DFunLike.congr_fun hu z)

/-- Correct any initial section by a kernel-valued map extended from the
    smaller preimage. The same correction works for every test on X. -/
theorem fixedSection (P : M →ₗ[ℝ] E) (i : X →ₗ[ℝ] E) (D : Submodule ℝ M) :
    ∃ b : X →ₗ[ℝ] M, (∀ x, i x ∈ range P → P (b x) = i x) ∧
      (∀ x, i x ∈ D.map P → b x ∈ D) := by
  obtain ⟨f, hf⟩ := liftOnPreimage P i
  obtain ⟨d, hd⟩ := liftOnPreimage (P ∘ₗ D.subtype) i
  let T := (D.map P).comap i
  let e : X →ₗ[ℝ] M := D.subtype ∘ₗ d - f
  have he (x : T) : e x ∈ ker P := by
    obtain ⟨m, hm, hm'⟩ := mem_map.mp (show i x ∈ D.map P from x.property)
    have hs : P (d x) = i x := hd x ⟨⟨m, hm⟩, hm'⟩
    change P ((d x : M) - f x) = 0
    rw [map_sub, hs, hf x ⟨m, hm'⟩, sub_self]
  let c := (e ∘ₗ T.subtype).codRestrict (ker P) he
  obtain ⟨k, hk⟩ := c.exists_extend
  refine ⟨f + (ker P).subtype ∘ₗ k, ?_, ?_⟩
  · intro x hx
    change P (f x + k x) = i x
    rw [map_add, hf x hx, show P (k x) = 0 from (k x).property, add_zero]
  · intro x hx
    have eq : (k x : M) = (d x : M) - f x :=
      congrArg Subtype.val (DFunLike.congr_fun hk (⟨x, hx⟩ : T))
    change f x + (k x : M) ∈ D
    rw [eq, add_sub_cancel]
    exact (d x).property

/-- All pullbacks from the remaining coordinates cost just the deficiency
    in X, even after applying an arbitrary common linear transformation. -/
theorem unpaidRank [FiniteDimensional ℝ X] {F : Type*} [AddCommGroup F] [Module ℝ F]
    (b : X →ₗ[ℝ] M) (o : M →ₗ[ℝ] R) (t : Dual ℝ X →ₗ[ℝ] F)
    (A : Submodule ℝ X) (ha : ∀ x ∈ A, b x ∈ ker o) :
    finrank ℝ ((range (o ∘ₗ b).dualMap).map t) + finrank ℝ A ≤ finrank ℝ X := by
  have h : A ≤ ker (o ∘ₗ b) := fun x hx => ha x hx
  apply le_trans (Nat.add_le_add (finrank_map_le t _) (finrank_mono h))
  rw [range_dualMap_eq_dualAnnihilator_ker, add_comm]
  exact (Subspace.finrank_add_finrank_dualAnnihilator_eq _).le

/-- Testing against the annihilator of all possible cancellations gives
    exactly the visible directions with a lift obeying the support restriction.
    Here h records the coordinates that must vanish. -/
theorem cancellation (P : M →ₗ[ℝ] E) (h : M →ₗ[ℝ] R) (m : M) :
    h m ∈ ((ker P).map h).dualAnnihilator.dualCoannihilator ↔
    P m ∈ (ker h).map P := by
  rw [Subspace.dualAnnihilator_dualCoannihilator_eq]
  change m ∈ ((ker P).map h).comap h ↔ m ∈ ((ker h).map P).comap P
  rw [comap_map_eq, comap_map_eq, sup_comm]

#print axioms fixedSection
#print axioms unpaidRank
#print axioms cancellation

end ConnectReview
