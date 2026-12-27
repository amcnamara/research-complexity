import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/-! Absence of every prescribed site after a second thinning.
    The first random subset need not have independent sites. -/
namespace Holes
open Finset

variable {Ω V : Type} [Fintype Ω] [DecidableEq V]

theorem expansion (p : Ω → ℝ) (absent : Ω → V → ℝ) (q r : ℝ) (hr : 0 ≤ r)
    (law : ∀ A : Finset V, (∑ w, p w * ∏ i ∈ A, absent w i) ≤ q ^ #A)
    (S : Finset V) :
    (∑ w, p w * ∏ i ∈ S, (absent w i + r)) ≤ (q+r) ^ #S := by
  rw [← sum_pow_mul_eq_add_pow]
  simp_rw [prod_add, mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun A hA => ?_
  simp_rw [prod_const, card_sdiff (mem_powerset.mp hA), ← mul_assoc, ← sum_mul]
  exact mul_le_mul_of_nonneg_right (law A) (pow_nonneg hr _)

def miss (live : Ω → V → Bool) (w : Ω) (i : V) : ℝ :=
  if live w i then 0 else 1

theorem thinning (p : Ω → ℝ) (hp : ∀ w, 0 ≤ p w) (live : Ω → V → Bool)
    (q r : ℝ) (hr : 0 ≤ r)
    (law : ∀ A : Finset V, (∑ w, p w * ∏ i ∈ A, miss live w i) ≤ q ^ #A)
    (S : Finset V) :
    (∑ w, p w * ∏ i ∈ S, (if live w i then r else (1:ℝ))) ≤ (q+r) ^ #S := by
  refine le_trans ?_ (expansion p (miss live) q r hr law S)
  refine sum_le_sum fun w _ => mul_le_mul_of_nonneg_left ?_ (hp w)
  apply prod_le_prod
  · intro i _
    split <;> simp [hr]
  intro i _
  unfold miss
  split <;> simp [hr]

/-- Markov's inequality for one conditional bound per possible environment. -/
theorem badMass (p err : Ω → ℝ) (t : ℝ) (bad : Finset Ω)
    (hp : ∀ w, 0 ≤ p w) (he : ∀ w, 0 ≤ err w)
    (fails : ∀ w ∈ bad, t ≤ err w) :
    (∑ w ∈ bad, p w) * t ≤ ∑ w, p w * err w := by
  rw [sum_mul]
  refine le_trans (b := ∑ w ∈ bad, p w * err w) ?_ ?_
  · exact sum_le_sum fun w hw => mul_le_mul_of_nonneg_left (fails w hw) (hp w)
  exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun w _ _ => mul_nonneg (hp w) (he w)

#print axioms expansion
#print axioms thinning
#print axioms badMass
end Holes
