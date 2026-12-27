import Mathlib.Data.Nat.Basic

/-! The fixed-word comparison on a shared circuit. Words are most significant
bit first. On a mismatch, later cut-input values need not be authentic. -/
namespace CutComparison

def rank : List Bool → ℕ
  | [] => 0
  | a :: l => (if a then 2 ^ l.length else 0) + rank l

theorem bounded (l : List Bool) : rank l < 2 ^ l.length := by
  induction l with
  | nil => decide
  | cons a l ih =>
    rw [List.length_cons, Nat.pow_succ]
    cases a <;> simp only [rank, Bool.false_eq_true, ↓reduceIte] <;> omega

/-- A chain of single binary gates from cut inputs p, one per proposal bit. -/
def guard : List Bool → List Bool → Bool → Bool
  | a :: as, p :: ps, t =>
    if a then p || guard as ps t else p && guard as ps t
  | _, _, t => t

/-- Until the first mismatch the cut producer equals the complement of
the actual NOT output. At a mismatch the residual guards are arbitrary. -/
inductive Prefix : List Bool → List Bool → List Bool → Prop where
  | nil : Prefix [] [] []
  | same (a : Bool) {as bs ps : List Bool} (h : Prefix as bs ps) :
    Prefix (a :: as) (a :: bs) ((!a) :: ps)
  | low (as bs ps : List Bool) (h : as.length = bs.length) (hp : ps.length = as.length) :
    Prefix (true :: as) (false :: bs) (true :: ps)
  | high (as bs ps : List Bool) (h : as.length = bs.length) (hp : ps.length = as.length) :
    Prefix (false :: as) (true :: bs) (false :: ps)

theorem lengths {a b p : List Bool} (h : Prefix a b p) :
    a.length = b.length ∧ p.length = a.length := by
  induction h <;> simp_all

theorem correct {a b p : List Bool} (h : Prefix a b p) (t : Bool) :
    guard a p t =
    (if rank b < rank a then true else if rank a < rank b then false else t) := by
  induction h with
  | nil => simp [guard]
  | @same bit as bs ps h ih =>
    have e := (lengths h).1
    cases bit <;> simp [rank, guard, e, ih]
  | low as bs ps h hp =>
    have u := bounded bs
    rw [← h] at u
    have lt : rank (false :: bs) < rank (true :: as) := by
      simp only [rank, Bool.false_eq_true, ↓reduceIte]
      omega
    rw [if_pos lt]
    simp [guard]
  | high as bs ps h hp =>
    have u := bounded as
    rw [h] at u
    have gt : rank (false :: as) < rank (true :: bs) := by
      simp only [rank, Bool.false_eq_true, ↓reduceIte]
      omega
    rw [if_neg (not_lt_of_ge (Nat.le_of_lt gt)), if_pos gt]
    simp [guard]

/-- If the threshold lies weakly between all positive and negative ranks,
the monotone guard separates. The cut output must be correct only on ties. -/
theorem separates {a b p : List Bool} (h : Prefix a b p) (t d : Bool)
    (acc : d = true → rank b ≤ rank a) (rej : d = false → rank a ≤ rank b)
    (tie : rank a = rank b → t = d) : guard a p t = d := by
  rw [correct h]
  cases d
  · have le := rej rfl
    rw [if_neg (not_lt_of_ge le)]
    split
    · rfl
    · exact tie (by omega)
  · have le := acc rfl
    rw [if_neg (not_lt_of_ge le)]
    split
    · rfl
    · exact tie (by omega)

#print axioms bounded
#print axioms lengths
#print axioms correct
#print axioms separates
end CutComparison
