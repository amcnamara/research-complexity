import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Pulling back all-wire exposed directions along a family of linear
   sections. The same maps apply to strict, tied and bypassed wires. -/
namespace SignedSection

open Submodule Finset
noncomputable section

def agree (a b : ℝ) := 1-a-b+2*a*b

theorem product (a b c : ℝ) (ha : a*a = a) :
    agree a b * agree a c = 1-a-b-c+a*b+a*c+b*c := by
  unfold agree
  apply sub_eq_zero.mp
  calc
    _ = (a*a-a)*(1-2*b)*(1-2*c) := by ring
    _ = 0 := by rw [ha,sub_self,zero_mul,zero_mul]

theorem repeatBit (a b : ℝ) (ha : a*a = a) :
    agree a (agree a b) = b := by
  unfold agree
  apply sub_eq_zero.mp
  calc
    _ = (a*a-a)*(4*b-2) := by ring
    _ = 0 := by rw [ha,sub_self,zero_mul]

theorem blockLoss {Q : Type} [Fintype Q] (loss : Q → ℝ)
    (ok : ∀ i, 0 ≤ loss i) :
    0 ≤ ∑ i, loss i ∧ ((∑ i, loss i) = 0 ↔ ∀ i, loss i = 0) := by
  have nonneg : ∀ i ∈ (Finset.univ : Finset Q), 0 ≤ loss i := fun i _ => ok i
  refine ⟨sum_nonneg nonneg, ?_⟩
  simpa using sum_eq_zero_iff_of_nonneg nonneg

variable {E F : Type} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F] {I J : Type}

def winners (p : E →ₗ[ℝ] ℝ) (S : Set E) :=
  {a | a ∈ S ∧ ∀ b ∈ S, p b ≤ p a}

def directions (S : Set E) : Submodule ℝ E :=
  span ℝ {x | ∃ a ∈ S, ∃ b ∈ S, a-b = x}

theorem exposed (A : E →ₗ[ℝ] F) (p : F →ₗ[ℝ] ℝ) (S : Set E) (z : F) :
    winners p ((fun u => A u + z) '' S) =
      (fun u => A u + z) '' winners (p.comp A) S := by
  ext x
  constructor
  · rintro ⟨⟨u,hu,rfl⟩,h⟩
    refine ⟨u, ⟨hu, ?_⟩, rfl⟩
    intro v hv
    have test := h (A v + z) ⟨v,hv,rfl⟩
    simpa only [map_add, add_le_add_iff_right, LinearMap.comp_apply] using test
  · rintro ⟨u,⟨hu,h⟩,rfl⟩
    refine ⟨⟨u,hu,rfl⟩, ?_⟩
    rintro _ ⟨v,hv,rfl⟩
    rw [map_add,map_add,add_le_add_iff_right]
    exact h v hv

theorem transport (A : E →ₗ[ℝ] F) (p : F →ₗ[ℝ] ℝ) (S : Set E) (z : F) :
    directions (winners p ((fun u => A u + z) '' S)) =
      (directions (winners (p.comp A) S)).map A := by
  rw [exposed,directions,directions,map_span]
  congr 1
  ext x
  constructor
  · rintro ⟨_,⟨u,hu,rfl⟩,_,⟨v,hv,rfl⟩,rfl⟩
    exact ⟨u-v, ⟨u,hu,v,hv,rfl⟩, by rw [map_sub, add_sub_add_right_eq_sub]⟩
  · rintro ⟨_,⟨u,hu,v,hv,rfl⟩,rfl⟩
    exact ⟨_,⟨u,hu,rfl⟩,_,⟨v,hv,rfl⟩, by rw [map_sub, add_sub_add_right_eq_sub]⟩

theorem extendIdentity (A : E →ₗ[ℝ] F) (B : F →ₗ[ℝ] E) (t : ℝ)
    (h : J → E) (full : span ℝ (Set.range h) = ⊤) (bits : ∀ y, B (A (h y)) = t • h y)
    (x : E) : B (A x) = t • x := by
  have hx : x ∈ span ℝ (Set.range h) := by rw [full]; exact mem_top
  refine span_induction (p := fun v _ => B (A v) = t • v) ?_ ?_ ?_ ?_ hx
  · rintro _ ⟨y,rfl⟩
    exact bits y
  · simp
  · intro u v _ _ hu hv
    rw [map_add,map_add,hu,hv,smul_add]
  · intro a u _ hu
    rw [map_smul,map_smul,hu,smul_comm a t]

def W (A : I → E →ₗ[ℝ] F) (v : E) : Submodule ℝ F :=
  span ℝ (Set.range fun i => A i v)

/-- All section images together recover the full required space. -/
theorem unfoldSpace (A : I → E →ₗ[ℝ] F) (v : E) (S : I → Submodule ℝ E)
    (hit : ∀ i, v ∈ S i) :
    W A v ≤ ⨆ i, (S i).map (A i) := by
  apply span_le.mpr
  rintro _ ⟨i,rfl⟩
  exact (le_iSup (fun j => (S j).map (A j)) i : (S i).map (A i) ≤ _)
    (show A i v ∈ (S i).map (A i) from ⟨v,hit i,rfl⟩)

/-- No loss of the wall direction when the spare bits are ignored. -/
theorem collapse (A : I → E →ₗ[ℝ] F) (B : F →ₗ[ℝ] E)
    (t : ℝ) (nz : t ≠ 0) (sectionEq : ∀ i x, B (A i x) = t • x)
    (i : I) (v : E) (S : Submodule ℝ F) (hit : W A v ≤ S) : v ∈ S.map B := by
  have h : A i v ∈ S := hit (subset_span (Set.mem_range_self i))
  have m : t • v ∈ S.map B := ⟨A i v,h,sectionEq i v⟩
  exact ((S.map B).smul_mem_iff nz).mp m

/-- At a generic center, even inherited directions from one section
    lie on its one prescribed line. -/
theorem fixedLine (A : I → E →ₗ[ℝ] F) (B : F →ₗ[ℝ] E)
    (t : ℝ) (nz : t ≠ 0) (sectionEq : ∀ i x, B (A i x) = t • x)
    (i : I) (v : E) : W A v ⊓ LinearMap.range (A i) = ℝ ∙ A i v := by
  have sub : (W A v).map B ≤ ℝ ∙ v := by
    apply (map_span_le _ _ _).mpr
    rintro _ ⟨j,rfl⟩
    rw [sectionEq]
    exact (ℝ ∙ v).smul_mem _ (mem_span_singleton_self v)
  apply le_antisymm
  · rintro x ⟨hx, y, rfl⟩
    have hv : B (A i y) ∈ ℝ ∙ v := sub ⟨A i y,hx,rfl⟩
    rw [sectionEq] at hv
    obtain ⟨a,ha⟩ := mem_span_singleton.mp (((ℝ ∙ v).smul_mem_iff nz).mp hv)
    exact mem_span_singleton.mpr ⟨a, by rw [← map_smul,ha]⟩
  · apply (span_singleton_le_iff_mem _ _).mpr
    exact ⟨subset_span (Set.mem_range_self i), v,rfl⟩

#print axioms product
#print axioms repeatBit
#print axioms blockLoss
#print axioms exposed
#print axioms transport
#print axioms extendIdentity
#print axioms unfoldSpace
#print axioms collapse
#print axioms fixedLine

end
end SignedSection
