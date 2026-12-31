import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceCharge
open Finset

variable {A B : Type*}

noncomputable def positiveRow (c y : ℝ) : ℝ := (c + y)/2
noncomputable def reverseRow (c y : ℝ) : ℝ := (c - y)/2

/-- One row and the exceptional labels. Both reserves are paid at this row. -/
theorem reserve (bad : Finset B) (c budget : ℝ) (y : B → ℝ)
    (bound : ∀ b ∈ bad, |y b| ≤ c)
    (enough : (bad.card : ℝ) * c ≤ budget) :
    (∀ b ∈ bad, 0 ≤ positiveRow c (y b) ∧ 0 ≤ reverseRow c (y b)) ∧
    (∑ b ∈ bad, positiveRow c (y b)) ≤ budget ∧
    (∑ b ∈ bad, reverseRow c (y b)) ≤ budget := by
  have pointwise (b : B) (hb : b ∈ bad) :
      0 ≤ positiveRow c (y b) ∧ 0 ≤ reverseRow c (y b) ∧
      positiveRow c (y b) ≤ c ∧ reverseRow c (y b) ≤ c := by
    obtain ⟨h₁,h₂⟩ := abs_le.mp (bound b hb)
    unfold positiveRow reverseRow
    constructor
    · linarith
    constructor
    · linarith
    constructor <;> linarith
  have hc : (∑ _b ∈ bad, c) ≤ budget := by simpa using enough
  exact ⟨fun b hb => ⟨(pointwise b hb).1, (pointwise b hb).2.1⟩,
    le_trans (sum_le_sum fun b hb => (pointwise b hb).2.2.1) hc,
    le_trans (sum_le_sum fun b hb => (pointwise b hb).2.2.2) hc⟩

/-- One coordinate of the exceptional label's price. -/
theorem moment (rows : Finset A) (w c y : A → ℝ) (p : ℝ)
    (reproduce : ∑ a ∈ rows, y a * w a = p) :
    ∑ a ∈ rows, (positiveRow (c a) (y a) * w a +
      reverseRow (c a) (y a) * (-w a)) = p := by
  rw [← reproduce]
  apply sum_congr rfl
  intro a _
  unfold positiveRow reverseRow
  ring

/-- The last label takes both unused reserves and all discarded allocations. -/
theorem residual (mean κ good bad star prescribedGood prescribedBad
    reservePlus reserveMinus usedPlus usedMinus : ℝ)
    (original : good + bad + star = mean)
    (balanced : reservePlus + reserveMinus = 0)
    (kept : good = prescribedGood)
    (repaired : usedPlus + usedMinus = prescribedBad)
    (target : prescribedGood + prescribedBad = κ * mean) :
    star + bad + (reservePlus - usedPlus) + (reserveMinus - usedMinus)
      = (1 - κ) * mean := by
  linarith

/-- Componentwise width charges survive summation without a common good set. -/
theorem addition (pieces : Finset B) (weights L W : B → ℝ) (η : ℝ)
    (pos : ∀ b ∈ pieces, 0 ≤ weights b)
    (charge : ∀ b ∈ pieces, η * W b ≤ L b) :
    η * (∑ b ∈ pieces, weights b * W b) ≤ ∑ b ∈ pieces, weights b * L b := by
  rw [mul_sum]
  apply sum_le_sum
  intro b hb
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (charge b hb) (pos b hb)

/-- The gap in the two support balances persists through all padding. -/
theorem obstruction (q r K t x : ℝ) (delta : r = q - K)
    (cap : 0 ≤ (1 + t) * r - x * (q + t * r)) :
    K ≤ (1 - x) * (q + t * r) := by
  linarith

#print axioms reserve
#print axioms moment
#print axioms residual
#print axioms addition
#print axioms obstruction
end PriceCharge
