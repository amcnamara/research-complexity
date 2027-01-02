import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwinRows
open Finset

/-- The four alternating weights leave both incident sums unchanged.
    On the two axes the same monomial is recovered. -/
def form (a b c d w : ℝ) : ℝ := w*a*c - w*a*d - w*b*c + w*b*d

theorem both (s t w : ℝ) :
    form s 0 t 0 w = w*s*t ∧ form 0 s 0 t w = w*s*t ∧
    form 0 0 0 0 w = 0 := by
  unfold form
  constructor
  · ring
  constructor <;> ring

/-- The first and second unsigned fields supply opposite baseline signs. -/
theorem twoFields (s t w x y : ℝ) :
    form s 0 t 0 (w*(2*x-1)) + form s 0 t 0 (-w*(2*y-1)) =
      2*w*(x-y)*s*t := by
  unfold form
  ring

/-- A mixed finite difference across two distinct banks. -/
theorem isolate (k p q c x y : ℝ) :
    let f := fun a b => k + p*a + q*b + c*a*b
    f (x+1) (y+1) + f x y - f (x+1) y - f x (y+1) = c := by
  dsimp
  ring

/-- The weighted totals from one bank imply a nonnegative term vanishes
    at every positive atom. -/
theorem rigidity {ι : Type} (s : Finset ι) (w b j : ι → ℝ) (r M : ℝ)
    (hw : ∀ i ∈ s, 0 < w i)
    (hn : ∀ i ∈ s, 0 ≤ b i*(j i-r)^2 + (1-b i)*j i*(j i-1))
    (hc : ∑ i ∈ s, w i*b i = M)
    (hl : ∑ i ∈ s, w i*b i*j i = r*M)
    (hq : ∑ i ∈ s, w i*j i*(j i-1) = r*(r-1)*M) :
    ∀ i ∈ s, b i*(j i-r)^2 + (1-b i)*j i*(j i-1) = 0 := by
  let a := fun i => b i*(j i-r)^2 + (1-b i)*j i*(j i-1)
  have hz : ∑ i ∈ s, w i*a i = 0 := by
    calc
      _ = ∑ i ∈ s, (w i*j i*(j i-1) + (1-2*r)*(w i*b i*j i) +
                     r^2*(w i*b i)) := by
        apply sum_congr rfl
        intro i _
        dsimp [a]
        ring
      _ = 0 := by
        rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, hc, hl, hq]
        ring
  intro i hi
  have he := (sum_eq_zero_iff_of_nonneg
    (fun x hx => mul_nonneg (hw x hx).le (show 0 ≤ a x from hn x hx))).mp hz i hi
  exact (mul_eq_zero.mp he).resolve_left (hw i hi).ne'

/-- An indistinguishable neighbor pair offers the same multiset, including
    full edge values, in either orientation. -/
theorem view {Edge Color : Type} (x y : Edge) (a b : Color) (h : a = b) :
    ({(x,a), (y,b)} : Multiset (Edge × Color)) = {(y,a), (x,b)} := by
  subst b
  exact Multiset.pair_comm _ _

#print axioms both
#print axioms twoFields
#print axioms isolate
#print axioms rigidity
#print axioms view
end TwinRows
