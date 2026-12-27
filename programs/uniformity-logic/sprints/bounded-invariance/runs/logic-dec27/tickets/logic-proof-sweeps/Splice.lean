import Std

/- Configurations include counters and an incremental output monitor.
   A transition depends on the old configuration and one proof symbol.
   O can encode either a bit or silence. Use a total extension after halt. -/
namespace SweepingSplice
variable {S B O : Type}
abbrev Tape (B : Type) := Nat → B

def legal (pos : S → Nat) (step : S → B → S × O)
    (x : Tape B) (a : Nat → S) (u : Nat → O) : Prop :=
  ∀ t, step (a t) (x (pos (a t))) = (a (t+1), u t)

def crosses (pos : S → Nat) (p : Nat) (a : Nat → S) (t : Nat) : Prop :=
  (pos (a t) ≤ p ∧ p < pos (a (t+1))) ∨
  (p < pos (a t) ∧ pos (a (t+1)) ≤ p)

def splice {T : Type} (pos : S → Nat) (p : Nat)
    (a : Nat → S) (u v : Nat → T) (t : Nat) : T :=
  if pos (a t) ≤ p then u t else v t

def join (p : Nat) (x y : Tape B) (i : Nat) := if i ≤ p then x i else y i

theorem combine {pos : S → Nat} {step : S → B → S × O} {x y : Tape B}
    {a b : Nat → S} {u v : Nat → O} {p : Nat}
    (l : legal pos step x a u) (r : legal pos step y b v)
    (init : a 0 = b 0)
    (records : ∀ t, crosses pos p a t ∨ crosses pos p b t → a (t+1) = b (t+1)) :
    legal pos step (join p x y) (splice pos p a a b) (splice pos p a u v) := by
  have side : ∀ t, pos (a t) ≤ p ↔ pos (b t) ≤ p := by
    intro t
    induction t with
    | zero => rw [init]
    | succ t ih =>
      by_cases h : crosses pos p a t ∨ crosses pos p b t
      · rw [records t h]
      · unfold crosses at h
        omega
  intro t
  have adj := side t
  by_cases f : pos (a t) ≤ p
  · have eq : splice pos p a a b (t+1) = a (t+1) := by
      unfold splice
      split
      · rfl
      · next z => exact (records t (.inl (.inl ⟨f, by omega⟩))).symm
    rw [eq]
    simpa [splice, join, f] using l t
  · have eq : splice pos p a a b (t+1) = b (t+1) := by
      unfold splice
      split
      · next z => exact records t (.inl (.inr ⟨by omega, z⟩))
      · rfl
    rw [eq]
    have g : ¬pos (b t) ≤ p := by omega
    simpa [splice, join, f, g] using r t

-- A single shared symbol also handles a long pause at the output cut.
theorem suffix {pos : S → Nat} {step : S → B → S × O} {x y : Tape B}
    {z b : Nat → S} {u v : Nat → O} {p s : Nat}
    (mix : legal pos step (join p x y) z u) (r : legal pos step y b v)
    (symbol : x p = y p) (meet : z s = b s)
    (n : Nat) (right : ∀ j, j < n → p ≤ pos (b (s+j))) :
    z (s+n) = b (s+n) ∧ ∀ j, j < n → u (s+j) = v (s+j) := by
  induction n with
  | zero => exact ⟨meet, fun j h => by omega⟩
  | succ n ih =>
    obtain ⟨before, out⟩ := ih (fun j h => right j (by omega))
    have h := mix (s+n)
    rw [before] at h
    have same : join p x y (pos (b (s+n))) = y (pos (b (s+n))) := by
      have le := right n (by omega)
      unfold join
      split
      · next he => rw [Nat.le_antisymm he le, symbol]
      · rfl
    rw [same, r (s+n)] at h
    have post := (Prod.mk.inj h.symm)
    refine ⟨post.1, fun j hj => ?_⟩
    by_cases e : j = n
    · subst j
      exact post.2
    exact out j (by omega)

#print axioms combine
#print axioms suffix
end SweepingSplice
