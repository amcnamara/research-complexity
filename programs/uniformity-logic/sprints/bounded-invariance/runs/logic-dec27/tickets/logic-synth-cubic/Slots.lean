import Std

/- A state includes its remaining *real* step budget. The relations incorporate
   the reading symbol and local legality, including work and end checks. -/
namespace Forward

structure Model (A S : Type) where
  accept : S → Prop
  step : A → S → Bool → S → Prop -- true consumes this position
  fuel : S → Nat
  drops : ∀ {a s b t}, step a s b t → fuel t < fuel s

variable {A S : Type} (m : Model A S)

inductive Run : List A → S → Prop
  | halt {s w} : m.accept s → Run w s
  | stay {s t a w} : m.step a s false t → Run (a::w) t → Run (a::w) s
  | move {s t a w} : m.step a s true t → Run w t → Run (a::w) s

-- A completed exit waits through unused slots. An actual halt needs no
-- future position. n counts remaining slots at just the current position.
def block (a : A) (next : S → Prop) : Nat → S → Prop
  | 0, s => m.accept s
  | n+1, s => m.accept s ∨ (∃ t, m.step a s false t ∧ block a next n t)
                           ∨ (∃ t, m.step a s true t ∧ next t)

def packed (q : Nat) : List A → S → Prop
  | [], s => m.accept s
  | a::w, s => block m a (packed q w) q s

theorem eraseWait {a : A} {w : List A} {next : S → Prop}
    (hn : ∀ t, next t → Run m w t) (n : Nat) (s : S)
    (h : block m a next n s) : Run m (a::w) s := by
  induction n generalizing s with
  | zero => exact .halt h
  | succ n ih =>
    rcases h with h | ⟨t, h, ht⟩ | ⟨t, h, ht⟩
    · exact .halt h
    · exact .stay h (ih t ht)
    · exact .move h (hn t ht)

theorem unpack (q : Nat) (w : List A) (s : S) (h : packed m q w s) : Run m w s := by
  induction w generalizing s with
  | nil => exact .halt h
  | cons a w ih => exact eraseWait m ih q s h

def rest (q n : Nat) : List A → S → Prop
  | [], s => m.accept s
  | a::w, s => block m a (packed m q w) n s

theorem pack (q : Nat) {w : List A} {s : S} (h : Run m w s)
    (n : Nat) (hs : m.fuel s ≤ n) (hn : n ≤ q) : rest m q n w s := by
  induction h generalizing n with
  | @halt s w ha =>
    cases w with
    | nil => exact ha
    | cons a w =>
      cases n with
      | zero => exact ha
      | succ => exact Or.inl ha
  | @stay s t a w tr _ ih =>
    have ht := m.drops tr
    cases n with
    | zero => omega
    | succ n => exact Or.inr (Or.inl ⟨t, tr, ih n (by omega) (by omega)⟩)
  | @move s t a w tr _ ih =>
    have ht := m.drops tr
    cases n with
    | zero => omega
    | succ n =>
      have hq : packed m q w t := by
        have hw := ih q (by omega) (by omega)
        cases w <;> exact hw
      exact Or.inr (Or.inr ⟨t, tr, hq⟩)

theorem fixedSlots (q : Nat) (w : List A) (s : S) (h : m.fuel s ≤ q) :
    Run m w s ↔ packed m q w s := by
  constructor
  · intro he
    have hw := pack m q he q h (by omega)
    cases w <;> exact hw
  · exact unpack m q w s

#print axioms fixedSlots
end Forward
