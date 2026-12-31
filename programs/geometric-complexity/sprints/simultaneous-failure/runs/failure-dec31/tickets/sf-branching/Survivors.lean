import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Deterministic implications for the oriented mask experiment. -/
open Finset

namespace SurvivingSlots

/-- On an aligned parent, a cost change constant on every direction preserves
the whole normalized loss, even away from the optimum. -/
theorem sameReading (a b c d : ℝ) (flat : a-c = b-d) : a-b = c-d := by linarith

/-- For every term and every word, a decrease vanishes on each slot tight at
the reference point. -/
theorem decline {I : Type*} (slots : Finset I) (alive : I → Prop) [DecidablePred alive]
    (u x y : I → ℝ) (hu : ∀ i ∈ slots, 0 ≤ u i)
    (hx : ∀ i ∈ slots, 0 ≤ x i) (hy : ∀ i ∈ slots, 0 ≤ y i)
    (dead : ∀ i ∈ slots, ¬ alive i → y i = 0) :
    (∑ i ∈ slots, u i * max 0 (y i - x i)) =
      ∑ i ∈ slots.filter alive, u i * max 0 (y i - x i) ∧
    (∑ i ∈ slots, u i * max 0 (y i - x i)) ≤ ∑ i ∈ slots, u i * y i := by
  constructor
  · symm
    refine sum_subset (filter_subset _ _) ?_
    intro i hi h
    have hn : ¬ alive i := fun ha => h (mem_filter.mpr ⟨hi, ha⟩)
    rw [dead i hi hn, max_eq_left (sub_nonpos.mpr (hx i hi)), mul_zero]
  · apply sum_le_sum
    intro i hi
    exact mul_le_mul_of_nonneg_left (max_le (hy i hi) (sub_le_self _ (hx i hi))) (hu i hi)

/-- The two nonnegative parts agree with all multiplicities on a zero. -/
theorem atZero {I : Type*} (slots : Finset I) (u x y : I → ℝ)
    (eq : ∑ i ∈ slots, u i * x i = ∑ i ∈ slots, u i * y i) :
    ∑ i ∈ slots, u i * max 0 (x i - y i) =
    ∑ i ∈ slots, u i * max 0 (y i - x i) := by
  apply sub_eq_zero.mp
  apply Eq.trans _ (sub_eq_zero.mpr eq)
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  rcases le_total (x i) (y i) with h | h
  · rw [max_eq_left (sub_nonpos.mpr h), max_eq_right (sub_nonneg.mpr h)]
    ring
  · rw [max_eq_right (sub_nonneg.mpr h), max_eq_left (sub_nonpos.mpr h)]
    ring

/-- The heaviest labels at the minimum coefficient in the whole class
constrain the pairs, without requiring a shared set of active labels. -/
theorem head {T headMass bad good zeros : ℝ}
    (major : T/2 ≤ headMass) (split : headMass = bad+good)
    (lose : bad/4 ≤ zeros) (small : zeros ≤ T/32) :
    3*T/8 ≤ good := by linarith

/-- Tail loss in the separate minimum for the chosen pair. -/
theorem tail {T average loss : ℝ} (major : T/4 ≤ average)
    (small : loss ≤ T/32) : 7*T/32 ≤ average-loss := by linarith

/-- If the mean decrease is below the threshold on every selected mask,
shattering a sixteenth of the labels on each pair consumes a physical budget. -/
theorem traceLimit {p edges rows C cost r : ℝ} (score : r/4 ≤ C*rows+64*cost)
    (low : cost ≤ p*edges/8192) (large : p*edges/16 ≤ r) :
    p*edges ≤ 128*C*rows := by linarith

#print axioms sameReading
#print axioms decline
#print axioms atZero
#print axioms head
#print axioms tail
#print axioms traceLimit

end SurvivingSlots
