import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Digits

/-- One pair of binary digits. Averaging erases the common sign in
    decoded coordinates and leaves it in the observation. -/
theorem digit (s u v p q : ℝ) :
    (s/2+u/8) + 2*(-s/4+v/8) = (u+2*v)/8 ∧
    p*(s/2+u/8)+q*(-s/4+v/8) = s*(p/2-q/4)+(p*u+q*v)/8 := by
  constructor <;> ring

/-- Conditional correction of the sum of lower-bit probabilities. -/
theorem carry (n old upper correction raw lower : ℝ)
    (hn : 48 ≤ n) (ho : -1 ≤ old ∧ old ≤ 1)
    (hu : -1 ≤ upper ∧ upper ≤ 1)
    (hc : n*correction = -(4*old+2*upper))
    (hr : 3/8 ≤ raw ∧ raw ≤ 5/8) (hl : -1 ≤ lower ∧ lower ≤ 1) :
    (0 ≤ raw+correction ∧ raw+correction ≤ 1) ∧
    -1 ≤ 4*old+2*upper+n*correction+lower ∧
    4*old+2*upper+n*correction+lower ≤ 1 := by
  have l : -(1/8) ≤ correction := by
    by_contra! h
    nlinarith [ho.2, hu.2]
  have u : correction ≤ 1/8 := by
    by_contra! h
    nlinarith [ho.1, hu.1]
  exact ⟨⟨by linarith [hr.1], by linarith [hr.2]⟩,
    by linarith [hl.1], by linarith [hl.2]⟩

/-- Removing the top-level image gives a kernel vector with
    maximum absolute entry M, and hence an error of at most 128 M. -/
theorem chart (M T err : ℝ) (ht : 256 ≤ T)
    (h : M ≤ 2 + err / T) (he : err ≤ 128*M) : err ≤ 512 := by
  have hpos : 0 < T := by linarith
  have ha := (le_div_iff₀ hpos).mp (show M - 2 ≤ err / T by linarith)
  by_contra! hh
  have hm : 4 < M := by linarith
  nlinarith

/-- Normalization at zero plus the sum of all tight slacks. -/
theorem face (tot α T L count budget : ℝ) (ha : 0 ≤ α) (hs : 0 ≤ tot)
    (hl : 0 < L) (ht : (count+1)*L ≤ T)
    (h : T*α + L*(tot-count*α) < L*budget) :
    tot < budget ∧ α < budget := by
  have h' : L*(tot+α) < L*budget := by
    linarith [mul_le_mul_of_nonneg_right ht ha]
  have hb := lt_of_mul_lt_mul_left h' hl.le
  constructor <;> linarith

#print axioms digit
#print axioms carry
#print axioms chart
#print axioms face
end Digits
