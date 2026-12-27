import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Two finite identities for moments.md. The affine restrictions, earlier
   count interpretation and coefficient bounds remain mathematical inputs. -/
open Finset
namespace FiberMoments

/-- With a unit factor extracted, the alternating sum telescopes. -/
theorem firstRepeat (a b : ℕ → ℝ) (h0 : a 0 = b 0)
    (hs : ∀ j, a (j+1) = b (j+1) + b j) (n : ℕ) :
    ∑ j ∈ range (n+1), (-1:ℝ)^j * a j = (-1:ℝ)^n * b n := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [sum_range_succ, ih, hs, pow_succ]
    ring

/-- A nonnegative coefficient only needs an upper bound on the excess.
Other coefficients need a two-sided estimate. -/
theorem charge {a b x t : ℝ} (ha : |a| ≤ b)
    (h : |x| ≤ t ∨ (0 ≤ a ∧ x ≤ t ∧ 0 ≤ t)) :
    a*x ≤ b*t := by
  rcases h with h | ⟨h0, h1, h2⟩
  · exact (le_abs_self _).trans (by
      rw [abs_mul]
      exact mul_le_mul ha h (abs_nonneg _) ((abs_nonneg _).trans ha))
  · exact (mul_le_mul_of_nonneg_left h1 h0).trans
      (mul_le_mul_of_nonneg_right ((le_abs_self _).trans ha) h2)

/-- Pass from the monomial charges in (21) and (22) to the penalty. -/
theorem penalty {ι : Type*} (terms : Finset ι) (a p q t : ι → ℝ)
    (ρ b : ℝ) (hcoef : ∀ i ∈ terms, |a i| ≤ b)
    (err : ∀ i ∈ terms, |q i - ρ * p i| ≤ t i ∨
      (0 ≤ a i ∧ q i - ρ * p i ≤ t i ∧ 0 ≤ t i)) :
    (∑ i ∈ terms, a i * q i) ≤ ρ * (∑ i ∈ terms, a i * p i)
      + b * (∑ i ∈ terms, t i) := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i hi
  linarith [charge (hcoef i hi) (err i hi)]

#print axioms firstRepeat
#print axioms charge
#print axioms penalty
end FiberMoments
