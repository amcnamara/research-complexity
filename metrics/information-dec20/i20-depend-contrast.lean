import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WitnessMask
open Finset

/-- A bounded hub log odds cannot simultaneously see many distinct
orthogonal witnesses, each oriented toward a positive coefficient. -/
theorem hub {I X : Type} [Fintype I] [Fintype X]
    [DecidableEq I] (p f : X → ℝ) (g : I → X → ℝ) (a L : ℝ)
    (hp : ∀ x, 0 ≤ p x) (ha : 0 ≤ a)
    (energy : ∑ x, p x * f x ^ 2 ≤ L^2)
    (hit : ∀ i, a ≤ ∑ x, p x * f x * g i x)
    (orth : ∀ i, ∀ j, (∑ x, p x * g i x * g j x) =
      if i = j then (1:ℝ) else 0) :
    (Fintype.card I : ℝ)*a^2 ≤ L^2 := by
  let G := fun x => ∑ i, g i x
  have total : (Fintype.card I : ℝ)*a ≤ ∑ x, p x * f x * G x := by
    dsimp [G]
    simp_rw [mul_sum]
    rw [sum_comm]
    simpa using sum_le_sum (s:=univ) (fun i _ => hit i)
  have sq : ∑ x, p x * G x ^ 2 = (Fintype.card I : ℝ) := by
    dsimp [G]
    simp_rw [pow_two, ← mul_assoc, mul_sum, sum_mul]
    rw [sum_comm]
    have row (j : I) : ∑ x, ∑ i, p x * g i x * g j x = 1 := by
      rw [sum_comm]
      simp [orth]
    simp [row]
  have nonneg : 0 ≤ ∑ x, p x * (f x - a * G x)^2 :=
    sum_nonneg fun x _ => mul_nonneg (hp x) (sq_nonneg _)
  have expand (x : X) : p x * (f x - a * G x)^2 =
      p x * f x ^ 2 - 2*a*(p x * f x * G x) + a^2*(p x * G x ^ 2) := by ring
  simp_rw [expand, sum_add_distrib, sum_sub_distrib, ← mul_sum, sq] at nonneg
  nlinarith [mul_le_mul_of_nonneg_left total ha]
/-- Use the same common density for every mask. Each good word must be
exposed with probability at least q. No union over the masks is paid. -/
theorem expose {X M : Type} [Fintype X] [Fintype M]
    (w : M → ℝ) (f : X → ℝ) (test : M → X → ℝ) (q c : ℝ)
    (hw : ∀ m, 0 ≤ w m) (norm : ∑ m, w m = 1)
    (hf : ∀ x, 0 ≤ f x)
    (visible : ∀ x, f x ≠ 0 → q ≤ ∑ m, w m * test m x)
    (bound : ∀ m, ∑ x, f x * test m x ≤ c) :
    q * (∑ x, f x) ≤ c := by
  calc
    _ = ∑ x, f x * q := by rw [← sum_mul, mul_comm]
    _ ≤ ∑ x, f x * ∑ m, w m * test m x := by
      apply sum_le_sum
      intro x _
      by_cases h : f x = 0
      · simp [h]
      · exact mul_le_mul_of_nonneg_left (visible x h) (hf x)
    _ = ∑ m, w m * ∑ x, f x * test m x := by
      simp_rw [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun m _ => sum_congr rfl fun x _ => mul_left_comm _ _ _
    _ ≤ ∑ m, w m * c := sum_le_sum fun m _ => mul_le_mul_of_nonneg_left (bound m) (hw m)
    _ = c := by rw [← sum_mul, norm, one_mul]

#print axioms hub
#print axioms expose
end WitnessMask
