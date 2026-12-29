import Std

/- An upward pair (lo,hi) contributes its downward edge weight.
   Color codes 0,1 are binary. Every other code represents background.
   None is a missing signed slot. -/
namespace Succinct

def weight (lo hi : Nat) : Int :=
  if lo = 1 ∧ hi = 0 then 1 else if lo = 0 ∧ hi = 1 then -1 else 0

def down (a : Nat) : List Nat → Int
  | [] => 0
  | b :: bs => weight a b + down b bs

def value : Option Bool → Int
  | none => 0
  | some false => -1
  | some true => 1

def gap : List (Option Bool) → Int
  | [] => 0
  | a :: xs => value a + gap xs

def word : Option Bool → List Nat
  | none => [2,2,2,2]
  | some false => [0,1,2,2]
  | some true => [1,0,2,2]

def slots : List (Option Bool) → List Nat
  | [] => []
  | a :: xs => word a ++ slots xs

def tailRows (xs : List (Option Bool)) (extra : Nat) : List Nat :=
  2 :: (slots (xs ++ xs ++ xs ++ [some false]) ++ List.replicate extra 2)

theorem gap_append (xs ys : List (Option Bool)) :
    gap (xs ++ ys) = gap xs + gap ys := by
  induction xs with
  | nil => simp [gap]
  | cons x xs ih => simp [gap, ih, Int.add_assoc]

theorem len (xs : List (Option Bool)) :
    (slots xs).length = 4 * xs.length := by
  induction xs with
  | nil => simp [slots]
  | cons x xs ih =>
    have hw : (word x).length = 4 := by
      match x with
      | none | some false | some true => rfl
    simp [slots, hw, ih, Nat.mul_add, Nat.add_comm]

theorem slot_sum (xs : List (Option Bool)) (extra : Nat) :
    down 2 (slots xs ++ List.replicate extra 2) = gap xs := by
  induction xs with
  | nil =>
    simp [slots, gap]
    induction extra with
    | zero => rfl
    | succ n ih =>
      rw [List.replicate_succ, down, ih]
      rfl
  | cons x xs ih =>
    match x with
    | none | some false | some true =>
      simp [slots, word, gap, value, down, weight, ih]

theorem biased (xs : List (Option Bool)) (extra : Nat) :
    (tailRows xs extra).length = 12 * xs.length + 5 + extra ∧
    down 1 (tailRows xs extra) = 3 * gap xs - 1 := by
  constructor
  · simp only [tailRows, List.length_cons, List.length_append, len, List.length_nil,
      List.length_replicate]
    omega
  · rw [tailRows, down, slot_sum]
    simp only [gap_append, gap, value, weight]
    omega

def votes (right : Bool) (z : Int) : Bool :=
  if right then decide (0 < z) else decide (z < 0)

/-- Both occupied boxes are charged, and either one's sign determines
    strict majority. This includes zero gap and the single-word cases. -/
theorem boxes (xs : List (Option Bool)) (extra : Nat) (r : Bool) :
    let d := down 1 (tailRows xs extra)
    let z := if r then d else 1-d
    z ≠ 0 ∧ votes r z = decide (0 < gap xs) := by
  simp only [(biased xs extra).2]
  cases r <;> simp only [votes, Bool.false_eq_true, if_false, if_true,
    decide_eq_decide] <;> omega

def ones : List Bool → Nat
  | [] => 0
  | b :: xs => (if b then 1 else 0) + ones xs

theorem boolean (xs : List Bool) :
    gap (xs.map some) = 2 * (ones xs : Int) - xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases x <;> simp [gap, value, ones, ih] <;> omega

/-- When the two labels are distinct binary codes, return the lower one.
    All other rows give a split pair of votes. -/
def accept (lo hi : Nat) (coin : Bool) : Bool :=
  if lo < 2 ∧ hi < 2 ∧ lo ≠ hi then decide (lo = 1) else coin

def bit (v : Bool) : Int := if v then 1 else 0

theorem pair (a b : Nat) :
    bit (accept a b false) + bit (accept a b true) = 1 + weight a b := by
  by_cases h : a < 2 ∧ b < 2 ∧ a ≠ b
  · have : (a = 1 ∧ b = 0) ∨ (a = 0 ∧ b = 1) := by omega
    rcases this with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> rfl
  · have h₁ : ¬(a = 1 ∧ b = 0) := by omega
    have h₂ : ¬(a = 0 ∧ b = 1) := by omega
    simp [bit, accept, h, weight, h₁, h₂]

def count (a : Nat) : List Nat → Int
  | [] => 0
  | b :: bs => bit (accept a b false) + bit (accept a b true) + count b bs

theorem reverse_sum (a : Nat) (xs : List Nat) :
    count a xs = (xs.length : Int) + down a xs := by
  induction xs generalizing a with
  | nil => rfl
  | cons x xs ih =>
    rw [count, pair, ih, down, List.length_cons]
    omega

/-- One accepting coin per padded row beyond the top. -/
theorem reverse_majority (a : Nat) (xs : List Nat) (q : Nat)
    (fit : xs.length ≤ 2^q) :
    let total := count a xs + ((2^q - xs.length : Nat) : Int)
    total = ((2^q : Nat) : Int) + down a xs ∧
      (2 * total > ((2^(q+1) : Nat) : Int) ↔ 0 < down a xs) := by
  simp only [reverse_sum, Int.ofNat_sub fit, Nat.pow_succ]
  omega

end Succinct

#print axioms Succinct.biased
#print axioms Succinct.boxes
#print axioms Succinct.boolean
#print axioms Succinct.reverse_majority
