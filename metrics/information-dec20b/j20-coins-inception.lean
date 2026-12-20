import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenCompression
open Finset

/-- Exact compression of one block in an arbitrary fixed environment.
The two index alphabets of hidden assignments can differ. -/
theorem replace_block {I U V : Type} (s : Finset I)
    (u : Finset U) (v : Finset V) (a : I → U → ℝ) (b : I → V → ℝ)
    (gram : ∀ i ∈ s, ∀ j ∈ s,
      (∑ k ∈ u, a i k * a j k) = ∑ k ∈ v, b i k * b j k)
    (c : I → ℝ) :
    (∑ k ∈ u, (∑ i ∈ s, c i * a i k)^2) =
    ∑ k ∈ v, (∑ i ∈ s, c i * b i k)^2 := by
  have expand {K : Type} (w : Finset K) (f : I → K → ℝ) :
      (∑ k ∈ w, (∑ i ∈ s, c i * f i k)^2) =
      ∑ i ∈ s, ∑ j ∈ s, c i*c j*(∑ k ∈ w, f i k*f j k) := by
    simp only [pow_two, sum_mul]
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    simp only [mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro j _
    apply sum_congr rfl
    intro k _
    ring
  rw [expand u a, expand v b]
  apply sum_congr rfl
  intro i hi
  apply sum_congr rfl
  intro j hj
  rw [gram i hi j hj]

/-- For two balanced cuts of 24n sites we may orient the columns
so two opposite corners each contain at least 4n sites. -/
theorem corners (a b c d n : ℕ)
    (r : 8*n ≤ a+b) (s : 8*n ≤ c+d)
    (u : 8*n ≤ a+c) (v : 8*n ≤ b+d) :
    (4*n ≤ a ∧ 4*n ≤ d) ∨ (4*n ≤ b ∧ 4*n ≤ c) := by
  omega

/-- A nonzero scalar quadratic form on an individual product family
need not be identifiable. On all sums of two, polarization suffices. -/
theorem pair_tomography (xx yy xy : ℝ)
    (diag1 : xx+2*xx+xx=0) (diag2 : yy+2*yy+yy=0)
    (pair : xx+2*xy+yy=0) : xy=0 := by
  linarith

end HiddenCompression
#print axioms HiddenCompression.replace_block
#print axioms HiddenCompression.corners
#print axioms HiddenCompression.pair_tomography
