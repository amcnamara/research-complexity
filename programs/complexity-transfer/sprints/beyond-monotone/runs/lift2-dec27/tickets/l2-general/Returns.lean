import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The conditional laws are ordinary real masses on a finite vertex set.
The random walks generating them need only be independent of one another. -/
namespace ReturnTests
open Finset

variable {V T : Type} [Fintype V]

noncomputable def norm (f : V → ℝ) : ℝ := Real.sqrt (∑ x, f x ^ 2)

theorem triangle (f g : V → ℝ) :
    norm (fun x => f x + g x) ≤ norm f + norm g := by
  have h : (∑ x, f x * g x) ≤ norm f * norm g :=
    Real.sum_mul_le_sqrt_mul_sqrt univ f g
  have hf : norm f ^ 2 = ∑ x, f x ^ 2 := Real.sq_sqrt (by positivity)
  have hg : norm g ^ 2 = ∑ x, g x ^ 2 := Real.sq_sqrt (by positivity)
  refine (Real.sqrt_le_iff).2 ⟨add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _), ?_⟩
  change ∑ x, (f x + g x)^2 ≤ (norm f + norm g)^2
  simp_rw [add_sq, mul_assoc (2 : ℝ), sum_add_distrib, ← mul_sum]
  nlinarith only [hf, hg, h]

theorem scale (a : ℝ) (ha : 0 ≤ a) (f : V → ℝ) :
    norm (fun x => a * f x) = a * norm f := by
  simp only [norm, mul_pow, ← mul_sum, Real.sqrt_mul (sq_nonneg a),
    Real.sqrt_sq ha]

theorem marginal (f g mu : V → ℝ) (p Z : ℝ) (hp : 0 ≤ p) (hZ : 0 ≤ Z)
    (bounds : ∀ x, 0 ≤ f x ∧ f x ≤ 1)
    (law : ∀ x, Z * mu x = f x * g x) :
    Z * norm mu ≤ p * (norm (fun _ : V => p) + norm (fun x => f x - p)) +
      norm (fun x => g x - p) := by
  have hf := triangle (fun _ : V => p) (fun x => f x - p)
  simp only [add_sub_cancel] at hf
  have prod : norm (fun x => f x * (g x - p)) ≤ norm (fun x => g x - p) := by
    apply Real.sqrt_le_sqrt
    refine sum_le_sum fun x _ => ?_
    rw [mul_pow]
    have h := bounds x
    exact mul_le_of_le_one_left (sq_nonneg _) (by nlinarith [h.1, h.2])
  have heq : (fun x => Z * mu x) =
      (fun x => p * f x + f x * (g x - p)) := by
    funext x
    rw [law]
    ring
  rw [← scale Z hZ mu, heq]
  apply (triangle (fun x => p * f x) (fun x => f x * (g x - p))).trans
  rw [scale p hp]
  exact add_le_add (mul_le_mul_of_nonneg_left hf hp) prod

theorem collisions (mu : T → V → ℝ) (inside allTimes : Finset T) (s a b : ℝ)
    (hs : 0 ≤ s)
    (hi : s * (∑ i ∈ inside, norm (mu i)) ≤ a)
    (ha : s * (∑ j ∈ allTimes, norm (mu j)) ≤ b) :
    s^2 * (∑ i ∈ inside, ∑ j ∈ allTimes, ∑ x, mu i x * mu j x) ≤ a * b := by
  have dot : (∑ i ∈ inside, ∑ j ∈ allTimes, ∑ x, mu i x * mu j x) ≤
      (∑ i ∈ inside, norm (mu i)) * (∑ j ∈ allTimes, norm (mu j)) := by
    rw [sum_mul]
    refine sum_le_sum fun i _ => ?_
    rw [mul_sum]
    exact sum_le_sum fun j _ => Real.sum_mul_le_sqrt_mul_sqrt univ (mu i) (mu j)
  apply (mul_le_mul_of_nonneg_left dot (sq_nonneg s)).trans
  rw [sq, mul_mul_mul_comm]
  have hn : ∀ j, 0 ≤ norm (mu j) := fun _ => Real.sqrt_nonneg _
  exact mul_le_mul hi ha (mul_nonneg hs (sum_nonneg fun j _ => hn j))
    (le_trans (mul_nonneg hs (sum_nonneg fun i _ => hn i)) hi)

#print axioms triangle
#print axioms scale
#print axioms marginal
#print axioms collisions
end ReturnTests
