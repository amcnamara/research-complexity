import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite steps in the hidden matching comparison. -/
namespace HiddenPairs
noncomputable section
open Finset

variable {A B F G I Ω : Type*}

/-- Divide a nonnegative row entry by its marginal, allowing unused rows. -/
theorem restore [Fintype B] (w : B → ℝ) (h : ∀ b, 0 ≤ w b)
    (p : ℝ) (hp : ∑ b, w b = p) (b : B) :
    p * (w b / p) = w b := by
  classical
  by_cases hz : p = 0
  · have hle : w b ≤ p := by
      rw [← hp]
      exact single_le_sum (f := w) (fun i _ => h i) (mem_univ b)
    have hw : w b = 0 := le_antisymm (hz ▸ hle) (h b)
    simp [hw]
  · exact mul_div_cancel₀ (w b) hz

/-- A real record has law p, then the real flip vector has law u a.
Sample a virtual record using just a. Only after the actual flips f arrive
sample virtual flips. The output marginal is the prescribed joint law q v.
The two conditional row/column hypotheses are essential. -/
theorem replay [Fintype A] [Fintype B] [Fintype F] [Fintype G]
    (p : A → ℝ) (q : B → ℝ) (u : A → F → ℝ) (v : B → G → ℝ)
    (c : A → B → ℝ) (k : A → B → F → G → ℝ)
    (hc : ∀ a b, 0 ≤ c a b) (hk : ∀ a b f g, 0 ≤ k a b f g)
    (hp : ∀ a, ∑ b, c a b = p a) (hq : ∀ b, ∑ a, c a b = q b)
    (hu : ∀ a b f, ∑ g, k a b f g = u a f)
    (hv : ∀ a b g, ∑ f, k a b f g = v b g)
    (b : B) (g : G) :
    (∑ a, ∑ f, p a * u a f * (c a b / p a) * (k a b f g / u a f))
      = q b * v b g := by
  calc
    _ = ∑ a, ∑ f, c a b * k a b f g := by
      apply sum_congr rfl
      intro a _
      apply sum_congr rfl
      intro f _
      calc
        _ = (p a * (c a b / p a)) * (u a f * (k a b f g / u a f)) := by ring
        _ = _ := by
          rw [restore (c a) (hc a) _ (hp a), restore (k a b f) (hk a b f) _ (hu a b f)]
    _ = q b * v b g := by
      simp_rw [← mul_sum, hv]
      rw [← sum_mul, hq]

/-- Average a conditional squared total variation bound before summing steps.
Here p is a history law and d is one conditional divergence in nats. -/
theorem average [Fintype Ω] (p t d : Ω → ℝ)
    (hn : ∀ x, 0 ≤ p x) (hm : ∑ x, p x = 1)
    (h : ∀ x, 2 * t x ^ 2 ≤ d x) :
    2 * (∑ x, p x * t x) ^ 2 ≤ ∑ x, p x * d x := by
  let m := ∑ x, p x * t x
  calc
    _ = ∑ x, (4 * m * (p x * t x) - 2 * m ^ 2 * p x) := by
      rw [sum_sub_distrib, ← mul_sum, ← mul_sum, hm]
      dsimp [m]
      ring
    _ ≤ _ := by
      apply sum_le_sum
      intro x _
      have h₁ := mul_le_mul_of_nonneg_left (h x) (hn x)
      have h₂ := mul_nonneg (hn x) (sq_nonneg (t x - m))
      nlinarith only [h₁, h₂]

/-- The squared expected number charged is at most n times divergence.
The masses x,y bound first-record and still-matched flip charges respectively. -/
theorem charges (s : Finset I) (x y d e : I → ℝ)
    (hx : ∀ i ∈ s, 2 * x i ^ 2 ≤ d i) (hy : ∀ i ∈ s, 2 * y i ^ 2 ≤ e i)
    (U D : ℝ) (hu : 0 ≤ U) (h : U ≤ ∑ i ∈ s, (x i + y i))
    (hd : ∑ i ∈ s, (d i + e i) = D) :
    U ^ 2 ≤ (s.card : ℝ) * D := by
  calc
    _ ≤ (∑ i ∈ s, (x i + y i)) ^ 2 := pow_le_pow_left₀ hu h 2
    _ ≤ (s.card : ℝ) * ∑ i ∈ s, (x i + y i) ^ 2 := sq_sum_le_card_mul_sum_sq
    _ ≤ _ := by
      rw [← hd]
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      apply sum_le_sum
      intro i hi
      nlinarith only [hx i hi, hy i hi, sq_nonneg (x i - y i)]

/-- Mixing a strict margin with an excess bound covers the total shortfall. -/
theorem cover (n r δ γ b : ℝ) (h : n * δ ≤ r * γ) :
    n * (b + δ) + r * (b - γ) ≤ (n+r) * b := by
  linarith only [h]

end
end HiddenPairs

#print axioms HiddenPairs.restore
#print axioms HiddenPairs.replay
#print axioms HiddenPairs.average
#print axioms HiddenPairs.charges
#print axioms HiddenPairs.cover
