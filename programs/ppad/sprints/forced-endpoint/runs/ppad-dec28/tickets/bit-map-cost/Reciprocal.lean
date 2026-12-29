import Std

/- Local parts of the two-stage construction in transfer.md.
   The predicate filter is Lee's Lemma 3.1. A trace need not be stored
   in full at both ends of a reciprocal pair. -/
namespace Reciprocal

def filterStep (b : Bool) (t : Bool × Bool × Bool) :=
  (b, t.1 && !t.2.2, t.2.1)

theorem guard_pair (a b : Bool) (x y : Bool × Bool × Bool) :
    (filterStep a x = y ∧ filterStep b y = x) ↔
    (a = false ∧ b = false ∧ x = (false,false,false) ∧ y = (false,false,false)) := by
  rcases x with ⟨x,u,v⟩
  rcases y with ⟨y,w,z⟩
  revert a b x u v y w z
  decide

/- On a genuine layer boundary the deeper record has at most one more
   layer. With equal depth we can also use identity for one whole update.
   Both directions must already agree with the specified primary bits. -/
structure Trace (I : Type) where
  level : I → Nat
  actual : I → Bool
  eval : (I → Bool) → I → Bool
  correct : ∀ x i, level i > 0 →
    (∀ j, level j < level i → x j = actual j) → eval x i = actual i

namespace Trace
variable {I : Type} (q : Trace I)
def Good (x : I → Bool) (d : Nat) :=
  ∀ i, q.level i ≤ d → x i = q.actual i

def Primary (x : I → Bool) :=
  ∀ i, q.level i = 0 → x i = q.actual i

def Recompute (x y : I → Bool) (d : Nat) :=
  ∀ i, 0 < q.level i → q.level i ≤ d → y i = q.eval x i

theorem both_updates {x y : I → Bool} {d e : Nat} (l : d ≤ e+1) (r : e ≤ d+1)
    (px : q.Primary x) (py : q.Primary y)
    (fw : q.Recompute x y e) (bw : q.Recompute y x d) :
    q.Good x d ∧ q.Good y e := by
  have pair : ∀ k, ∀ i, q.level i = k →
      (k ≤ d → x i = q.actual i) ∧ (k ≤ e → y i = q.actual i) := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro i h
      by_cases z : q.level i = 0
      · exact ⟨fun _ => px i z, fun _ => py i z⟩
      constructor
      · intro hd
        rw [bw i (by omega) (by omega)]
        apply q.correct _ i (by omega)
        intro j hj
        exact (ih _ (by omega : q.level j < k) j rfl).2 (by omega)
      · intro he
        rw [fw i (by omega) (by omega)]
        apply q.correct _ i (by omega)
        intro j hj
        exact (ih _ (by omega : q.level j < k) j rfl).1 (by omega)
  exact ⟨fun i => (pair _ i rfl).1, fun i => (pair _ i rfl).2⟩

theorem one_copy {x y : I → Bool} {d : Nat} (px : q.Primary x)
    (copy : ∀ i, q.level i ≤ d → y i = x i)
    (bw : q.Recompute y x d) :
    q.Good x d ∧ q.Good y d := by
  have by_time : ∀ k, ∀ j, q.level j = k → k ≤ d → x j = q.actual j := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro j hj hkd
      by_cases hz : q.level j = 0
      · exact px j hz
      rw [bw j (by omega) (by omega)]
      apply q.correct _ _ (by omega)
      intro u hu
      exact (copy u (by omega)).trans (ih _ (by omega : q.level u < k) u rfl (by omega))
  have hx : q.Good x d := fun i hi => by_time _ i rfl hi
  exact ⟨hx, fun i hi => (copy i hi).trans (hx i hi)⟩
end Trace

#print axioms guard_pair
#print axioms Trace.both_updates
#print axioms Trace.one_copy
end Reciprocal
