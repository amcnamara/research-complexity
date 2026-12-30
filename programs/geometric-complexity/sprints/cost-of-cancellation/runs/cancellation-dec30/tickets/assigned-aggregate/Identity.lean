import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Pointwise identities for the scalar graphs (3), (4), (10) and (16). -/
namespace AssignedAggregate

open Finset

/-- The unmodified coordinates are passed on the active region. -/
lemma rawGate (x R B : ℝ) (hx : |x| ≤ B) (hr : B < R) :
    max (x + R) 0 - max R 0 = x ∧ 0 < x + R ∧ 0 < R := by
  have h₀ : 0 < R := (abs_nonneg x).trans_lt (hx.trans_lt hr)
  have h₁ : 0 < x + R := by linarith [(abs_le.mp hx).1]
  rw [max_eq_left h₁.le, max_eq_left h₀.le, add_sub_cancel_right]
  exact ⟨rfl, h₁, h₀⟩

/-- The two branches may differ by a controlled multiple of the positive
part of the guard. The winning branch is strict off the zero guard. -/
theorem select (f f₁ f₂ H c C : ℝ) (hc : c < C) (hC : 0 < C)
    (h₁ : |f₁ - f| ≤ c * max H 0) (h₂ : 0 < H → f₂ = f) :
    max (f₁ - C * max H 0) (min f₂ (f₁ + C * H)) = f ∧
      (H < 0 → min f₂ (f₁ + C * H) < f₁ - C * max H 0) ∧
      (0 < H → f₁ - C * max H 0 < f₂ ∧ f₂ < f₁ + C * H) := by
  rcases le_or_gt H 0 with hm | hp
  · rw [max_eq_right hm, mul_zero] at h₁
    have h : f₁ = f := sub_eq_zero.mp (abs_nonpos_iff.mp h₁)
    have hle := (min_le_right f₂ (f₁+C*H)).trans
      (add_le_of_nonpos_right (mul_nonpos_of_nonneg_of_nonpos hC.le hm))
    rw [max_eq_right hm, mul_zero, sub_zero, max_eq_left hle]
    refine ⟨h, fun hneg => ?_, fun hpos => (not_lt.mpr hm hpos).elim⟩
    exact (min_le_right _ _).trans_lt
      (add_lt_of_neg_right _ (mul_neg_of_pos_of_neg hC hneg))
  · rw [max_eq_left hp.le] at h₁ ⊢
    have h := abs_lt.mp (h₁.trans_lt (mul_lt_mul_of_pos_right hc hp))
    have hleft : f₁ - C*H < f₂ := by rw [h₂ hp]; linarith
    have hright : f₂ < f₁ + C*H := by rw [h₂ hp]; linarith
    rw [min_eq_left hright.le, max_eq_right hleft.le]
    exact ⟨h₂ hp, fun hn => (lt_asymm hp hn).elim, fun _ => ⟨hleft, hright⟩⟩

/-- Only one tent can be positive. Each correction is nonnegative and
zero on the positive part of its own tent. -/
theorem tents {ι : Type*} (s : Finset ι) (U L : ι → ℝ) (b : ℝ)
    (hL : ∀ i ∈ s, 0 ≤ L i)
    (hz : ∀ i ∈ s, 0 < U i → L i = 0)
    (hone : ∀ i ∈ s, ∀ j ∈ s, 0 < U i → 0 < U j → i = j)
    (hb : 0 ≤ b) (hu : ∀ i ∈ s, U i ≤ b)
    (hm : 0 < b → ∃ i ∈ s, U i = b) :
    (∑ i ∈ s, max (U i - L i) 0) = b := by
  classical
  rcases hb.eq_or_lt with heq | hp
  · rw [← heq]
    apply sum_eq_zero
    intro i hi
    exact max_eq_right ((sub_le_self _ (hL i hi)).trans ((hu i hi).trans heq.ge))
  · obtain ⟨i, hi, hv⟩ := hm hp
    have hip : 0 < U i := hv.symm ▸ hp
    rw [sum_eq_single_of_mem i hi, hz i hi hip, sub_zero, hv, max_eq_left hb]
    intro j hj hji
    apply max_eq_right
    exact (sub_le_self _ (hL j hj)).trans
      (le_of_not_gt fun hjp => hji (hone j hj i hi hjp hip))

lemma signedTerm (D q : ℝ) :
    |2 * (max (D+q) 0 - max q 0) - D| ≤ |D| := by
  have hn := neg_le_abs D
  have hp := le_abs_self D
  rcases le_total (D+q) 0 with h | h <;> rcases le_total q 0 with k | k
  · rw [max_eq_right h, max_eq_right k]; exact abs_le.mpr (by constructor <;> linarith)
  · rw [max_eq_right h, max_eq_left k]; exact abs_le.mpr (by constructor <;> linarith)
  · rw [max_eq_left h, max_eq_right k]; exact abs_le.mpr (by constructor <;> linarith)
  · rw [max_eq_left h, max_eq_left k]; exact abs_le.mpr (by constructor <;> linarith)

/-- The added scalar on one address in (16) is identically zero. -/
theorem route {ι : Type*} (s : Finset ι) (D q : ι → ℝ) (R B p : ℝ)
    (hoff : B < R → ∀ i ∈ s, D i = 0) :
    let S := ∑ i ∈ s, (2 * (max (D i + q i) 0 - max (q i) 0) - D i)
    let Q := min (R-B) p - ∑ i ∈ s, |D i|
    max (S+Q) 0 - max Q 0 = 0 := by
  intro S Q
  rcases lt_or_ge B R with h | h
  · have heq : S = 0 := by
      apply sum_eq_zero
      intro i hi
      simp [hoff h i hi]
    rw [heq, zero_add, sub_self]
  · have hsum : S ≤ ∑ i ∈ s, |D i| := by
      apply sum_le_sum
      intro i _
      exact (le_abs_self _).trans (signedTerm (D i) (q i))
    have hmin := min_le_left (R-B) p
    have hfirst : S + Q ≤ 0 := by unfold Q; linarith
    have hsecond : Q ≤ 0 := by
      have hz : 0 ≤ ∑ i ∈ s, |D i| := sum_nonneg fun _ _ => abs_nonneg _
      unfold Q
      linarith
    rw [max_eq_right hfirst, max_eq_right hsecond, sub_self]

#print axioms rawGate
#print axioms select
#print axioms tents
#print axioms route

end AssignedAggregate
