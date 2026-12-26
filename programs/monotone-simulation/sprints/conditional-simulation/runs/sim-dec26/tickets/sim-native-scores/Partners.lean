import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! From high comparisons to weighted tests at shared partners. -/
namespace PartnerTests
open Finset

/-- One side viewed as rows. The second side may be indexed differently. -/
theorem empty_top {ι κ : Type*} (partner : ι → ℕ → κ)
    (left : ι → ℕ) (right : κ → ℕ) {r s h : ℕ}
    (high : ∀ i j, j < s → r + j ≤ left i ∨ r + j ≤ right (partner i j))
    {p : ι} {q : κ} {u v : ℕ} (tight : left p = r + u)
    (below : right q < r + v) (hu : u + h < s) (hv : v + h < s)
    {j : ℕ} (top : s ≤ j + h) (js : j < s) : partner p j ≠ q := by
  intro eq
  have hh := high p j js
  rw [eq, tight] at hh
  omega

/-- Fiber f counts tight blocks at one partner. The extra product condition
on the rectangle suffices regardless of repeated matchings. -/
theorem ordered_pairs {κ : Type*} (Q : Finset κ) (f : κ → ℝ)
    {m h R : ℝ} (nm : 0 ≤ m) (nh : 0 ≤ h)
    (mass : ∑ q ∈ Q, f q = m)
    (rectangle : h * m * Q.card ≤ R)
    (many : 2 * R ≤ h * m ^ 2) :
    h * m ^ 3 ≤ 2 * R * ∑ q ∈ Q, f q * (f q - 1) := by
  have cs := sum_mul_sq_le_sq_mul_sq Q (fun _ => (1 : ℝ)) f
  simp [mass] at cs
  have pair : (∑ q ∈ Q, f q * (f q - 1)) = (∑ q ∈ Q, f q ^ 2) - m := by
    simp_rw [mul_sub, mul_one, ← sq]
    rw [sum_sub_distrib, mass]
  have a : h * m ^ 3 ≤ R * ∑ q ∈ Q, f q ^ 2 := by
    calc
      _ = h * m * m ^ 2 := by ring
      _ ≤ h * m * (Q.card * ∑ q ∈ Q, f q ^ 2) :=
        mul_le_mul_of_nonneg_left cs (by positivity)
      _ = h * m * Q.card * ∑ q ∈ Q, f q ^ 2 := by ring
      _ ≤ R * ∑ q ∈ Q, f q ^ 2 :=
        mul_le_mul_of_nonneg_right rectangle (sum_nonneg fun _ _ => sq_nonneg _)
  rw [pair]
  linarith only [a, mul_le_mul_of_nonneg_right many nm]

/-- Rejecting all bands under either of two summable tolerances would
lose too many active blocks. -/
theorem band {ι : Type*} (scales : Finset ι) (a low small : ι → ℝ)
    (nl : ∀ i ∈ scales, 0 ≤ low i)
    (ns : ∀ i ∈ scales, 0 ≤ small i)
    (many : (∑ i ∈ scales, low i) + (∑ i ∈ scales, small i) < ∑ i ∈ scales, a i) :
    ∃ i ∈ scales, low i < a i ∧ small i < a i := by
  by_contra! fail
  rw [← sum_add_distrib] at many
  apply not_le.mpr many
  exact sum_le_sum fun i hi => by
    rcases le_or_gt (a i) (low i) with h | h
    · linarith [ns i hi]
    · linarith [nl i hi, fail i hi h]

#print axioms empty_top
#print axioms ordered_pairs
#print axioms band
end PartnerTests
