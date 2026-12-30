import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AggregateRobust

open Finset

/-- The barycentric slack dominates every difference of consecutive prefix prices. -/
theorem spread {ι : Type} [Fintype ι] (p : ι → ℝ) (u : ℝ)
    (major : ∀ i, p i ≤ u) (a b : ι) :
    |p a - p b| ≤ ∑ i, (u - p i) := by
  have hs (j : ι) : u - p j ≤ ∑ i, (u - p i) :=
    single_le_sum (f := fun i => u - p i) (fun i _ => sub_nonneg.mpr (major i))
      (mem_univ j)
  apply abs_le.mpr
  constructor <;> linarith [hs a, hs b, major a, major b]

/-- Losses from sampling the support difference on a box boundary. -/
theorem interior (atCenter atBoundary anchor shift ε jump loss : ℝ)
    (hc : atCenter ≤ anchor + ε)
    (hb : anchor + shift + jump - ε - loss ≤ atBoundary)
    (h : 2*ε + loss < jump) :
    atCenter < atBoundary - shift := by linarith

/-- A coordinate contributes strictly when the two unperturbed ranks differ. -/
theorem coordinate (k z : ℝ) (hk : k = 0 ∨ 1 ≤ k ∨ k ≤ -1)
    (hz : |z| ≤ 1/2) :
    0 ≤ (k+z)*k ∧ ((k+z)*k = 0 → k = 0) := by
  obtain ⟨lo, hi⟩ := abs_le.mp hz
  rcases hk with h | h | h
  · simp [h]
  · have hp := mul_pos (show 0 < k+z by linarith) (show 0 < k by linarith)
    exact ⟨hp.le, fun c => False.elim (ne_of_gt hp c)⟩
  · have hp := mul_pos_of_neg_of_neg (show k+z < 0 by linarith) (show k < 0 by linarith)
    exact ⟨hp.le, fun c => False.elim (ne_of_gt hp c)⟩

/-- Displacement of barycenters is k/D.  A common maximizing positive
    face would force the two lifted slope differences to pair to zero. -/
theorem distinct {ι : Type} [Fintype ι] (k z q : ι → ℝ) (D : ℝ) (hd : 0 < D)
    (hk : ∀ i, k i = 0 ∨ 1 ≤ k i ∨ k i ≤ -1) (hz : ∀ i, |z i| ≤ 1/2)
    (diff : ∃ i, k i ≠ 0)
    (mono : 0 ≤ ∑ i, (k i+z i)*q i) :
    0 < ∑ i, (k i+z i)*(k i/D + q i) := by
  have nonneg (i : ι) := (coordinate (k i) (z i) (hk i) (hz i)).1
  have hp : 0 < ∑ i, (k i+z i)*k i := by
    obtain ⟨i, h⟩ := diff
    have hi : 0 < (k i+z i)*k i :=
      lt_of_le_of_ne (nonneg i)
        (fun e => h ((coordinate (k i) (z i) (hk i) (hz i)).2 e.symm))
    exact lt_of_lt_of_le hi (single_le_sum (f := fun j => (k j+z j)*k j)
      (fun j _ => nonneg j) (mem_univ i))
  simp only [mul_add, sum_add_distrib, ← mul_div_assoc, div_eq_mul_inv, ← mul_assoc, ← sum_mul]
  exact add_pos_of_pos_of_nonneg (mul_pos hp (inv_pos.mpr hd)) mono

#print axioms spread
#print axioms interior
#print axioms coordinate
#print axioms distinct

end AggregateRobust
