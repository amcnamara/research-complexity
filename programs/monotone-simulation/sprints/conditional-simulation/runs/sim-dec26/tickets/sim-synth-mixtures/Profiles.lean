import Std
namespace Profiles

/-- Clip ending at address j, with left endpoint j-d+1 (possibly negative). -/
theorem clip (w j d : Nat) (y : Bool) :
    (j < w ∨ (j < w+d ∧ y = true)) ↔ j < w + d*y.toNat := by
  cases y <;> simp <;> omega

/-- The untouched allowance is padded by equal numbers of zero and one
    constants. This implements a list of one fixed odd length. -/
theorem padding (n w d h : Nat) (y : Bool) (hw : w ≤ n)
    (pad : 2*h + d = 2*n+1) :
    n+(n+d)+2*h = 4*n+1 ∧
    (if y then 2*(n-w+(w+d*y.toNat)+h) = (4*n+1)+d
     else 2*(n-w+(w+d*y.toNat)+h)+d = 4*n+1) := by
  cases y <;> simp <;> omega

theorem chooseOdd (d : Nat) (pos : 0 < d) :
    ∃ k, (2*k+1 ≤ d ∧ d ≤ 2*(2*k+1)) := by
  exact ⟨(d-1)/2, by omega⟩

theorem room (n d : Nat) (hd : d ≤ n) (odd : d % 2 = 1) :
    2*((2*n+1-d)/2) + d = 2*n+1 := by omega

#print axioms clip
#print axioms padding
#print axioms chooseOdd
#print axioms room
end Profiles
