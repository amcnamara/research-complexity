import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Tactic.Linarith

/- Pointwise charge and finite averaging, with frequency hypotheses explicit. -/
namespace CenterCharges

theorem combine (f : ℕ → ℝ) (mono : Monotone f) (zero : f 0 = 0)
    (step : ∀ d, 2 * f d ≤ f (d+1)) (i j : ℕ) :
    f i + f j ≤ f (i+j) := by
  by_cases hi : i = 0
  · simp [hi, zero]
  by_cases hj : j = 0
  · simp [hj, zero]
  rcases le_total i j with h | h
  · have e : j+1 ≤ i+j := by omega
    linarith [mono h, step j, mono e]
  · have e : i+1 ≤ i+j := by omega
    linarith [mono h, step i, mono e]

theorem charge (f : ℕ → ℝ) (mono : Monotone f) (zero : f 0 = 0)
    (step : ∀ d, 2 * f d ≤ f (d+1)) (sizes : List ℕ) (k : ℕ)
    (budget : sizes.sum ≤ k) : (sizes.map f).sum ≤ f k := by
  apply le_trans _ (mono budget)
  clear budget
  induction sizes with
  | nil => simp [zero]
  | cons d ds ih =>
    simp only [List.map_cons, List.sum_cons]
    exact le_trans (add_le_add_left ih _) (combine f mono zero step d ds.sum)

open Finset
theorem average {ι Ω : Type} [Fintype ι] [Fintype Ω]
    (pivotal charged : ι → Ω → ℝ) (bound : ℝ)
    (cover : ∀ i, ∑ w, pivotal i w ≤ ∑ w, charged i w)
    (pointwise : ∀ w, ∑ i, charged i w ≤ bound) :
    ∑ i, ∑ w, pivotal i w ≤ (Fintype.card Ω : ℝ) * bound := by
  apply le_trans (Finset.sum_le_sum (fun i _ => cover i))
  rw [sum_comm]
  simpa using (Finset.sum_le_sum (s := univ) (fun w _ => pointwise w))

theorem tailGap (e1 e2 : ℝ) (hi : 2/3 ≤ e1) (lo : e2 ≤ 1/3) :
    1 ≤ 3 * (e1 - e2) := by linarith

#print axioms combine
#print axioms charge
#print axioms average
#print axioms tailGap
end CenterCharges
