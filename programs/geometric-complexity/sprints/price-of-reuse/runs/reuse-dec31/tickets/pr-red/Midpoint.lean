import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Box scores and the two-sided move at a common minimum. -/
namespace GuardMidpoint
open Finset

def contribution (bit : Bool) (w : ℝ) : ℝ :=
  if bit then 1 + w else -w

theorem marker {w : ℝ} (lo : -1 ≤ w) (hi : w ≤ 0) (b : Bool) :
    0 ≤ contribution b w := by
  cases b <;> simp [contribution] <;> linarith

theorem mismatch {I : Type} [Fintype I] {s t : I → Bool} (diff : s ≠ t)
    (w : I → ℝ) (lo : ∀ i, -1 ≤ w i) (hi : ∀ i, w i ≤ 0) :
    (1 : ℝ) / 2 ≤ ∑ i, (contribution (s i) (w i) + contribution (t i) (w i)) / 2 := by
  have he : ∃ i, s i ≠ t i := by
    by_contra! hn
    exact diff (funext hn)
  obtain ⟨i, h⟩ := he
  have hv : contribution (s i) (w i) + contribution (t i) (w i) = 1 := by
    generalize s i = a at *
    generalize t i = b at *
    cases a <;> cases b <;> simp [contribution] at *
  conv_lhs => rw [← hv]
  exact single_le_sum (f := fun j =>
    (contribution (s j) (w j) + contribution (t j) (w j)) / 2)
    (fun j _ => div_nonneg (add_nonneg (marker (lo j) (hi j) (s j))
      (marker (lo j) (hi j) (t j))) (by norm_num)) (mem_univ i)

theorem unchanged {m p q e : ℝ} (he : 0 < e)
    (plus : m ≤ m + e * (p - q)) (minus : m ≤ m - e * (p - q)) : p = q := by
  have h : e * (p - q) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left he.ne')

#print axioms mismatch
#print axioms unchanged
end GuardMidpoint
