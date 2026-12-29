import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A common target S and components T on a finite cube. The spectral tests
   may come from different cuts. No common matrix indices are assumed. -/
namespace Optional

open Finset

variable {X I : Type} [Fintype X] [Fintype I]

def energy (v : X → ℝ) := ∑ x, (v x)^2
def corr (s v : X → ℝ) := ∑ x, s x * v x

private theorem one (b h e c : ℝ) (hh : 0 ≤ h) (he : 0 ≤ e) (hc : c^2 ≤ h*e) :
    2*b*c ≤ b^2*h + e := by
  have h1 : (2*b*c)^2 ≤ (b^2*h + e)^2 := by
    nlinarith only [sq_nonneg (b^2*h - e), mul_le_mul_of_nonneg_left hc (sq_nonneg b)]
  have h2 := mul_nonneg (sq_nonneg b) hh
  nlinarith only [h1, h2, he]

theorem budget (s : X → ℝ) (t : I → X → ℝ) (price : I → ℝ)
    (b : ℝ) (hb : 0 < b) (hp : ∀ i, 0 ≤ price i)
    (test : ∀ i, (corr s (t i))^2 ≤ price i * energy (t i))
    (control : ∑ i, energy (t i) ≤ b * energy (fun x => ∑ i, t i x)) :
    energy s - energy (fun x => s x - ∑ i, t i x) ≤ b * ∑ i, price i := by
  have hsum : ∑ i, 2*b*corr s (t i) ≤ ∑ i, (b^2*price i + energy (t i)) := by
    apply sum_le_sum
    intro i _
    exact one _ _ _ _ (hp i) (sum_nonneg fun x _ => sq_nonneg (t i x)) (test i)
  rw [← mul_sum, sum_add_distrib, ← mul_sum] at hsum
  have cross : ∑ i, corr s (t i) = corr s (fun x => ∑ i, t i x) := by
    unfold corr
    rw [sum_comm]
    simp only [mul_sum]
  rw [cross] at hsum
  have expand :
      energy (fun x => s x - ∑ i, t i x) =
      energy s - 2*corr s (fun x => ∑ i, t i x) + energy (fun x => ∑ i, t i x) := by
    unfold energy corr
    rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro x _
    ring
  rw [expand]
  apply le_of_mul_le_mul_left _ hb
  linarith only [hsum, control]

theorem partition (t : I → X → ℝ) (branch : X → I)
    (disjoint : ∀ x i, i ≠ branch x → t i x = 0) :
    ∑ i, energy (t i) = energy (fun x => ∑ i, t i x) := by
  unfold energy
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  change ∑ i, (t i x)^2 = (∑ i, t i x)^2
  rw [sum_eq_single (branch x), sum_eq_single (branch x)]
  · intro i _ hi
    exact disjoint x i hi
  · simp
  · intro i _ hi
    simp [disjoint x i hi]
  · simp

end Optional

#print axioms Optional.budget
#print axioms Optional.partition
