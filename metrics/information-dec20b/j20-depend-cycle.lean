import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Tactic.Linarith

namespace CycleReplica

open MeasureTheory

/-- At a common value x, all common interactions u cancel.
The statistic v survives once and the exterior coefficients can be arbitrary. -/
theorem active (x u v a b c t θ : ℝ) :
    (θ*v+t*(u+a*x)) + (θ*v+t*(u+b*x)) - (θ*v+2*t*(u+c*x)) =
    θ*v + (t*(a+b-2*c))*x := by ring

/-- The signed cycle detects the chosen corner and kills all row and column fields. -/
theorem corner (a b c d e f θ : ℝ) :
    (θ+a+d)-(a+e)+(b+e)-(b+f)+(c+f)-(c+d) = θ := by ring

/-- A boundary estimate involving distinct arguments gives an estimate at
one real interpolation point. Use the bounded truncation of the log loss.
Integrability follows by domination by multiples of the density or its dilation. -/
theorem dilate (β h : ℝ → ℝ) (L : ℝ)
    (loss : ∀ t, 0 ≤ h t)
    (bound : ∀ t, L ≤ 2*h t + h (2*t))
    (pos : ∀ t, 0 ≤ β t) (dec : ∀ t, β (2*t) ≤ β t)
    (mass : (∫ t, β t) = 1)
    (iβ : Integrable fun t => β (2*t))
    (i : Integrable fun t => h t * β t)
    (id : Integrable fun t => h (2*t) * β (2*t)) :
    L/5 ≤ ∫ t, h t * β t := by
  have p : (fun t => L * β (2*t)) ≤
      (fun t => 2 * (h t * β t) + h (2*t) * β (2*t)) := by
    intro t
    calc
      _ ≤ (2*h t + h (2*t)) * β (2*t) := mul_le_mul_of_nonneg_right (bound t) (pos _)
      _ ≤ _ := by
        have := mul_le_mul_of_nonneg_left (dec t) (loss t)
        dsimp only
        linarith
  have k := integral_mono (iβ.const_mul L) ((i.const_mul 2).add id) p
  change (∫ t, L * β (2*t)) ≤ ∫ t, 2 * (h t * β t) + h (2*t) * β (2*t) at k
  rw [integral_add (i.const_mul 2) id, integral_const_mul, integral_const_mul,
    Measure.integral_comp_mul_left β, mass,
    Measure.integral_comp_mul_left (fun t => h t * β t) 2] at k
  norm_num at k
  rw [abs_of_pos (by norm_num : (0 : ℝ) < 1/2)] at k
  linarith

#print axioms active
#print axioms corner
#print axioms dilate

end CycleReplica
