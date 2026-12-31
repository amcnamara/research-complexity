import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace OneCone

/-- Replacing very large penalties preserves the value after the zero option. -/
theorem cap {ι : Type*} (s : Finset ι) (p : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (t : ℝ) :
    let d := max t 0
    max 0 (d - ∑ i ∈ s, min (p i) (2*d)) = max 0 (t - ∑ i ∈ s, p i) := by
  intro d
  have nd : 0 ≤ d := le_max_right _ _
  have td : t ≤ d := le_max_left _ _
  by_cases h : ∀ i ∈ s, p i ≤ 2*d
  · have e : ∑ i ∈ s, min (p i) (2*d) = ∑ i ∈ s, p i :=
      Finset.sum_congr rfl fun i hi => min_eq_left (h i hi)
    rw [e]
    rcases le_total 0 t with ht | ht
    · rw [show d = t from max_eq_left ht]
    · have hp' := Finset.sum_nonneg (s := s) (fun i _ => hp i)
      rw [show d = 0 from max_eq_right ht, max_eq_left (by linarith : 0 - _ ≤ (0:ℝ)),
        max_eq_left (by linarith : t - _ ≤ (0:ℝ))]
  · push_neg at h
    obtain ⟨j,hj,hp'⟩ := h
    have raw : p j ≤ ∑ i ∈ s, p i := Finset.single_le_sum (fun i _ => hp i) hj
    have cut : min (p j) (2*d) ≤ ∑ i ∈ s, min (p i) (2*d) :=
      Finset.single_le_sum (f := fun i => min (p i) (2*d))
        (fun i _ => le_min (hp i) (by linarith)) hj
    rw [min_eq_right hp'.le] at cut
    apply Eq.trans (max_eq_left (by linarith))
    exact (max_eq_left (by linarith)).symm

/-- Two samples in one affine piece of the second branch. The selected penalties
    of its winning word use the moving cap j times. -/
theorem flatForcesFirst {a b d e r s u v z h : ℝ} (j : ℕ)
    (hab : a < b) (hd : e - d = b - a)
    (hc : s - r = (j:ℝ) * (2*(e-d)))
    (hu : u = d - r) (hv : v = e - s)
    (ha : max z u = h) (hb : max z v = h) : z = h := by
  by_contra hz
  have hu' := (max_choice z u).resolve_left (by rw [ha]; exact Ne.symm hz)
  have hv' := (max_choice z v).resolve_left (by rw [hb]; exact Ne.symm hz)
  cases j with
  | zero => simp only [Nat.cast_zero, zero_mul] at hc; linarith
  | succ n =>
    rw [Nat.cast_succ, add_mul, one_mul] at hc
    have aux : (0:ℝ) ≤ (n:ℝ) * (2 * (e - d)) :=
      mul_nonneg (Nat.cast_nonneg n) (by linarith)
    linarith

/-- At most one child has nonzero mass. Both coordinates can be positive
    in any prescribed ratio on either child, by the inverse formulas below. -/
noncomputable def child (r s : ℝ) : ℝ × ℝ :=
  let v := max (r-s) 0
  (min v s, v - min v s)

theorem off {r s : ℝ} (hs : 0 ≤ s) (h : r ≤ s) : child r s = (0,0) := by
  simp [child, max_eq_right (sub_nonpos.mpr h), min_eq_left hs]

theorem route {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    child (2*x+y) x = (x,y) ∧ child x (2*x+y) = (0,0) := by
  constructor
  · unfold child
    dsimp
    rw [max_eq_left (by linarith), min_eq_right (by linarith)]
    exact Prod.ext rfl (by dsimp; linarith)
  · exact off (by linarith) (by linarith)

/-- Only the affected copy pays a guard. A strict guard makes the unaffected
    copy the unique winner, even if the affected value has increased. -/
theorem guard {x y h g : ℝ} (hy : y = h) (hx : x - h < g) :
    x - g < y ∧ max (x - g) y = h := by
  have lt : x - g < y := by linarith
  exact ⟨lt, by rw [max_eq_right lt.le, hy]⟩

#print axioms cap
#print axioms flatForcesFirst
#print axioms off
#print axioms route
#print axioms guard
end OneCone
