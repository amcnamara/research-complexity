import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Passing a zero Walsh sum to a larger fiber in rank.md (9)-(10).
For b in the larger kernel we only need the annihilator condition on
products of two frequencies present in the polynomial. -/
namespace JointFiber
open Finset
variable {X : Type*} [AddCommGroup X] (H : AddSubgroup X) [Fintype H]

theorem translate (f : X → ℝ) (a b : X)
    (character : ∀ x y, f (x+y) = f x * f y)
    (annihilator : (∀ h : H, f h = 1) → f b = 1) :
    (∑ x : H, f (a+x+b)) = ∑ x : H, f (a+x) := by
  let v := ∑ x : H, f (a+x)
  have shift (y : X) : (∑ x : H, f (a+x+y)) = v * f y := by
    rw [show v = ∑ x : H, f (a+x) from rfl, sum_mul]
    exact sum_congr rfl (fun x _ => character _ _)
  rw [shift]
  by_cases hz : v = 0
  · exact (congrArg (· * f b) hz).trans ((zero_mul _).trans hz.symm)
  have trivial (h : H) : f h = 1 := by
    have same : (∑ x : H, f (a+x+(h : X))) = v := by
      simpa only [Equiv.coe_addRight, AddSubgroup.coe_add, add_assoc, v] using
        (Equiv.sum_comp (Equiv.addRight h) (fun x : H => f (a+x)))
    apply mul_left_cancel₀ hz
    rw [← shift, same, mul_one]
  rw [annihilator trivial, mul_one]

variable {I : Type*} [Fintype I]

theorem vanish (a b : X) (χ : I → X → ℝ) (c : I → ℝ)
    (character : ∀ i x y, χ i (x+y) = χ i x * χ i y)
    (annihilator : ∀ i j, (∀ h : H, χ i h * χ j h = 1) → χ i b * χ j b = 1)
    (zero : ∀ x : H, (∑ i, c i * χ i (a+x)) = 0) :
    (∑ i, c i * χ i (a+b)) = 0 := by
  let P := fun y => ∑ i, c i * χ i y
  have expand (y : X) :
      P y ^ 2 = ∑ i, ∑ j, c i * c j * (χ i y * χ j y) := by
    unfold P
    rw [sq, sum_mul_sum]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    ring
  have same : (∑ x : H, P (a+x+b)^2) = ∑ x : H, P (a+x)^2 := by
    simp only [expand]
    rw [sum_comm, sum_comm (s := (univ : Finset H)) (t := (univ : Finset I))
      (f := fun x i => ∑ j, c i * c j * (χ i (a+x) * χ j (a+x)))]
    refine sum_congr rfl fun i _ => ?_
    rw [sum_comm, sum_comm (s := (univ : Finset H)) (t := (univ : Finset I))
      (f := fun x j => c i * c j * (χ i (a+x) * χ j (a+x)))]
    refine sum_congr rfl fun j _ => ?_
    rw [← mul_sum, ← mul_sum]
    apply congrArg (c i * c j * ·)
    refine translate H (fun y => χ i y * χ j y) a b ?_ (annihilator i j)
    intro x y
    simp only [character]
    ring
  have z : (∑ x : H, P (a+x+b)^2) = 0 := by
    rw [same]
    exact sum_eq_zero fun x _ => by rw [show P (a+x) = 0 from zero x, zero_pow (by decide)]
  have h := (sum_eq_zero_iff_of_nonneg (fun x _ => sq_nonneg (P (a+(x : H)+b)))).mp z
  simpa only [AddSubgroup.coe_zero, add_zero, P] using
    (sq_eq_zero_iff.mp (h 0 (mem_univ _)))

#print axioms translate
#print axioms vanish
end JointFiber
