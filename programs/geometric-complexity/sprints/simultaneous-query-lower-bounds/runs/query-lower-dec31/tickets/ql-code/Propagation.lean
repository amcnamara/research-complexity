import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Data.Real.Basic

/- All containments concern entire spaces of simultaneous outputs.
   No coefficient, nonzero pattern within a list, or norm is given. -/
namespace SpanPath
open Submodule
variable {V : Type} [AddCommGroup V] [Module ℝ V]

/-- If one extra label is essential for the target and every other
    vector is inside H, then that label also belongs to H. -/
theorem essential {S U H : Submodule ℝ V} {v : V}
    (need : ¬ U ≤ S) (hit : U ≤ S ⊔ span ℝ {v}) (s : S ≤ H) (u : U ≤ H) :
    v ∈ H := by
  obtain ⟨x,hx,out⟩ : ∃ x ∈ U, x ∉ S := by
    by_contra! h
    exact need (fun _ hx => h _ hx)
  obtain ⟨y,hy,z,hz,rfl⟩ := mem_sup.mp (hit hx)
  obtain ⟨a,rfl⟩ := mem_span_singleton.mp hz
  have ha : a ≠ 0 := by
    rintro rfl
    exact out (by simpa using hy)
  have inside := H.sub_mem (u hx) (s hy)
  rw [add_sub_cancel_left] at inside
  exact (H.smul_mem_iff ha).mp inside

/-- Each test omits just one vector from a basis of the complementary
    space. Projection f reads those basis coordinates. -/
theorem guards {I : Type} (f : V →ₗ[ℝ] (I → ℝ)) (U : Submodule ℝ V)
    (S : I → Submodule ℝ V) (v : V)
    (need : ∀ i, ¬ U ≤ S i) (hit : ∀ i, U ≤ S i ⊔ span ℝ {v})
    (omitted : ∀ i, ∀ y ∈ S i, f y i = 0) (target : ∀ y ∈ U, f y = 0) :
    f v = 0 := by
  ext i
  let g : V →ₗ[ℝ] ℝ := (LinearMap.proj i).comp f
  change g v = 0
  apply LinearMap.mem_ker.mp
  apply essential (need i) (hit i)
  · exact fun y hy => LinearMap.mem_ker.mpr (omitted i y hy)
  · exact fun y hy => LinearMap.mem_ker.mpr (congrFun (target y hy) i)

/-- Propagate through all edges, then use the missing direction at
    the right endpoint. G i is the subspace forced by the guards. -/
theorem impossible (n : ℕ) (H : Submodule ℝ V) (v : ℕ → V)
    (G S U : ℕ → Submodule ℝ V) (Y Z : Submodule ℝ V)
    (left : v 0 ∈ H)
    (guarded : ∀ i < n, v i ∈ G i)
    (inside : ∀ i < n, S i ≤ H)
    (request : ∀ i < n, U i ≤ H)
    (need : ∀ i < n, ¬ U i ≤ S i ⊔ (G i ⊓ H))
    (edge : ∀ i < n, U i ≤ (S i ⊔ span ℝ {v i}) ⊔ span ℝ {v (i+1)})
    (endHit : Z ≤ Y ⊔ span ℝ {v n})
    (endNeed : ¬ Z ≤ Y ⊔ H) : False := by
  have chain : ∀ i ≤ n, v i ∈ H := by
    intro i
    induction i with
    | zero => exact fun _ => left
    | succ i ih =>
      intro h
      have step : i < n := h
      have hi := ih (Nat.le_of_lt step)
      have both : span ℝ {v i} ≤ G i ⊓ H :=
        (span_singleton_le_iff_mem _ _).mpr ⟨guarded i step,hi⟩
      exact essential (fun le => need i step (le.trans (sup_le_sup_left both _)))
        (edge i step)
        (sup_le (inside i step) ((span_singleton_le_iff_mem _ _).mpr hi))
        (request i step)
  exact endNeed (endHit.trans (sup_le_sup_left
    ((span_singleton_le_iff_mem _ _).mpr (chain n le_rfl)) _))

#print axioms essential
#print axioms guards
#print axioms impossible
end SpanPath
