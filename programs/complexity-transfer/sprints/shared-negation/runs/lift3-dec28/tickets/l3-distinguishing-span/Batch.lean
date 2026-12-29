import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.Subgroup.Basic

namespace PrefixBatch

section
variable {V R : Type} [AddCommGroup V] [AddCommGroup R] (D : V →+ R)

/-- Two solution pairs of the same difference give an intersection witness. -/
theorem intersection (T U : AddSubgroup V) {x x' y y' : V}
    (a : x ∈ T) (a' : x' ∈ T) (b : y ∈ U) (b' : y' ∈ U)
    (same : x-y = x'-y') :
    ∃ z : V, z ∈ T ⊓ U ∧ D z = D x - D x' := by
  have h : x-x' = y-y' := by
    rw [sub_eq_iff_eq_add] at same
    rw [sub_eq_iff_eq_add, same, sub_add_eq_add_sub, sub_add_eq_add_sub, add_comm x' y]
  exact ⟨x-x', ⟨T.sub_mem a a', h.symm ▸ U.sub_mem b b'⟩, D.map_sub x x'⟩

/-- Vanishing in the quotient by two supported kernels. -/
theorem quotient (T U : AddSubgroup V) {x y i j : V}
    (a : x ∈ T) (b : y ∈ U) (c : i ∈ T) (d : j ∈ U)
    (z : D i = 0) (same : x-y = i+j) :
    ∃ w : V, w ∈ T ⊓ U ∧ D w = D x := by
  have h : x-i = j+y := by
    rw [sub_eq_iff_eq_add, add_right_comm, add_comm j i]
    exact sub_eq_iff_eq_add.mp same
  refine ⟨x-i, ⟨T.sub_mem a c, h.symm ▸ U.add_mem d b⟩, ?_⟩
  rw [map_sub, z, sub_zero]

end

#print axioms intersection
#print axioms quotient

end PrefixBatch
