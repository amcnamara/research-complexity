import Std

namespace CountClock

abbrev Word := List Bool

/-- A bounded deterministic procedure whose only branching is a fresh bit.
    Stop may occur before all the raw input symbols have been requested. -/
inductive Plan
  | fail
  | stop
  | ask (zero one : Plan)
open Plan

/-- A stop ignores the remainder of the supplied word. -/
def accepts : Plan → Word → Bool
  | fail, _ => false
  | stop, _ => true
  | ask _ _, [] => false
  | ask l _, false :: w => accepts l w
  | ask _ r, true :: w => accepts r w

def fork (l r : List Word) :=
  l.map (false :: ·) ++ r.map (true :: ·)

/-- A list, not a set. Each entry comes from one completed branch. -/
def branches : Nat → Plan → List Word
  | _, fail => []
  | 0, stop => [[]]
  | n+1, stop => fork (branches n stop) (branches n stop)
  | 0, ask _ _ => []
  | n+1, ask l r => fork (branches n l) (branches n r)

private theorem tagged (b c : Bool) (w : Word) (xs : List Word) :
    (xs.map (b :: ·)).count (c :: w) = if b = c then xs.count w else 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp only [List.map_cons, List.count_cons, ih, beq_iff_eq, List.cons.injEq]
    by_cases h : b = c <;> simp [h]

private theorem fork_nil (l r : List Word) : (fork l r).count [] = 0 := by
  apply List.count_eq_zero_of_not_mem
  simp [fork]

private theorem fork_false (l r : List Word) (w : Word) :
    (fork l r).count (false :: w) = l.count w := by
  simp [fork, List.count_append, tagged]

private theorem fork_true (l r : List Word) (w : Word) :
    (fork l r).count (true :: w) = r.count w := by
  simp [fork, List.count_append, tagged]

/-- Exactly one branch per accepted length-n word, including an immediate stop. -/
theorem multiplicity (n : Nat) (p : Plan) (w : Word) :
    (branches n p).count w = if w.length = n ∧ accepts p w then 1 else 0 := by
  induction n generalizing p w with
  | zero =>
    cases p <;> cases w <;> simp [branches, accepts]
  | succ n ih =>
    cases p <;> cases w with
    | nil => simp [branches, fork_nil]
    | cons b w =>
      cases b <;> simp [branches, fork_false, fork_true, ih, accepts]

/-- Unread suffixes give two independent continuations per missing bit. -/
theorem suffix (n : Nat) : (branches n stop).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [branches, fork, List.length_append, List.length_map, ih, Nat.pow_succ]
    omega

def mass : Nat → Plan → Nat
  | _, fail => 0
  | n, stop => 2^n
  | 0, ask _ _ => 0
  | n+1, ask l r => mass n l + mass n r

theorem transcript_weight (n : Nat) (p : Plan) :
    (branches n p).length = mass n p := by
  induction n generalizing p with
  | zero => cases p <;> rfl
  | succ n ih =>
    cases p with
    | stop => exact suffix _
    | fail => rfl
    | ask l r => simp [branches, fork, ih, mass]

#print axioms multiplicity
#print axioms suffix
#print axioms transcript_weight
end CountClock
