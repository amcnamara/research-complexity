import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Star

/- Two endpoints of a physical edge are affine in the three swaps.
   Here each swap is 0 or 1. This identity holds even without the
   combinatorial restrictions on the affine coefficients. -/
theorem parity (a b c d e f g h : ℝ) :
    a*e + (a+b+c)*(e+f+g) + (a+b+d)*(e+f+h) + (a+c+d)*(e+g+h) =
    (a+b)*(e+f) + (a+c)*(e+g) + (a+d)*(e+h) + (a+b+c+d)*(e+f+g+h) := by
  ring

-- Given the averaged edge identity, the subtraction is paid on every
-- edge by the same seven replacement weights.
theorem repair (p C r t d a b c ab ac bc abc : ℝ)
    (h : d + ab + ac + bc = a + b + c + abc)
    (ht : 0 < t) (hp : t ≤ p) (hc : t ≤ C) (hr : t ≤ r) :
    0 ≤ t ∧ 0 ≤ p-t ∧ 0 ≤ C-t ∧ 0 ≤ r-t ∧
    -t*d + p*a + p*b + C*c + r*abc =
      (p-t)*a + (p-t)*b + (C-t)*c + (r-t)*abc + t*ab + t*ac + t*bc := by
  refine ⟨ht.le, sub_nonneg.mpr hp, sub_nonneg.mpr hc, sub_nonneg.mpr hr, ?_⟩
  have hh := congrArg (fun z : ℝ => t*z) h
  change t * (d + ab + ac + bc) = t * (a + b + c + abc) at hh
  linarith only [hh]

-- Every edge of the graph contributes zero to the loss
-- when its endpoints are not both in the chosen set.
noncomputable def loss (j : ℝ) := (j-1)*(j-2)/2

theorem obstruction {V E : Type} (s : Finset V) (edges : Finset E)
    (u v : E → V) (x : V → ℝ) (bit : ∀ i, x i = 0 ∨ x i = 1)
    (indep : ∀ e ∈ edges, x (u e) * x (v e) = 0)
    (p C r t : ℝ) (ht : 0 < t) :
    -t * loss 0 + C * loss 1 +
      (∑ i ∈ s, (p * x i * loss (x i) + (r - 2*x i) * loss (1 + x i))) +
      (∑ e ∈ edges, r * loss (1 + x (u e) + x (v e))) < 0 := by
  have hv : ∀ i ∈ s, p * x i * loss (x i) + (r - 2*x i) * loss (1 + x i) = 0 := by
    intro i _
    rcases bit i with hx | hx <;> rw [hx] <;> unfold loss <;> ring
  have he : ∀ e ∈ edges, r * loss (1 + x (u e) + x (v e)) = 0 := by
    intro e h
    have hh := indep e h
    rcases bit (u e) with hu | hu <;> rcases bit (v e) with hw | hw <;>
      simp only [hu, hw] at hh ⊢ <;> unfold loss <;> norm_num at hh ⊢
  rw [Finset.sum_eq_zero hv, Finset.sum_eq_zero he]
  unfold loss
  linarith

theorem spoke (r x degree : ℝ) (hr : 3 ≤ r) :
    let p := 2*(r-2)/(r-1)
    1 ≤ p ∧
    p*x*(r-1) + (r-2*x)*(r-2) + r*degree*(r-3) =
      r*((r-2) + degree*(r-3)) := by
  have hp : 0 < r-1 := by linarith
  dsimp
  constructor
  · rw [le_div_iff₀ hp]
    linarith
  · field_simp
    ring

#print axioms parity
#print axioms repair
#print axioms obstruction
#print axioms spoke
end Star
