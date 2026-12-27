import Std

/- A local decision gains w unary units on success.
   Each cut is a single clipped window. A whole class has disjoint supports,
   so the sum of baseline weights plus the unused weight equals the total. -/

namespace JointBands

def clipped (w j t : Nat) (b : Bool) : Prop :=
  j ≤ t ∨ (j - w ≤ t ∧ b = true)

theorem local_cut (w j t : Nat) (b : Bool) :
    clipped w j t b ↔ j ≤ t + (if b then w else 0) := by
  cases b <;> simp [clipped] <;> omega

abbrev Entry := Nat × Bool

def base : List Entry → Nat
  | [] => 0
  | (t, _) :: xs => t + base xs

def score (w : Nat) : List Entry → Nat
  | [] => 0
  | (t, b) :: xs => t + (if b then w else 0) + score w xs

def passes : List Entry → Prop
  | [] => True
  | (_, b) :: xs => b = true ∧ passes xs

theorem score_cases (w : Nat) (xs : List Entry) :
    (passes xs ∧ score w xs = base xs + xs.length * w) ∨
    (¬passes xs ∧ score w xs + w ≤ base xs + xs.length * w) := by
  induction xs with
  | nil => simp [passes, score, base]
  | cons x xs ih =>
    rcases x with ⟨t,b⟩
    cases b <;> simp [passes, score, base, Nat.add_mul]
    all_goals
      rcases ih with ⟨hp, he⟩ | ⟨hp, he⟩
      all_goals first | omega | simp [hp] <;> omega

theorem shared_decision {w lo unused : Nat} (xs : List Entry)
    (hl : lo ≤ unused + base xs) (hu : unused + base xs < lo + w) :
    (lo + xs.length * w ≤ unused + score w xs) ↔ passes xs := by
  rcases score_cases w xs with ⟨hp, he⟩ | ⟨hp, he⟩
  all_goals simp [hp] <;> omega

theorem own_rank {w t unused : Nat} (xs : List Entry)
    (hw : 0 < w) (h : t = unused + base xs) :
    (t / w * w + xs.length * w ≤ unused + score w xs) ↔ passes xs := by
  have hmod := Nat.mod_add_div t w
  have hlt := Nat.mod_lt t hw
  rw [Nat.mul_comm w] at hmod
  apply shared_decision <;> omega

-- No partition is needed for a single corrected primitive.
theorem corrected {w lo total localWeight outside : Nat} (b : Bool)
    (h : total = outside + localWeight) (hl : lo ≤ total)
    (hu : total < lo + w) :
    (lo + w ≤ outside + (localWeight + (if b then w else 0))) ↔ b = true := by
  cases b <;> simp <;> omega

#print axioms local_cut
#print axioms score_cases
#print axioms shared_decision
#print axioms own_rank
#print axioms corrected

end JointBands
