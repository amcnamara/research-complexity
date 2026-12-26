import Std

namespace Repeated

/-- At one group, 'a' counts uses across two copies of the pure list.
    's' sums the lift on the group's four edges. -/
structure Column where
  a : Int
  s : Int
  c : Nat

def admissible (Q : Nat) (v : Column) : Prop :=
  v.a ≤ 4 * (Q : Int) ∧ v.c < 3 ∧ v.s % 3 = (2 * (v.c : Int)) % 3

def positive (u : Int) : Nat := u.toNat

def loss (Q : Nat) (v : Column) : Nat :=
  positive (4 * (Q : Int) - (v.a + v.s)) +
  positive (4 * (Q : Int) - (v.a - v.s))

/-- Crossing signs cannot cancel a deficit. Division by 2Q is
    postponed until after summing the integral numerators. -/
theorem coefficient (Q : Nat) (v : Column) (h : admissible Q v) :
    (if v.c = 0 then 0 else 1) ≤ loss Q v := by
  unfold admissible at h
  unfold loss positive
  split <;> omega

def weight (vs : List Column) : Nat := (vs.map (fun v => if v.c = 0 then 0 else 1)).sum

theorem support (Q : Nat) (vs : List Column) (h : ∀ v ∈ vs, admissible Q v) :
    weight vs ≤ (vs.map (loss Q)).sum := by
  induction vs with
  | nil => simp [weight]
  | cons v vs ih =>
    have head := coefficient Q v (h v (by simp))
    have tail := ih (fun w hw => h w (by simp [hw]))
    unfold weight at tail ⊢
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add head tail

/-- Given the two decomposition bounds and a list corresponding
    to any kernel vector, bound its support in the actual units. -/
theorem sparse (m Q : Nat) (vs : List Column) (h : ∀ v ∈ vs, admissible Q v)
    (budget : 65536 * (vs.map (loss Q)).sum ≤ 4 * Q * m) :
    65536 * weight vs ≤ 4 * Q * m :=
  Nat.le_trans (Nat.mul_le_mul_left 65536 (support Q vs h)) budget

/-- B rows differ, a word sees 'ideal' nonzero rows, each singleton
    can alter at most two, and each nontrivial merge saves at least
    half its nonzero rows. -/
theorem progress (m B ideal singles actual before after : Nat)
    (bad : m < 4*B) (word : B ≤ 2*ideal) (rare : 65536*singles ≤ m)
    (omissions : ideal ≤ actual + 2*singles)
    (join : actual + 2*after ≤ 2*before) :
    32*after + m < 32*before := by omega

/-- Passage from kernel support to path count, given independent
    coordinates, deletion of rows and a nonzero determinant term. -/
theorem paths (m Q kept badRows nullity joins : Nat) (vs : List Column)
    (listBound : Q ≤ 258) (omitted : 65536*(m-kept) ≤ 2*m)
    (stop : 4*badRows ≤ m) (chosen : nullity ≤ weight vs)
    (h : ∀ v ∈ vs, admissible Q v)
    (budget : 65536 * (vs.map (loss Q)).sum ≤ 4 * Q * m)
    (rank : kept ≤ joins + badRows + nullity) :
    m ≤ 2*joins := by
  have s := sparse m Q vs h budget
  have q := Nat.mul_le_mul_right m (Nat.mul_le_mul_left 4 listBound)
  omega

#print axioms coefficient
#print axioms support
#print axioms sparse
#print axioms progress
#print axioms paths

end Repeated
