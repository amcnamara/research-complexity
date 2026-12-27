import Std

namespace Boundary

variable {S : Type}

-- R i is the truth-data relation of chunk i in original order.
-- w t is one boundary's decoded wire vector at scheduled cut t.
-- It is needed only from the first endpoint to the second.
def Track (w : Nat → S) (a b : Nat) (x y : S) : Prop :=
  w a = x ∧ w b = y ∧
    ∀ t, min a b ≤ t → t < max a b → w (t+1) = w t

theorem flat (w : Nat → S) (l r : Nat) (lr : l ≤ r)
    (eq : ∀ t, l ≤ t → t < r → w (t+1) = w t) : w r = w l := by
  induction r with
  | zero => rw [show l = 0 by omega]
  | succ r ih =>
    by_cases e : l = r+1
    · rw [e]
    rw [eq r (by omega) (by omega)]
    exact ih (by omega) (fun i li hi => eq i li (by omega))

theorem tied {w : Nat → S} {a b : Nat} {x y : S} (ok : Track w a b x y) :
    x = y := by
  obtain ⟨rfl, rfl, eq⟩ := ok
  by_cases h : a ≤ b
  · rw [Nat.min_eq_left h, Nat.max_eq_right h] at eq
    exact (flat w a b h eq).symm
  · have h' : b ≤ a := by omega
    rw [Nat.min_eq_right h', Nat.max_eq_left h'] at eq
    exact flat w b a h' eq

-- The cut after the earlier chunk and the cut before the later one.
def Connect (u v : Nat) (w : Nat → S) (x y : S) : Prop :=
  if u < v then Track w (u+1) v x y else Track w u (v+1) x y

theorem glue {u v : Nat} {w : Nat → S} {x y : S}
    (ok : Connect u v w x y) : x = y := by
  unfold Connect at ok
  split at ok <;> exact tied ok

def Scheduled (n : Nat) (R : Nat → S → S → Prop) (order : Nat → Nat) (s e : S) :=
  ∃ (x y : Nat → S) (w : Nat → Nat → S),
    x 0 = s ∧ y (n-1) = e ∧
    (∀ i, i < n → R i (x i) (y i)) ∧
    ∀ i, i+1 < n → Connect (order i) (order (i+1)) (w i) (y i) (x (i+1))

theorem exactOrder {n : Nat} (pos : 0 < n) (R : Nat → S → S → Prop)
    (order : Nat → Nat) (s e : S) :
    Scheduled n R order s e ↔
      ∃ z : Nat → S, z 0 = s ∧ z n = e ∧ ∀ i, i < n → R i (z i) (z (i+1)) := by
  constructor
  · rintro ⟨x,y,w,first,last,each,links⟩
    let z := fun t => if t = 0 then s else y (t-1)
    refine ⟨z, by simp [z], by simp [z, Nat.ne_of_gt pos, last], ?_⟩
    intro i hi
    have a : z i = x i := by
      cases i with
      | zero => simpa [z] using first.symm
      | succ i => simpa [z] using glue (links i hi)
    have b : z (i+1) = y i := by simp [z]
    rw [a, b]
    exact each i hi
  · rintro ⟨z,first,last,each⟩
    refine ⟨z, fun i => z (i+1), fun i _ => z (i+1), first, ?_, each, ?_⟩
    · dsimp
      rwa [show n-1+1 = n by omega]
    · intro i _
      unfold Connect
      split <;> exact ⟨rfl, rfl, fun _ _ _ => rfl⟩

-- Even a malformed representation can give a harmless fallback. Such
-- fallback is not an authenticated witness for a source output.
theorem release {X A Y : Type} (truth : X → Prop)
    (out : A → X) (valid : A → Prop) (link : A → X) (V : Y → X)
    (safe : ∀ y, truth (V y))
    (faithful : ∀ a, valid a → ¬ truth (out a) → ¬ truth (link a))
    (a : A) (y : Y) (ok : valid a) (matchText : V y = link a) :
    truth (out a) := by
  apply Classical.byContradiction
  intro bad
  apply faithful a ok bad
  rw [← matchText]
  exact safe y

#print axioms tied
#print axioms exactOrder
#print axioms release
end Boundary
