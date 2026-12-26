import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The last-coordinate functional and the product argument.
The signed measures, clause construction, pivots and counting are hand proofs. -/
namespace UnaryDensity

def extract (z : ℤ) (steps : ℕ → ℤ) : ℕ → ℤ
  | 0 => z
  | i+1 => steps i - 2 * extract z steps i

theorem recover (n t : ℕ) (u : ℤ) (a b c : ℕ → ℤ) :
    extract ((a 0 + u) - u) (fun i =>
      (a i + b i + a (i+1) + (if i < n then u else 0)) +
      (a i + c i) - (b i + c i) - (if i < n then u else 0)) t = a t := by
  induction t with
  | zero => simp [extract]
  | succ i ih => rw [extract, ih]; ring

theorem norm (z : ℤ) (steps : ℕ → ℤ) (hz : |z| ≤ 2)
    (hs : ∀ i, |steps i| ≤ 4) (t : ℕ) :
    |extract z steps t| + 4 ≤ 6 * (2 : ℤ)^t := by
  induction t with
  | zero => rw [extract, pow_zero]; omega
  | succ i ih =>
    rw [extract, pow_succ]
    have h := hs i
    rw [abs_eq_max_neg] at h ih ⊢
    omega

theorem target (n l : ℕ) :
    3 * extract 0 (fun i => if i < n then 0 else 1) (n+l) =
      1 - (-2 : ℤ)^l := by
  have start : ∀ i ≤ n, extract 0 (fun j => if j < n then 0 else 1) i = 0 := by
    intro i
    induction i with
    | zero => simp [extract]
    | succ i ih =>
      intro hi
      rw [extract, if_pos (show i < n by omega), ih (by omega)]
      ring
  induction l with
  | zero => simp [start n le_rfl]
  | succ i ih =>
    rw [← Nat.add_assoc, extract, if_neg (show ¬ n+i < n by omega), pow_succ]
    omega

variable {I J : Type}

-- x and y evaluate separate assignments. No assumption on the correction matrix.
theorem independent (s : Finset I) (t : Finset J)
    (g w : I → ℤ) (h : J → ℤ) (a : I → J → ℤ)
    (binary : ∑ i ∈ s, w i * g i = 1) :
    (∑ i ∈ s, g i * (w i - ∑ j ∈ t, a i j * h j)) +
    (∑ j ∈ t, (∑ i ∈ s, a i j * g i) * h j) = 1 := by
  simp only [mul_sub, Finset.sum_sub_distrib, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm (s := t)]
  simp only [mul_comm (g _) (w _), binary, ← mul_assoc, mul_comm (g _) (a _ _),
    sub_add_cancel]

-- After applying the product of signed measures to a separated identity.
theorem dualBound (s : Finset I) (a f : I → ℚ) (z cap : ℚ)
    (eq : ∑ i ∈ s, a i * f i = z) (bound : ∀ i ∈ s, |f i| ≤ cap) :
    |z| ≤ (∑ i ∈ s, |a i|) * cap := by
  rw [← eq, Finset.sum_mul]
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  exact Finset.sum_le_sum fun i hi => by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (bound i hi) (abs_nonneg _)

#print axioms recover
#print axioms norm
#print axioms target
#print axioms independent
#print axioms dualBound
end UnaryDensity
