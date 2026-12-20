import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The single-bit squared attenuation, the sign of an integrated
collision correction, and the final dual bound. Integrals and entropy
estimates are external hypotheses, not formalized here. -/
namespace SharpPrivate
open Finset

/-- Given extension membership, the conditional expectation of the
centered reveal bit is r/t-r inside and -r outside. -/
theorem bitMoment {t : ℝ} (ht : 0 < t) :
    t * (1/3/t - 1/3)^2 + (1-t) * (-1/3)^2 =
      (1/3 * (1-1/3)) * ((1-t)/(2*t)) := by
  field_simp
  ring

/-- Each term is a weight times an integrated moment difference.
This includes the nonnegative mass left over after all squares. -/
theorem correction {ι : Type} (s : Finset ι) (mass diff : ι → ℝ)
    (hm : ∀ i ∈ s, 0 ≤ mass i) (hd : ∀ i ∈ s, diff i ≤ 0) :
    ∑ i ∈ s, mass i * diff i ≤ 0 :=
  sum_nonpos fun i hi => mul_nonpos_of_nonneg_of_nonpos (hm i hi) (hd i hi)

/-- g is rate above the shared baseline, j is encoder randomness,
delta is integrated input deficit, err includes all continuity losses. -/
theorem sharp {g j delta err weight erase reveal : ℝ}
    (w : 1 ≤ weight) (h0 : 0 ≤ delta + err)
    (chain : j + delta ≤ g) (ev : erase ≤ 0) (rv : 0 ≤ reveal)
    (dual : weight * (1/3 - j) + reveal ≤ delta + erase + err) :
    1/3 ≤ g + err := by
  rcases le_total j (1/3) with hj | hj
  · nlinarith [mul_nonneg (sub_nonneg.mpr w) (sub_nonneg.mpr hj)]
  · linarith

#print axioms bitMoment
#print axioms correction
#print axioms sharp
end SharpPrivate
