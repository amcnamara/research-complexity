import Std

namespace SimpleWalk

/-- Emit the changes after seeing the first old vertex. -/
def changes (x : Nat) : List Nat → List Nat
  | [] => []
  | y :: ys => if x = y then changes y ys else y :: changes y ys

theorem skip (n x : Nat) (ys : List Nat) :
    changes x (List.replicate n x ++ ys) = changes x ys := by
  induction n with
  | zero => simp
  | succ n ih => simp [List.replicate_succ, changes, ih]

def crossing (last : Bool) := if last then 2 else 4
def charge (last : Bool) := if last then 1 else 0

/-- Local projection after dropping the departure port. All internal
    track vertices have the smaller endpoint's label. The turn contributes
    another four copies of the arrival label. -/
def word (x y : Nat) (last rev : Bool) :=
  List.replicate (crossing last - 1) (if rev then y else x) ++ List.replicate 5 y

theorem advance {x y : Nat} (diff : x ≠ y) (last rev : Bool) (rest : List Nat) :
    changes x (word x y last rev ++ rest) = y :: changes y rest := by
  cases rev
  · simp only [word, Bool.false_eq_true, if_false, List.append_assoc, skip]
    rw [show 5 = 4+1 from rfl, List.replicate_succ, List.cons_append, changes, if_neg diff, skip]
  · cases last <;> simp [word, crossing, List.replicate_succ, changes, diff]

/-- Each list is half-open on the left, including the following turn.
    For a closed route the initial departure thus occurs at the very end.
    Freshness is imposed on a single piece against the subsequent pieces. -/
inductive Route (p : Nat → Nat) : Nat → List Nat → List Nat → Nat → Prop where
  | stop (x : Nat) : Route p x [] [] 0
  | step {x y e : Nat} {ys piece rest : List Nat} (last rev : Bool)
      (diff : x ≠ y)
      (labels : piece.map p = word x y last rev)
      (one : piece.Nodup)
      (apart : ∀ a, a ∈ piece → ∀ b, b ∈ rest → a ≠ b)
      (tail : Route p y ys rest e) :
      Route p x (y :: ys) (piece ++ rest) (charge last + e)

theorem decoded {p : Nat → Nat} {x e : Nat} {ys walk : List Nat}
    (h : Route p x ys walk e) :
    walk.Nodup ∧ changes x (walk.map p) = ys ∧ walk.length + 2*e = 8*ys.length := by
  induction h with
  | stop x => simp [changes]
  | @step x y e ys piece rest last rev diff labels one apart tail ih =>
    refine ⟨?_, ?_, ?_⟩
    · exact List.pairwise_append.mpr ⟨one, ih.1, apart⟩
    · rw [List.map_append, labels, advance diff, ih.2.1]
    · have size := congrArg List.length labels
      simp only [List.length_map, word, List.length_append, List.length_replicate] at size
      simp only [List.length_cons, List.length_append]
      cases last <;> simp [crossing, charge] at size ⊢ <;> omega

#print axioms skip
#print axioms advance
#print axioms decoded

end SimpleWalk
