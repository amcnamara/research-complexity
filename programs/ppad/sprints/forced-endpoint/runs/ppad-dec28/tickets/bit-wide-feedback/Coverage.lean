import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The probability space is a finite list of tuples of samples with
   nonnegative weights. Counts are fractions of ordered column pairs.
   Product-law comparison supplies two scalar inequalities per target. -/
namespace Coverage
open Finset

variable {X T : Type} [Fintype X] [Fintype T]

theorem centered (w f : X → ℝ) (a e : ℝ) (total : ∑ x, w x = 1)
    (ha : 0 ≤ a) (cap : a ≤ 1) (he : 0 ≤ e)
    (mean : a - e ≤ ∑ x, w x * f x)
    (second : (∑ x, w x * (f x)^2) ≤ a^2 + e) :
    (∑ x, w x * (f x - a)^2) ≤ 3 * e := by
  have expand : (∑ x, w x * (f x - a)^2) =
      (∑ x, w x * (f x)^2) - 2*a*(∑ x, w x * f x) + (∑ x, w x)*a^2 := by
    rw [mul_sum, sum_mul, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun x _ => by ring
  rw [expand,total]
  nlinarith [mul_le_mul_of_nonneg_left mean ha, mul_le_mul_of_nonneg_right cap he]

theorem simultaneous (w : X → ℝ) (f : T → X → ℝ) (a : T → ℝ) (b e : ℝ)
    (hw : ∀ x, 0 ≤ w x) (total : ∑ x, w x = 1)
    (hb : 0 < b) (he : 0 ≤ e) (large : ∀ t, b ≤ a t) (cap : ∀ t, a t ≤ 1)
    (mean : ∀ t, a t - e ≤ ∑ x, w x * f t x)
    (second : ∀ t, (∑ x, w x * (f t x)^2) ≤ (a t)^2 + e)
    (room : Fintype.card T * (3*e) < b^2) :
    ∃ x, 0 < w x ∧ ∀ t, f t x ≠ 0 := by
  classical
  by_contra bad
  have each (x : X) : w x * b^2 ≤ ∑ t, w x * (f t x - a t)^2 := by
    by_cases pos : 0 < w x
    · obtain ⟨t,miss⟩ : ∃ t, f t x = 0 := by
        by_contra h
        exact bad ⟨x,pos,fun t e => h ⟨t,e⟩⟩
      have single : w x * (f t x - a t)^2 ≤ ∑ s, w x * (f s x - a s)^2 :=
        single_le_sum (f := fun s => w x * (f s x - a s)^2)
          (fun _ _ => mul_nonneg (hw x) (sq_nonneg _)) (mem_univ t)
      apply le_trans _ single
      rw [miss,zero_sub,neg_sq]
      exact mul_le_mul_of_nonneg_left (by nlinarith [large t]) (hw x)
    · have h : w x = 0 := le_antisymm (le_of_not_gt pos) (hw x)
      simp [h]
  apply (not_le.mpr room)
  calc
    _ = ∑ x, w x * b^2 := by rw [← sum_mul,total,one_mul]
    _ ≤ ∑ x, ∑ t, w x * (f t x - a t)^2 := sum_le_sum fun x _ => each x
    _ = ∑ t, ∑ x, w x * (f t x - a t)^2 := sum_comm
    _ ≤ ∑ _t : T, 3*e := sum_le_sum fun t _ =>
      centered w (f t) _ _ total (hb.le.trans (large t)) (cap t) he (mean t) (second t)
    _ = _ := by simp

/-- Truncate both densities to their uniform baseline. No coordinatewise
    lower bound on either distribution is needed. -/
theorem overlap (f g : X → ℝ) (v : ℝ) (pos : 0 ≤ v)
    (hf : ∀ x, 0 ≤ f x) (hg : ∀ x, 0 ≤ g x)
    (base : (Fintype.card X : ℝ) * v = 1)
    (left : (∑ x, max (v - f x) 0) ≤ 1/4)
    (right : (∑ x, max (v - g x) 0) ≤ 1/4) :
    v/2 ≤ ∑ x, f x * g x := by
  have step (x : X) :
      v*v - v * max (v-f x) 0 - v * max (v-g x) 0 ≤ f x * g x := by
    generalize h : f x = u
    generalize j : g x = t
    have hu : 0 ≤ u := h ▸ hf x
    have ht : 0 ≤ t := j ▸ hg x
    rcases le_total v u with a|a <;> rcases le_total v t with b|b
    · rw [max_eq_right (by linarith : v-u ≤ 0),max_eq_right (by linarith : v-t ≤ 0)]
      nlinarith [mul_le_mul a b pos hu]
    · rw [max_eq_right (by linarith : v-u ≤ 0),max_eq_left (by linarith : 0 ≤ v-t)]
      nlinarith [mul_le_mul_of_nonneg_right a ht]
    · rw [max_eq_left (by linarith : 0 ≤ v-u),max_eq_right (by linarith : v-t ≤ 0)]
      nlinarith [mul_le_mul_of_nonneg_left b hu]
    · rw [max_eq_left (by linarith : 0 ≤ v-u),max_eq_left (by linarith : 0 ≤ v-t)]
      nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]
  have h := sum_le_sum (s := univ) fun x _ => step x
  rw [sum_sub_distrib,sum_sub_distrib,sum_const,card_univ,
      nsmul_eq_mul,← mul_assoc,base,← mul_sum,← mul_sum] at h
  linarith [mul_le_mul_of_nonneg_left left pos, mul_le_mul_of_nonneg_left right pos]

#print axioms overlap
#print axioms centered
#print axioms simultaneous
end Coverage
