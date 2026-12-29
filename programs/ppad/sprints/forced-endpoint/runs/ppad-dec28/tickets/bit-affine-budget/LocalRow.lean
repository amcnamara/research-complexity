import Mathlib.LinearAlgebra.Dual.Lemmas

/-!
The two observations are the original coordinates of a charged row and
all the exposed helper values (after removing their constant offsets).
Compatibility only needs to be checked on the intersection of row spaces.
-/
namespace LocalRow
open LinearMap
variable {K V A B : Type*} [Field K]
  [AddCommGroup V] [Module K V] [AddCommGroup A] [Module K A]
  [AddCommGroup B] [Module K B]

theorem realize (p : V →ₗ[K] A) (q : V →ₗ[K] B) (x y : V)
    (agree : ∀ f : Module.Dual K V, f ∈ range p.dualMap →
      f ∈ range q.dualMap → f x = f y) :
    ∃ z, p z = p x ∧ q z = q y := by
  have mem : x - y ∈ ker p ⊔ ker q := by
    apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff _ _).mp
    intro f hf
    rw [Submodule.dualAnnihilator_sup_eq,
        ← range_dualMap_eq_dualAnnihilator_ker,
        ← range_dualMap_eq_dualAnnihilator_ker] at hf
    rw [map_sub, agree f hf.1 hf.2, sub_self]
  obtain ⟨u, hu, v, hv, he⟩ := Submodule.mem_sup.mp mem
  have eq : x - u = v + y := by
    rw [sub_eq_iff_eq_add, add_right_comm, add_comm v u, he, sub_add_cancel]
  refine ⟨x-u, ?_, ?_⟩
  · rw [map_sub, mem_ker.mp hu, sub_zero]
  · rw [eq, map_add, mem_ker.mp hv, zero_add]

theorem noWrongRow (p : V →ₗ[K] A) (q : V →ₗ[K] B) (x y : V)
    (agree : ∀ f : Module.Dual K V, f ∈ range p.dualMap →
      f ∈ range q.dualMap → f x = f y)
    (offset : B) (bad : A → B → Prop)
    (correct : ∀ z, ¬ bad (p z) (q z + offset)) :
    ¬ bad (p x) (q y + offset) := by
  obtain ⟨z, hx, hy⟩ := realize p q x y agree
  rw [← hx, ← hy]
  exact correct z

#print axioms realize
#print axioms noWrongRow
end LocalRow
