import Std

/-!
Logical core of (4), (6)–(8). Cut an unfolded proof at occurrences of V.
The validity predicate retains which proofs are legal for the producer.
The two table invariants in proof.md and the translation from circuits
to this cut representation are external premises.
-/

namespace Exterior

abbrev Word (I : Type) := I → Prop
variable {I P Q : Type}

def sub (x y : Word I) := ∀ i, x i → y i
def join (x y : Word I) : Word I := fun i => x i ∨ y i

inductive Tree (I P : Type) where
  | raw (s : Word I)
  | port (p : P)
  | node (l r : Tree I P)

namespace Tree

def support (a : P → Word I) : Tree I P → Word I
  | raw s => s
  | port p => a p
  | node l r => join (l.support a) (r.support a)

def relabel (f : P → Q) : Tree I P → Tree I Q
  | raw s => raw s
  | port p => port (f p)
  | node l r => node (l.relabel f) (r.relabel f)

def avoids (K : P → Prop) : Tree I P → Prop
  | raw _ => True
  | port p => ¬K p
  | node l r => l.avoids K ∧ r.avoids K

def marked : Tree I (Option P) → Prop
  | raw _ => False
  | port p => p = none
  | node l r => l.marked ∨ r.marked

def outside (a : P → Word I) (u : Tree I (Option P)) : Word I :=
  u.support (fun o => match o with
    | none => fun _ => False
    | some p => a p)

def fill (p : P) (u : Tree I (Option P)) := u.relabel (fun o => o.getD p)

theorem fill_at (a : P → Word I) (p : P) (u : Tree I (Option P)) (i : I) :
    (u.fill p).support a i ↔ u.outside a i ∨ (u.marked ∧ a p i) := by
  induction u with
  | raw s => simp [fill, relabel, support, outside, marked]
  | port o => cases o <;> simp [fill, relabel, support, outside, marked]
  | node l r il ir =>
    change ((l.fill p).support a i ∨ (r.fill p).support a i) ↔
      (l.outside a i ∨ r.outside a i) ∨ (l.marked ∨ r.marked) ∧ a p i
    rw [il, ir]
    constructor
    · rintro ((x | ⟨m, v⟩) | (y | ⟨m, v⟩))
      · exact .inl (.inl x)
      · exact .inr ⟨.inl m, v⟩
      · exact .inl (.inr y)
      · exact .inr ⟨.inr m, v⟩
    · rintro ((x | y) | ⟨m | m, v⟩)
      · exact .inl (.inl x)
      · exact .inr (.inl y)
      · exact .inl (.inr ⟨m, v⟩)
      · exact .inr (.inr ⟨m, v⟩)

theorem exact_fill (a : P → Word I) (p : P) (u : Tree I (Option P)) (used : u.marked) :
    (u.fill p).support a = join (a p) (u.outside a) := by
  funext i
  exact propext (by simp [fill_at, used, join, or_comm])

theorem synchronized (a : P → Word I) (K : P → Prop) (d : Word I) (p : P)
    (bad : ¬K p) (le : sub (a p) d) (t : Tree I P) (en : sub (t.support a) d) :
    sub ((t.relabel (fun _ => p)).support a) d ∧
    (t.relabel (fun _ => p)).avoids K := by
  induction t with
  | raw _ => exact ⟨en, trivial⟩
  | port _ => exact ⟨le, bad⟩
  | node l r il ir =>
    obtain ⟨sl, al⟩ := il (fun i h => en i (.inl h))
    obtain ⟨sr, ar⟩ := ir (fun i h => en i (.inr h))
    refine ⟨?_, al, ar⟩
    intro i h
    exact Or.elim h (sl i) (sr i)

end Tree

variable (a : P → Word I) (valid : Tree I P → Prop)
variable (G C : Word I → Prop) (T : Word I)

def K (p : P) := ¬G (join T (a p))

def guard (x y : Word I) := G (join x y) ∨ (G (join T x) ∧ C (join x y))

-- When every occurrence of V is replaced, even the unmarked ones change.
theorem saturate
    (closed : ∀ t, valid t → ∀ p, valid (t.relabel (fun _ => p)))
    (complete : ∀ d t, valid t → sub (t.support a) d →
      ¬G (t.support a) → t.avoids (K a G T) → C d)
    (mono : ∀ x y, sub x y → G x → G y)
    (d : Word I) (low : ¬G d) (p : P) (bad : ¬K a G T p)
    (enabled : sub (a p) d) (t : Tree I P) (ok : valid t) (ready : sub (t.support a) d) :
    C d := by
  obtain ⟨en, avoid⟩ := Tree.synchronized a _ d p bad enabled t ready
  exact complete d _ (closed t ok p) en (fun h => low (mono _ _ en h)) avoid

theorem proof_guard
    (closed : ∀ t, valid t → ∀ p, valid (t.relabel (fun _ => p)))
    (complete : ∀ d t, valid t → sub (t.support a) d →
      ¬G (t.support a) → t.avoids (K a G T) → C d)
    (mono : ∀ x y, sub x y → G x → G y)
    (u : Tree I (Option P)) (used : u.marked)
    (legal : ∀ p, valid (u.fill p))
    (sound : ∀ p, K a G T p → ¬G ((u.fill p).support a))
    (p : P) : ¬guard G C T (a p) (u.outside a) ↔ K a G T p := by
  have eq := u.exact_fill a p used
  constructor
  · intro hg bad
    have low : ¬G (join (a p) (u.outside a)) := fun h => hg (.inl h)
    have ready : sub ((u.fill p).support a) (join (a p) (u.outside a)) := by
      rw [eq]
      exact fun _ h => h
    have c := saturate a valid G C T closed complete mono _ low p
      (fun h => h bad) (fun _ h => .inl h) _ (legal p) ready
    exact hg (.inr ⟨bad, c⟩)
  · intro good
    have lo := sound p good
    rw [eq] at lo
    exact fun h => h.elim lo (fun e => good e.1)

theorem word_guard (D f : Word I → Prop) (x y : Word I)
    [Decidable (G (join x y))] [Decidable (C (join x y))]
    (ready : D (join x y))
    (low : ∀ d, ¬G d → D d → f d)
    (high : ∀ d, G d → (C d ↔ f d)) :
    C (join x y) ∨ ¬guard G C T x y ↔ f (join x y) := by
  by_cases h : G (join x y)
  · exact ⟨fun e => e.elim (high _ h).mp (fun n => False.elim (n (.inl h))),
      fun v => .inl ((high _ h).mpr v)⟩
  · have goal := low _ h ready
    constructor
    · exact fun _ => goal
    · intro _
      by_cases k : C (join x y)
      · exact .inl k
      · exact .inr (fun e => e.elim h (fun w => k w.2))

#print axioms Tree.exact_fill
#print axioms Tree.synchronized
#print axioms saturate
#print axioms proof_guard
#print axioms word_guard

end Exterior
