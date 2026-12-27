import Std

namespace Prescribed

/-- When isolates are abundant, the count with the other sign on the
    live part is the only remaining vote test. -/
theorem votes {n k live other : Nat} (fit : live+k ≤ n) (part : other ≤ live) :
    (k ≤ other ∧ k ≤ live-other+(n-live)) ↔ k ≤ other := by omega

/-- The same live certificate passes throughout a sufficiently large
    block, for either polarity of the isolates. -/
theorem transfer {n n' k live other limit : Nat} (part : other ≤ live)
    (cap : live < limit) (a : limit+k ≤ n) (b : limit+k ≤ n') :
    (k ≤ other ∧ k ≤ live-other+(n-live)) ↔
    (k ≤ other ∧ k ≤ live-other+(n'-live)) :=
  (votes (by omega : live+k ≤ n) part).trans (votes (by omega : live+k ≤ n') part).symm

/-- For the two-pattern case the isolate count is at most three. For
    the one-pattern case there are k isolates and just k pattern copies. -/
theorem room {n k ball used iso : Nat} (fit : 2*(k*ball)+5 ≤ n)
    (b : 1 ≤ ball) (sz : 3 ≤ k)
    (mode : (used ≤ 2*(k*ball) ∧ iso ≤ 3) ∨ (used ≤ k*ball ∧ iso = k)) :
    used+iso+2 ≤ n ∧ 2*ball+1 ≤ n-iso := by
  have h := Nat.mul_le_mul_left k b
  have j := Nat.mul_le_mul_right ball sz
  rw [Nat.mul_one] at h
  omega

theorem filler (n : Nat) (fit : 2 ≤ n) :
    ∃ edges paths : Nat, paths ≤ 1 ∧ 2*edges+3*paths = n := by
  by_cases h : n%2 = 0
  · exact ⟨n/2,0,by omega,by omega⟩
  exact ⟨(n-3)/2,1,by omega,by omega⟩

#print axioms votes
#print axioms transfer
#print axioms room
#print axioms filler
end Prescribed
