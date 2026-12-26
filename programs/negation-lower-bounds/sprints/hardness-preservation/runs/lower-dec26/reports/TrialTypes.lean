import Std

namespace TrialTypes

/-- Number of visits to row i in the first z positions of a cyclic list. -/
def visits (m i z : Nat) : Nat := (z + (m - 1 - i)) / m

theorem mono (m i x y : Nat) (hm : 0 < m) (h : x ≤ y) :
    visits m i x ≤ visits m i y := by
  unfold visits
  apply (Nat.le_div_iff_mul_le hm).mpr
  exact Nat.le_trans (Nat.div_mul_le_self _ _) (Nat.add_le_add_right h _)

theorem oneBit (m i u v b : Nat) (hi : i < m)
    (uv : u ≤ v) (gap : v ≤ u + m) (cap : u ≤ b * m) :
    visits m i u ≤ b ∧ visits m i u ≤ visits m i v ∧
    visits m i v ≤ visits m i u + 1 := by
  have hm : 0 < m := by omega
  refine ⟨?_, mono m i u v hm uv, ?_⟩
  · unfold visits
    rw [Nat.le_iff_lt_add_one, Nat.div_lt_iff_lt_mul hm, Nat.add_mul, Nat.one_mul]
    omega
  · have bound := mono m i v (u + m) hm gap
    unfold visits at bound ⊢
    rw [Nat.add_right_comm u m, Nat.add_div_right _ hm] at bound
    exact bound

theorem downStep (u v u' v' : Nat) (up : u ≤ u') (vp : v ≤ v')
    : (v - u) - (v' - u') ≤ u' - u := by
  omega

theorem extend (u a a' : Nat) : u + a ≤ u + (a - a') + a' := by
  omega

theorem twoMasses (t light heavy : Nat) (hl : light ≤ 1) :
    (light + 2 * heavy ≤ 2*t + 1 ↔ heavy ≤ t) ∧
    (4*t + 2 ≤ light + 2 * heavy ↔ 2*t + 1 ≤ heavy) := by
  omega

end TrialTypes
#print axioms TrialTypes.mono
#print axioms TrialTypes.oneBit
#print axioms TrialTypes.downStep
#print axioms TrialTypes.extend
#print axioms TrialTypes.twoMasses
