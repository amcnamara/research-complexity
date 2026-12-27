import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Module.NatInt
import Mathlib.Algebra.Group.Even
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

open Finset

namespace FiberHull

/-- In characteristic two the sum over a cube vanishes if the
output is constant on a partition into even parts. -/
theorem evenLeaves {X L R : Type*} [DecidableEq L] [AddCommMonoid R]
    (cube : Finset X) (leaves : Finset L) (path : X → L) (answer : L → R)
    (binary : ∀ x : R, x + x = 0) (maps : ∀ x ∈ cube, path x ∈ leaves)
    (sizes : ∀ leaf ∈ leaves, Even (cube.filter (fun x => path x = leaf)).card) :
    ∑ x ∈ cube, answer (path x) = 0 := by
  rw [← sum_fiberwise_of_maps_to' maps answer]
  apply sum_eq_zero
  intro j hj
  obtain ⟨n, hn⟩ := sizes j hj
  rw [sum_const, hn, add_smul, binary]

/-- A linear combination of the coordinates and an affine offset
vanish on the exceptional corner if they do on every other point. -/
theorem corner {X I R : Type*} [DecidableEq X] [AddCommMonoid R]
    (cube : Finset X) (indices : Finset I) (x : X)
    (bit : I → X → R) (c : R) (hx : x ∈ cube)
    (binary : ∀ z : R, z+z = 0) (even : Even cube.card)
    (col : ∀ i ∈ indices, ∑ y ∈ cube, bit i y = 0)
    (rest : ∀ y ∈ cube.erase x, (∑ i ∈ indices, bit i y) + c = 0) :
    (∑ i ∈ indices, bit i x) + c = 0 := by
  have all : ∑ y ∈ cube, ((∑ i ∈ indices, bit i y) + c) = 0 := by
    obtain ⟨n, hn⟩ := even
    rw [sum_add_distrib, sum_comm, sum_eq_zero col, sum_const, hn, add_smul,
      binary, zero_add]
  rw [← sum_erase_add _ _ hx, sum_eq_zero rest, zero_add] at all
  exact all

/-- Selecting one erroneous shifted list per unsuccessful planted
corner is injective for a fixed split if the full shift is injective. -/
theorem loss {X D Y : Type*}
    (bad : Finset X) (err : Finset Y) (pick : X → D) (shift : X × D → Y)
    (recover : Function.Injective shift)
    (into : ∀ x ∈ bad, shift (x, pick x) ∈ err) : bad.card ≤ err.card := by
  apply card_le_card_of_injOn (fun x => shift (x, pick x))
  · exact into
  · intro x _ y _ h
    exact congrArg Prod.fst (recover h)

#print axioms evenLeaves
#print axioms corner
#print axioms loss
end FiberHull
