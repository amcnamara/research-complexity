import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The finite trace calculation of gates.md. The score-gap and routing
   hypotheses are inputs. No circuit complexity definitions are assumed. -/
namespace Threshold

open Finset
variable {I : Type*} [Fintype I]

/-- D is supported on primary inputs. The signed matrix K includes the
    backward multiplier at each destination. -/
theorem cancel (d e : I → ℝ) (K : I → I → ℝ) :
    (∑ i, e i * (d i * e i + (∑ j, K i j * e j) - (∑ j, K j i * e j))) =
      ∑ i, d i * e i ^ 2 := by
  have h : (∑ i, e i * ∑ j, K i j * e j) =
           (∑ i, e i * ∑ j, K j i * e j) := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib]
  rw [h, add_sub_cancel_right]
  exact sum_congr rfl fun i _ => by ring

def separated (b f c r : ℝ) : Prop :=
  (b = 0 ∧ f ≤ c) ∨ (b = 1 ∧ c + r ≤ f)

/-- w is one column of K. Charge each child its whole signed range. -/
theorem reverse_budget (w z : I → ℝ) (hz : ∀ j, z j = 0 ∨ z j = 1)
    {b score low high r : ℝ}
    (h : (b = 0 ∧ score ≤ low) ∨ (b = 1 ∧ high ≤ score))
    (budget : (∑ j, |w j|) + r ≤ high - low) :
    separated b (score - ∑ j, w j * z j) (low + ∑ j, max (-w j) 0) r := by
  have lo : (∑ j, -(w j * z j)) ≤ ∑ j, max (-w j) 0 := by
    refine sum_le_sum fun j _ => ?_
    rcases hz j with h0 | h1
    · rw [h0, mul_zero, neg_zero]
      exact le_max_right _ _
    · rw [h1, mul_one]
      exact le_max_left _ _
  have hi : (∑ j, w j * z j) + (∑ j, max (-w j) 0) ≤ ∑ j, |w j| := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun j _ => ?_
    rcases hz j with h0 | h1
    · rw [h0, mul_zero, zero_add]
      exact max_le (neg_le_abs _) (abs_nonneg _)
    · rw [h1, mul_one, max_def]
      split
      · rw [add_zero]
        exact le_abs_self _
      · rw [add_neg_cancel]
        exact abs_nonneg _
  rw [Finset.sum_neg_distrib] at lo
  rcases h with ⟨hb, hs⟩ | ⟨hb, hs⟩
  · exact Or.inl ⟨hb, by linarith⟩
  · exact Or.inr ⟨hb, by linarith⟩

noncomputable def margin (b f c r : ℝ) : ℝ := if b = 0 then c - f else f - c - r

theorem margin_nonneg {b f c r : ℝ} (h : separated b f c r) :
    0 ≤ margin b f c r := by
  rcases h with ⟨rfl,h0⟩ | ⟨rfl,h1⟩ <;> simp [margin] <;> linarith

/-- The two orientations are rectangles. Each splits into two products
    of nonnegative functions on the respective sides. -/
theorem oriented {x y f g c r : ℝ}
    (hx : separated x f c r) (hy : separated y g c r) :
    (x - y) * (f - g) - (x - y) ^ 2 * r =
      (x * (1 - y) + (1 - x) * y) * (margin x f c r + margin y g c r) := by
  rcases hx with ⟨rfl,_⟩ | ⟨rfl,_⟩ <;>
    rcases hy with ⟨rfl,_⟩ | ⟨rfl,_⟩ <;> simp [margin] <;> ring

theorem factor (x y f g c r d : I → ℝ) (K : I → I → ℝ)
    (hx : ∀ i, separated (x i) (f i) (c i) (r i))
    (hy : ∀ i, separated (y i) (g i) (c i) (r i))
    (routing : ∀ i, f i - g i =
      d i * (x i - y i) + (∑ j, K i j * (x j - y j)) - (∑ j, K j i * (x j - y j)))
    (output : (∑ i, (x i - y i) ^ 2 * r i) = 1) :
    (∑ i, d i * (x i - y i) ^ 2) - 1 =
      ∑ i, (x i * (1 - y i) + (1 - x i) * y i) *
        (margin (x i) (f i) (c i) (r i) + margin (y i) (g i) (c i) (r i)) := by
  have h : (∑ i, (x i - y i) * (f i - g i)) = ∑ i, d i * (x i - y i) ^ 2 := by
    simp_rw [routing]
    exact cancel d (fun i => x i - y i) K
  rw [← h]
  conv_lhs => rw [← output, ← Finset.sum_sub_distrib]
  exact sum_congr rfl fun i _ => oriented (hx i) (hy i)

#print axioms Threshold.cancel
#print axioms Threshold.reverse_budget
#print axioms Threshold.margin_nonneg
#print axioms Threshold.oriented
#print axioms Threshold.factor
end Threshold
