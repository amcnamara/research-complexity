import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

open Finset
namespace Equalize

/-- A change on an independent site has exactly its effect on a reference path. -/
theorem local_effect {ι G : Type} [AddCommGroup G]
    (f : (ι → Bool) → G) (N : ι → Prop)
    (off on' : (ι → Bool) → (ι → Bool))
    (locality : ∀ x y, (∀ j, N j → x j = y j) →
      f (on' x) - f (off x) = f (on' y) - f (off y))
    (actual reference : ι → Bool)
    (replay : ∀ j, N j → actual j = reference j)
    (top bottom : ι → Bool)
    (a : top = on' actual) (b : bottom = off actual) :
    f top - f bottom = f (on' reference) - f (off reference) := by
  rw [a,b]
  exact locality actual reference replay

/-- Correcting every coordinate of the histogram equalizes the total effect. -/
theorem sum_effect {ι G : Type} [AddCommGroup G] (u : Finset ι)
    (a target : ι → ℕ) (effect : ι → G)
    (bounded : ∀ i ∈ u, a i ≤ target i) :
    (∑ i ∈ u, a i • effect i) + (∑ i ∈ u, (target i-a i) • effect i) =
      ∑ i ∈ u, target i • effect i := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← add_nsmul, Nat.add_sub_of_le (bounded i hi)]

/-- Supply for each colour, including all copies of the largest shortfall. -/
theorem supply (n D r L N c : ℕ) (pos : 0 < N)
    (number : 16*D*r*n ≤ N) (bound : N*c ≤ 4*r*L) :
    4*D*(n*c) ≤ L := by
  apply Nat.le_of_mul_le_mul_left _ pos
  calc
    N*(4*D*(n*c)) = (4*D*n)*(N*c) := by ring
    _ ≤ (4*D*n)*(4*r*L) := Nat.mul_le_mul_left _ bound
    _ = (16*D*r*n)*L := by ring
    _ ≤ N*L := Nat.mul_le_mul_right _ number

/-- Every execution visits the same leading bin when one point has margin. -/
theorem shared_bin (x y lo W B : ℕ) (loss : x ≤ y+B) (gain : y ≤ x+B)
    (left : lo+B ≤ x) (right : x+B < lo+W) :
    lo ≤ y ∧ y < lo+W := by omega

#print axioms local_effect
#print axioms sum_effect
#print axioms supply
#print axioms shared_bin
end Equalize
