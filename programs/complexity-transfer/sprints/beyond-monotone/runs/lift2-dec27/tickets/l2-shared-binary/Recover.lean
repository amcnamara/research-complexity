import Mathlib.LinearAlgebra.Dimension.LinearMap
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.Tactic.Abel

/-! Linear lift of a block through previous deletions and arbitrary mixed repairs.
The second lemma lifts the final test generators back to a whole old star. -/
namespace BinarySplit
open Finset
variable {K P : Type} [Field K] [AddCommGroup P] [Module K P]

theorem restore (I T : Submodule K P) :
    ∃ π : P →ₗ[K] P, (∀ x ∈ T, π x = 0) ∧ (∀ x, π x ∈ I) ∧
      ∀ x ∈ I, x - π x ∈ I ⊓ T := by
  let f := T.mkQ.comp I.subtype
  obtain ⟨s, hs⟩ := f.rangeRestrict.exists_rightInverse_of_surjective f.range_rangeRestrict
  obtain ⟨g, hg⟩ := s.exists_extend
  let π := I.subtype.comp (g.comp T.mkQ)
  refine ⟨π, ?_, fun x => (g (T.mkQ x)).property, ?_⟩
  · intro x hx
    simp only [π, LinearMap.comp_apply, T.mkQ_apply, (Submodule.Quotient.mk_eq_zero T).mpr hx,
      map_zero]
  intro x hx
  refine ⟨I.sub_mem hx (g (T.mkQ x)).property, ?_⟩
  let u : I := ⟨x, hx⟩
  let y := f.rangeRestrict u
  have gs : g (T.mkQ x) = s y := LinearMap.congr_fun hg y
  have fs : f (s y) = T.mkQ x := congrArg Subtype.val (LinearMap.congr_fun hs y)
  change x - π x ∈ T
  rw [← Submodule.Quotient.mk_eq_zero, ← T.mkQ_apply, map_sub, sub_eq_zero]
  change T.mkQ x = f (g (T.mkQ x))
  rw [gs, fs]

variable {E J : Type} [Fintype J] [DecidableEq E]

def star (W : Finset E) (p : E → P) (q : E → K) : P :=
  ∑ h ∈ W, q h • p h

theorem recover (W U : Finset E) (p : E → P) (q z : E → K) (Q : J → E → K)
    (c : J → K) (f : P) (π : P →ₗ[K] P)
    (old : π (star W p z) = 0)
    (err : π (star W p q - f) = 0)
    (agree : ∀ h ∈ W, h ∉ U → π (p h) = 0 ∨ q h = z h + ∑ j, c j * Q j h) :
    f = star (W ∩ U) (fun h => π (p h)) (fun h => q h - z h - ∑ j, c j * Q j h)
      + (f - π f) + ∑ j, c j • π (star W p (Q j)) := by
  rw [map_sub, sub_eq_zero] at err
  let r := fun h => q h - z h - ∑ j, c j * Q j h
  have drop : star (W ∩ U) (fun h => π (p h)) r = star W (fun h => π (p h)) r := by
    apply sum_subset inter_subset_left
    intro h hw hn
    have hu : h ∉ U := fun hh => hn (mem_inter.mpr ⟨hw, hh⟩)
    rcases agree h hw hu with hp|heq
    · simp [hp]
    · simp [r, heq]
  have key : star W (fun h => π (p h)) r = π (star W p q) - π (star W p z)
      - ∑ j, c j • π (star W p (Q j)) := by
    simp only [star, r, sub_smul, sum_smul, mul_smul, sum_sub_distrib,
      map_sum, map_smul, Finset.smul_sum]
    rw [sum_comm (s := W)]
  rw [drop, key, old, err]
  abel

#print axioms restore
#print axioms recover
end BinarySplit
