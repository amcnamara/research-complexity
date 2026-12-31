import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Tactic.Linarith

namespace BlockMaximum

/-- The subtree indicators are dual to the ordered contrasts at the
second and third child of every chosen node. -/
theorem independent {I E : Type*} [Fintype I] [DecidableEq I]
    [AddCommGroup E] [Module ℝ E] (v : I → E) (test : I → E →ₗ[ℝ] ℝ)
    (delta : ∀ i j, test i (v j) = if i = j then 1 else 0) :
    LinearIndependent ℝ v := by
  rw [Fintype.linearIndependent_iff]
  intro c eq i
  have h := congrArg (test i) eq
  simpa only [map_sum, map_smul, smul_eq_mul, delta, mul_ite, mul_one,
    mul_zero, Finset.sum_ite_eq, Finset.mem_univ, if_true, map_zero] using h

/-- Here p is the number of affordable completed triples,
T = u + r and B is strictly below r. -/
def completed (u r B : ℕ) := B*u/(u+r-B)

theorem price {u r B : ℕ} (low : B < r) :
    completed u r B ≤ B ∧
    (u+r) * completed u r B ≤ B * (u+completed u r B) := by
  let p := completed u r B
  have bound : p * (u+r-B) ≤ B*u := Nat.div_mul_le_self _ _
  have pos : 0 < u+r-B := by omega
  have eq : u+r-B+B = u+r := by omega
  constructor
  · have h : p * (u+r-B) ≤ B * (u+r-B) :=
      bound.trans (Nat.mul_le_mul_left _ (by omega))
    exact Nat.le_of_mul_le_mul_right h pos
  · change (u+r)*p ≤ B*(u+p)
    rw [← eq, Nat.add_mul, Nat.mul_add, Nat.mul_comm (u+r-B)]
    exact Nat.add_le_add_right bound _

/-- Every maximum has the same three counts, even if it discards old
readings or computes combinations of many new tree nodes at once. -/
theorem maximum {u r B i d e : ℕ} (low : B < r) (old : i ≤ u) (cost : d ≤ e)
    (valid : (u+r)*e ≤ B*(i+d))
    (large : u+2*completed u r B ≤ i+d+e) :
    i = u ∧ d = completed u r B ∧ e = completed u r B := by
  have pos : 0 < u+r-B := by omega
  have up : e ≤ completed u r B := by
    rw [completed, Nat.le_div_iff_mul_le pos]
    have h := valid.trans (Nat.mul_le_mul_left B (Nat.add_le_add old cost))
    have eq : u+r-B+B = u+r := by omega
    rw [← eq, Nat.add_mul, Nat.mul_add, Nat.mul_comm (u+r-B)] at h
    omega
  omega

/-- A change of c proposed dimensions can alter the count of new
desired readings by at most c. -/
theorem swapBound {i e i' e' c : ℕ}
    (same : i+e = i'+e') (ratio : i ≤ e) (edit : i' ≤ i+c) (one : e' ≤ 1) :
    i' ≤ 1+2*c := by omega

/-- Compare the scalar to a child with a wholly new computation. -/
theorem discard {u r B C copied other : ℕ}
    (budget : C = 1+u+r+B) (need : 2*r ≤ other)
    (cheap : copied+other ≤ C) : copied+(r-B) ≤ 1+u ∨ r < B := by omega

#print axioms independent
#print axioms price
#print axioms maximum
#print axioms swapBound
#print axioms discard

end BlockMaximum
