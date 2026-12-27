import Std

/-! A classifier on the whole scan. There is no midpoint argument.
True is plus. The incoming previous sign is plus. -/
namespace RowTurns

def changes (p : Bool) : List Bool → Nat
  | [] => 0
  | a :: xs => (if a = p then 0 else 1) + changes a xs

def stream (x : List Bool) := x ++ x.map Bool.not

def bounded (s : List Bool) := min 6 (changes true s)

/-- Inspect at most three signs following the first minus, plus the
saturated number of sign changes. -/
def shift (s : List Bool) : Prop :=
  let f := s.dropWhile id
  f[1]? = some true ∧
    (bounded s ≠ 5 ∨ (f[2]? = some true ∧ f[3]? = some true))

theorem last (a : List Bool) (p : Bool) (b : List Bool) :
    changes p ((a ++ [true]) ++ b) =
      changes p (a ++ [true]) + changes true b := by
  induction a generalizing p with
  | nil => simp [changes]
  | cons x xs ih => simp only [List.cons_append, changes, ih, Nat.add_assoc]

theorem flip (a : List Bool) (p : Bool) :
    changes (!p) (a.map Bool.not) = changes p a := by
  induction a generalizing p with
  | nil => rfl
  | cons x xs ih => simp [changes, ih]

theorem zero (a : List Bool) :
    changes true a = 0 ↔ false ∉ a := by
  induction a with
  | nil => simp [changes]
  | cons x xs ih => cases x <;> simp [changes, ih]

theorem doubled (a : List Bool) :
    changes true (stream (true :: a ++ [true])) =
      2 * changes true (true :: a ++ [true]) + 1 := by
  unfold stream
  rw [last]
  have f := flip (a ++ [true]) true
  simp only [List.cons_append, List.map_cons, changes, Bool.not_true, decide_true,
    if_true, Bool.false_eq_true, if_false, Nat.zero_add] at f ⊢
  omega

theorem root (a : List Bool) :
    bounded (stream (true :: a ++ [true])) = 1 ↔ false ∉ a := by
  unfold bounded
  rw [doubled]
  have h := zero (true :: a ++ [true])
  simp at h
  rw [← h]
  simp only [List.cons_append]
  omega

def pos (n : Nat) := List.replicate n true

theorem skip (n : Nat) (a : List Bool) :
    changes true (pos n ++ a) = changes true a ∧
    (pos n ++ a).dropWhile id = a.dropWhile id := by
  induction n with
  | zero => simp [pos]
  | succ n ih =>
    unfold pos at *
    simp [List.replicate_succ, changes, ih.1, ih.2]

/-- Every strict child considered here starts with plus and ends with two
pluses. Its first minus can move right precisely if the following sign is
plus and at least three positions of the original row remain. -/
theorem sibling (n : Nat) (v : List Bool) :
    shift (stream (pos (n+1) ++ false :: (v ++ [true,true]))) ↔
      v.head? = some true := by
  let body := pos n ++ false :: (v ++ [true])
  have eq : pos (n+1) ++ false :: (v ++ [true,true]) = true :: body ++ [true] := by
    simp [body, pos, List.replicate_succ, List.append_assoc]
  have len := doubled body
  rw [← eq] at len
  rw [(skip (n+1) _).1] at len
  have trim : (stream (pos (n+1) ++ false :: (v ++ [true,true]))).dropWhile id =
      false :: (v ++ [true,true] ++ (pos (n+1) ++ false :: (v ++ [true,true])).map Bool.not) := by
    unfold stream
    rw [List.append_assoc, (skip (n+1) _).2]
    simp
  unfold shift bounded
  rw [trim]
  cases v with
  | nil =>
    have five : changes true (false :: [true,true]) = 2 := by decide
    rw [len]
    simp [pos, List.replicate_succ, five]
    decide
  | cons a v =>
    cases a with
    | false => simp
    | true =>
      simp only [List.cons_append, changes, Bool.false_eq_true, if_false,
        Bool.true_eq_false, if_true, Nat.zero_add] at len
      by_cases h : false ∈ v
      · have nz : changes true (v ++ [true,true]) ≠ 0 := by
          rw [Ne, zero]
          simp [h]
        simp only [List.cons_append]
        rw [len]
        have big : 6 ≤ 2 * (1 + (1 + changes true (v ++ [true,true]))) + 1 := by omega
        rw [Nat.min_eq_left big]
        simp
      · cases v with
        | nil => simp
        | cons b w =>
          cases b with
          | false => simp at h
          | true =>
            cases w with
            | nil => simp
            | cons c r => cases c <;> simp_all

#print axioms root
#print axioms sibling
end RowTurns
