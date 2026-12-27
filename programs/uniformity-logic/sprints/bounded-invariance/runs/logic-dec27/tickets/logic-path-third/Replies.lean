/- Two complementary background tables.  Each feasible leaf different
   from the common output contains a one and a zero among the free bits.
   a,b count distinct free addresses of these two kinds, r,s the frozen ones. -/
import Std
namespace PathReplies

def bit (p : Prop) [Decidable p] : Nat := if p then 1 else 0

-- The two half-bias leaf probabilities have common denominator 2^(a+b-r-s).
def numer (r s : Nat) := bit (r = 0) + bit (s = 0)

def slope (a b r s : Nat) :=
  bit (r = 0) * bit (a = 1) + bit (s = 0) * bit (b = 1)

def endpoint (a b r s : Nat) :=
  bit (r = 0) * bit (s = b) + bit (s = 0) * bit (r = a)

theorem leaf (a b r s : Nat) (ha : 0 < a) (hb : 0 < b) (hd : a+b ≤ 3)
    (hr : r ≤ a) (hs : s ≤ b) :
    4 * numer r s = 2^(a+b-r-s) * (slope a b r s + endpoint a b r s) := by
  have hab : (a = 1 ∧ b = 1) ∨ (a = 1 ∧ b = 2) ∨ (a = 2 ∧ b = 1) := by omega
  have hr' : r = 0 ∨ r = 1 ∨ r = 2 := by omega
  have hs' : s = 0 ∨ s = 1 ∨ s = 2 := by omega
  rcases hab with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;>
    rcases hr' with rfl | rfl | rfl <;>
    rcases hs' with rfl | rfl | rfl <;>
    first | omega | decide

/-- With counts in common integer units, changing fewer than gap votes
    cannot cross the forbidden interval about n/2. -/
theorem stay (n gap x y : Int) (old : 2*x ≤ n-gap) (jump : y-x < gap)
    (limit : 4*y*(n-y) ≤ n*n-gap*gap) : 2*y ≤ n-gap := by
  suffices ¬ (n-gap < 2*y) by omega
  intro bad
  have a : 0 < 2*y - (n-gap) := by omega
  have b : 0 < n+gap-2*y := by omega
  have h := Int.mul_pos a b
  have two (z : Int) : 2*z = z+z := by omega
  have four (z : Int) : 4*z = (z+z)+(z+z) := by omega
  simp only [two, four, Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add,
    Int.mul_left_comm, Int.mul_assoc, Int.mul_comm] at h limit
  omega

#print axioms leaf
#print axioms stay
end PathReplies
