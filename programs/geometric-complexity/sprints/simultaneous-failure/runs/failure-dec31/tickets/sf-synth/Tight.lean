import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! A strict reserve on nonnegative tests rules out a tight signed payment. -/
namespace ActiveComparison

/-- Conditional disjoint and hit integrals before and after the moment
correction. A positive corrected hit integral pays a strictly positive slack. -/
theorem reserve {p q p' q' ε : ℝ}
    (hq : 0 ≤ q) (hp : p ≤ 7/4*q)
    (hε : 0 ≤ ε) (he : ε ≤ 1/85)
    (hd : p' ≤ (1+ε)*p) (hh : (1-ε)*q ≤ q') :
    q'/20 ≤ 11/5*q' - 6/5*p' := by
  have hi := mul_le_mul_of_nonneg_left hp (show 0 ≤ 1+ε by linarith)
  linarith [mul_le_mul_of_nonneg_right he hq]

/-- On each prefix with surviving disjoint weight, at least half of the
corrected hit weight has slack above 1/10. The zero case needs no estimate. -/
theorem prefixCharge {p q bad s : ℝ} (hs : 0 ≤ s)
    (h : p ≠ 0 → q/20 ≤ 11/5*q - 6/5*p ∧ bad ≤ q/2 ∧ (q-bad)/10 ≤ s) :
    p ≤ 40*s := by
  by_cases hp : p = 0
  · linarith
  obtain ⟨h₁, h₂, h₃⟩ := h hp
  linarith

/-- Apply the integrated prefix charge to a product. The reserve now
tests the product times the point slack. -/
theorem productCharge {p s v c : ℝ} (hc : 0 ≤ c) (hs : 0 ≤ s)
    (hp : p ≤ 40*s) (hv : s/20 ≤ v) :
    c*(6/5*p) ≤ 1000*(c*v) := by
  have hi : 6/5*p ≤ 1000*v := by linarith
  rw [mul_left_comm (1000 : ℝ) c v]
  exact mul_le_mul_of_nonneg_left hi hc

variable {W I : Type} [Fintype W] [Fintype I]

/-- If a negative entry forces a strictly positive hit, a zero slack
pairing can only come from a nonnegative vector. -/
theorem tightTerm (f hit s : W → ℝ) (c : ℝ) (hc : 0 < c)
    (h : ∀ w, 0 ≤ hit w * s w)
    (neg : ∀ w, f w < 0 → ∃ v, 0 < hit v * s v)
    (reserveBound : c * (∑ w, hit w * s w) ≤ ∑ w, f w * s w)
    (zero : ∑ w, f w * s w = 0) :
    ∀ w, 0 ≤ f w := by
  intro w
  by_contra! hw
  obtain ⟨v, hv⟩ := neg w hw
  have hp := hv.trans_le (Finset.single_le_sum (f := fun i => hit i * s i)
    (fun i _ => h i) (Finset.mem_univ v))
  exact ((mul_pos hc hp).trans_le reserveBound).ne' zero

/-- R and C stand for the slacks at a decomposed maximizing vertex.
An arbitrary signed adjustment on the tight rows cannot create a payment
on C when the adjusted sum is tight on R. Include nonnegative vectors in
the list and absorb nonnegative coefficients into the terms. -/
theorem noPayment (R C d a : W → ℝ) (F : I → W → ℝ)
    (hC : ∀ w, 0 ≤ C w) (hle : ∀ w, C w ≤ R w)
    (ha : ∀ w, a w = 0 ∨ R w = 0)
    (hd : ∀ w, d w = a w + ∑ i, F i w)
    (feas : ∀ i, 0 ≤ ∑ w, F i w * R w)
    (tight : ∀ i, (∑ w, F i w * R w) = 0 → ∀ w, 0 ≤ F i w)
    (pay : ∑ w, d w * R w = 0) :
    ∑ w, d w * C w = 0 := by
  have hr : ∀ w, a w * R w = 0 := fun w => mul_eq_zero.mpr (ha w)
  have hs : ∀ w, a w * C w = 0 := by
    intro w
    rcases ha w with he | he
    · rw [he, zero_mul]
    rw [le_antisymm ((hle w).trans_eq he) (hC w), mul_zero]
  simp_rw [hd, add_mul, hr, zero_add, Finset.sum_mul] at pay
  rw [Finset.sum_comm] at pay
  simp_rw [hd, add_mul, hs, zero_add, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro i _
  have hz := le_antisymm ((Finset.single_le_sum
    (f := fun j => ∑ w, F j w * R w) (fun j _ => feas j)
    (Finset.mem_univ i)).trans_eq pay) (feas i)
  have hn := tight i hz
  apply le_antisymm
  · exact (Finset.sum_le_sum (fun w _ =>
      mul_le_mul_of_nonneg_left (hle w) (hn w))).trans_eq hz
  · exact Finset.sum_nonneg (fun w _ => mul_nonneg (hn w) (hC w))

#print axioms reserve
#print axioms prefixCharge
#print axioms productCharge
#print axioms tightTerm
#print axioms noPayment
end ActiveComparison
