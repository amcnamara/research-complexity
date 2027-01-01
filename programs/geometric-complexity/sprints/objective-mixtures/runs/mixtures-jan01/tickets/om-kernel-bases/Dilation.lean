import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedBases
open Finset
variable {I B A : Type*} [Fintype I] [Fintype B] [Fintype A]

/-- The common factor coordinates used at one arbitrary word and vertex. -/
theorem dilate (c m f : I → ℝ) (r : B → ℝ) (j : I → B → ℝ)
    (u v : A → ℝ) (t g gamma : ℝ)
    (basis : g = ∑ i, c i * f i)
    (shared : ∀ i, ∑ l, r l * j i l = c i + m i * t)
    (lift : ∑ a, u a * v a = t) :
    (∑ l, r l * ∑ i, j i l * f i) +
    (∑ a, u a * ((gamma - ∑ i, m i * f i) * v a)) = g + gamma*t := by
  have part : (∑ l, r l * ∑ i, j i l * f i) =
      ∑ i, (c i + m i * t) * f i := by
    simp only [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => ?_
    rw [← shared i, sum_mul]
    simp only [mul_assoc]
  have rem : (∑ a, u a * ((gamma - ∑ i, m i * f i) * v a)) =
      (gamma - ∑ i, m i * f i) * t := by
    rw [← lift, mul_sum]
    exact sum_congr rfl fun a _ => by ring
  rw [part, rem, basis]
  simp only [add_mul, sum_add_distrib]
  have e : (∑ i, m i * t * f i) = (∑ i, m i * f i) * t := by
    rw [sum_mul]
    exact sum_congr rfl fun i _ => by ring
  rw [e]
  ring

omit [Fintype B] [Fintype A] in
theorem signs (j : I → B → ℝ) (f m : I → ℝ) (v : A → ℝ) (gamma : ℝ)
    (hj : ∀ i l, 0 ≤ j i l) (hf : ∀ i, 0 ≤ f i)
    (hv : ∀ a, 0 ≤ v a) (cap : (∑ i, m i * f i) ≤ gamma) :
    (∀ l, 0 ≤ ∑ i, j i l * f i) ∧ (∀ a, 0 ≤ (gamma - ∑ i, m i * f i) * v a) :=
  ⟨fun l => sum_nonneg (fun i _ => mul_nonneg (hj i l) (hf i)),
   fun a => mul_nonneg (sub_nonneg.mpr cap) (hv a)⟩

/-- The interior tie vertex has a sharp surcharge 2 for the chosen basis. -/
theorem tie (p x : ℝ) : -x + 2 * (p - x/2) = 2*(p-x) := by ring

theorem sharp (x m : ℝ) (hx : 0 < x) (ok : 0 ≤ -x + m*(x - x/2)) :
    2 ≤ m := by
  by_contra! h
  linarith [mul_lt_mul_of_pos_right h hx]

#print axioms dilate
#print axioms signs
#print axioms tie
#print axioms sharp
end SharedBases
