import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finite

/- Separate extension fields for the summands. The samples are fixed
   simultaneously for every entry of the identity matrix. -/
namespace ExtensionCharge
open Finset Module

variable {I B X K : Type*} [Fintype I] [Fintype B] [Fintype X] [DecidableEq X]
  [Field K] {E : I → Type*} [∀ i, Field (E i)] [∀ i, Algebra K (E i)]
  [∀ i, Module.Finite K (E i)]

theorem charge (l : ∀ i, E i →ₗ[K] K) (a b : X → B → ∀ i, E i)
    (identity : ∀ x y, (∑ s, ∑ i, l i (a x s i * b y s i)) =
      if x = y then 1 else 0) :
    Fintype.card X ≤ Fintype.card B * ∑ i, finrank K (E i) := by
  let test (y : X) : (B → ∀ i, E i) →ₗ[K] K :=
    { toFun := fun v => ∑ s, ∑ i, l i (v s i * b y s i)
      map_add' := by
        intro v w
        simp only [Pi.add_apply, add_mul, map_add, sum_add_distrib]
      map_smul' := by
        intro c v
        simp only [Pi.smul_apply, smul_mul_assoc, map_smul, RingHom.id_apply,
          Finset.smul_sum] }
  have lin : LinearIndependent K a := by
    rw [Fintype.linearIndependent_iff]
    intro g h y
    have hy := congrArg (test y) h
    have act (x : X) : test y (a x) = if x = y then 1 else 0 := identity x y
    rw [map_sum, map_zero] at hy
    simpa [map_smul, act] using hy
  have size := lin.fintype_card_le_finrank
  rw [Module.finrank_pi_fintype, Module.finrank_pi_fintype, sum_const, card_univ,
    smul_eq_mul] at size
  exact size

#print axioms ExtensionCharge.charge
end ExtensionCharge
