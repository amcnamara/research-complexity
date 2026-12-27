import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! A tilt of the uniform measure with zeros allowed, and the mass estimate. -/
namespace CommonTilt
open Finset Real
variable {I X : Type} [Fintype I] [Fintype X]

/-- Tangency of the logarithm, including the case of a zero density. -/
theorem variation (p q : X → ℝ) (hp : ∀ x, 0 < p x) (hq : ∀ x, 0 ≤ q x)
    (norm : (∑ x, q x) = ∑ _ : X, (1:ℝ))
    (cost : (∑ x, q x * log (q x)) ≤ ∑ x, q x * log (p x)) :
    (∑ _ : X, (1:ℝ)) ≤ ∑ x, p x := by
  have aux (x : X) : q x * log (p x) - q x * log (q x) ≤ p x - q x := by
    rcases (hq x).eq_or_lt with e | e
    · simpa [← e] using (hp x).le
    · have w := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos (hp x) e)) e.le
      rwa [log_div (hp x).ne' e.ne', mul_sub, mul_sub, mul_div_cancel₀ _ e.ne', mul_one] at w
  have b := sum_le_sum (s := univ) (fun x _ => aux x)
  rw [sum_sub_distrib, sum_sub_distrib, norm] at b
  exact sub_nonneg.mp ((sub_nonneg.mpr cost).trans b)

/-- Each frequency may choose a different law for the common tilt. -/
theorem square (z : X → ℝ) (f : I → X → ℝ) (l : I → ℝ)
    (sel : ∀ x, ∃ i, z x = l i * f i x) :
    ∑ x, (z x)^2 ≤ ∑ i, (l i)^2 * ∑ x, (f i x)^2 := by
  simp only [mul_sum]
  rw [sum_comm (s := univ (α := I))]
  apply sum_le_sum
  intro x _
  obtain ⟨i,h⟩ := sel x
  rw [h, mul_pow]
  exact single_le_sum (f := fun i => (l i)^2 * (f i x)^2)
    (fun j _ => mul_nonneg (sq_nonneg _) (sq_nonneg _)) (mem_univ i)

/-- Tangent at 3/2 to a/(2+a) as used for the three assigned masses. -/
theorem tangent (z a : ℝ) (ha : 0 ≤ a) (h : z ≤ a/2 * (1-z)) :
    z ≤ 3/7 + 8/49 * (a-3/2) := by
  apply le_of_mul_le_mul_left _ (show 0 < 2+a by linarith)
  nlinarith [sq_nonneg (2*a-3)]

theorem mass {u v w a b c : ℝ} (hu : u ≤ a/2 * (1-u)) (hv : v ≤ b/2 * (1-v))
    (hw : w ≤ c/2 * (1-w)) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (first : u ≤ 1/2) (hs : a+b+c ≤ 9/2) :
    9/10*u + 2/3*v + 2/3*w < 1 := by
  linarith [tangent u a ha hu, tangent v b hb hv, tangent w c hc hw]

#print axioms variation
#print axioms square
#print axioms tangent
#print axioms mass
end CommonTilt
