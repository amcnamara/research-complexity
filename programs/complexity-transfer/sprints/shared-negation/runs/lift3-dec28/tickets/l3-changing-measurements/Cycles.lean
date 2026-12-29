import Mathlib

namespace DirectionGraph

open Finset
variable {V ι : Type*} [AddCommGroup V] [Module (ZMod 2) V]

omit [Module (ZMod 2) V] in
/-- A cycle supported by endpoints from a dictionary gives a short
    zero sum, even if sums were chosen by an arbitrary rule. -/
theorem cycle [Fintype ι] (left : ι → V) (next : Equiv.Perm ι)
    (edge : ι → V) (ends : ∀ i, edge i = left i - left (next i)) :
    ∑ i, edge i = 0 := by
  simp_rw [ends, sum_sub_distrib, Equiv.sum_comp next left, sub_self]

/-- The last active time isolates one nonempty sum inside its demand basis. -/
theorem last_strip {Y W : Type*} [AddCommGroup Y] [AddCommGroup W]
    [Module (ZMod 2) Y] [Module (ZMod 2) W]
    (window : V →ₗ[ZMod 2] W) (Z : Y →ₗ[ZMod 2] W) (c : ι → Y)
    (a : ι → V) (new old : Finset ι)
    (hit : Z (∑ i ∈ new, c i) ≠ 0)
    (current : ∀ i ∈ new, window (a i) = Z (c i))
    (prior : ∀ i ∈ old, window (a i) = 0) :
    (∑ i ∈ new, a i) + (∑ i ∈ old, a i) ≠ 0 := by
  intro empty
  apply hit
  have h := congrArg window empty
  rw [map_add, map_sum, map_sum, sum_eq_zero prior, add_zero, map_zero] at h
  rw [map_sum, ← sum_congr (rfl : new = new) current]
  exact h

#print axioms cycle
#print axioms last_strip
end DirectionGraph
