import Std

namespace Retirement

/- A segment starts just after the edit at x. It ends before the
   next retirement or at halt. Returning to x itself is permitted. -/
structure Segment where
  x : Int
  path : List Int
  floor : ∀ y ∈ path, x ≤ y

def ordered (a b : Segment) := a.x < b.x

def crossesLeft (x : Int) : List Int → Prop
  | a :: b :: rest =>
    ((a < x ∧ x ≤ b) ∨ (b < x ∧ x ≤ a)) ∨ crossesLeft x (b :: rest)
  | _ => False

private theorem none (x : Int) (xs : List Int) (h : ∀ y ∈ xs, x ≤ y) :
    ¬ crossesLeft x xs := by
  induction xs with
  | nil => simp [crossesLeft]
  | cons a xs ih =>
    cases xs with
    | nil => simp [crossesLeft]
    | cons b ys =>
      have ha := h a (by simp)
      have hb := h b (by simp)
      have tail := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
      rw [crossesLeft]
      rintro (bad | later)
      · omega
      · exact tail later

/-- The editing transition is excluded. No crossing in a later segment
    or at a join can invalidate the charge at this edit. -/
theorem noFuture (s : Segment) (tail : List Segment)
    (increasing : (s :: tail).Pairwise ordered) :
    ¬ crossesLeft s.x ((s :: tail).flatMap Segment.path) := by
  apply none
  intro y mem
  obtain ⟨t, ht, hit⟩ := List.mem_flatMap.mp mem
  rcases List.mem_cons.mp ht with eq | later
  · subst t
    exact s.floor y hit
  · have le : s.x < t.x := (List.pairwise_cons.mp increasing).1 t later
    exact Int.le_trans (Int.le_of_lt le) (t.floor y hit)

/- Signed tape positions are represented by physical offset and track. -/
def place (x : Int) := (x.natAbs, decide (x < 0))

theorem distinct (x y : Int) : place x = place y ↔ x = y := by
  constructor
  · intro eq
    simp [place] at eq
    omega
  · intro h
    rw [h]

theorem step (x y : Int) (unit : (x-y).natAbs ≤ 1) :
    ((place x).1 = (place y).1 ↔ x = y) ∧
    ((place x).1 ≤ (place y).1 + 1) ∧ ((place y).1 ≤ (place x).1 + 1) := by
  simp only [place]
  omega

variable {A : Type}
abbrev Fold (A : Type) := Nat × Bool → A

def put {X : Type} [DecidableEq X] (t : X → A) (x : X) (a : A) :=
  fun y => if y = x then a else t y

theorem readAfterWrite (t : Int → A) (f : Fold A)
    (rep : ∀ x, f (place x) = t x) (x : Int) (a : A) :
    ∀ y, put f (place x) a (place y) = put t x a y := by
  intro y
  simp [put, distinct, rep]

/-- A finite update route with arbitrary stays has the same movement
    count after folding. -/
def moves {X : Type} [DecidableEq X] : List X → Nat
  | a :: b :: rest => (if a = b then 0 else 1) + moves (b :: rest)
  | _ => 0

def localPath : List Int → Prop
  | x :: y :: rest => (x-y).natAbs ≤ 1 ∧ localPath (y :: rest)
  | _ => True

theorem sameMoves (walk : List Int)
    (path : localPath walk) :
    moves (walk.map (fun x => (place x).1)) = moves walk := by
  induction walk with
  | nil => simp [moves]
  | cons x xs ih =>
    cases xs with
    | nil => simp [moves]
    | cons y ys =>
      rw [localPath] at path
      obtain ⟨unit, rest⟩ := path
      rw [List.map_cons, List.map_cons, moves, moves]
      simp only [(step x y unit).1]
      exact congrArg (fun z => (if x = y then 0 else 1) + z) (ih rest)

/-- An explicit finite absorption bound. The large alternative is
    normalized as J ≤ a * max YES NO. -/
theorem absorb (J a C K B P T Y R : Nat)
    (disj : J ≤ a * max Y R) (small : a * Y < J)
    (simulation : R ≤ C * (K * (B+P)) + T)
    (overhead : 2 * (a * (C * (K * B))) ≤ J) :
    J ≤ 2 * (a * (C * (K * P) + T)) := by
  have no : J ≤ a * R := by
    by_cases h : R ≤ Y
    · rw [Nat.max_eq_left h] at disj
      omega
    · rw [Nat.max_eq_right (by omega)] at disj
      exact disj
  have combined := Nat.le_trans no (Nat.mul_le_mul_left a simulation)
  simp only [Nat.mul_add] at combined ⊢
  omega

#print axioms noFuture
#print axioms distinct
#print axioms step
#print axioms readAfterWrite
#print axioms sameMoves
#print axioms absorb
end Retirement
