import Mathlib.Data.Int.Basic

namespace SeamWinding

-- The residue is the distance from the length to the largest upper bound.
def loss (n a b : ℤ) := (n+a-b)%3
def cap (n a b : ℤ) := n - loss n a b

theorem round (x n a b : ℤ) (h : x ≤ n) (e : (x+a-b)%3 = 0) :
    x ≤ cap n a b ∧ cap n a b ≤ n ∧ (cap n a b + a-b)%3 = 0 := by
  unfold cap loss
  omega

theorem unitEdge (n a b : ℤ) (h : n = 1) :
    -1 ≤ cap n a b ∧ cap n a b ≤ 1 := by
  unfold cap loss
  omega

-- A closed interior detour of winding w cannot improve the upper bound.
theorem detour (n k a b w : ℤ) (h : 3*w ≤ k) :
    cap n a b ≤ cap (n+k) a b - 3*w := by
  unfold cap loss
  omega

theorem insertion (s t a b c : ℤ) :
    cap s a c + cap t c b = cap (s+t) a b -
      (if loss s a c ≤ loss (s+t) a b then 0 else 3) := by
  have h : (loss s a c + loss t c b - loss (s+t) a b)%3 = 0 := by
    unfold loss
    omega
  have f (x u v : ℤ) : 0 ≤ loss x u v ∧ loss x u v ≤ 2 := by
    unfold loss
    omega
  have := f s a c
  have := f t c b
  have := f (s+t) a b
  unfold cap
  split_ifs <;> omega

theorem cut (s t a b c r w : ℤ)
    (hok : cap (s+t) a b + r ≥ 3*w)
    (hcong : (cap (s+t) a b + r)%3 = 0) :
    cap s a c + cap t c b + r < 3*w ↔
      cap (s+t) a b + r = 3*w ∧ loss (s+t) a b < loss s a c := by
  rw [insertion]
  split_ifs <;> omega

theorem both (n a b : ℤ) (hn : 0 ≤ n) :
    0 ≤ cap n a b + cap n b a ∧
      (cap n a b + cap n b a)%3 = 0 ∨ n = 0 := by
  unfold cap loss
  omega

#print axioms round
#print axioms unitEdge
#print axioms detour
#print axioms insertion
#print axioms cut
#print axioms both
end SeamWinding
