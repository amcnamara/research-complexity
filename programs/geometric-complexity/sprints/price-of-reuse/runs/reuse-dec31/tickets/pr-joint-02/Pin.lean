import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A paid replacement on complete columns. All statements are scalar and pointwise,
except the simultaneous sum over coded stages. -/
namespace JointPin
open Finset

theorem overlap (a b c x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 < c) :
    let u := min a (b / c)
    0 ≤ u ∧ 0 ≤ a-u ∧ 0 ≤ b-c*u ∧
      a*x+b*y = u*(x+c*y)+(a-u)*x+(b-c*u)*y := by
  dsimp
  refine ⟨le_min ha (div_nonneg hb hc.le), sub_nonneg.mpr (min_le_left _ _), ?_, by ring⟩
  rw [mul_comm c]
  exact sub_nonneg.mpr ((le_div_iff₀ hc).mp (min_le_right _ _))

/-- Splitting an old position without losing any untested contribution. -/
theorem oldRow (β z v w : ℝ) :
    β * (z - v - w) + β*v + β*w = β*z := by ring

/-- The three nontrivial private row equations. The other four are direct reads. -/
theorem rows (w₁ w₂ w₃ w₄ c₁ c₂ c₄ ε δ γ : ℝ) (hg : γ ≠ 0) :
    let u₁ := c₁ - ε*w₁
    let u₄ := c₄ - ε*w₄
    let z := γ * (c₂ - δ*(u₁+u₄+ε*w₂+ε*w₃))
    (1+ε)*w₁ + u₁ = w₁+c₁ ∧
    (1+ε)*w₄ + u₄ = w₄+c₄ ∧
    w₂ + δ*(u₁+u₄+ε*w₂+ε*w₃)+z/γ = w₂+c₂ := by
  dsimp
  rw [mul_comm γ, mul_div_cancel_right₀ _ hg]
  exact ⟨by ring, by ring, by ring⟩

/-- At a mixed coordinate off the last payload, the private rows force the value
even for signed arrays satisfying the same equations with the residuals zero. -/
theorem forced (w₁ w₂ w₃ w₄ u₁ u₄ z ε δ γ : ℝ) (hg : γ ≠ 0)
    (h₁ : (1+ε)*w₁+u₁=w₁)
    (h₄ : (1+ε)*w₄+u₄=w₄)
    (h₂ : w₂+δ*(u₁+u₄+ε*w₂+ε*w₃)+z/γ=w₂) :
    z = γ*δ*ε*(w₁-w₂-w₃+w₄) := by
  have e₁ : u₁ = -ε*w₁ := by linarith
  have e₄ : u₄ = -ε*w₄ := by linarith
  rw [e₁, e₄] at h₂
  have hz : z/γ = δ*ε*(w₁-w₂-w₃+w₄) := by linarith
  rw [(div_eq_iff hg).mp hz]
  ring

/-- The simultaneous four-row code, with a separate common offset at each stage.
The first-stage tag contributes the extra term which cancels by its rectangle. -/
theorem coded {ι : Type*} (T : Finset ι) (p w a b v : ι → ℝ)
    (r s t u f m : ℝ) (tag : r - s - t + u = 0) :
    (f*(m-r) + ∑ i ∈ T, (w i + p i)*(v i-a i)) -
    (f*(m-s) + ∑ i ∈ T, w i*(v i-a i)) -
    (f*(m-t) + ∑ i ∈ T, (w i + p i)*(v i-b i)) +
    (f*(m-u) + ∑ i ∈ T, w i*(v i-b i)) =
    ∑ i ∈ T, p i*(b i-a i) := by
  have main :
      (∑ i ∈ T, (w i + p i)*(v i-a i)) -
      (∑ i ∈ T, w i*(v i-a i)) -
      (∑ i ∈ T, (w i + p i)*(v i-b i)) +
      (∑ i ∈ T, w i*(v i-b i)) = ∑ i ∈ T, p i*(b i-a i) := by
    rw [← sum_sub_distrib, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [← main]
  linarith [congrArg (fun x => f*x) tag]

end JointPin
#print axioms JointPin.overlap
#print axioms JointPin.oldRow
#print axioms JointPin.rows
#print axioms JointPin.forced
#print axioms JointPin.coded
