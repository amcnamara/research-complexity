import Std

/-! The numerical inequalities in (4), (13) and (16).
    The pair charging step counts a covered label only once. -/
namespace PairCounts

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

-- z marked neighbors, w others. The first term on the right counts
-- ordered pairs of distinct marked neighbors.
theorem ranked (z w : Nat) :
    (z+w-1)*z ≤ z*(z-1) + (z+w)*(z+w)/4 := by
  have h := product z w
  cases z with
  | zero => simp
  | succ z =>
    rw [Nat.succ_sub_one, Nat.succ_add, Nat.succ_sub_one]
    rw [Nat.succ_add] at h
    rw [Nat.add_mul, Nat.mul_comm z (z+1), Nat.mul_comm w (z+1)]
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
    32*(u*v) + (u+v)*(u+v) ≤ 32*((u+v)*(u+v)/4) := by
  have h : 3*u ≤ v := by omega
  obtain ⟨w,rfl⟩ := Nat.exists_eq_add_of_le h
  have aux : 16*(u*(3*u+w)) ≤ 3*((u+(3*u+w))*(u+(3*u+w))) := by
    simp only [Nat.add_mul,Nat.mul_add,Nat.mul_assoc,Nat.mul_comm w u,
      Nat.mul_left_comm u 3,Nat.mul_left_comm w 3]
    omega
  have cap : 64 ≤ (u+(3*u+w))*(u+(3*u+w)) := Nat.mul_le_mul big big
  omega

#print axioms product
#print axioms ranked
#print axioms charge
#print axioms baseline
#print axioms skew
end PairCounts
