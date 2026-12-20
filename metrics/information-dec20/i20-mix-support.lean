/- A row lying in all four-column supports of a recursively closed table
   has to be an original row. No cardinality or linearity assumption. -/
namespace CopySupport

def Cube : Nat → Type
  | 0 => Unit
  | n+1 => Bool × Cube n

variable {A : Type}

def liftCol {n : Nat} (f : Cube n → A) : Cube (n+1) → A :=
  fun r => f (Prod.snd (α := Bool) r)

def half {n : Nat} (b : Bool) (f : Cube (n+1) → A) : Cube n → A :=
  fun r => f (b, r)

def closed : (n : Nat) → ((Cube n → A) → Prop) → Prop
  | 0, _ => True
  | n+1, P =>
    (∀ f, P f → ∀ b, P (liftCol (n := n) (half b f))) ∧
    closed n (fun g => P (liftCol g))

def localFour {n : Nat} (P : (Cube n → A) → Prop) (y : (Cube n → A) → A) :=
  ∀ f g h k, P f → P g → P h → P k →
    ∃ r, y f = f r ∧ y g = g r ∧ y h = h r ∧ y k = k r

theorem globalRow (n : Nat) (P : (Cube n → A) → Prop) (y : (Cube n → A) → A)
    (hc : closed n P) (hy : localFour P y) :
    ∃ r, ∀ f, P f → y f = f r := by
  induction n with
  | zero =>
    refine ⟨(), fun f hf => ?_⟩
    obtain ⟨r, h, _⟩ := hy f f f f hf hf hf hf
    cases r
    exact h
  | succ n ih =>
    rw [closed] at hc
    let D := fun (b : Bool) (f : Cube (n+1) → A) => liftCol (n := n) (half b f)
    have side : ∃ b, ∀ f, P f → y f = y (D b f) := by
      by_cases l : ∀ f, P f → y f = y (D false f)
      · exact ⟨false, l⟩
      · refine ⟨true, fun g hg => ?_⟩
        apply Classical.byContradiction
        intro bad
        apply l
        intro f hf
        obtain ⟨r, h1, h2, h3, h4⟩ := hy f (D false f) g (D true g)
          hf (hc.1 f hf false) hg (hc.1 g hg true)
        obtain ⟨b, u⟩ := r
        cases b
        · exact h1.trans h2.symm
        · exact (bad (h3.trans h4.symm)).elim
    have proj : localFour (n := n) (fun g => P (liftCol g)) (fun g => y (liftCol g)) := by
      intro f g h k hf hg hh hk
      obtain ⟨r, hs⟩ := hy (liftCol f) (liftCol g) (liftCol h) (liftCol k) hf hg hh hk
      exact ⟨Prod.snd (α := Bool) r, hs⟩
    obtain ⟨u, hu⟩ := ih _ _ hc.2 proj
    obtain ⟨b, hb⟩ := side
    refine ⟨(b,u), fun f hf => ?_⟩
    exact (hb f hf).trans (hu (half b f) (hc.1 f hf b))

#print axioms globalRow
end CopySupport
