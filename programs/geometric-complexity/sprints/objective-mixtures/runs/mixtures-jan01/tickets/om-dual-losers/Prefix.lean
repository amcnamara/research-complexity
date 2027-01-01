import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace DirectPrefix

/-- The integer coefficient on pq is B. The two cross slots
fi and pi together contribute 1 before the stock correction. -/
theorem cross (r v : ℝ) (hr : 2 < r) :
    (2-r*v) + (2-r*(1+v)+r*(r-1)*v)/(r-2) = 1 := by
  have hn : r-2 ≠ 0 := by linarith
  field_simp
  ring

/-- After projection along the common tight span, double the loss in units L.
The three terms come from pq, the pi entries, and the variable pairs. -/
theorem tail (r s j : ℝ) :
    2*(r-s)*(r-1) + 2*(r-s)*(s-r*j) +
    2*s*(s-1) - 2*r*(s-1)*j + r*(r-1)*j*(j-1) =
        r*(r-1)*(j-1)*(j-2) := by ring

/-- Quantization rigidity from an error smaller than the rational step. -/
theorem exact (q v k m : ℤ) (h₁ : -1 < (q:ℝ)*k-(v:ℝ)*m)
    (h₂ : (q:ℝ)*k-(v:ℝ)*m < 1) : q*k = v*m := by
  have a : -1 < q*k-v*m := by exact_mod_cast h₁
  have b : q*k-v*m < 1 := by exact_mod_cast h₂
  omega

/-- At a tied pin comparison, the later perturbation moves only inward. -/
theorem tie (a δ m : ℝ) (ha : 0 ≤ a) (hm : 0 ≤ m)
    (hδ : 0 ≤ δ) (h : δ*m ≤ a) :
    max (abs (a-δ*m)) (abs (-a)) = a := by
  rw [abs_of_nonneg (sub_nonneg.mpr h), abs_neg, abs_of_nonneg ha]
  exact max_eq_right (sub_le_self _ (mul_nonneg hδ hm))

/-- With the scale fixed by the chosen coordinate, subtracting the
exact normalized direction preserves every remaining coefficient. -/
theorem step (q a w t : ℝ) :
    q*(a*w+t)-a*(q*w) = q*t := by ring

/-- Feasibility at the centre and a local implication on an affine
section suffice to test every feasible point on that section. -/
theorem contact {E : Type*} (P : E → Prop) (f : E → ℝ)
    (seg : E → E → ℝ → E)
    (z : E) (hz : P z) (hzero : f z = 0)
    (hseg : ∀ x y : E, P x → P y → ∀ θ : ℝ, 0 < θ → θ < 1 → P (seg x y θ))
    (haff : ∀ x y : E, ∀ θ : ℝ,
                 f (seg x y θ) = (1-θ)*f x + θ*f y)
    (hlocal : ∀ y : E, ∃ θ : ℝ, 0 < θ ∧ θ < 1 ∧
              (P (seg z y θ) → 0 ≤ f (seg z y θ))) :
    ∀ y, P y → 0 ≤ f y := by
  intro y hy
  obtain ⟨θ,hθ,hθ',h⟩ := hlocal y
  specialize h (hseg z y hz hy θ hθ hθ')
  rw [haff, hzero, mul_zero, zero_add] at h
  exact nonneg_of_mul_nonneg_right h hθ

#print axioms cross
#print axioms tail
#print axioms exact
#print axioms tie
#print axioms step
#print axioms contact
end DirectPrefix
