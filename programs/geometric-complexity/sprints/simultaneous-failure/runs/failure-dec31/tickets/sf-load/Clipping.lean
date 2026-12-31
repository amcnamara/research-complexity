import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local numerical steps for signed group charges on selector columns. -/

namespace SelectorClipping
open Finset

variable {ι : Type*} (s : Finset ι)

/-- Individual clipping preserves a unit demand in an arbitrary signed sum. -/
theorem clipDemand (v : ι → ℝ) (unit : 1 ≤ |∑ i ∈ s, v i|) :
    1 ≤ ∑ i ∈ s, min 1 |v i| := by
  classical
  by_cases h : ∃ i ∈ s, 1 ≤ |v i|
  · obtain ⟨i, hi, hv⟩ := h
    have near : 1 ≤ min 1 |v i| := le_min le_rfl hv
    exact near.trans (single_le_sum (f := fun j => min 1 |v j|)
      (fun j _ => le_min (by norm_num) (abs_nonneg _)) hi)
  · apply (unit.trans (abs_sum_le_sum_abs _ _)).trans
    exact sum_le_sum fun i hi => le_min (le_of_not_ge (fun hi' => h ⟨i, hi, hi'⟩)) le_rfl

/-- Bounded expansion in the selected basis yields a clipped envelope. -/
theorem basisEnvelope (a v : ι → ℝ) (bounded : ∀ i ∈ s, |a i| ≤ 1) :
    min 1 |∑ i ∈ s, a i * v i| ≤ ∑ i ∈ s, min 1 |v i| := by
  classical
  by_cases h : ∃ i ∈ s, 1 ≤ |v i|
  · obtain ⟨i, hi, hv⟩ := h
    exact (min_le_left _ _).trans ((le_min le_rfl hv).trans
      (single_le_sum (f := fun j => min 1 |v j|)
        (fun j _ => le_min (by norm_num) (abs_nonneg _)) hi))
  · refine (min_le_right _ _).trans ((abs_sum_le_sum_abs _ _).trans ?_)
    refine sum_le_sum fun i hi => ?_
    rw [abs_mul]
    have hv : |v i| ≤ 1 := le_of_not_ge fun hh => h ⟨i, hi, hh⟩
    rw [min_eq_right hv]
    simpa using mul_le_mul_of_nonneg_right (bounded i hi) (abs_nonneg (v i))

/-- On a target zero the clipped mass certifies equal total transfers in
the two directions, with no individual bound on the summands. -/
theorem crossCharge (v : ι → ℝ) (zero : ∑ i ∈ s, v i = 0) :
    (∑ i ∈ s, min 1 |v i|) ≤ 2 * ∑ i ∈ s, max (v i) 0 := by
  have h : (∑ i ∈ s, min 1 |v i|) ≤ ∑ i ∈ s, (2 * max (v i) 0 - v i) := by
    refine sum_le_sum fun i _ => (min_le_right _ _).trans ?_
    rw [abs_le]
    constructor <;> linarith [le_max_left (v i) 0, le_max_right (v i) 0]
  rwa [sum_sub_distrib, zero, sub_zero, ← mul_sum] at h

/-- Transfer an eligible price to a common representative in a size class. -/
theorem transferNet {base m outside moved : ℝ} (hb : 0 ≤ base)
    (size : m ≤ 2 * base) (good : 128 * outside ≤ m)
    (dist : moved ≤ outside + base / 128) :
    32 * moved ≤ base := by
  linarith

/-- The first labels accounting for half of a size class must carry
at least three eighths at labels with small individual error. -/
theorem heavyLabels {T m bad good : ℝ} (first : T ≤ 2 * m)
    (split : m = bad + good) (budget : 32 * (bad / 4) ≤ T) :
    3 * T ≤ 8 * good := by
  linarith

/-- Payments missing eligibility are charged to the common zero-side bill. -/
theorem aggregate (pay err : ι → ℝ) (cost : ℝ)
    (bill : (∑ i ∈ s, err i) ≤ cost)
    (positive : ∀ i ∈ s, 0 ≤ err i) :
    (∑ i ∈ s, pay i) ≤
    (∑ i ∈ s, if 128 * err i ≤ pay i then pay i else 0) + 128 * cost := by
  have h := mul_le_mul_of_nonneg_left bill (show (0 : ℝ) ≤ 128 by norm_num)
  refine le_trans ?_ (add_le_add le_rfl h)
  rw [mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun i hi => by split <;> linarith [positive i hi]

/-- Complementary costs let an optimizer from the second draw pay for
the mask of the first even when neither draw was exact. -/
theorem overlap {d d' c c' δ δ' e e' t : ℝ} (nd : 0 ≤ d) (nc : 0 ≤ c)
    (ne : 0 ≤ e) (nδ' : 0 ≤ δ')
    (across : d + c = δ + e') (other : d' + c' = δ' + e')
    (first : δ + e ≤ 2 * t) (second : d' + c' ≤ 2 * t) :
    0 ≤ d ∧ d ≤ 4 * t := by
  exact ⟨nd, by linarith⟩

#print axioms clipDemand
#print axioms basisEnvelope
#print axioms crossCharge
#print axioms transferNet
#print axioms heavyLabels
#print axioms aggregate
#print axioms overlap
end SelectorClipping
