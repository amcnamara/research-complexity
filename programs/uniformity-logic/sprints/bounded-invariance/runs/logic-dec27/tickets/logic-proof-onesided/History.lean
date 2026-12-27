import Std

/- A pair at time i has old and new copies. Local steps need not be
   consistent across different pairs. -/
namespace PairedHistory

variable {Row : Type}

def run (f : Row → Row) (x : Row) : Nat → Row
  | 0 => x
  | t+1 => f (run f x t)

def lawful (f : Row → Row) (x : Row) (n : Nat) (a b : Nat → Row) : Prop :=
  a 0 = x ∧ ∀ i, i ≤ n → b i = f (a i)

def linked (n : Nat) (a b : Nat → Row) : Prop := ∀ i, i < n → b i = a (i+1)

def canonical (f : Row → Row) (x : Row) (n : Nat) (a b : Nat → Row) : Prop :=
  ∀ i, i ≤ n → a i = run f x i ∧ b i = run f x (i+1)

theorem links {f : Row → Row} {x : Row} {n : Nat} {a b : Nat → Row} :
    lawful f x n a b ∧ linked n a b ↔ canonical f x n a b := by
  constructor
  · rintro ⟨⟨init, step⟩, edge⟩ i hi
    have first : a i = run f x i := by
      induction i with
      | zero => exact init
      | succ i ih =>
        rw [← edge i hi, step i (by omega), ih (by omega), run]
    exact ⟨first, by rw [step i hi, first, run]⟩
  · intro h
    refine ⟨⟨(h 0 (by omega)).1, fun i hi => ?_⟩, fun i hi => ?_⟩
    · rw [(h i hi).1, (h i hi).2, run]
    exact (h i (by omega)).2.trans (h (i+1) hi).1.symm

theorem reflection (f : Row → Row) (x : Row) (n : Nat) (a b : Nat → Row)
    (refutable : Row → Prop) :
    (¬ (¬lawful f x n a b ∨ ¬linked n a b ∨ refutable (b n))) ↔
    canonical f x n a b ∧ ¬refutable (run f x (n+1)) := by
  constructor
  · intro h
    have l : lawful f x n a b := Classical.byContradiction (fun v => h (.inl v))
    have r : linked n a b := Classical.byContradiction (fun v => h (.inr (.inl v)))
    have c := links.mp ⟨l, r⟩
    refine ⟨c, fun e => h (.inr (.inr ?_))⟩
    rwa [(c n (by omega)).2]
  · rintro ⟨c, good⟩ (bad | bad | bad)
    · exact bad (links.mpr c).1
    · exact bad (links.mpr c).2
    · rw [(c n (by omega)).2] at bad
      exact good bad

-- Independent of competitor soundness, release requires an authenticated link.
theorem release {Proof Formula : Type} (truth : Formula → Prop)
    (old aux default : Formula) (v : Proof → Formula) (y : Proof)
    (safe : ∀ p, truth (v p)) (fallback : truth default)
    (checked : Prop) (link : checked → ¬truth old → ¬truth aux)
    [Decidable (checked ∧ v y = aux)] :
    truth (if checked ∧ v y = aux then old else default) := by
  split
  · next h =>
      apply Classical.byContradiction
      intro bad
      exact link h.1 bad (h.2 ▸ safe y)
  · exact fallback

#print axioms links
#print axioms reflection
#print axioms release
end PairedHistory
