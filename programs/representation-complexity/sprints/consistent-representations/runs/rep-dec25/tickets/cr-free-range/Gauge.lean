import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! The division into a scalar estimate and bounded coordinates is
independent of the rounding grid. Here b can be the maximum ratio
obtained by combining child maximizers, even at zero child scales. -/
namespace ScalarGauge
open Finset

theorem bound {p q t b : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t)
    (hb : t * p ≤ q * b) :
    0 ≤ t*p/(q*b) ∧ t*p/(q*b) ≤ 1 := by
  have h := mul_nonneg ht hp
  have h' := h.trans hb
  refine ⟨div_nonneg h h', ?_⟩
  rcases h'.eq_or_lt with z|pos
  · rw [← z, div_zero]; norm_num
  · exact (div_le_iff₀ pos).mpr (by simpa using hb)

theorem triple {a b c x y z e : ℝ}
    (hb : 0 ≤ b ∧ b ≤ 2) (hc : 0 ≤ c ∧ c ≤ 2)
    (hx : 0 ≤ x ∧ x ≤ 2) (hy : 0 ≤ y ∧ y ≤ 2)
    (h1 : a-x ≤ e) (h2 : b-y ≤ e) (h3 : c-z ≤ e) (he : 0 ≤ e) :
    a*b*c-x*y*z ≤ 12*e := by
  have step (u v d : ℝ) (hu : 0 ≤ u ∧ u ≤ 2) (hv : 0 ≤ v ∧ v ≤ 2) (hd : d ≤ e) :
      d*u*v ≤ 4*e := by
    calc
      _ ≤ e*u*v := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right hd hu.1) hv.1
      _ ≤ e*2*2 := mul_le_mul (mul_le_mul_of_nonneg_left hu.2 he)
        hv.2 hv.1 (by linarith)
      _ = _ := by ring
  linarith [step b c (a-x) hb hc h1, step x c (b-y) hx hc h2, step x y (c-z) hx hy h3]

theorem endpoints {g f u e : ℝ} (hg : 0 ≤ g)
    (he : e ≤ g/64) (hf : 9*g/10-e ≤ f) (hu : u ≤ 11*g/10+e) :
    u-f ≤ f := by linarith

theorem affine (a b c u v w x y z : ℝ) :
    (a+u*x)*(b+v*y)*(c+w*z)-a*b*c =
    u*b*c*x+a*v*c*y+a*b*w*z+u*v*c*(x*y)+u*b*w*(x*z)+a*v*w*(y*z)+u*v*w*(x*y*z) := by
  ring

theorem weights {I : Type} [Fintype I] (a z : I → ℝ) (s t f u : ℝ)
    (hs : f ≤ s) (ht : t ≤ u) (h : t = s + ∑ i, a i)
    (ha : ∀ i, 0 ≤ a i) (hu : f < u) :
    let d := u-f
    0 ≤ (s-f)/d ∧ 0 ≤ (u-t)/d ∧ (∀ i, 0 ≤ a i/d) ∧
    (s-f)/d+(u-t)/d+(∑ i, a i/d) = 1 ∧
    f + d*((s-f)/d + ∑ i, a i/d*z i) = s + ∑ i, a i*z i := by
  have pos : 0 < u-f := sub_pos.mpr hu
  have ne := pos.ne'
  refine ⟨div_nonneg (sub_nonneg.mpr hs) pos.le, div_nonneg (sub_nonneg.mpr ht) pos.le,
    fun i => div_nonneg (ha i) pos.le, ?_, ?_⟩
  · dsimp only
    rw [← sum_div, ← add_div, ← add_div, div_eq_iff ne]
    linarith
  · dsimp only
    simp_rw [div_mul_eq_mul_div, ← sum_div]
    rw [← add_div, mul_div_cancel₀ _ ne]
    ring

#print axioms bound
#print axioms triple
#print axioms endpoints
#print axioms affine
#print axioms weights
end ScalarGauge
