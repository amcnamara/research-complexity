import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PrivateFlags

/-- Probability that a uniform marked m-set contains a prescribed k-set.
This is also the factor reducing the number of external seeds. -/
theorem containing (l m k : ℕ) (hml : m ≤ l) (hkm : k ≤ m) :
    ((l-k).choose (m-k) : ℝ) / l.choose m = (m.choose k : ℝ) / l.choose k := by
  have hm : 0 < (l.choose m : ℝ) := by exact_mod_cast Nat.choose_pos hml
  have hk : 0 < (l.choose k : ℝ) := by exact_mod_cast Nat.choose_pos (hkm.trans hml)
  rw [div_eq_div_iff hm.ne' hk.ne', mul_comm, mul_comm (m.choose k : ℝ)]
  exact_mod_cast (Nat.choose_mul hml hkm).symm

/-- Split the required shared index length among external seed
and the two directional surpluses. -/
theorem split (a R C f r s : ℝ) (ha : a ≤ f) (hr : R ≤ r)
    (hc : 0 ≤ C) (hs : 0 ≤ s) (total : a+R+C ≤ f+r+s) :
    ∃ x y z : ℝ, 0 ≤ x ∧ 0 ≤ y ∧ 0 ≤ z ∧ a+x ≤ f ∧ R+y ≤ r ∧
      z ≤ s ∧ x+y+z=C := by
  by_cases h : C ≤ s
  · exact ⟨0,0,C,le_rfl,le_rfl,hc,by linarith,by linarith,h,by ring⟩
  by_cases h' : C-s ≤ r-R
  · exact ⟨0,C-s,s,le_rfl,by linarith,hs,by linarith,by linarith,le_rfl,by ring⟩
  exact ⟨C-s-(r-R), r-R, s, by linarith, by linarith, hs, by linarith,
    by linarith, le_rfl, by ring⟩

/-- The zero-seed extremizer adds independent extra marks at
the same probability w wherever there is no true reveal. -/
theorem extra (rho t w : ℝ) :
    rho*(t+(1-t)*w)+(1-rho)*w = rho*t+(1-rho*t)*w := by ring

/-- Sum charge after overlap. The residual flag entropy h is conditional
on both inputs and the transcript. -/
theorem total (wire seed tr cond a R flags h eps : ℝ)
    (capacity : tr ≤ wire+seed)
    (input : a+R-eps ≤ tr-cond) (noise : flags ≤ h+cond) :
    a+R+flags-h ≤ wire+seed+eps := by linarith

#print axioms containing
#print axioms split
#print axioms extra
#print axioms total
end PrivateFlags
