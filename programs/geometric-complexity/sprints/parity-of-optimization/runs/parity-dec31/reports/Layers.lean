import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Layers
open Finset

section Elimination
variable {K E V Z I : Type} [Field K] [AddCommGroup E] [Module K E]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup Z] [Module K Z] [FiniteDimensional K Z]

/-- In the fixed part of the readings, at least j-h different rows
survive removal of the ports. Only the projection must be injective. -/
theorem rowSupport (p : V →ₗ[K] E) (r : V →ₗ[K] Z) (z : Z →ₗ[K] E)
    (f : E →ₗ[K] (I → K)) (S : Finset I)
    (hi : Function.Injective (fun v => f (p v + z (r v))))
    (out : ∀ v : LinearMap.ker r, ∀ i ∉ S, f (p v.val) i = 0) :
    Module.finrank K V ≤ Module.finrank K Z + S.card := by
  let g : LinearMap.ker r →ₗ[K] (↥S → K) :=
    { toFun := fun v i => f (p v.val) i.val
      map_add' := by intro x y; ext i; simp
      map_smul' := by intro c x; ext i; simp }
  have inj : Function.Injective g := by
    intro x y eq
    apply Subtype.ext
    apply hi
    change f (p x.val + z (r x.val)) = f (p y.val + z (r y.val))
    rw [LinearMap.mem_ker.mp x.property,LinearMap.mem_ker.mp y.property,map_zero,
      add_zero,add_zero]
    ext i
    by_cases h : i ∈ S
    · exact congrFun eq ⟨i,h⟩
    · rw [out x i h,out y i h]
  have bound := LinearMap.finrank_le_finrank_of_injective inj
  simp only [Module.finrank_pi,Fintype.card_coe] at bound
  have dim := r.finrank_range_add_finrank_ker
  have le := Submodule.finrank_le (LinearMap.range r)
  omega
end Elimination

/-- A neighborhood with maximal deficit can be removed. -/
theorem remove {I : Type} [DecidableEq I] (u v : Finset I)
    (size : Finset I → ℕ) (L h : ℕ) (dis : Disjoint u v)
    (sub : size (u ∪ v) ≤ size u + size v)
    (best : ∀ w, L * w.card + size u ≤ L * u.card + size w)
    (rich : 2*h ≤ u.card → L * u.card ≤ size u)
    (strict : u.Nonempty → size u < L * u.card) :
    (u = ∅ ∨ u.card < 2*h) ∧ L * v.card ≤ size v := by
  constructor
  · rcases u.eq_empty_or_nonempty with e|ne
    · exact Or.inl e
    · exact Or.inr (lt_of_not_ge fun ge => not_lt_of_ge (rich ge) (strict ne))
  · have b := best (u ∪ v)
    rw [card_union_of_disjoint dis,mul_add] at b
    omega

theorem margin (d j h a : ℕ) (marks : 2*h ≤ j) (bits : 8*a ≤ d) :
    a*j + a*h + a*j + a*j ≤ d*(j-h) := by
  have b := Nat.mul_le_mul bits (show j ≤ 2*(j-h) by omega)
  nlinarith [Nat.mul_le_mul_left a marks]

/-- Reuse of the same two strict comparisons across all words in a row. -/
theorem field (p t : ℤ) (ht : t < 0)
    (h : 5*p + 2*t < 0 ∧ 4*p + 2*t < 0 ∨ 0 < 4*p + 2*t) :
    max (5*p + 2*t) 0 - max (4*p + 2*t) 0 = if 0 < 4*p + 2*t then p else 0 := by
  split <;> omega

/-- The sets fixed independently in the surviving rows are disjoint. -/
theorem occupied {I J : Type} [DecidableEq I] [DecidableEq J]
    (S : Finset I) (C : I → Finset J) (j h d : ℕ)
    (rank : j ≤ h + S.card) (weight : ∀ i ∈ S, d ≤ (C i).card) :
    d * (j-h) ≤ (S.biUnion fun i => (C i).image (fun a => (i,a))).card := by
  have dis : Set.PairwiseDisjoint (↑S : Set I)
      (fun i => (C i).image (fun a => (i,a))) := by
    intro i _ l _ ne
    apply disjoint_left.mpr
    intro x hx hy
    obtain ⟨a,_,rfl⟩ := mem_image.mp hx
    obtain ⟨b,_,e⟩ := mem_image.mp hy
    exact ne (congrArg Prod.fst e.symm)
  rw [card_biUnion dis]
  calc
    _ ≤ d*S.card := Nat.mul_le_mul_left _ (by omega)
    _ = ∑ _i ∈ S, d := by simp [Nat.mul_comm]
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      rw [card_image_of_injective _ (fun a b e => congrArg Prod.snd e)]
      exact weight i hi

#print axioms occupied
#print axioms rowSupport
#print axioms remove
#print axioms margin
#print axioms field
end Layers
