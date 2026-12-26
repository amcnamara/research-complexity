import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Tactic.Ring

namespace Support
open Finset Polynomial
variable {F : Type*} [Field F] {ι : Type*} [DecidableEq ι]

/-- Extract a chosen frequency from equally spaced samples. The coefficient
    vector can depend arbitrarily on the visible input. The readout cannot. -/
theorem extract (s : Finset ι) (z : ι → F) (inj : Set.InjOn z s)
    (i : ι) (hi : i ∈ s) :
    ∃ a : ℕ → F, ∀ c : ι → F,
      (∑ k ∈ range s.card, a k * ∑ j ∈ s, c j * z j ^ k) = c i := by
  let P := Lagrange.basis s z i
  have pd : P.natDegree < s.card := by
    rw [show P.natDegree = s.card-1 from Lagrange.natDegree_basis inj hi]
    have hp : 0 < s.card := card_pos.mpr ⟨i,hi⟩
    omega
  refine ⟨P.coeff, ?_⟩
  intro c
  simp only [mul_sum]
  rw [sum_comm]
  calc
    _ = ∑ j ∈ s, c j * P.eval (z j) := by
      refine sum_congr rfl fun j _ => ?_
      have aux := aeval_eq_sum_range' pd (z j)
      rw [coe_aeval_eq_eval] at aux
      rw [aux, mul_sum]
      refine sum_congr rfl fun k _ => ?_
      rw [smul_eq_mul]
      ring
    _ = c i := by
      rw [sum_eq_single_of_mem i hi]
      · rw [show P.eval (z i) = 1 from Lagrange.eval_basis_self inj hi, mul_one]
      · intro j hj ne
        rw [show P.eval (z j) = 0 from Lagrange.eval_basis_of_ne ne.symm hj, mul_zero]

#print axioms extract
end Support
