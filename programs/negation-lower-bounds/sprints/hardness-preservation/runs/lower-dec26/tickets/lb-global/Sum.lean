import Std

namespace PackedRank

def bit (b : Bool) := b.toNat

def clamp (lo hi r : Nat) := min hi (max lo r)

-- The only changes made by clipping lie below a zero or above a one.
def Good (lo hi r : Nat) (f : Bool) : Prop :=
  (r < lo → f = false) ∧ (hi < r → f = true)

theorem inherit {lo a b hi r : Nat} {f : Bool}
    (h : Good lo hi r f)
    (child : Good a b (clamp lo hi r) f) : Good a b r f := by
  unfold Good clamp at *
  constructor
  · intro lt
    by_cases e : r < lo
    · exact h.1 e
    exact child.1 (by omega)
  · intro lt
    by_cases e : hi < r
    · exact h.2 e
    exact child.2 (by omega)

theorem clip_cut {lo hi r key : Nat} {f : Bool}
    (order : lo ≤ hi) (valid : Good lo hi r f)
    (live : 0 < key) (top : key ≤ 2*(hi-lo)+1) :
    (key ≤ 2*(clamp lo hi r - lo) + bit f ↔ 2*lo + key ≤ 2*r + bit f) := by
  unfold Good at valid
  unfold clamp bit
  cases f <;> simp_all <;> omega

def majority (x y z : Bool) := (x && y) || ((x || y) && z)

-- If the two incoming signals agree, no later calls have obligations.
-- Otherwise the partial prefix has both signs and selects its continuation.
theorem cross (x y t m : Nat) (tail : Bool → Bool → Bool) (f : Bool)
    (lower : x < m → t < m+y →
      (tail false true = true ↔ t < x+y ∨ (t = x+y ∧ f = true)))
    (upper : m ≤ x → m+y ≤ t →
      (tail true false = true ↔ t < x+y ∨ (t = x+y ∧ f = true))) :
    (majority (decide (m ≤ x)) (decide (t < m+y))
        (tail (decide (m ≤ x)) (decide (t < m+y))) = true ↔
      t < x+y ∨ (t = x+y ∧ f = true)) := by
  by_cases a : m ≤ x <;> by_cases b : t < m+y
  · simp [majority, a, b, show t < x+y by omega]
  · simpa [majority, a, b] using upper a (by omega)
  · simpa [majority, a, b] using lower (by omega) b
  · simp [majority, a, b, show ¬ t < x+y by omega, show t ≠ x+y by omega]

-- Sum is t at the reachable leaf. Only in that case must the data match.
theorem finish (x y t : Nat) (g f : Bool)
    (eq : x+y = t → g = f) :
    ((decide (t < x+y) || (decide (t ≤ x+y) && g)) = true ↔
      t < x+y ∨ (t = x+y ∧ f = true)) := by
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq]
  rcases Nat.lt_trichotomy (x+y) t with h|h|h
  · simp [show ¬ t < x+y by omega, show ¬ t ≤ x+y by omega, show t ≠ x+y by omega]
  · simp [h, eq h]
  · simp [h]

theorem unsort (a b : Bool) :
    ((!(a || b)) || (b && !(a && b))) = !a ∧
    ((!(a || b)) || (a && !(a && b))) = !b := by
  cases a <;> cases b <;> decide

theorem read_seed (r j : Nat) (f : Bool) :
    ((2*j+1 ≤ 2*r+f.toNat) ∧ ¬ (j+1 ≤ r)) ↔ j = r ∧ f = true := by
  cases f <;> simp <;> omega

#print axioms inherit
#print axioms clip_cut
#print axioms cross
#print axioms finish
#print axioms unsort
#print axioms read_seed
end PackedRank
