import Std

/- The marks are ordered from one through M. The last passing rank
   s is in [0,M]. A padded entry is treated as a failure. -/
namespace TwoStages

def test (M s i : Nat) := i ≤ M ∧ i ≤ s

theorem digits {r M s : Nat} (hr : 1 ≤ r) (hm : M < r*r) (hs : s ≤ M) :
    let a := s / r
    let b := s % r
    a < r ∧ b < r ∧ a*r+b = s ∧
    (∀ j, test M s (j*r) ↔ j ≤ a) ∧
    (∀ j, test M s (a*r+j) ↔ j ≤ b) := by
  have pos : 0 < r := hr
  have decomp : s/r*r + s%r = s := by
    rw [Nat.mul_comm, Nat.add_comm,Nat.mod_add_div]
  refine ⟨(Nat.div_lt_iff_lt_mul pos).mpr (Nat.lt_of_le_of_lt hs hm),
    Nat.mod_lt _ pos,decomp,?_,?_⟩
  · intro j
    rw [Nat.le_div_iff_mul_le pos]
    unfold test
    omega
  · intro j
    unfold test
    omega

#print axioms digits
end TwoStages
