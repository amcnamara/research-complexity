import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ComposeWords

/-- The common entropy charge. Here c is posterior cross entropy,
x the conditional entropy of the pooled state given its observation,
h the sum of conditional site entropies with the mixed histories, and
j the entropy of both state words given the common record. -/
theorem shared (n x₁ x₂ c₁ c₂ h₁ h₂ j b a : ℝ)
    (hx₁ : n*x₁ ≤ c₁) (hx₂ : n*x₂ ≤ c₂)
    (hj : j ≤ n*h₁ + n*h₂) (hb : c₁ + c₂ - j ≤ b + a) :
    n*((x₁-h₁)+(x₂-h₂)) ≤ b + a := by
  linarith

/-- On any given answer path, the sum over the branches is taken
after looking up the second row for that first answer. -/
theorem readPath {I A B X Y : Type*} [Fintype I]
    (w : I → ℝ) (p : I → X → A → ℝ) (q : I → Y → B → ℝ)
    (x : X) (y : A → Y) (a : A) (b : B)
    (p' : I → X → A → ℝ) (q' : I → Y → B → ℝ)
    (ht : ∀ z c, (∑ i, w i * p i x c * q i z b) =
      ∑ i, w i * p' i x c * q' i z b) :
    (∑ i, w i * (p i x a * q i (y a) b)) =
      ∑ i, w i * (p' i x a * q' i (y a) b) := by
  simp_rw [← mul_assoc]
  exact ht (y a) a

theorem gap (f a b : ℝ) (hb : b ≤ 4/10^12)
    (hf : 2 * (1/2 - 2/10^7 - (1/2 - 5/10^6))^2 ≤ f + b)
    (ha : (14/27 - 2/10^7 - (1/2 - 5/10^6))^2 ≤ a + b) :
    0 < f ∧ 1/3000 < a ∧
      (1-1/10000 : ℝ)/2 + 4/(9*10000) + 2/10^7 < 1/2 - 5/10^6 := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms shared
#print axioms readPath
#print axioms gap
end ComposeWords
