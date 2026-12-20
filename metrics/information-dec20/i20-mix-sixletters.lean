import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace SixLetters

/-- Restrict one coset to words vanishing off a fixed set.
The difference belongs to the correspondingly restricted linear code.
Used pointwise under the random set of available positions. -/
theorem restrictCard {G : Type} [AddGroup G] (s c : Finset G)
    (difference : ∀ x ∈ s, ∀ y ∈ s, x-y ∈ c) : s.card ≤ c.card := by
  by_cases h : s.Nonempty
  · obtain ⟨y, hy⟩ := h
    apply Finset.card_le_card_of_injOn (fun x => x-y)
    · intro x hx
      exact difference x hx y hy
    · intro x _ z _ eq
      exact sub_left_injective eq
  · rw [Finset.not_nonempty_iff_eq_empty.mp h, Finset.card_empty]
    exact Nat.zero_le _

/-- At each level the preceding digit prefixes may have different
children, with a common bound on their total weighted mass. -/
theorem extend {ι κ : Type} (nodes : Finset ι) (child : ι → Finset κ)
    (w : ι → ℝ) (f : ι → κ → ℝ) (b : ℝ)
    (pos : ∀ i ∈ nodes, 0 ≤ w i)
    (cap : ∀ i ∈ nodes, ∑ j ∈ child i, f i j ≤ b) :
    ∑ i ∈ nodes, ∑ j ∈ child i, w i * f i j ≤
        (∑ i ∈ nodes, w i) * b := by
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i hi
  rw [← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left (cap i hi) (pos i hi)

/-- The matched term cancels before normalization. -/
theorem cancel (q k p field off : ℝ) (hq : 0 < q) :
    k*p + k/q * (field-(q*p+off)) = k/q * (field-off) := by
  field_simp
  ring

/-- The frame bound leaves a fixed negative exponent. -/
theorem exponent (k u v : ℝ) (hk : k^2 ≤ 1/2)
    (hu : 0 ≤ u) (hv : v ≤ u) :
    -4*u + 2*k^2*v ≤ -3*u := by
  have left := mul_le_mul_of_nonneg_left hv (sq_nonneg k)
  have right := mul_le_mul_of_nonneg_right hk hu
  linarith

#print axioms restrictCard
#print axioms extend
#print axioms cancel
#print axioms exponent
end SixLetters
