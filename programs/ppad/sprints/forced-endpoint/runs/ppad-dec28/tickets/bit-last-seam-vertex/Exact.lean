import Mathlib.Data.Int.Basic

namespace SeamExact

-- The three retained sequences start at t=8,5,4.
theorem cutoffs (t : ℤ) :
    (22 ≤ 3*t ↔ 8 ≤ t) ∧ (22 ≤ 5*t ↔ 5 ≤ t) ∧
    (22 ≤ 5*t+3 ↔ 4 ≤ t) := by omega

theorem prices (a T : ℤ) (ha : 288 ≤ a) (ht : T = (a-20)/5) :
    53 ≤ T ∧ (T-7)+(T-4)+(T-3) = 3*T-14 ∧
    (3*T+1)+(5*T+4) = 8*T+5 ∧ 8*T+5 ≤ 2*a-7 ∧
    3*T+1 ≤ a ∧ 3*a+5*T+9 ≤ 4*a-1 ∧
    2*a-7+3*T-14 < 2*a-7+8*T+5 ∧
    2*a-7+8*T+5 ≤ 4*a-2 := by omega

theorem capacity (T r k : ℤ) (hr : 23 ≤ r)
    (hk : 3*T-14-k ≤ (r/3-7)+(r/5-4)+((r-3)/5-3)) :
    3*T-14+22 ≤ r+1+k := by omega

-- Absolute seam ranges of every remaining candidate.
theorem ranges (F T t : ℤ) (ht : 2 ≤ t ∧ t ≤ T) :
    1 ≤ T+1-t ∧ T+1-t+3*t ≤ 3*T+1 ∧
    F+6-t+t = F+6 ∧ F+6-t+(6*t+3) ≤ F+5*T+9 := by omega

theorem signal (h s : ℤ) (hs : s = 1 ∨ s = 2) :
    (2+h+s)%3 ≠ (2+h)%3 := by omega

theorem tell (a t : ℤ) (ha : 288 ≤ a) (ht : t = 9 ∨ t = 12) :
    let y := 3*a+6-t
    let m := 2*a-1-6*t
    let b := 4*a-y-4*t
    let c := y-2*a-1
    a+1 ≤ y ∧ y ≤ 3*a ∧ a+2 ≤ m ∧
    (c-b)%3 = 2 ∧ 3*a-4-3*t < y := by omega

theorem older (t u off : ℤ) (hd : off = 0 ∨ off = 3)
    (he : 6*u+off < 6*t) :
    6-u+(6*u+off)-6*t < 6-t := by omega

theorem clip (a b c : ℤ) (ha : 288 ≤ a)
    (hb : b = 2 ∨ b = 3) (hc : c = 2 ∨ c = 3) :
    (-a+b)%3 ≠ (-a+1)%3 ∧ (a-1-c)%3 ≠ (a-2)%3 ∧
    2*a+4 ≤ (2*a-7)+3*((a-20)/5)-14 := by omega

#print axioms tell
#print axioms older
#print axioms clip
#print axioms cutoffs
#print axioms prices
#print axioms capacity
#print axioms ranges
#print axioms signal
end SeamExact
