import Std

/- Compare two runs whose key ranks differ by one adjacent transposition.
   Only the two affected ranks must be unique. Comparators may be in
   either direction and ties use a fixed choice per comparator. -/
namespace Switches

variable {I : Type} [DecidableEq I]

structure Comparator (I : Type) where
  lo : I
  hi : I
  tie : Bool

def exchange (i j x : I) : I := if x = i then j else if x = j then i else x

theorem involutive (i j x : I) : exchange i j (exchange i j x) = x := by
  by_cases hij : i = j
  · subst j
    by_cases h : x = i <;> simp [exchange, h]
  by_cases h : x = i
  · subst x
    simp [exchange, Ne.symm hij]
  by_cases k : x = j
  · subst x
    simp [exchange, h]
  simp [exchange, h, k]

def adj (r x : Nat) : Nat :=
  if x = r then r+1 else if x = r+1 then r else x

def pick (a b : Nat) (tie : Bool) : Bool := if b < a then true else if a = b then tie else false

theorem meeting {a b r : Nat} {t : Bool}
    (h : pick (adj r a) (adj r b) t ≠ pick a b t) :
    (a = r ∧ b = r+1) ∨ (a = r+1 ∧ b = r) := by
  apply Classical.byContradiction
  intro hn
  have lt : adj r b < adj r a ↔ b < a := by
    unfold adj
    repeat' split
    all_goals omega
  have eq : adj r a = adj r b ↔ a = b := by
    unfold adj
    repeat' split
    all_goals omega
  exact h (by simp only [pick, lt, eq])

def flag (c : Comparator I) (f : I → Nat) := pick (f c.lo) (f c.hi) c.tie

def step (c : Comparator I) (f : I → Nat) : I → Nat :=
  fun x => f (if flag c f then exchange c.lo c.hi x else x)

def UniquePair (r : Nat) (f : I → Nat) :=
  ∀ i j, (f i = r ∨ f i = r+1) → f i = f j → i = j

theorem remains {r : Nat} {f : I → Nat} (u : UniquePair r f) (c : Comparator I) :
    UniquePair r (step c f) := by
  cases h : flag c f with
  | false => simpa [UniquePair, step, h] using u
  | true =>
    intro i j hi he
    simp only [step, h, if_true] at hi he
    have heq := u _ _ hi he
    simpa only [involutive] using congrArg (exchange c.lo c.hi) heq

theorem coalesce {r : Nat} {f : I → Nat} {c : Comparator I} (u : UniquePair r f)
    (h : flag c (adj r ∘ f) ≠ flag c f) : step c (adj r ∘ f) = step c f := by
  have meet : (f c.lo = r ∧ f c.hi = r+1) ∨ (f c.lo = r+1 ∧ f c.hi = r) :=
    meeting (t := c.tie) h
  have different : c.lo ≠ c.hi := by
    intro bad
    rw [bad] at meet
    omega
  have same (x : I) : (adj r ∘ f) x = f (exchange c.lo c.hi x) := by
    by_cases hlo : x = c.lo
    · subst x
      rcases meet with ⟨a,b⟩|⟨a,b⟩ <;> simp [exchange, adj, a, b]
    by_cases hhi : x = c.hi
    · subst x
      rcases meet with ⟨a,b⟩|⟨a,b⟩ <;> simp [exchange, adj, a, b, Ne.symm different]
    have away : ¬(f x = r ∨ f x = r+1) := by
      intro hx
      have alt : f x = f c.lo ∨ f x = f c.hi := by omega
      exact alt.elim (fun e => hlo (u _ _ hx e)) (fun e => hhi (u _ _ hx e))
    simp [exchange, hlo, hhi, adj, not_or.mp away]
  funext x
  unfold step
  cases a : flag c (adj r ∘ f) <;> cases b : flag c f <;>
    simp [a, b] at h
  · exact same x
  · simpa only [involutive] using same (exchange c.lo c.hi x)

def changes : List (Comparator I) → (I → Nat) → (I → Nat) → Nat
  | [], _, _ => 0
  | c :: cs, a, b =>
    (if flag c a = flag c b then 0 else 1) + changes cs (step c a) (step c b)

theorem identical (cs : List (Comparator I)) (f : I → Nat) : changes cs f f = 0 := by
  induction cs generalizing f with
  | nil => rfl
  | cons c cs ih => simp [changes, ih]

theorem at_most_one (cs : List (Comparator I)) {r : Nat} {f : I → Nat}
    (u : UniquePair r f) : changes cs (adj r ∘ f) f ≤ 1 := by
  induction cs generalizing f with
  | nil => exact Nat.zero_le _
  | cons c cs ih =>
    by_cases h : flag c (adj r ∘ f) = flag c f
    · have eq : step c (adj r ∘ f) = adj r ∘ step c f := by
        funext x
        simp only [step, h, Function.comp_apply]
      simpa only [changes, if_pos h, Nat.zero_add, eq] using ih (remains u c)
    · simp only [changes, if_neg h, coalesce u h, identical, Nat.add_zero, Nat.le_refl]

#print axioms meeting
#print axioms coalesce
#print axioms at_most_one
end Switches
