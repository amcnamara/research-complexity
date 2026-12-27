import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith

/-! Integer accounting for the interval argument in jump_budget.md. -/
namespace JumpBudget
open Finset

/-- Reserve j places per rank, retaining the original additive allowance. -/
theorem residual {live own w j len S : ℕ} (hj : j ≤ w)
    (cover : own + j*len ≤ live) (win : live ≤ w*len+S) :
    own ≤ (w-j)*len+S := by
  have h : (w-j)*len+j*len=w*len := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hj]
  omega

/-- Apply this once to the union of all surplus subtrees. -/
theorem overflow {live total w len S : ℕ}
    (cover : total + w*len ≤ live) (win : live ≤ w*len+S) :
    total ≤ S := by omega

theorem charge {initial rest w D S : ℕ} (hw : 1 ≤ w)
    (p : initial ≤ w*D + S) (q : rest ≤ S) :
    initial + rest ≤ (D+2*S)*w := by
  have h := Nat.mul_le_mul_left (2*S) hw
  rw [Nat.mul_one] at h
  rw [Nat.add_mul, Nat.mul_comm D w]
  omega

/-- b counts maximal address runs. The receiver of width zero is padded
with zero terms. A cut is given the total initial and overflow allowance. -/
theorem count (F : ℕ → ℕ → ℕ) (C : ℕ)
    (base : ∀ w, F 0 w = 0)
    (step : ∀ b w, F (b+1) w ≤ C*w + ∑ v ∈ range (w+1), F b v)
    (b w : ℕ) :
    F b w + C ≤ C * (w+b).choose b := by
  induction b generalizing w with
  | zero => simp [base]
  | succ b ih =>
    have s : (∑ v ∈ range (w+1), (F b v+C)) ≤
        ∑ v ∈ range (w+1), C * (v+b).choose b := by
      exact sum_le_sum (fun i _ => ih i)
    rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, Nat.cast_id, ← mul_sum,
      Nat.sum_range_add_choose, Nat.mul_comm (w+1) C, Nat.mul_add, Nat.mul_one] at s
    rw [← Nat.add_assoc w b 1]
    have bound := step b w
    omega

#print axioms residual
#print axioms overflow
#print axioms charge
#print axioms count
end JumpBudget
