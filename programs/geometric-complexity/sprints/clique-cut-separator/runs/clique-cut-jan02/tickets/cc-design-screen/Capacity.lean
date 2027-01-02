import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Aggregate all-ones tests for variable-size children. -/
namespace ScreenCapacity
open Finset

def defect (s c a b : ℝ) := 2*b - (2*s-3)*a + (s-1)^2*c

/-- Slack identity with no frozen child size and no child row equations. -/
theorem split (s h c a b : ℝ) :
    2*b-(s-1)*(s-2)*h =
      defect s c a b + (2*s-3)*(a-(s-2)*h-c) + (s-2)^2*(h-c) := by
  unfold defect
  ring

/-- An aggregate edge budget and two affine endpoints force equality at
    every reveal, including all the scalar moment constraints. -/
theorem rigidity {I : Type*} [Fintype I] [DecidableEq I]
    (s : ℝ) (hs : 3 ≤ s) (h c a b : I → ℝ)
    (cap : ∑ i, 2*b i ≤ ∑ i, (s-1)*(s-2)*h i)
    (zeroth : ∀ i, c i ≤ h i)
    (first : ∀ i, (s-2)*h i+c i ≤ a i)
    (second : ∀ i, 0 ≤ defect s (c i) (a i) (b i)) :
    ∀ i, c i = h i ∧ a i = (s-1)*h i ∧ 2*b i = (s-1)*(s-2)*h i := by
  let e (i : I) := 2*b i-(s-1)*(s-2)*h i
  have pos : 0 < 2*s-3 := by linarith
  have pos' : 0 < (s-2)^2 := pow_pos (by linarith) _
  have f (i : I) := mul_nonneg pos.le (sub_nonneg.mpr (first i))
  have g (i : I) := mul_nonneg pos'.le (sub_nonneg.mpr (zeroth i))
  have good (i : I) : 0 ≤ e i := by
    dsimp [e]
    rw [split s (h i) (c i) (a i) (b i)]
    linarith [f i, g i, second i]
  have bound : ∑ i, e i ≤ 0 := by
    dsimp [e]
    rw [sum_sub_distrib]
    exact sub_nonpos.mpr cap
  intro i
  have zero : e i = 0 := le_antisymm
    (le_trans (single_le_sum (f := e) (fun j _ => good j) (mem_univ i)) bound) (good i)
  dsimp [e] at zero
  have eq := zero
  rw [split s (h i) (c i) (a i) (b i)] at eq
  have fc : (s-2)^2*(h i-c i) = 0 := by linarith [f i, g i, second i]
  have fa : (2*s-3)*(a i-((s-2)*h i+c i)) = 0 := by linarith [f i, g i, second i]
  have cc := (mul_eq_zero.mp fc).resolve_left pos'.ne'
  have aa := (mul_eq_zero.mp fa).resolve_left pos.ne'
  exact ⟨by linarith, by linarith, by linarith⟩

/-- Coupled budgets at a single product density. The constant has already
    been fixed by normalization. -/
theorem productTest (s h a b p : ℝ) (hs : 3 ≤ s) (rate : p = 2/(2*s-3)) :
    2*(p*(a-(s-1)*h) + p^2*((s-1)*(s-2)*h/2-b)) =
       -p^2 * defect s h a b := by
  have hx : 0 < 2*s-3 := by linarith
  rw [rate]
  unfold defect
  field_simp
  ring

/-- At t selected labels in a uniform parent, the base unused payment is
    (t-2) times the charge beta from one miss. Redistribute an entire reveal
    and tilt it by 1/64 of an arbitrary child. -/
theorem tilt (t beta old fresh : ℝ) (ht : 4 ≤ t) (b : 0 ≤ beta)
    (hold : old ≤ beta) (hnew : fresh ≤ 64*beta) :
    (63*old+fresh)/64 ≤ (t-2)*beta := by
  linarith [mul_nonneg (sub_nonneg.mpr ht) b]

#print axioms split
#print axioms rigidity
#print axioms productTest
#print axioms tilt
end ScreenCapacity
