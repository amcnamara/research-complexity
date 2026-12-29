import Mathlib.Data.Int.Basic

namespace SeamRanked

-- In four backward steps one transition shifts both ends up by one,
-- then neither moves. If the first step gives no contraction and a site
-- was missing, the top endpoint must still be missing after deletions.
theorem block (p q r s t a b c d : ℤ)
    (hp : 0 ≤ p) (ha : 0 ≤ a)
    (h₁ : q ≤ p+a) (h₂ : r ≤ q+b)
    (h₃ : s ≤ r+c) (h₄ : t ≤ s+d)
    (gain : 0 < q → r < q+b ∨ s < r+c) :
    t ≤ max (p-1) 0 + a+b+c+d := by omega

theorem insert (cnt inc best : ℤ) (hi : 0 ≤ inc ∧ inc ≤ 1) :
    max cnt best ≤ max (cnt+inc) best ∧
    max (cnt+inc) best ≤ max cnt best + 1 := by omega

-- The moving upper ray stays in its band even after D.
theorem upper (a T t d : ℤ) (ha : 288 ≤ a) (ht : T = (a-9)/4)
    (hs : 2 ≤ t ∧ t ≤ T) (hd : 0 ≤ d ∧ d ≤ 4*t+6) :
    let j := 3*a+1+4*t-d
    3*a+1-(d+1)/2 ≤ j ∧ j ≤ 4*a-1-(d+1)/4 ∧
      3*a+1 ≤ 4*a-1-(d+1)/4 := by omega

theorem lower (a T t d : ℤ) (ha : 288 ≤ a) (ht : T = (a-9)/4)
    (hs : 2 ≤ t ∧ t ≤ T) (hd : 0 ≤ d ∧ d ≤ 4*t+6) :
    let j := T+1-t
    1 ≤ j ∧ j + 2*t ≤ a-((d+1)/2+1)/2 := by omega

-- The earlier marks of larger turns miss the variable part of this fan.
theorem rays (a T t u d : ℤ) (h : t < u) :
    3*a+1+4*t-d < 3*a+1+4*u-d ∧ T+1-u < T+1-t := by omega

-- k candidates with larger or equal return capacity precede the first
-- available choice. The strictly larger ones must all precede it.
theorem quantity (T k r : ℤ) (ht : 69 ≤ T) (hr : 4 ≤ r)
    (small : k < 11*T/7) (hk : T-r/4 + max 0 (T-r/2) ≤ k) :
    11*T/7 ≤ 2*(T-1) ∧ 11*T/7 ≤ r+1+min k T := by omega

-- For a depth m, every earlier candidate has its start after m,
-- or the suffix contains every candidate of one band above m.
theorem credit (T k m b saved outside : ℤ)
    (hm : 0 ≤ m)
    (ho : outside ≤ saved + b) (hc : k ≤ outside ∨ T-m/4 ≤ outside) :
    min k T ≤ saved + b + m/4 := by omega

-- b probes in the right middle, u on the left, c others.
theorem finish (W g u b c cost saved k T r more : ℤ)
    (trigger : u + cost = W-1)
    (supply : g ≤ r+1+min k T)
    (funded : min k T ≤ saved+b-cost)
    (budget : u+b+c+1+more ≤ W+g-1) :
    1 ≤ r+1-(c-saved)-more := by omega

#print axioms block
#print axioms insert
#print axioms upper
#print axioms lower
#print axioms rays
#print axioms quantity
#print axioms credit
#print axioms finish
end SeamRanked
