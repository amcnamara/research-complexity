import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The signed endpoint contrast is on two marginal lists.
The projection identity allows the fitted and erased terms to overlap. -/
open Matrix
namespace EndpointPayments

theorem centered (x y s : ℝ) :
    (x-s)*(y-s) - (x-s)*(1-y-s) = (x-s)*(2*y-1) := by ring

theorem cancel (p q p' q' x y s : ℝ)
    (hp : p = (x-s)*(y-s) + q) (hp' : p' = (x-s)*(1-y-s) + q') :
    (p-p')-(q-q') = (x-s)*(2*y-1) := by
  rw [hp, hp', ← centered]
  ring

theorem pair (x y s t : ℝ) :
    (x-s)*(2*y-1) - (x-t)*(2*y-1) = (t-s)*(2*y-1) := by ring

theorem projection {I J : Type} [Fintype I] [Fintype J] [DecidableEq I]
    (E A : Matrix I I ℝ) (D : Matrix I J ℝ) (Z G : Matrix J I ℝ)
    (m : ℝ) (readout : D * Z = A) (gram : A * Aᵀ = m • (1 : Matrix I I ℝ))
    (removed : E * D * G = 0) :
    trace (E * D * (Z-G) * Aᵀ) = m * trace E := by
  rw [Matrix.mul_sub, removed, sub_zero, Matrix.mul_assoc E D Z, readout,
    Matrix.mul_assoc, gram, Matrix.mul_smul, Matrix.mul_one, trace_smul, smul_eq_mul]

theorem variation_bound {I : Type} (s : Finset I) (w pay : I → ℝ)
    (m z r : ℝ) (hz : 0 < z) (sq : m = z*z)
    (pairing : ∑ i ∈ s, pay i = m*r)
    (bound : ∀ i ∈ s, pay i ≤ z*w i) :
    r*z ≤ ∑ i ∈ s, w i := by
  apply le_of_mul_le_mul_left _ hz
  have h := Finset.sum_le_sum bound
  rw [← Finset.mul_sum, pairing, sq] at h
  exact le_trans (by ring_nf; exact le_rfl) h

#print axioms centered
#print axioms cancel
#print axioms pair
#print axioms projection
#print axioms variation_bound
end EndpointPayments
