import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local payment and loss checks in the common history family. -/
namespace CommonSwitches
open Finset
variable {ι : Type}

theorem highUse (v retained θ tail : ℝ) (active : θ ≤ v)
    (clip : v ≤ retained + θ/4) (levels : retained ≤ θ/2 + tail) :
    v ≤ 4 * tail := by linarith

theorem rowMean (a tail s E : ℝ) (point : a ≤ 4*tail)
    (bound : tail*E ≤ 160*(1+s)) (small : s ≤ E) (one : 1 ≤ E) :
    a ≤ 1280 := by
  have : a * E ≤ 1280 * E := by
    linarith [mul_le_mul_of_nonneg_right point (show 0 ≤ E by linarith)]
  exact le_of_mul_le_mul_right this (by linarith)

theorem lostHistories (s : Finset ι) (lost : ι → ℝ) (cap budget : ℝ)
    (remove : ∀ x ∈ s, cap ≤ lost x)
    (account : ∑ x ∈ s, lost x ≤ budget) :
    (s.card : ℝ)*cap ≤ budget := by
  have h : (∑ _x ∈ s, cap) ≤ ∑ x ∈ s, lost x := sum_le_sum remove
  rw [Finset.sum_const, nsmul_eq_mul] at h
  exact h.trans account

theorem deficient (lost early erased small late d t : ℝ)
    (bill : lost ≤ early + erased + small + late)
    (a : early ≤ t/1024) (b : erased ≤ t/1024)
    (c : small ≤ t/1024) (e : late ≤ t/256)
    (miss : d ≤ 2*lost) (n : 0 ≤ t) :
    lost ≤ t/128 ∧ d ≤ t/32 := by constructor <;> linarith

theorem withinMass (allMass across inside v : ℝ)
    (total : allMass = across + inside) (count : across ≤ v)
    (large : v*v < allMass) (two : 2 ≤ v) :
    v*v/2 < inside := by nlinarith

theorem acrossBank (μ x y : ℝ) (atStart : μ*x = 0)
    (pattern : x = 0 → y = 0) : μ*y = 0 := by
  rcases mul_eq_zero.mp atStart with h | h
  · rw [h, zero_mul]
  · rw [pattern h, mul_zero]

theorem actualCross (last first slack loss : ℝ)
    (monotone : last ≤ first) (nonneg : 0 ≤ slack)
    (total : first*slack ≤ loss) : last*slack ≤ loss :=
  le_trans (mul_le_mul_of_nonneg_right monotone nonneg) total

#print axioms highUse
#print axioms rowMean
#print axioms lostHistories
#print axioms deficient
#print axioms withinMass
#print axioms acrossBank
#print axioms actualCross
end CommonSwitches
