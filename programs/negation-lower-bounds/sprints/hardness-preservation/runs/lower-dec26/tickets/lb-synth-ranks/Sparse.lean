import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace Sparse

/-- The two cases in padding the conditional law onto disjoint copies.
Here b is the product acceptance on one copy. -/
theorem dilution (a b K η : ℝ) (pa : a ≤ 1) (pe : 0 ≤ η) (err : η ≤ 1/2)
    (hit : 1 - η ≤ K * b) (pad : K = 1 ∨ K * a ≤ 1/2) (pos : 0 < K) :
    a - η ≤ b := by
  rcases pad with one | small
  · rw [one,one_mul] at hit
    linarith
  · have h : K * a ≤ K * b := by linarith
    have ab := le_of_mul_le_mul_left h pos
    linarith

/-- If mass a is padded using ceil(M/a) copies and the hit probability
exceeds 1/2, then the output law pays for a even when its mass is tiny. -/
theorem charge (a b M K : ℝ) (pa : 0 ≤ a) (pb : 0 ≤ b)
    (le : a ≤ M) (upper : (K-1)*a ≤ M) (hit : 1/2 ≤ K * b) :
    a ≤ 4 * M * b := by
  have ka : K*a ≤ 2*M := by linarith
  nlinarith [mul_le_mul_of_nonneg_right ka pb, mul_le_mul_of_nonneg_left hit pa]

/-- For 1 ≤ j ≤ d the row ratio is at most (j+3*l)/(32*d).
These coefficients dominate the j^2 geometric sum without passing to
infinite series. -/
private theorem decay (j : ℕ) :
    ((j:ℝ) + 1)^2 * ((1:ℝ)/8)^j ≤ (1/2:ℝ)^j := by
  induction j with
  | zero => norm_num
  | succ j ih =>
    rw [Nat.cast_succ,pow_succ ((1:ℝ)/8), pow_succ ((1:ℝ)/2)]
    have aux : ((j:ℝ) + 1 + 1)^2 ≤ 4*((j:ℝ)+1)^2 := by
      nlinarith [Nat.cast_nonneg (α := ℝ) j]
    nlinarith [mul_le_mul_of_nonneg_right aux (pow_nonneg
      (show (0:ℝ) ≤ 1/8 by norm_num) j)]

private theorem geom (d : ℕ) : (∑ j ∈ range d, (1/2:ℝ)^j) = 2 - 2*(1/2:ℝ)^d := by
  induction d with
  | zero => simp
  | succ d ih => rw [sum_range_succ, ih, pow_succ]; ring

/-- Here a j is the mass using length j+1. -/
theorem expected (a : ℕ → ℝ) (d : ℕ) (l b : ℝ) (hl : 1 ≤ l) (hb : 0 ≤ b)
    (large : 3*l ≤ d)
    (mass : ∀ j < d, a j ≤ 8 * (((j:ℝ)+1+3*l)/(32*d))^(j+1) * b) :
    d * (∑ j ∈ range d, ((j:ℝ)+1)*a j) ≤ 2*l*b := by
  have hd : 0 < (d:ℝ) := by linarith
  rw [mul_sum]
  calc
    _ ≤ ∑ j ∈ range d, l * b * (1/2:ℝ)^j := by
      refine sum_le_sum fun j hj => ?_
      have h : (j:ℝ)+1 ≤ d := by exact_mod_cast Nat.succ_le_of_lt (mem_range.mp hj)
      have pj : 0 ≤ (j:ℝ) := Nat.cast_nonneg _
      let x := ((j:ℝ)+1+3*l)/(32*d)
      have nonneg : 0 ≤ x := div_nonneg (by linarith) (by linarith)
      have tiny : x ≤ 1/8 := (div_le_iff₀ (by linarith : 0 < 32*(d:ℝ))).2 (by linarith)
      have eq : 32 * (d:ℝ) * x = j+1+3*l := by
        unfold x
        exact mul_div_cancel₀ _ (by linarith)
      have bound : (d:ℝ)*8*x ≤ ((j:ℝ)+1)*l := by nlinarith
      calc
        _ ≤ (d:ℝ) * (((j:ℝ)+1) * (8 * x^(j+1) * b)) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
            (mass j (mem_range.mp hj)) (by linarith)) hd.le
        _ = (d*8*x) * x^j * (((j:ℝ)+1)*b) := by rw [pow_succ]; ring
        _ ≤ (((j:ℝ)+1)*l) * (1/8:ℝ)^j * (((j:ℝ)+1)*b) :=
          mul_le_mul_of_nonneg_right (mul_le_mul bound
            (pow_le_pow_left₀ nonneg tiny j) (pow_nonneg nonneg _)
            (mul_nonneg (by linarith) (by linarith))) (mul_nonneg (by linarith) hb)
        _ = l * b * (((j:ℝ)+1)^2 * (1/8:ℝ)^j) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left (decay j) (mul_nonneg (by linarith) hb)
    _ ≤ _ := by
      rw [← mul_sum, geom]
      nlinarith [mul_nonneg (mul_nonneg (show 0 ≤ l by linarith) hb)
        (pow_nonneg (show (0:ℝ) ≤ 1/2 by norm_num) d)]

#print axioms dilution
#print axioms charge
#print axioms expected

end Sparse
