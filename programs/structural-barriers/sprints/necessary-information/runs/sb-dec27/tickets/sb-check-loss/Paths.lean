import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Count heavy answer paths, allowing the next law to depend on the
entire restricted table cell. A forbidden child gets weight zero. -/
noncomputable section
namespace AnswerPaths
open Finset

variable {X A : Type*} (w : X → A → ℝ) (step : X → A → X)

def mass : (n : ℕ) → X → (Fin n → A) → ℝ
  | 0, _, _ => 1
  | n+1, x, a => w x (a 0) * mass n (step x (a 0)) (Fin.tail a)

lemma nonnegative (pos : ∀ x a, 0 ≤ w x a) (n : ℕ) (x : X) (a : Fin n → A) :
    0 ≤ mass w step n x a := by
  induction n generalizing x with
  | zero => simp [mass]
  | succ n ih => exact mul_nonneg (pos x _) (ih _ _)

variable [Fintype A]

theorem moment (k : ℕ) (C : ℝ) (pos : ∀ x a, 0 ≤ w x a) (hc : 0 ≤ C)
    (cap : ∀ x, (∑ a, w x a ^ k) ≤ C) (n : ℕ) (x : X) :
    ∑ a, mass w step n x a ^ k ≤ C ^ n := by
  induction n generalizing x with
  | zero => simp [mass]
  | succ n ih =>
    rw [← (Fin.consEquiv (n := n) (fun _ => A)).sum_comp, Fintype.sum_prod_type]
    change (∑ a : A, ∑ b : Fin n → A,
      mass w step (n+1) x (Fin.cons a b) ^ k) ≤ _
    simp only [mass, Fin.cons_zero, Fin.tail_cons, mul_pow, ← mul_sum]
    calc
      _ ≤ ∑ a, w x a ^ k * C ^ n :=
            sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (ih _) (pow_nonneg (pos x _) k)
      _ ≤ _ := by
        rw [← sum_mul, pow_succ']
        exact mul_le_mul_of_nonneg_right (cap x) (pow_nonneg hc n)

/-- Take one exact answer string per retained tuple. The combined letter and
answer words distinguish the tuples even if individual letters repeat. -/
theorem count {Y : Type*} [Fintype Y] (k n : ℕ) (C p : ℝ)
    (pos : ∀ x a, 0 ≤ w x a) (hc : 0 ≤ C) (hp : 0 ≤ p)
    (cap : ∀ x, (∑ a, w x a ^ k) ≤ C) (x : X)
    (keep : Y → Fin n → A) (inj : Function.Injective keep)
    (large : ∀ y, p ≤ mass w step n x (keep y)) :
    (Fintype.card Y : ℝ) * p ^ k ≤ C ^ n := by
  classical
  calc
    _ = ∑ _y : Y, p ^ k := by simp [nsmul_eq_mul]
    _ ≤ ∑ y : Y, mass w step n x (keep y) ^ k :=
      sum_le_sum fun y _ => pow_le_pow_left₀ hp (large y) k
    _ = ∑ a ∈ univ.image keep, mass w step n x a ^ k :=
      (sum_image (f := fun a => mass w step n x a ^ k) inj.injOn).symm
    _ ≤ ∑ a, mass w step n x a ^ k :=
      sum_le_univ_sum_of_nonneg fun a => pow_nonneg (nonnegative w step pos n x a) k
    _ ≤ _ := moment w step k C pos hc cap n x

#print axioms moment
#print axioms count
end AnswerPaths
