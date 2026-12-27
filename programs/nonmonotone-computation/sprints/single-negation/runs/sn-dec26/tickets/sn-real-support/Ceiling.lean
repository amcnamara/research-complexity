import Std

/-! Deterministic charge in (5) and (6). Product, pair charge and
    the skew estimate adapted from sn-all-pairs/Counts.lean at
    49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e. -/
namespace ExactBlock

-- Z, Y are realized counts. The last premise is (2) and Y ≥ M/2
-- after clearing denominators, needed only when s > 0.
theorem pay (N ell s Z Y : Nat) (enough : 1280 ≤ ell)
    (rare : Z ≤ s) (small : 64 * Z ≤ 3 * N)
    (many : 0 < s → 15 * min (ell*s) (2*N) ≤ 512*Y) :
    Z ≤ Y := by
  by_cases hs : 0 < s
  · have bound := many hs
    have lb := Nat.mul_le_mul_right s enough
    rw [Nat.min_def] at bound
    split at bound <;> omega
  · omega

theorem product (x y : Nat) : x*y ≤ (x+y)*(x+y)/4 := by
  have aux (a b : Nat) (ab : a ≤ b) : 4*(a*b) ≤ (a+b)*(a+b) := by
    obtain ⟨c,rfl⟩ := Nat.exists_eq_add_of_le ab
    simp only [Nat.mul_add,Nat.add_mul,Nat.mul_comm c a]
    omega
  rcases Nat.le_total x y with h | h
  · have := aux x y h
    omega
  · have := aux y x h
    rw [Nat.mul_comm y x, Nat.add_comm y x] at this
    omega

def val (x : Bool) : Nat := if x then 1 else 0

-- At the fixed sign, a,b indicate preferred endpoints and x,y marks.
def missing (a b x y : Bool) :=
  val (a && !b && !x) + val (b && !a && !y)

def extra (a b x y : Bool) := val (!a && x) + val (!b && y)

theorem charge (a b x y : Bool) :
    val (x || y) + missing a b x y ≤ val (a || b) + extra a b x y := by
  cases a <;> cases b <;> cases x <;> cases y <;> decide

theorem baseline (a b : Bool) :
    val (a || b) + val (!a || !b) = 1 + val (a != b) := by
  cases a <;> cases b <;> decide

-- Integer statement for the skew case with m = u+v and u ≤ m/4.
theorem skew (u v : Nat) (small : 4*u ≤ u+v) (big : 8 ≤ u+v) :
    64*(u*v) + 3*((u+v)*(u+v)) ≤ 64*((u+v)*(u+v)/4) := by
  have h : 3*u ≤ v := by omega
  obtain ⟨w,rfl⟩ := Nat.exists_eq_add_of_le h
  have aux : 16*(u*(3*u+w)) ≤ 3*((u+(3*u+w))*(u+(3*u+w))) := by
    simp only [Nat.add_mul,Nat.mul_add,Nat.mul_assoc,Nat.mul_comm w u,
      Nat.mul_left_comm u 3,Nat.mul_left_comm w 3]
    omega
  have cap : 64 ≤ (u+(3*u+w))*(u+(3*u+w)) := Nat.mul_le_mul big big
  omega


-- The summation over pairs gives account by charge and baseline.
-- Applying pay and summing over positions gives balanced. The cap
-- comes by summing the per-position upper-tail condition on Z.
theorem ceiling (u v Q plus minus misses added : Nat) (big : 8 ≤ u+v)
    (account : plus + minus + misses ≤ Q + u*v + added)
    (balanced : u+v ≤ 4*u → u+v ≤ 4*v → added ≤ misses)
    (cap : 64*added ≤ 3*((u+v)*(u+v))) :
    plus + minus ≤ Q + (u+v)*(u+v)/4 := by
  by_cases hu : u+v ≤ 4*u
  · by_cases hv : u+v ≤ 4*v
    · have := balanced hu hv
      have := product u v
      omega
    · have h := skew v u (by omega) (by omega)
      rw [Nat.mul_comm v u, Nat.add_comm v u] at h
      omega
  · have := skew u v (by omega) big
    omega

#print axioms pay
#print axioms product
#print axioms charge
#print axioms baseline
#print axioms skew
#print axioms ceiling
end ExactBlock
