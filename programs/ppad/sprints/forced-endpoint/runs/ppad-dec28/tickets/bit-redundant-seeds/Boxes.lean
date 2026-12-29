import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Factorial.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A box with index N has length N+1. The signs in lag agree with
Cancellation.lean. Boxes are numbered from zero. -/
namespace Boxes
open Finset
noncomputable section

def box (N : ℕ) (f : ℤ → ℝ) (r : ℤ) :=
  (∑ t ∈ range (N+1), f (r-t)) / ((N:ℝ)+1)

def smooth (N : ℕ → ℕ) (a : ℕ) : ℕ → ℤ → ℝ
  | 0 => fun r => if r ≤ 0 then 1 else 0
  | m+1 => box (N a) (smooth N (a+1) m)

def size (N : ℕ → ℕ) (a : ℕ) : ℕ → ℕ
  | 0 => 0
  | m+1 => N a + size N (a+1) m

def lag (p : ℤ → ℝ) : ℕ → ℤ → ℝ
  | 0 => p
  | j+1 => fun r => lag p j (r-1) - lag p j r

theorem unit (N : ℕ → ℕ) (a m : ℕ) (r : ℤ) :
    0 ≤ smooth N a m r ∧ smooth N a m r ≤ 1 := by
  induction m generalizing a r with
  | zero => simp only [smooth]; split <;> norm_num
  | succ m ih =>
    rw [smooth, box]
    constructor
    · exact div_nonneg (sum_nonneg fun i _ => (ih _ _).1) (by positivity)
    apply (div_le_iff₀ (by positivity : (0:ℝ) < N a + 1)).mpr
    refine le_trans (sum_le_sum (s := range (N a + 1))
      (fun i _ => (ih (a+1) (r-i)).2)) ?_
    simp

theorem left (N : ℕ → ℕ) (a m : ℕ) (r : ℤ) (hr : r ≤ 0) :
    smooth N a m r = 1 := by
  induction m generalizing a r with
  | zero => simp [smooth, hr]
  | succ m ih =>
    rw [smooth, box, sum_congr rfl (g := fun _ => (1:ℝ)) (fun i _ => ih _ _ (by omega))]
    simp [div_self (show (N a:ℝ)+1 ≠ 0 by positivity)]

theorem right (N : ℕ → ℕ) (a m : ℕ) (r : ℤ) (hr : (size N a m:ℤ) < r) :
    smooth N a m r = 0 := by
  induction m generalizing a r with
  | zero => simp [size] at hr; simp [smooth, not_le.mpr hr]
  | succ m ih =>
    rw [smooth, box, sum_eq_zero, zero_div]
    intro i hi
    rw [size] at hr
    have := mem_range.mp hi
    exact ih _ _ (by omega)

theorem support (N : ℕ → ℕ) (a m j : ℕ) (r : ℤ)
    (hr : (size N a m:ℤ) + j < r) :
    lag (smooth N a m) j r = 0 := by
  induction j generalizing r with
  | zero => exact right N a m r (by omega)
  | succ j ih =>
    change lag (smooth N a m) j (r-1) - lag (smooth N a m) j r = 0
    rw [ih (r-1) (by omega), ih r (by omega), sub_zero]

theorem ends (n : ℕ) (f : ℤ → ℝ) (r : ℤ) :
    box n f (r-1) - box n f r = (f (r-1-n) - f r) / ((n:ℝ)+1) := by
  unfold box
  rw [← sub_div]
  congr 1
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ (fun t : ℕ => f (r-t)) (n+1)]
    rw [show r - ((n+1:ℕ):ℤ) = r-1-n by omega]
    linarith only [ih]

theorem endpoints (n j : ℕ) (f : ℤ → ℝ) (r : ℤ) :
    lag (box n f) (j+1) r =
    (lag f j (r-1-n) - lag f j r) / ((n:ℝ)+1) := by
  induction j generalizing r with
  | zero => exact ends n f r
  | succ j ih =>
    change lag (box n f) (j+1) (r-1) - lag (box n f) (j+1) r = _
    rw [ih, ih, show r-1-1-(n:ℤ) = r-1-n-1 by omega]
    simp only [lag]
    ring

def cost (N : ℕ → ℕ) (a : ℕ) : ℕ → ℝ
  | 0 => 1
  | j+1 => 2 / ((N a:ℝ)+1) * cost N (a+1) j

theorem sup (N : ℕ → ℕ) (a m j : ℕ) (hj : j ≤ m) (r : ℤ) :
    |lag (smooth N a m) j r| ≤ cost N a j := by
  induction j generalizing a m r with
  | zero =>
    rw [lag, abs_of_nonneg (unit N a m r).1]
    exact (unit N a m r).2
  | succ j ih =>
    cases m with
    | zero => omega
    | succ m =>
      have step : j ≤ m := by omega
      rw [smooth, endpoints, abs_div, abs_of_pos (by positivity : (0:ℝ) < N a + 1), cost]
      refine le_trans (div_le_div_of_nonneg_right
        ((abs_sub _ _).trans (add_le_add
          (ih (a+1) m step (r-1-N a)) (ih (a+1) m step r))) (by positivity)) ?_
      exact le_of_eq (by ring)

theorem append (N : ℕ → ℕ) (a j : ℕ) :
    cost N a (j+1) = cost N a j * (2 / ((N (a+j):ℝ)+1)) := by
  induction j generalizing a with
  | zero => simp [cost]
  | succ j ih =>
    rw [cost, ih, cost, show a+1+j = a+(j+1) by omega, mul_assoc]

theorem scaled (N : ℕ → ℕ) (C : ℝ) (hC : 0 ≤ C) (m j : ℕ) (hj : j ≤ m)
    (length : ∀ i < m, 2 / ((N i:ℝ)+1) ≤ (i+1:ℝ) * C) :
    cost N 0 j ≤ j.factorial * C ^ j := by
  induction j with
  | zero => simp [cost]
  | succ j ih =>
    rw [append, zero_add, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, pow_succ]
    refine (mul_le_mul (ih (by omega)) (length j hj) (by positivity) (by positivity)).trans ?_
    exact le_of_eq (by ring)

#print axioms append
#print axioms scaled
#print axioms unit
#print axioms left
#print axioms right
#print axioms support
#print axioms ends
#print axioms endpoints
#print axioms sup
end
end Boxes
