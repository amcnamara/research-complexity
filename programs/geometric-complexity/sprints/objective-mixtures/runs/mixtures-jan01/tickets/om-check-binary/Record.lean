import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Quotient.Basic

/- Alternative check with one coordinate set. The incidence vectors are
   real functions on size-r masks. No choice of a common row is assumed. -/
namespace BinaryReview
open Module LinearMap

variable {M U E : Type*} [AddCommGroup M] [Module ℝ M]
    [AddCommGroup U] [Module ℝ U] [AddCommGroup E] [Module ℝ E]

/-- Use the preimage of the fixed item span as the domain M here. The
    coordinate rank is at most the sum of hidden and visible ranks. -/
theorem budget [FiniteDimensional ℝ M] (P : M →ₗ[ℝ] U) (R : M →ₗ[ℝ] E) :
    finrank ℝ (range R) ≤ finrank ℝ ((ker P).map R) + finrank ℝ (range P) := by
  let s := R.domRestrict (ker P)
  have im : range s = (ker P).map R := by
    ext y
    change (∃ x : ker P, R x = y) ↔ ∃ x ∈ ker P, R x = y
    exact ⟨fun ⟨x, h⟩ => ⟨x, x.property, h⟩, fun ⟨x,h,k⟩ => ⟨⟨x,h⟩, k⟩⟩
  let f : ker s →ₗ[ℝ] ker R :=
    { toFun := fun x => ⟨x.val.val, (mem_ker.mp x.property : s x.val = 0)⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have inj : Function.Injective f := by
    intro x y h
    have heq : x.val.val = y.val.val := congrArg (fun z : ker R => z.val) h
    exact Subtype.ext (Subtype.ext heq)
  have le := LinearMap.finrank_le_finrank_of_injective inj
  have hp := P.finrank_range_add_finrank_ker
  have hr := R.finrank_range_add_finrank_ker
  have hs := s.finrank_range_add_finrank_ker
  rw [← im]
  omega

variable {ι : Type*} [Fintype ι]

/-- Here A is the reading image of changes annihilated by the recorded
    coordinates. The separation hypothesis need only hold on the item span. -/
theorem independent [DecidableEq ι] (D : ι → U) (A : Submodule ℝ U)
    (ev : ι → U →ₗ[ℝ] ℝ)
    (dual : ∀ i j, ev i (D j) = if i = j then 1 else 0)
    (sep : ∀ u ∈ Submodule.span ℝ (Set.range D), u ∈ A → ∀ i, ev i u = 0) :
    LinearIndependent ℝ (fun i => A.mkQ (D i)) := by
  rw [Fintype.linearIndependent_iff]
  intro g hg i
  have hD : (∑ j, g j • D j) ∈ Submodule.span ℝ (Set.range D) :=
    Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
  have hA : (∑ j, g j • D j) ∈ A := by
    rw [← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply, map_sum]
    simpa only [map_smul] using hg
  have h := sep _ hD hA i
  simpa [map_sum, map_smul, dual] using h

/-- Columns in two arrays sharing the record each lie in two small
    subspaces of the same quotient. All mismatches together are independent. -/
theorem distance [FiniteDimensional ℝ U] (e : ℕ) (v : ι → Bool → U)
    (s t : ι → Bool) (K L : Bool → Submodule ℝ U)
    (hk : ∀ b, finrank ℝ (K b) ≤ e) (hl : ∀ b, finrank ℝ (L b) ≤ e)
    (hs : ∀ i, v i (s i) ∈ K (s i)) (ht : ∀ i, v i (t i) ∈ L (t i))
    (li : LinearIndependent ℝ (fun i => v i false - v i true)) :
    (Finset.univ.filter fun i => s i ≠ t i).card ≤ 4 * e := by
  let R := Finset.univ.filter fun i => s i ≠ t i
  let S := (K false ⊔ K true) ⊔ (L false ⊔ L true)
  have f (i : R) : v i.val false - v i.val true ∈ S := by
    have h₁ := hs i
    have h₂ := ht i
    have h := (Finset.mem_filter.mp i.property).2
    cases a : s i.val <;> cases b : t i.val <;> simp only [a,b] at h₁ h₂ h
    · exact (h rfl).elim
    · exact S.sub_mem (Submodule.mem_sup_left (Submodule.mem_sup_left h₁))
        (Submodule.mem_sup_right (Submodule.mem_sup_right h₂))
    · exact S.sub_mem (Submodule.mem_sup_right (Submodule.mem_sup_left h₂))
        (Submodule.mem_sup_left (Submodule.mem_sup_right h₁))
    · exact (h rfl).elim
  let w : R → S := fun i => ⟨_, f i⟩
  have hw : LinearIndependent ℝ w :=
    LinearIndependent.of_comp S.subtype (li.comp (fun i : R => i.val) Subtype.val_injective)
  have h := hw.fintype_card_le_finrank
  rw [Fintype.card_coe] at h
  have hh := Submodule.finrank_add_le_finrank_add_finrank (K false ⊔ K true) (L false ⊔ L true)
  dsimp only [S] at h
  have hK := Submodule.finrank_add_le_finrank_add_finrank (K false) (K true)
  have hL := Submodule.finrank_add_le_finrank_add_finrank (L false) (L true)
  have k₁ := hk false
  have k₂ := hk true
  have l₁ := hl false
  have l₂ := hl true
  change R.card ≤ _
  omega

#print axioms budget
#print axioms independent
#print axioms distance
end BinaryReview
