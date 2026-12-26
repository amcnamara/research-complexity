import Std

/- A complete binary tree of positive tests. Each internal node stands
   for a monotone circuit after a prefix of actual NOTs has been fixed.
   The last test can be the residual output. -/
namespace Advantage
open Classical
noncomputable section

variable {α : Type} {n : Nat}

inductive Fork (α : Type) (le : α → α → Prop) : Nat → Type where
  | tip : Fork α le 1
  | split {h : Nat} (g : α → Prop) (up : ∀ x y, le x y → g x → g y)
      (lo hi : Fork α le h) : Fork α le (h+h)

variable {le : α → α → Prop}

def rank : {n : Nat} → Fork α le n → α → Nat
  | _, .tip, _ => 0
  | _, @Fork.split _ _ h g _ l r, x =>
    if g x then h + rank r x else rank l x

theorem bound (T : Fork α le n) (x : α) : rank T x < n := by
  induction T with
  | tip => simp [rank]
  | split g u l r il ir =>
    rw [rank]
    split <;> omega

-- j is fixed before the circuit runs. No complemented test appears.
def cut : {n : Nat} → Fork α le n → Nat → α → Prop
  | _, .tip, j, _ => j = 0
  | _, @Fork.split _ _ h g _ l r, j, x =>
    if j ≤ h then g x ∨ cut l j x else g x ∧ cut r (j-h) x

theorem cut_eq (T : Fork α le n) (j : Nat) (x : α) :
    cut T j x ↔ j ≤ rank T x := by
  induction T generalizing j with
  | tip => simp [cut, rank]
  | split g u l r il ir =>
    have hl := bound l x
    rw [cut, rank]
    split <;> split <;> simp_all <;> omega

theorem cut_up (T : Fork α le n) (x y : α) (h : le x y) (j : Nat) :
    cut T j x → cut T j y := by
  induction T generalizing j with
  | tip => simp [cut]
  | split g u l r il ir =>
    rw [cut, cut]
    split
    · exact Or.imp (u x y h) (il j)
    · exact And.imp (u x y h) (ir _)

-- Read t as an unsigned integer on all fair bits, most significant first.
-- The two intervals have opposite monotonicities in the transcript rank.
def vote (B s t : Nat) : Prop :=
  ¬(2*B-1 ≤ t + 2*(s/2)) ∨ 4*B ≤ t + 2*((s+1)/2)

def left (B s : Nat) := 2*B-1-2*(s/2)
def start (B s : Nat) := 4*B-2*((s+1)/2)

theorem two_intervals (B s t : Nat) (hs : s < 2*B) :
    vote B s t ↔ t < left B s ∨ start B s ≤ t := by
  unfold vote left start
  omega

theorem lengths (B s : Nat) (hs : s < 2*B) :
    left B s ≤ start B s ∧ start B s ≤ 4*B ∧
    left B s + (4*B-start B s) = 2*B-1+2*(s%2) := by
  unfold left start
  omega

-- Count the actual successful words by a prefix recurrence.
def counts (P : Nat → Prop) : Nat → Nat
  | 0 => 0
  | m+1 => counts P m + if P m then 1 else 0

theorem count_votes (B s m : Nat) (hs : s < 2*B) :
    counts (vote B s) m = min m (left B s) + (m - start B s) := by
  have disjoint := (lengths B s hs).1
  induction m with
  | zero => simp [counts]
  | succ i ih =>
    rw [counts, ih, two_intervals B s i hs]
    split <;> omega

theorem successes (B s : Nat) (hs : s < 2*B) :
    (s%2 = 1 ∧ counts (vote B s) (4*B) = 2*B+1) ∨
    (s%2 = 0 ∧ 4*B - counts (vote B s) (4*B) = 2*B+1) := by
  have h := lengths B s hs
  rw [count_votes B s (4*B) hs]
  omega

end
end Advantage

#print axioms Advantage.bound
#print axioms Advantage.cut_eq
#print axioms Advantage.cut_up
#print axioms Advantage.two_intervals
#print axioms Advantage.lengths
#print axioms Advantage.count_votes
#print axioms Advantage.successes
