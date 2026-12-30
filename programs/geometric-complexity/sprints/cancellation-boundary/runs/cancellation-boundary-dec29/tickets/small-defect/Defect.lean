import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace SmallDefect

/-- Grouped positions give a shifted unique-disjointness pattern.
    Only one nonnegative row correction is needed. -/
theorem grouped (h t d D : ℝ) (hh : 0 < h) (hd : d ≤ D) :
    0 ≤ D-d ∧
    (h^2 - (2*h*(h*t) - (h*t)^2) + d + (D-d))/h^2 =
       (1-t)^2 + D/h^2 := by
  refine ⟨sub_nonneg.mpr hd, ?_⟩
  have hn := ne_of_gt hh
  field_simp
  ring

/-- Numerical inversion of the shifted lower bound, with a floor remainder.
    L represents the binary log of the available rank. -/
theorem price (s k h D L : ℝ) (hh : 0 < h)
    (hk : s < h*(k+1)) (hr : k ≤ 8*(1+D/h^2)*L) :
    s < h + 8*(h+D/h)*L := by
  have he : h*(8*(1+D/h^2)*L + 1) = h + 8*(h+D/h)*L := by
    have hn := ne_of_gt hh
    field_simp
    ring
  rw [← he]
  exact hk.trans_le (mul_le_mul_of_nonneg_left (by linarith) hh.le)

/-- Nonnegativity of the sampled table for an integer intersection z.
    The second moment coefficient is B and A is the linear coefficient. -/
theorem localSample (A B : ℝ) (ha : 0 ≤ A) (hb : A ≤ 2*B) (z : ℕ) :
    0 ≤ A - A*z + B*z*(z-1) := by
  cases z with
  | zero => simpa
  | succ k =>
    have step : (0 : ℝ) ≤ k := Nat.cast_nonneg _
    push_cast
    have hb0 : 0 ≤ B := by linarith
    have hn : 0 ≤ B*((k:ℝ)+1)-A ∨ k=0 := by
      by_cases hk : k=0
      · exact Or.inr hk
      · left
        have h1 : (1:ℝ) ≤ k := by
          exact_mod_cast (show 1 ≤ k by omega)
        nlinarith
    rcases hn with hn|hn
    · nlinarith [mul_nonneg step hn]
    · simp [hn]

/-- Exact average using the two factorial moment identities. -/
theorem sampleMean (h t a b m1 m2 : ℝ)
    (h1 : a*m1=t) (h2 : b*m2=t*(t-1)) :
    (2*h-1)*a - (2*h-1)*a*m1 + b*m2 =
    (h-t)^2 + ((2*h-1)*a - h^2) := by
  rw [mul_assoc (2*h-1) a m1, h1, h2]
  ring

#print axioms grouped
#print axioms price
#print axioms localSample
#print axioms sampleMean

end SmallDefect
