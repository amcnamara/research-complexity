import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointCost
open Finset
variable {ι : Type*}

/-- The fourth-moment minorant for the sign construction. -/
theorem minorant (x : ℝ) :
    12*x^2 - 6 - x^4 ≤ 36 * (if 1/2 ≤ x^2 then (1:ℝ) else 0) := by
  split_ifs with h
  · nlinarith [sq_nonneg (x^2-6)]
  · nlinarith [sq_nonneg (x^2)]

theorem hits (S : Finset ι) (x : ι → ℝ) (second : ∑ i ∈ S, (x i)^2 = S.card)
    (fourth : ∑ i ∈ S, (x i)^4 ≤ 3*(S.card : ℝ)) :
    (S.card : ℝ) ≤ 12 * ∑ i ∈ S, (if 1/2 ≤ (x i)^2 then (1:ℝ) else 0) := by
  have h := sum_le_sum (s := S) fun i _ => minorant (x i)
  simp only [sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul] at h
  linarith

/-- The ordinary mixed coordinates can be scaled separately. -/
theorem rescale (a c r : ℝ) (hr : 0 < r) :
    (a/r) * (r*c) = a*c ∧ |a/r| * r = |a| := by
  rw [← mul_assoc, div_mul_cancel₀ _ hr.ne', abs_div, abs_of_pos hr,
    div_mul_cancel₀ _ hr.ne']
  exact ⟨rfl,rfl⟩

/-- Nρ times each nonnegative charged length is at most the target length.
The conclusion bounds the unnormalized sum before multiplying by m/d. -/
theorem charge (S : Finset ι) (l : ι → ℝ) (h ρ : ℝ) (hr : 0 ≤ ρ)
    (hs : 0 < (S.card : ℝ)) (hl : ∀ i ∈ S, 0 ≤ l i)
    (bound : ∀ i ∈ S, (S.card : ℝ)*ρ*l i ≤ h) :
    (S.card : ℝ)*ρ^2*(∑ i ∈ S, l i ^ 2) ≤ h^2 := by
  apply le_of_mul_le_mul_left _ hs
  rw [← mul_assoc, mul_sum]
  calc
    _ ≤ ∑ _ ∈ S, h^2 := by
      refine sum_le_sum fun i hi => ?_
      have p : 0 ≤ (S.card : ℝ)*ρ*l i := mul_nonneg (mul_nonneg hs.le hr) (hl i hi)
      have q := bound i hi
      nlinarith only [mul_self_le_mul_self p q]
    _ = _ := by rw [sum_const, nsmul_eq_mul]

/-- The common segment multiplicity covers the grid with the charged widths. -/
theorem width (a b td w v : ℝ) (ha : 0 ≤ a) (h : a+b ≤ w)
    (h1 : td ≤ w) (h2 : v ≤ w+td) :
    (a+2*v)+30*(b+2*v) ≤ 154*w := by linarith

/-- In the two-column cone a cofactor row is a nonnegative combination
of the first direction and the negative of the second, up to sign. -/
theorem cone (a b u : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hu : 0 ≤ u) :
    |(a+u*b) + (-u*a-b)| ≤ |1-u| * (|(a+u*b)| + |(-u*a-b)|) := by
  have h₁ : 0 ≤ a+u*b := add_nonneg ha (mul_nonneg hu hb)
  have h₂ : -u*a-b ≤ 0 := by nlinarith
  rw [abs_of_nonneg h₁, abs_of_nonpos h₂,
    show a + u*b + (-u*a-b) = (1-u)*(a-b) by ring, abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  apply abs_le.mpr
  constructor <;> nlinarith

end JointCost
#print axioms JointCost.minorant
#print axioms JointCost.hits
#print axioms JointCost.rescale
#print axioms JointCost.charge
#print axioms JointCost.width
#print axioms JointCost.cone
