import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RowCone

/-- A change on the minimal face has zero in both positive slots by
primary tightness. The separate unit ray equation then pins the good slot. -/
theorem pin (good posA posB u v target : ℝ)
    (tightA : posA = 0) (tightB : posB = 0)
    (probe : good + u * posA + v * posB = target) : good = target := by
  simpa [tightA, tightB] using probe

/-- The split pays exactly the two sides of the box and both marker prices.
The widths A+B may differ from pair to pair. -/
theorem products (A B z u v c : ℝ) :
    let ap := (1-z)*A/2
    let bp := (1-z)*B/2
    let am := (1+z)*A/2
    let bm := (1+z)*B/2
    u*(ap+bp) + v*(c*(am+bm)+(1-c)*((1+z)*(A+B)/2)) =
      (u*(1-z) + v*(1+z))*(A+B)/2 ∧
    am + 2*ap + bp = A + (1-z)*(A+B)/2 ∧
    bp + am + 2*bm = B + (1+z)*(A+B)/2 := by
  dsimp
  constructor
  · ring
  constructor <;> ring

/-- Signed within-face transfers appear with opposite signs in the two
parts. A remaining linear exceptional change forces a linear good one. -/
theorem signed {V : Type*} [AddCommGroup V] (g f h s l : V)
    (total : g + f = s) (linear : f - h = l) :
    g + h = s - l := by
  rw [← total, ← linear, add_sub_assoc, sub_sub_cancel]

/-- After the four-row identity, a new within vector outside the old
span enlarged by the single distance-price vector forces zero contrast. -/
theorem separate {V : Type*} [AddCommGroup V] [Module ℝ V]
    (S : Submodule ℝ V) (old price fresh : V) (a b : ℝ)
    (ho : old ∈ S) (hp : price ∈ S) (out : fresh ∉ S)
    (mixed : b • price = old - a • fresh) : a = 0 := by
  by_contra hn
  have h : a • fresh ∈ S := by
    rw [← sub_sub_cancel old (a • fresh), ← mixed]
    exact S.sub_mem ho (S.smul_mem b hp)
  apply out
  simpa [smul_smul, hn] using S.smul_mem a⁻¹ h

/-- A single adjacent swap changes only two rank readings. -/
theorem swap (x y i p q d : ℝ)
    (nz : d ≠ 0)
    (rows : x * (2*d*(i+1-p)) + y * (2*d*(i-q)) =
      x * (2*d*(i-p)) + y * (2*d*(i+1-q))) : x = y := by
  have h : d * (x-y) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left nz)

#print axioms pin
#print axioms products
#print axioms signed
#print axioms separate
#print axioms swap

end RowCone
