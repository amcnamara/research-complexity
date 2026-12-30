import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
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

/-- The error on an entire box at a price outside the selected set.
The scalar d already includes the box width N. -/
theorem residual (h w g d : ℝ) (guard : 10*d ≤ h)
    (size : w ≤ 2*d) (paid : g ≤ 4*d) : 4*d ≤ h-w-g := by linarith

/-- Norm comparison for the signed path transport. The two given scales
are multiplied by the largest path weight h. -/
theorem positiveScale (a b t : ℝ) (pos : 0 < t) (large : t ≤ a)
    (base : -a/32 ≤ b) (close : |a - (|b|)| ≤ 5*t/32) :
    0 < b ∧ |a-b| ≤ 5*t/32 := by
  have lo := (abs_le.mp close).2
  have p : 0 < b := by
    by_contra! hn
    rw [abs_of_nonpos hn] at lo
    linarith
  rw [abs_of_pos p] at close
  exact ⟨p, close⟩

open Module LinearMap

/-- Removing lost edge readings from the class array. A whole subspace
is charged once, even if its coordinates enter several orders. -/
theorem rankTransfer {X Y Z : Type*} [AddCommGroup X] [Module ℝ X]
    [AddCommGroup Y] [Module ℝ Y] [AddCommGroup Z] [Module ℝ Z]
    [FiniteDimensional ℝ X] [FiniteDimensional ℝ Z]
    (f : X →ₗ[ℝ] Y) (g : X →ₗ[ℝ] Z) (U : Submodule ℝ Z)
    (kill : ∀ x, f x = 0 → g x ∈ U) :
    finrank ℝ (range g) ≤ finrank ℝ (range f) + finrank ℝ U := by
  let r := g.domRestrict (ker f)
  have small : range r ≤ U := by
    rintro _ ⟨x, rfl⟩
    exact kill x x.property
  have dim := Submodule.finrank_mono small
  let inclusion : ker r →ₗ[ℝ] ker g :=
    { toFun := fun x => ⟨x.val.val, x.property⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have inj : Function.Injective inclusion := by
    intro a b he
    apply Subtype.ext
    apply Subtype.ext
    exact congrArg (fun z : ker g => z.val) he
  have size := finrank_le_finrank_of_injective inj
  have er := r.finrank_range_add_finrank_ker
  have ef := f.finrank_range_add_finrank_ker
  have eg := g.finrank_range_add_finrank_ker
  omega

#print axioms residual
#print axioms positiveScale
#print axioms rankTransfer
#print axioms pin
#print axioms products
#print axioms signed
#print axioms separate
#print axioms swap

end RowCone
