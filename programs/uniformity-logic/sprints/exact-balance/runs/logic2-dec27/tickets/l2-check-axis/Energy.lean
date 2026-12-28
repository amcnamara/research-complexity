import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AxisCheck
open Finset

-- Multiply a Taylor series by (x - z)/(1 - x*z). At time t the
-- state holds coefficients only through degree t-1.
def memVal (x : ℝ) (a : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | t+1 => a t + x * memVal x a t

def pass (x : ℝ) (a : ℕ → ℝ) (t : ℕ) : ℝ :=
  x * a t - (1 - x^2) * memVal x a t

theorem coeff (x : ℝ) (a : ℕ → ℝ) (t : ℕ) :
    pass x a 0 = x * a 0 ∧
    pass x a (t+1) - x * pass x a t = x * a (t+1) - a t := by
  constructor
  · simp [pass, memVal]
  · simp only [pass, memVal]
    ring

theorem energy (x : ℝ) (a : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range n, pass x a i ^ 2) + (1 - x^2) * memVal x a n ^ 2 =
      ∑ i ∈ range n, a i ^ 2 := by
  induction n with
  | zero => simp [memVal]
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, ← ih]
    unfold pass
    rw [memVal]
    ring

def cascade : List ℝ → (ℕ → ℝ)
  | [] => fun i => if i = 0 then 1 else 0
  | x :: rest => pass x (cascade rest)

theorem contract (xs : List ℝ) (h : ∀ x ∈ xs, x^2 ≤ 1) (n : ℕ) :
    (∑ i ∈ range (n+1), cascade xs i ^ 2) ≤ 1 := by
  induction xs with
  | nil => simp [cascade]
  | cons x xs ih =>
    have hx := h x (by simp)
    have hr := ih (fun t ht => h t (List.mem_cons_of_mem _ ht))
    have aux := mul_nonneg (sub_nonneg.mpr hx) (sq_nonneg (memVal x (cascade xs) (n+1)))
    rw [cascade]
    linarith only [energy x (cascade xs) (n+1), aux, hr]

theorem bounded (xs : List ℝ) (h : ∀ x ∈ xs, x^2 ≤ 1) (n : ℕ) :
    |cascade xs n| ≤ 1 := by
  rw [← sq_le_one_iff_abs_le_one]
  exact le_trans (single_le_sum (f := fun i => cascade xs i ^ 2)
    (fun i _ => sq_nonneg _) (show n ∈ range (n+1) by simp)) (contract xs h n)

-- Apply any finite coefficient interpolation identity to a short
-- polynomial. The two error terms come from the coefficient budget
-- and from the sampled values, respectively.
theorem reconstruct (xs : List ℝ) (h : ∀ x ∈ xs, x^2 ≤ 1)
    (m : ℕ) (hm : 0 < m) (c : ℕ → ℝ) (b : ℝ) (hb : 0 ≤ b)
    (tests : Finset ℕ) (w z : ℕ → ℝ)
    (identity : ∀ t < m,
       (if t = 0 then 1 else 0) = b * cascade xs t + ∑ i ∈ tests, w i * z i ^ t) :
    |c 0| ≤ b * (∑ t ∈ range m, |c t|) +
      ∑ i ∈ tests, |w i| * |∑ t ∈ range m, c t * z i ^ t| := by
  have eq : c 0 = (∑ t ∈ range m, b * (c t * cascade xs t)) +
      ∑ i ∈ tests, w i * ∑ t ∈ range m, c t * z i ^ t := by
    calc
      c 0 = ∑ t ∈ range m, c t * (if t = 0 then 1 else 0) := by
        simp [mul_ite, hm]
      _ = ∑ t ∈ range m, (b * (c t * cascade xs t) +
          ∑ i ∈ tests, w i * (c t * z i ^ t)) := by
        refine sum_congr rfl ?_
        intro t ht
        rw [identity t (mem_range.mp ht), mul_add, mul_sum]
        congr 1
        · ring
        · refine sum_congr rfl (fun i _ => ?_)
          ring
      _ = _ := by rw [sum_add_distrib, sum_comm (s := range m) (t := tests)]
                  simp only [mul_sum]
  rw [eq, mul_sum]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun t _ => ?_)
    rw [abs_mul, abs_of_nonneg hb, abs_mul]
    exact mul_le_mul_of_nonneg_left
      (mul_le_of_le_one_right (abs_nonneg _) (bounded xs h t)) hb
  · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul]

#print axioms coeff
#print axioms energy
#print axioms contract
#print axioms bounded
#print axioms reconstruct
end AxisCheck
