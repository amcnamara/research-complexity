import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Small probe transfer. The pivot set and its interpolation coefficients
are hypotheses. The geometric choice of rows and lifts is in the report. -/
namespace PatchPrice
open Finset

/-- A linear test away from a pivot set inherits its absolute precision. -/
theorem probe {J : Type} [Fintype J] (a e : J → ℝ) (δ : ℝ)
    (ha : ∀ i, |a i| ≤ 1) (he : ∀ i, |e i| ≤ δ) :
    |∑ i, a i * e i| ≤ (Fintype.card J : ℝ) * δ := by
  calc
    _ ≤ ∑ i, |a i * e i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i : J, δ := by
      refine sum_le_sum fun i _ => ?_
      rw [abs_mul]
      exact (mul_le_of_le_one_left (abs_nonneg _) (ha i)).trans (he i)
    _ = _ := by simp

/-- A perturbed forbidden price cannot have a fit, using a single winning
vertex in the unperturbed choice of physical body at the new price. -/
theorem reject (gap loss change score best value : ℝ) (hg : 0 < gap)
    (hn : loss ≤ -gap) (hc : change ≤ gap / 4) (hs : score ≤ best)
    (hv : 0 ≤ value)
    (fit : |value - (loss + change + score - best)| ≤ gap / 4) : False := by
  linarith [(abs_le.mp fit).2]

/-- At a touching normal, an active copy forces each live bit. -/
theorem live (s e w p : ℝ) (hs : 0 < s) (hw : 0 < w)
    (hp : 0 ≤ p) (hb : p ≤ w)
    (h0 : 0 < w - p → e = 0) (h1 : 0 < p → s - e = 0) :
    (p = 0 ∧ e = 0) ∨ (p = w ∧ e = s) := by
  rcases hp.eq_or_lt with he | he
  · exact Or.inl ⟨he.symm, h0 (by linarith)⟩
  have ee := h1 he
  rcases hb.eq_or_lt with eq | lt
  · exact Or.inr ⟨eq, by linarith⟩
  have := h0 (by linarith)
  linarith

/-- If the first nonzero block is positive, any later truncation stays
positive under the geometric tail estimate. -/
theorem keep (lead scale tail : ℝ) (h : 1 ≤ lead)
    (hs : 0 < scale) (ht : -scale < tail) :
    0 < scale * lead + tail := by
  linarith [mul_le_mul_of_nonneg_left h hs.le]

/-- Perturbing every price by the same linear map still permits bit products
with just one scalar reading of each vertex per bit. -/
theorem coupled {J : Type} [Fintype J] (b coeff freq : J → ℝ) (η q : ℝ) :
    (∑ i, b i * coeff i) + η * (∑ i, b i * freq i) * q =
      ∑ i, b i * (coeff i + η * freq i * q) := by
  rw [mul_sum, sum_mul, ← sum_add_distrib]
  exact sum_congr rfl fun i _ => by ring

#print axioms probe
#print axioms reject
#print axioms live
#print axioms keep
#print axioms coupled
end PatchPrice
