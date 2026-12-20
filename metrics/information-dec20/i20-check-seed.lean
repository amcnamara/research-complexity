import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! The weights are joint probabilities restricted to erased sites.
No normalization or strictly positive probabilities are required. -/
noncomputable section
namespace SeedReview
open Finset

abbrev Law := Fin 4 → ℝ

def leakage (u v : Law) := ∑ i, min (u i) (v i)
def collision (u v : Law) := ∑ i, u i * v i

theorem site (u v : Law) (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i) :
    leakage u v ^ 2 ≤ 4 * collision u v := by
  have h := sum_mul_sq_le_sq_mul_sq univ (fun _ : Fin 4 => (1:ℝ))
    (fun i => min (u i) (v i))
  simp only [one_mul, one_pow, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  norm_num at h
  refine h.trans (mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => ?_) (by norm_num))
  rw [sq]
  exact mul_le_mul (min_le_left _ _) (min_le_right _ _) (le_min (hu i) (hv i)) (hu i)

theorem average {W : Type} [Fintype W] (a : W → ℝ) (u v : W → Law)
    (ha : ∀ w, 0 ≤ a w) (hu : ∀ w i, 0 ≤ u w i) (hv : ∀ w i, 0 ≤ v w i) :
    (∑ w, a w * leakage (u w) (v w))^2 ≤
      (∑ w, a w) * (4 * ∑ w, a w * collision (u w) (v w)) := by
  let L := fun w => leakage (u w) (v w)
  have h := sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
    (r := fun w => a w * L w) (f := a) (g := fun w => a w * (L w)^2)
    (fun w _ => ha w) (fun w _ => mul_nonneg (ha w) (sq_nonneg _)) (fun _ _ => by ring)
  apply h.trans
  refine mul_le_mul_of_nonneg_left ?_ (sum_nonneg fun w _ => ha w)
  rw [mul_sum]
  refine sum_le_sum fun w _ => ?_
  rw [mul_left_comm (4:ℝ)]
  exact mul_le_mul_of_nonneg_left (site _ _ (hu w) (hv w)) (ha w)

/-- p is the law at one site given erasure and the input, message and seed.
The products here use independence of two fresh decoder calls. -/
theorem disagree (p : Law) (mass : ∑ i, p i = 1) (q : ℝ) :
    (∑ i, ∑ j, if i = j then 0 else (q * p i) * (q * p j)) =
      q^2 * (1 - collision p p) := by
  have row (i : Fin 4) :
      (∑ j, if i = j then 0 else (q * p i) * (q * p j)) =
      q^2 * (p i - p i * p i) := by
    have split (j : Fin 4) :
        (if i = j then 0 else (q * p i) * (q * p j)) =
        (q * p i) * (q * p j) - (if i = j then (q * p i) * (q * p j) else 0) := by
      by_cases hij : i = j <;> simp [hij]
    simp only [split, sum_sub_distrib, sum_ite_eq, mem_univ, if_true, ← mul_sum, mass]
    ring
  simp only [row, ← mul_sum, sum_sub_distrib, mass, collision]

#print axioms SeedReview.site
#print axioms SeedReview.average
#print axioms SeedReview.disagree
end SeedReview
