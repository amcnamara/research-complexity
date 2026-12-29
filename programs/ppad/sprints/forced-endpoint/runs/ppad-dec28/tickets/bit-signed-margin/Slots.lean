import Std

/-! Vote counts on the incident faces of each seam segment. The order
of the three labels given to vote is counterclockwise. -/

namespace SignedSlots

abbrev Label := Option Bool  -- none is the background colour 2

def edge : Label → Label → Int
  | some false, some true => 1
  | some true, some false => -1
  | _, _ => 0

def sign (a b c : Label) : Int := edge a b + edge b c + edge c a

theorem colors (a : Label) : a = none ∨ a = some false ∨ a = some true := by
  cases a with
  | none => decide
  | some b => cases b <;> decide

theorem full (a b c : Label) :
    sign a b c ≠ 0 ↔ (a ≠ b ∧ b ≠ c ∧ c ≠ a) := by
  rcases colors a with rfl|rfl|rfl <;>
    rcases colors b with rfl|rfl|rfl <;>
    rcases colors c with rfl|rfl|rfl <;> decide

def vote (want right : Bool) (a b c : Label) : Nat :=
  if sign a b c = 0 then 0 else
    if (right != decide (sign a b c < 0)) = want then 1 else 0

def tally (want : Bool) (out : Label) : Nat :=
  let upper := out.map (!·)
  vote want false none out upper + vote want true out none upper

def fixed (want : Bool) : Nat :=
  vote want false (some false) (some true) none +
  vote want true (some false) none (some true) +
  vote want true (some false) (some true) none

theorem paired (want : Bool) (out : Label) :
    tally want out = 2 * (if out = some want then 1 else 0) := by
  cases out with
  | none => cases want <;> decide
  | some b => cases b <;> cases want <;> decide

def votes (want : Bool) (slots : List Label) : Nat :=
  fixed want + (slots.map (tally want)).sum

theorem counts (want : Bool) (slots : List Label) :
    votes want slots = (if want then 1 else 2) + 2 * slots.count (some want) := by
  have h : fixed want = (if want then 1 else 2) := by cases want <;> decide
  unfold votes
  rw [h]
  congr 1
  induction slots with
  | nil => simp
  | cons a l ih =>
    simp only [List.map_cons, List.sum_cons, paired, ih, List.count_cons, beq_iff_eq]
    split <;> omega

/-- Both occupied boxes have nonzero charge including the bottom bias.
a and b count the selected yes and no words before duplication. -/
theorem charges (a b c : Int) (hc : 2 ≤ c) (diff : a ≠ b) :
    let d := c*(a-b)
    d ≠ 0 ∧ 1-d ≠ 0 ∧ (0 < d ↔ b < a) := by
  dsimp
  by_cases h : a < b
  · have L : a-b ≤ -1 := by omega
    have hh := Int.mul_le_mul_of_nonneg_left L (show 0 ≤ c by omega)
    rw [Int.mul_neg, Int.mul_one] at hh
    omega
  · have L : 1 ≤ a-b := by omega
    have hh := Int.mul_le_mul_of_nonneg_left L (show 0 ≤ c by omega)
    rw [Int.mul_one] at hh
    omega

#print axioms full
#print axioms paired
#print axioms counts
#print axioms charges
end SignedSlots
