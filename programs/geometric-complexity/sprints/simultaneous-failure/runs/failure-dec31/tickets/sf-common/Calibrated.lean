import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Checks for the boundary test on the actual marked columns.
These statements do not assume a choice of optimizer within a tied block. -/
namespace CalibratedColumns

/-- The two jumps are separated. All distinct scores are at least one half apart. -/
noncomputable def cut (threshold x : ℝ) := if x ≤ threshold then (-1/2 : ℝ) else 0
noncomputable def rest (x : ℝ) := x - cut (-2) x - cut (-1) x

theorem monotoneRest {x y : ℝ} (sep : x = y ∨ x + 1/2 ≤ y) :
    rest x ≤ rest y := by
  rcases sep with h | h
  · rw [h]
  unfold rest cut
  split_ifs <;> linarith

variable {ι : Type}

/-- Each receiver gains the same amount, with nonnegative swap weights
whose sum is at most one. The unused weight stays at the original point. -/
theorem swapWeights (s : Finset ι) (z : ι → ℝ) (u : ι) (δ : ℝ)
    (nonneg : 0 ≤ δ) (cost : (s.card : ℝ) * δ ≤ 1)
    (space : ∀ i ∈ s, 1 ≤ z u - z i) :
    ∃ w : ι → ℝ, (∀ i ∈ s, 0 ≤ w i ∧ w i * (z u - z i) = δ) ∧
      ∑ i ∈ s, w i ≤ 1 := by
  refine ⟨fun i => δ / (z u - z i), ?_, ?_⟩
  · intro i hi
    have pos : 0 < z u - z i := by linarith [space i hi]
    exact ⟨div_nonneg nonneg pos.le, div_mul_cancel₀ _ pos.ne'⟩
  calc
    _ ≤ ∑ _i ∈ s, δ :=
      Finset.sum_le_sum (fun i hi => div_le_self nonneg (space i hi))
    _ = (s.card : ℝ) * δ := by rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ 1 := cost

/-- This identity tests all row scores on the very same mixture. -/
theorem scoreChange (s : Finset ι) (z w f : ι → ℝ) (u : ι) (δ T : ℝ)
    (gain : ∀ i ∈ s, w i * (z u - z i) = δ) (scale : T * δ = 2)
    (zero : f u = 0) :
    T * ∑ i ∈ s, w i * ((z u - z i) * (f i - f u)) =
      2 * ∑ i ∈ s, f i := by
  rw [Finset.mul_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [zero, sub_zero, ← mul_assoc (w i), gain i hi, ← mul_assoc, scale]

/-- The original gap is measured on an optimizer of the column's own price.
The second column for each threshold is fixed before the testing row. -/
theorem allEntries (s h k α β d base d₁ d₂ d₃ d₁' d₂' : ℝ)
    (dTotal : d = base + d₁ + d₂ + d₃)
    (low : d₁' = d₁ - s*h - s*k)
    (mid : d₂' = d₂ - (1 - h*k))
    (target : α = h*k + s*(1-h-k))
    (paid : β = base + d₁' + d₂' + d₃) :
    α + d = 1 + s + β := by
  rw [paid, target, low, mid, dTotal]
  ring

/-- The alternating sum of four one-hot atoms kills the linear and other
single-bank terms. This includes any fixed earlier controls. -/
theorem rectangle (z x x' y y' a b c d : ℝ) :
    (z+x+y+a) - (z+x+y'+b) - (z+x'+y+c) + (z+x'+y'+d) =
    a-b-c+d := by ring

/-- With the same added segment, opposite preferred endpoints give a
quantitative gap in both directions, allowing either base-body optimizer. -/
theorem oppositeGaps (A B C D T : ℝ) (t : 0 ≤ T)
    (positive : 0 ≤ A) (negative : 0 ≤ B)
    (first : C = A + T) (second : D = B + T) :
    T ≤ C ∧ T ≤ D ∧ T*T ≤ C*D := by
  have hc : T ≤ C := by linarith
  have hd : T ≤ D := by linarith
  exact ⟨hc, hd, mul_le_mul hc hd t (t.trans hc)⟩

#print axioms monotoneRest
#print axioms swapWeights
#print axioms scoreChange
#print axioms allEntries
#print axioms rectangle
#print axioms oppositeGaps
end CalibratedColumns
