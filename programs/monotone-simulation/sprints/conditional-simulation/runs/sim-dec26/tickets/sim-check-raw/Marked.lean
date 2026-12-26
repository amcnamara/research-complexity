import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Fix the draw and the bias. Ω can include all masks. The vertex set
   has already been averaged conditional on containing the marked edge.
   gap is the mean change of the frozen continuation between sprinklings
   with no marked position excluded. A different coordinate flip is
   permitted for each summand. -/
namespace Marked
open Finset

variable {Ω E : Type} [Fintype Ω] [Fintype E]

theorem changeOfVariable (swap : Ω ≃ Ω) (mass read gap : Ω → ℝ)
    (blind : ∀ x, read (swap x) = read x)
    (ratio : ∀ x, mass x ≤ 7 * mass (swap x))
    (rn : ∀ x, 0 ≤ read x) (gn : ∀ x, 0 ≤ gap x) :
    ∑ x, mass x * (read x * gap (swap x)) ≤
      7 * ∑ x, mass x * (read x * gap x) := by
  let f := fun x => mass x * (read x * gap x)
  calc
    _ ≤ ∑ x, 7 * f (swap x) := by
      apply sum_le_sum
      intro x _
      dsimp [f]
      rw [blind x, ← mul_assoc (7 : ℝ)]
      exact mul_le_mul_of_nonneg_right (ratio x) (mul_nonneg (rn x) (gn _))
    _ = _ := by rw [← mul_sum, Equiv.sum_comp swap f]

theorem marked (swap : E → Ω ≃ Ω) (mass gap : Ω → ℝ)
    (read loss : E → Ω → ℝ) (err : ℝ)
    (mn : ∀ x, 0 ≤ mass x) (rn : ∀ e x, 0 ≤ read e x)
    (gn : ∀ x, 0 ≤ gap x)
    (blind : ∀ e x, read e (swap e x) = read e x)
    (ratio : ∀ e x, mass x ≤ 7 * mass (swap e x))
    (anchor : ∀ e x, loss e x ≤ err + gap x + gap (swap e x)) :
    (∑ x, mass x * ∑ e, read e x * loss e x) ≤
      err * (∑ x, mass x * ∑ e, read e x) +
      8 * (∑ x, mass x * ((∑ e, read e x) * gap x)) := by
  have per (e : E) :
      (∑ x, mass x * (read e x * loss e x)) ≤
       err * (∑ x, mass x * read e x) +
       8 * (∑ x, mass x * (read e x * gap x)) := by
    have shifted := changeOfVariable (swap e) mass (read e) gap
      (blind e) (ratio e) (rn e) gn
    have bound : (∑ x, mass x * (read e x * loss e x)) ≤
        ∑ x, (err * (mass x * read e x) + mass x * (read e x * gap x) +
          mass x * (read e x * gap (swap e x))) := by
      apply sum_le_sum
      intro x _
      have h := mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (anchor e x) (rn e x)) (mn x)
      linarith only [h]
    rw [sum_add_distrib,sum_add_distrib,← mul_sum] at bound
    linarith only [bound,shifted]
  have total := sum_le_sum (s := univ) (fun e _ => per e)
  rw [sum_add_distrib,← mul_sum,← mul_sum] at total
  rw [sum_comm, sum_comm (s := univ) (t := univ)
    (f := fun (e : E) (x : Ω) => mass x * read e x),
    sum_comm (s := univ) (t := univ)
    (f := fun (e : E) (x : Ω) => mass x * (read e x * gap x))] at total
  simpa only [← mul_sum,← sum_mul] using total

-- This step must not multiply expectations of correlated data.
theorem tail (mass gap count : Ω → ℝ) (K L : ℝ)
    (kn : 0 ≤ K) (ln : 0 ≤ L)
    (mn : ∀ x, 0 ≤ mass x) (cn : ∀ x, count x ≤ L)
    (gn : ∀ x, 0 ≤ gap x) (gb : ∀ x, gap x ≤ 1) :
    (∑ x, mass x * (count x * gap x)) ≤
      K * (∑ x, mass x * gap x) +
      L * (∑ x, mass x * (if K < count x then (1:ℝ) else 0)) := by
  rw [mul_sum,mul_sum,← sum_add_distrib]
  apply sum_le_sum
  intro x _
  have h : count x * gap x ≤
      K * gap x + L * (if K < count x then (1:ℝ) else 0) := by
    split
    · have lo := mul_nonneg kn (gn x)
      have up := mul_le_mul_of_nonneg_right (cn x) (gn x)
      have top := mul_le_mul_of_nonneg_left (gb x) ln
      linarith
    · rename_i h
      simpa using mul_le_mul_of_nonneg_right (le_of_not_gt h) (gn x)
  linarith only [mul_le_mul_of_nonneg_left h (mn x)]

#print axioms changeOfVariable
#print axioms marked
#print axioms tail
end Marked
