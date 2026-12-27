import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Numerical endgame for normalized incidence weights of a binding axis.
The reduction to the inequalities below is a hand proof. -/
namespace FaceWeights
open Finset

/-- An affine inequality attained in an open interval must pass at
one of its ends, strictly at zero unless it also passes at the other. -/
theorem ends {p q r s : ℕ} {x : ℚ} (pos : 0 < x) (upper : 10*x < 1)
    (bound : p + x*q ≤ r + x*s) :
    p < r ∨ 10*p + q ≤ 10*r + s := by
  by_contra! h
  have h₁ : (r : ℚ) ≤ p := by exact_mod_cast h.1
  have h₂ : (10:ℚ)*r + s < 10*p + q := by exact_mod_cast h.2
  have a := mul_lt_mul_of_pos_left h₂ pos
  have b := mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr upper.le)
  linarith

/-- After bounding the fractional part by a multiple of m, these
are the two endpoint tests for the scaled intersection inequality. -/
def room (cost m a : ℕ) : Prop :=
  3*cost + m < 3 + 38*a ∨
  10*(3*cost + m) + 8*m ≤ 10*(3 + 38*a) + 7*a

theorem two_two {s t a : ℕ} (hs : s ≤ 8) (ht : t ≤ 8)
    (bound : room (2*s + 2*t) (min s t) a) :
    s + t ≤ 6*a := by
  unfold room at bound
  have cases : a = 0 ∨ a = 1 ∨ a = 2 ∨ 3 ≤ a := by omega
  rcases le_total s t with h | h
  · rw [min_eq_left h] at bound
    rcases cases with a0 | a1 | a2 | big <;> omega
  · rw [min_eq_right h] at bound
    rcases cases with a0 | a1 | a2 | big <;> omega

theorem three_one_large {s t a : ℕ} (hs : s ≤ 8) (ht : t ≤ 8)
    (bound : room (3*s + t) t a) : 2*s + t ≤ 9*a := by
  unfold room at bound
  omega

theorem three_one_small {s t a : ℕ} (tall : 0 < a) (hs : s ≤ 8) (ht : t ≤ 8)
    (bound : room (3*s + t) (min s t) a)
    (inside : 4*s + t ≤ 3 + 13*a) : 3*s + t ≤ 12*a := by
  unfold room at bound
  have cases : a = 0 ∨ a = 1 ∨ a = 2 ∨ 3 ≤ a := by omega
  rcases le_total s t with h | h
  · rw [min_eq_left h] at bound
    rcases cases with a0 | a1 | a2 | big <;> omega
  · rw [min_eq_right h] at bound
    rcases cases with a0 | a1 | a2 | big <;> omega

/-- No fixed positive combination can have the stated coefficient
on the cardinality surplus of every type in the other axis. -/
theorem average {I : Type} [Fintype I] (y s t a : I → ℚ)
    (nn : ∀ i, 0 ≤ y i) (hs : ∑ i, y i * s i = 1)
    (ht : ∑ i, y i * t i = 1) (ha : 3 * ∑ i, y i * a i < 1)
    {c : ℚ} (pos : 0 < c)
    (ineq : ∀ i, c*s i + t i ≤ (c+1)*3*a i) : False := by
  have h := sum_le_sum (s := univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (ineq i) (nn i))
  simp only [mul_add, sum_add_distrib] at h
  have aux (u : ℚ) (v : I → ℚ) :
      ∑ i, y i * (u * v i) = u * ∑ i, y i * v i := by
    rw [mul_sum]
    exact sum_congr rfl fun _ _ => mul_left_comm _ _ _
  rw [aux, hs, ht, aux] at h
  nlinarith [mul_lt_mul_of_pos_left ha pos]

#print axioms ends
#print axioms two_two
#print axioms three_one_large
#print axioms three_one_small
#print axioms average
end FaceWeights
