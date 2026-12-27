import Mathlib.Data.Bool.Basic

/-! Common star domain. Represent a function modulo constants by its changes
on pairs of patterns. Only the star domain, never the entire word space,
is needed in this file. -/
namespace FourWay

variable {P Q Ω : Type*}

def diff (v : P → Bool) (p : P × P) := v p.1 ^^ v p.2

/-- The pullback of a nonconstant function still has a nonzero change. -/
theorem pull_nonzero (r : P → Q) (onto : Function.Surjective r) (v : Q → Bool)
    (nonconstant : ∃ q t, v q ≠ v t) :
    diff (v ∘ r) ≠ fun _ => false := by
  obtain ⟨q,t,h⟩ := nonconstant
  obtain ⟨i,rfl⟩ := onto q
  obtain ⟨j,rfl⟩ := onto t
  intro eq
  have e : (v (r i) ^^ v (r j)) = false := congrFun eq (i,j)
  exact h ((by decide : ∀ a b : Bool, (a ^^ b) = false → a = b) _ _ e)

def law (a b c d : Ω → Bool) (i j k l : Bool) :=
  ∀ p, ((i && a p) ^^ (j && b p)) = ((k && c p) ^^ (l && d p))

def pairs (a b c d : Ω → Bool) :=
  (a = b ∧ c = d) ∨ (a = c ∧ b = d) ∨ (a = d ∧ b = c)

private theorem linear : ∀ i j k l a b c d e f g h : Bool,
    (((i && a) ^^ (j && b)) ^^ ((k && c) ^^ (l && d))) =
    (((i && e) ^^ (j && f)) ^^ ((k && g) ^^ (l && h))) →
    ((i && (a ^^ e)) ^^ (j && (b ^^ f))) = ((k && (c ^^ g)) ^^ (l && (d ^^ h))) := by
  intro i j k l a b c d e f g h
  simp only [Bool.and_xor_distrib_left]
  generalize (i && a) = a'
  generalize (i && e) = e'
  generalize (j && b) = b'
  generalize (j && f) = f'
  generalize (k && c) = c'
  generalize (k && g) = g'
  generalize (l && d) = d'
  generalize (l && h) = h'
  revert a' e' b' f' c' g' d' h'
  decide

/-- A fixed incident parity on every attainable pattern forces the mask law. -/
theorem row_law (v w y z : P → Bool) (i j k l charge : Bool)
    (correct : ∀ p, (((i && v p) ^^ (j && w p)) ^^ ((k && y p) ^^ (l && z p))) = charge) :
    law (diff v) (diff w) (diff y) (diff z) i j k l := by
  rintro ⟨p,q⟩
  exact linear i j k l (v p) (w p) (y p) (z p) (v q) (w q) (y q) (z q)
    ((correct p).trans (correct q).symm)

private theorem bits : ∀ a b c d : Bool, (a ^^ b) = (c ^^ d) →
    ((a ^^ b) = false → a = b ∧ c = d) ∧
    (a = c → b = d) ∧ (a = d → b = c) ∧
    (a = (c ^^ d) → b = false) ∧
    ((a ^^ b) = c → d = false) ∧
    ((a ^^ b) = d → c = false) := by decide

/-- Start with four nonzero signals and a balanced full mask.
Either there is a static pairing, or *every* balanced mask is constant.
The latter condition applies also at terminals and on other rows. -/
theorem star (a b c d : Ω → Bool)
    (ha : a ≠ fun _ => false) (hb : b ≠ fun _ => false)
    (hc : c ≠ fun _ => false) (hd : d ≠ fun _ => false)
    (full : law a b c d true true true true) :
    pairs a b c d ∨ ∀ i j k l, law a b c d i j k l → i = j ∧ j = k ∧ k = l := by
  have f (p : Ω) : (a p ^^ b p) = (c p ^^ d p) := by simpa using full p
  have test (p : Ω) := bits _ _ _ _ (f p)
  have incoming (j k l : Bool) (h : law a b c d true j k l) :
      pairs a b c d ∨ (j = true ∧ k = true ∧ l = true) := by
    cases j <;> cases k <;> cases l <;> simp [law] at h
    · exact (ha (funext h)).elim
    · exact .inl (.inr (.inr ⟨funext h, funext fun p => (test p).2.2.1 (h p)⟩))
    · exact .inl (.inr (.inl ⟨funext h, funext fun p => (test p).2.1 (h p)⟩))
    · exact (hb (funext fun p => (test p).2.2.2.1 (h p))).elim
    · exact .inl (.inl ⟨funext fun p => ((test p).1 (by simp [h p])).1,
                           funext fun p => ((test p).1 (by simp [h p])).2⟩)
    · exact (hc (funext fun p => (test p).2.2.2.2.2 (h p))).elim
    · exact (hd (funext fun p => (test p).2.2.2.2.1 (h p))).elim
    · exact .inr ⟨rfl,rfl,rfl⟩
  have comp : ∀ a b c d j k l : Bool, (a ^^ b) = (c ^^ d) →
      (j && b) = ((k && c) ^^ (l && d)) →
      (a ^^ (!j && b)) = ((!k && c) ^^ (!l && d)) := by decide
  by_cases hp : pairs a b c d
  · exact .inl hp
  right
  intro i j k l h
  cases i
  · have h' : law a b c d true (!j) (!k) (!l) := by
      intro p
      simpa using comp _ _ _ _ j k l (f p) (by simpa using h p)
    have t := (incoming _ _ _ h').resolve_left hp
    simp only [Bool.not_eq_true'] at t
    simp [t.1,t.2.1,t.2.2]
  · obtain ⟨rfl,rfl,rfl⟩ := (incoming _ _ _ h).resolve_left hp
    exact ⟨rfl,rfl,rfl⟩

#print axioms pull_nonzero
#print axioms row_law
#print axioms star

end FourWay
