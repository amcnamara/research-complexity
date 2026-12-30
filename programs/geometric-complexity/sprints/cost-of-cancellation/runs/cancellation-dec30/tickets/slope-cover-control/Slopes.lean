import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SlopeCover

variable {I : Type} [Fintype I]

/-- The reverse intervals give the slack of the actual scalar graph.
    Entries above the diagonal may simply be set to zero. -/
theorem slack (A : I → I → ℝ) (r s u c t w : I → ℝ)
    (hs : ∀ i, s i = r i + ∑ j, A i j * u j)
    (hw : ∀ j, w j = c j + ∑ i, A i j * t i) :
    (∑ i, c i * u i) - (∑ i, t i * r i) =
      ∑ i, ((w i - t i) * u i + t i * (u i - s i)) := by
  have cross : (∑ j, (∑ i, A i j * t i) * u j) =
      ∑ i, t i * (∑ j, A i j * u j) := by
    simp only [Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have decomp (i : I) :
      (w i - t i) * u i + t i * (u i - s i) =
      (c i * u i - t i * r i) +
      ((∑ j, A j i * t j) * u i - t i * (∑ j, A i j * u j)) := by
    rw [hs, hw]
    ring
  simp only [decomp, Finset.sum_add_distrib, Finset.sum_sub_distrib, cross,
    sub_self, add_zero]

theorem endpoint (s t w : ℝ) (lo : 0 ≤ t) (hi : t ≤ w) :
    let u := max s 0
    0 ≤ (w-t)*u + t*(u-s) ∧
    ((w-t)*u + t*(u-s) = 0 ↔ (0 < s → t = w) ∧ (s < 0 → t = 0)) := by
  dsimp
  rcases lt_trichotomy s 0 with h | h | h
  · rw [max_eq_right h.le]
    simp [h, not_lt_of_ge h.le, h.ne, mul_nonpos_of_nonneg_of_nonpos lo h.le]
  · simp [h]
  · rw [max_eq_left h.le]
    simp [h, not_lt_of_ge h.le, h.ne', mul_nonneg (sub_nonneg.mpr hi) h.le,
      sub_eq_zero, eq_comm]

/-- Even at ties, no cancellation of positive slack between coordinates. -/
theorem exactFace (A : I → I → ℝ) (r s u c t w : I → ℝ)
    (hs : ∀ i, s i = r i + ∑ j, A i j * u j)
    (hw : ∀ j, w j = c j + ∑ i, A i j * t i)
    (hu : ∀ i, u i = max (s i) 0) (lo : ∀ i, 0 ≤ t i) (hi : ∀ i, t i ≤ w i) :
    (∑ i, c i * u i) = (∑ i, t i * r i) ↔
      ∀ i, (0 < s i → t i = w i) ∧ (s i < 0 → t i = 0) := by
  rw [← sub_eq_zero, slack A r s u c t w hs hw]
  simp only [hu]
  rw [Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => (endpoint (s i) (t i) (w i) (lo i) (hi i)).1)]
  simp only [Finset.mem_univ, forall_const]
  exact forall_congr' fun i => (endpoint (s i) (t i) (w i) (lo i) (hi i)).2

#print axioms slack
#print axioms endpoint
#print axioms exactFace

end SlopeCover
