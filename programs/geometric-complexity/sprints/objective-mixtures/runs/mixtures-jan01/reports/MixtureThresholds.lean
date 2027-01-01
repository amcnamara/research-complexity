import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureThresholds
open Finset

theorem ramp_zero {q x : ℝ} (h : q ≤ x) :
    max 0 (q - x) - max 0 (q - 1 - x) = 0 := by
  rw [max_eq_left (show q - x ≤ 0 by linarith),
    max_eq_left (show q - 1 - x ≤ 0 by linarith), sub_self]

theorem ramp_one {q x : ℝ} (h : x ≤ q - 1) :
    max 0 (q - x) - max 0 (q - 1 - x) = 1 := by
  rw [max_eq_right (show 0 ≤ q - x by linarith),
    max_eq_right (show 0 ≤ q - 1 - x by linarith)]
  ring

/-- The difference of two consecutive heights costs at most their total error. -/
theorem flag_error {a b s t : ℝ} (ha : s ≤ a) (hb : t ≤ b) :
    |(a-b)-(s-t)| ≤ (a-s)+(b-t) := by
  rw [abs_le]
  constructor <;> linarith

theorem sum_errors {I : Type*} [Fintype I] (u v e : I → ℝ)
    (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i)
    (he : ∀ i, e i = |u i - v i|) :
    ∑ i, e i ≤ ∑ i, (u i + v i) := by
  apply sum_le_sum
  intro i _
  rw [he, abs_le]
  constructor <;> linarith [hu i, hv i]

/-- A slot can underpay included singles or overpay extra pairs. -/
theorem slot_loss {m p u v e k : ℝ}
    (h : 0 ≤ 1-u+v) (hs : m-u ≤ e) (hp : v-p ≤ (k-1)*e) :
    -(k*e) ≤ 1-m+p := by linarith

/-- Total loss on the single deletions of a set of size m. -/
theorem deletion_sum (m p a : ℝ) :
    m - (m-1)*p + (m-2)*a = (m-2)*(1-p+a)+2-p := by ring

/-- A negative violation with every deletion nonnegative has mass below two. -/
theorem minimal_mass {m p f : ℝ} (hm : 2 < m)
    (hf : f < 0) (h : 0 ≤ (m-2)*f+2-p) : p < 2 := by
  linarith [mul_neg_of_pos_of_neg (sub_pos.mpr hm) hf]

/-- The quadratic error grows by exactly the deletion factor. -/
theorem propagate {m p f e : ℝ} (hm : 2 < m) (hp : 2 ≤ p)
    (h : -(m*((m-1)*(m-2)/2)*e) ≤ (m-2)*f+2-p) :
    -(m*(m-1)/2*e) ≤ f := by
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hm)
  linarith

theorem reflected_vertex (x m : ℝ) :
    x+(m-2*x) = m-x ∧ x^2+m*(m-2*x) = (m-x)^2 := by
  constructor <;> ring

#print axioms ramp_zero
#print axioms ramp_one
#print axioms flag_error
#print axioms sum_errors
#print axioms slot_loss
#print axioms deletion_sum
#print axioms minimal_mass
#print axioms propagate
#print axioms reflected_vertex
end MixtureThresholds
