import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local checks for rays.md, including both two-hit arguments. -/
namespace PriceSegments
open Finset

/-- All forms agree on the background. Some form vanishes on the tip.
    The scaled background reading is an attained minimum at every weight. -/
theorem extract {Z : Type*} (tip : Z → ℝ) (t b : ℝ) (ht : t ≤ 1)
    (hn : ∀ z, 0 ≤ tip z) (att : ∃ z, tip z = 0) :
    (∀ z, t*b ≤ t*b + (1-t)*tip z) ∧ (∃ z, t*b + (1-t)*tip z = t*b) := by
  obtain ⟨z, hz⟩ := att
  exact ⟨fun y => le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr ht) (hn y)),
    z, by simp [hz]⟩

/-- The two endpoint scores use p and q. At the background, p reads pc
    and q reads qc. At the tip, q reads qv. The only coupling hypothesis
    is that the reconstructed summand has the correct p-q reading. -/
theorem coupled {J : Type*} [Fintype J]
    (C delta m z : J → ℝ) (t gc gv hc hv pc qc qv : ℝ)
    (reconstruction : ∑ j, delta j * m j = t * (pc - qc)) :
    (t*gc+(1-t)*gv) + (t*hc+(1-t)*hv - ∑ j, C j * m j)
      - (t*qc+(1-t)*qv - ∑ j, (C j - delta j) * z j) =
    t*(gc+hc-pc)+(1-t)*(gv+hv-qv) +
      ∑ j, (C j - delta j) * (z j - m j) := by
  have split : ∑ j, (C j - delta j) * (z j - m j) =
      (∑ j, (C j - delta j) * z j) - ∑ j, C j * m j + ∑ j, delta j * m j := by
    rw [← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl (fun _ _ => by ring)
  rw [split, reconstruction]
  ring

/-- Eight times the unassigned constant on the signed matching backgrounds. -/
theorem background (u v : ℤ) :
    0 ≤ 8 - 4*(u+v) + (u+v)*(u+v-1) - 2*min u v := by
  have square : 0 ≤ (u+v-3)^2 - 1 + (max u v - min u v) := by
    rcases lt_trichotomy (u+v) 3 with lt | eq | gt
    · have h : 1 ≤ 3-(u+v) := by omega
      nlinarith [mul_le_mul_of_nonneg_left h (by omega : 0 ≤ 3-(u+v)), (min_le_max : min u v ≤ max u v)]
    · rw [eq]
      norm_num
      omega
    · have h : 1 ≤ u+v-3 := by omega
      nlinarith [mul_le_mul_of_nonneg_left h (by omega : 0 ≤ u+v-3), (min_le_max : min u v ≤ max u v)]
  nlinarith [show max u v + min u v = u+v by omega]

/-- If a nonnegative quadratic in the orbit counts vanishes on layer two
    and at a single disjoint point, its whole orbit polynomial vanishes. -/
theorem twoHit (a b c d e f : ℝ) :
    let p := fun x y : ℝ => a + b*x + c*y + d*x^2 + e*x*y + f*y^2
    p 2 0 = 0 → p 2 1 = 0 → p 2 2 = 0 → p 0 0 = 0 →
    0 ≤ p 1 0 → 0 ≤ p 3 0 → 0 ≤ p 0 1 → 0 ≤ p 3 1 →
    ∀ x y, p x y = 0 := by
  dsimp
  intro h20 h21 h22 h00 h10 h30 h01 h31 x y
  have ha : a = 0 := by linarith only [h00]
  have hd : d = 0 := by linarith only [ha, h10, h20, h30]
  have hb : b = 0 := by linarith only [ha, hd, h20]
  have hf : f = 0 := by linarith only [h20, h21, h22]
  have he : e = 0 := by linarith only [ha, hd, hb, hf, h21, h01, h31]
  have hc : c = 0 := by linarith only [ha, hd, hb, hf, he, h21]
  simp [ha, hb, hc, hd, he, hf]

/-- For a quadratic nonnegative at 0,1,2,3 the layer-zero and layer-two
    means control all layers from above. Only integral test points are used. -/
theorem layerBound {l t a b c : ℝ} (hl : 2 ≤ l) (ht : t ≤ l)
    (cases : t = 0 ∨ t = 1 ∨ 2 ≤ t) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (third : 0 ≤ a - 3*b + 3*c) :
    (t-1)*(t-2)/2*a - t*(t-2)*b + t*(t-1)/2*c ≤ l^2*(a+c)/2 := by
  have basic : a+c ≤ l^2*(a+c)/2 := by
    have hl' : 2 ≤ l^2 := by nlinarith
    linarith [mul_le_mul_of_nonneg_right hl' (add_nonneg ha hc)]
  rcases cases with zero | one | ge
  · rw [zero]
    linarith
  · rw [one]
    linarith
  · have sq : t^2 ≤ l^2 := by nlinarith
    have left : (t-1)*(t-2) ≤ l^2 := by nlinarith
    have right : t*(t-1) ≤ l^2 := by nlinarith
    have mid := mul_nonneg (mul_nonneg (by linarith : 0 ≤ t) (sub_nonneg.mpr ge)) hb
    linarith only [mid, mul_le_mul_of_nonneg_right left ha, mul_le_mul_of_nonneg_right right hc]

#print axioms extract
#print axioms coupled
#print axioms background
#print axioms twoHit
#print axioms layerBound
end PriceSegments
