import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceFibers

/-- A matched reading can use a different endpoint for each measurement. -/
theorem matchReading (z a v t : ℝ) (h : a = v) :
    (1-t)*z+t*a = (1-t)*z+t*v := by rw [h]

/-- A genuinely positive entry with a negative word difference forces strict loss. -/
theorem starLoss (c star word slack : ℝ) (hc : 0 < c) (hw : 0 ≤ word)
    (drop : word < star) (term : c*star ≤ slack) : 0 < slack :=
  lt_of_lt_of_le (mul_pos hc (lt_of_le_of_lt hw drop)) term

/-- The positive part of a signed column suffices on every unmarked row. -/
theorem clip (c f g : ℝ) (hc : 0 ≤ c) (safe : 0 < c → g ≤ f) :
    c * max (f-g) 0 = c*f - c*g := by
  rcases hc.eq_or_lt with h | h
  · rw [← h]
    ring
  · rw [max_eq_left (sub_nonneg.mpr (safe h)), mul_sub]

theorem pay {m : ℕ} (c f g : Fin m → ℝ) (d loss : ℝ)
    (hc : ∀ i, 0 ≤ c i) (safe : ∀ i, 0 < c i → g i ≤ f i)
    (star : ∑ i, c i * g i = d) (word : ∑ i, c i * f i = loss + d) :
    ∑ i, c i * max (f i - g i) 0 = loss := by
  simp_rw [fun i => clip (c i) (f i) (g i) (hc i) (safe i)]
  rw [Finset.sum_sub_distrib, star, word]
  ring

theorem manyRows (allRows marked k words : ℝ) (hw : 0 < words)
    (capacity : (allRows-marked)*(words/4) ≤ k*(5*words/8)) :
    allRows - 5*k/2 ≤ marked := by
  apply le_of_mul_le_mul_right _ hw
  linarith

end PriceFibers

#print axioms PriceFibers.matchReading
#print axioms PriceFibers.starLoss
#print axioms PriceFibers.clip
#print axioms PriceFibers.pay
#print axioms PriceFibers.manyRows
