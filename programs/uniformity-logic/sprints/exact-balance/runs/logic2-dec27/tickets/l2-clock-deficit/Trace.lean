import Std

/-!
One tape of a supplied joint row sequence. Both interpretations keep all
reads and moves. They can differ in the symbols written. Each attempted
left exit still fails, even on the last step.
-/
namespace Trace

structure Step where
  read : Nat
  old : Nat
  new : Nat
  shift : Int

abbrev Tape := Int → Nat
abbrev Write := Step → Nat

def put (m : Tape) (pos : Int) (v : Nat) : Tape :=
  fun j => if j = pos then v else m j

def valid (write : Write) : List Step → Int → Tape → Prop
  | [], p, _ => 0 ≤ p
  | a :: tail, p, m => 0 ≤ p ∧ a.read = m p ∧
      valid write tail (p + a.shift) (put m p (write a))

-- Through zero or more stays, a movement back and the immediate next read.
theorem neighbor {write : Write} {p q : Int} {c e : Step} {tail : List Step}
    (gap : List Step) (m : Tape)
    (diff : p ≠ q) (back : q + c.shift = p)
    (stays : ∀ step ∈ gap, step.shift = 0)
    (path : valid write (gap ++ c :: e :: tail) q m) :
    e.read = m p := by
  induction gap generalizing m with
  | nil =>
    simp only [List.nil_append, valid] at path
    have h := path.2.2.2.1
    simpa only [back, put, if_neg diff] using h
  | cons a gap ih =>
    have st := stays a (by simp)
    simp only [List.cons_append, valid, st, Int.add_zero] at path
    have h := ih _ (fun step mem => stays step (List.mem_cons_of_mem _ mem)) path.2.2
    simpa only [put, if_neg diff] using h

theorem firstReturn {write : Write} {p : Int} {m : Tape} {a c e : Step}
    {gap tail : List Step} (moved : a.shift ≠ 0) (opposite : c.shift = -a.shift)
    (stays : ∀ step ∈ gap, step.shift = 0)
    (path : valid write (a :: (gap ++ c :: e :: tail)) p m) :
    e.read = write a := by
  rw [valid] at path
  have h := neighbor (p := p) gap _ (by omega) (by omega) stays path.2.2
  simpa [put] using h

-- A final move can have any displacement. There is no read after it.
def parked : List Step → Prop
  | [] => True
  | a :: tail => (tail ≠ [] → a.shift = 0) ∧ parked tail

def restricted : List Step → Prop
  | [] => True
  | a :: tail => (a.old ≠ a.new → a.shift ≠ 0 ∧ parked tail) ∧ restricted tail

theorem onlyCurrent (write : Write) (tail : List Step) (p : Int) (m m' : Tape)
    (stop : parked tail) (same : m p = m' p) :
    valid write tail p m ↔ valid write tail p m' := by
  induction tail generalizing m m' with
  | nil => rfl
  | cons a tail ih =>
    rw [parked] at stop
    rw [valid, valid, same]
    refine and_congr_right (fun _ => and_congr_right (fun _ => ?_))
    by_cases h : tail = []
    · subst tail
      rfl
    · rw [stop.1 h, Int.add_zero]
      exact ih _ _ stop.2 (by simp [put])

-- Change all designated writes simultaneously. Neither direction assumes
-- that a trace valid after the changes was valid before the changes.
theorem erase (steps : List Step) (p : Int) (m : Tape) (guard : restricted steps) :
    valid Step.old steps p m ↔ valid Step.new steps p m := by
  induction steps generalizing p m with
  | nil => rfl
  | cons a tail ih =>
    rw [restricted] at guard
    rw [valid, valid]
    refine and_congr_right (fun _ => and_congr_right (fun _ => ?_))
    refine Iff.trans ?_ (ih _ _ guard.2)
    by_cases h : a.old = a.new
    · rw [h]
    · obtain ⟨left, stop⟩ := guard.1 h
      refine onlyCurrent _ tail _ _ _ stop ?_
      have ne : p + a.shift ≠ p := by omega
      simp only [put, if_neg ne]

#print axioms firstReturn
#print axioms onlyCurrent
#print axioms erase
end Trace
