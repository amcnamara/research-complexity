import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Independent real-variable check of the short marker estimate.
   All identities are for finite prefixes, with no infinite sums or divisions
   by probabilities. -/
namespace CheckBits
open Finset

def state (x : ℝ) (a : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | i+1 => a i + x * state x a i

def out (x : ℝ) (a : ℕ → ℝ) (i : ℕ) : ℝ :=
  x * a i - (1-x^2) * state x a i

-- Multiplication of power series by (x-z)/(1-xz), coefficient by coefficient.
theorem step (x : ℝ) (a : ℕ → ℝ) (i : ℕ) :
    out x a (i+1) - x * out x a i = x * a (i+1) - a i := by
  simp only [out, state]
  ring

theorem energy (x : ℝ) (a : ℕ → ℝ) (m : ℕ) :
    (∑ i ∈ range m, (out x a i)^2) + (1-x^2) * (state x a m)^2 =
      ∑ i ∈ range m, (a i)^2 := by
  induction m with
  | zero => simp [state]
  | succ m ih =>
    rw [sum_range_succ, sum_range_succ, ← ih]
    simp only [out, state]
    ring

def cascade : List ℝ → (ℕ → ℝ) → (ℕ → ℝ)
  | [], a => a
  | x :: xs, a => out x (cascade xs a)

theorem contract (xs : List ℝ) (hx : ∀ x ∈ xs, x^2 ≤ 1)
    (a : ℕ → ℝ) (m : ℕ) :
    (∑ i ∈ range m, (cascade xs a i)^2) ≤ ∑ i ∈ range m, (a i)^2 := by
  induction xs with
  | nil => simp [cascade]
  | cons x xs ih =>
    have h : 0 ≤ 1-x^2 := sub_nonneg.mpr (hx x (by simp))
    have hs := mul_nonneg h (sq_nonneg (state x (cascade xs a) m))
    rw [cascade]
    exact le_trans (le_of_le_of_eq (le_add_of_nonneg_right hs)
      (energy x (cascade xs a) m)) (ih (fun y hy => hx y (by simp [hy])))

theorem coefficients (xs : List ℝ) (hx : ∀ x ∈ xs, x^2 ≤ 1)
    (a : ℕ → ℝ) (m : ℕ) (ha : ∑ i ∈ range m, (a i)^2 ≤ 1)
    (i : ℕ) (hi : i < m) : |cascade xs a i| ≤ 1 := by
  have term : (cascade xs a i)^2 ≤ ∑ j ∈ range m, (cascade xs a j)^2 :=
    single_le_sum (f := fun j => (cascade xs a j)^2) (fun j _ => sq_nonneg _)
      (mem_range.mpr hi)
  have hh := term.trans ((contract xs hx a m).trans ha)
  rw [abs_le]
  constructor <;> nlinarith

-- E is an absolute error allowance on the retained event of mass b.
-- r is the magnitude of the leading coefficient, t the coefficient norm,
-- v bounds the finite samples, and h stands for the square of the side.
theorem absoluteMass (b E h m a L y r t v : ℝ)
    (hb : 0 ≤ b) (hh : 0 ≤ h) (ha : 0 ≤ a) (hl : 0 ≤ L)
    (lead : b ≤ r + E) (sample : r ≤ a * (t + L*v))
    (norm : t ≤ h*b + m*E) (mix : v ≤ 3*h*b*y + (m+1)*E)
    (gain : 4*a*h ≤ 1) (tail : 3*L*y ≤ 1) :
    b ≤ 2*(1 + a*(m + L*(m+1)))*E := by
  have small := mul_le_mul_of_nonneg_right tail (mul_nonneg hh hb)
  have sum : t + L*v ≤ 2*h*b + (m + L*(m+1))*E := by
    linarith only [norm, mul_le_mul_of_nonneg_left mix hl, small]
  linarith only [lead, sample, mul_le_mul_of_nonneg_left sum ha,
    mul_le_mul_of_nonneg_right gain hb]

#print axioms step
#print axioms energy
#print axioms contract
#print axioms coefficients
#print axioms absoluteMass
end CheckBits
