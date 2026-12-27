import Std.Tactic

/- The conditional logic of (4) and (5) in boundary.md.
   A state includes the fixed list, used masks and current spaces on one input.
   Finite-dimensional realizations, existence of lists and circuit sizes are
   separate hand arguments. A literal is a nonzero vector in a named block. -/

namespace BoundaryWindows

structure Rules (S L M : Type) where
  rank : S → Nat
  mem : S → L → Prop
  erased : S → L → Prop
  projection : S → L → Nat
  hits : S → L → M → Prop
  child : S → M → S
  outside : S → L → M → Nat
  ok : S → Prop
  kept : S → Prop
  signed : S → (L → Prop) → Prop
  mono : ∀ s n n', (∀ z, n z → n' z) → signed s n → signed s n'
  exactSigns : ∀ s, signed s (fun z => ¬mem s z) ↔ ok s
  protectedYes : ∀ s, kept s → ok s
  erasedAbsent : ∀ s z, erased s z → ¬mem s z
  projectionHit : ∀ s z, mem s z → projection s z + 1 = rank s
  projectionMiss : ∀ s z, ¬mem s z → projection s z = rank s
  protect : ∀ s z, kept s → ¬mem s z → ¬erased s z →
    ∃ j, hits s z j ∧ rank (child s j) + outside s z j = rank s ∧ kept (child s j)
  extra : ∀ s z j, hits s z j → mem s z →
    rank (child s j) + outside s z j + 1 ≤ rank s
  restricts : ∀ s j, ok (child s j) → ok s

namespace Rules

variable {S L M : Type} (F : Rules S L M)

def state : Nat → S → Nat → Prop
  | 0, s, p => p ≤ F.rank s ∧ F.signed s (fun z => p ≤ F.projection s z)
  | h + 1, s, p =>
      p ≤ F.rank s ∧ F.signed s (fun z =>
        F.erased s z ∨ ∃ j t, F.hits s z j ∧ t ≤ p ∧ t ≤ F.outside s z j ∧
          state h (F.child s j) (p - t))

theorem accepts (h : Nat) (s : S) (p : Nat)
    (eq : F.rank s = p) (yes : F.kept s) : F.state h s p := by
  induction h generalizing s p with
  | zero =>
    rw [state]
    refine ⟨by omega, F.mono s (fun z => ¬F.mem s z) _ ?_
      ((F.exactSigns s).mpr (F.protectedYes s yes))⟩
    intro z hz
    have := F.projectionMiss s z hz
    omega
  | succ h ih =>
    rw [state]
    refine ⟨by omega, F.mono s (fun z => ¬F.mem s z) _ ?_
      ((F.exactSigns s).mpr (F.protectedYes s yes))⟩
    intro z hz
    by_cases gone : F.erased s z
    · exact Or.inl gone
    obtain ⟨j, hit, loss, safe⟩ := F.protect s z yes hz gone
    exact Or.inr ⟨j, F.outside s z j, hit, by omega, Nat.le_refl _, ih _ _ (by omega) safe⟩

theorem rejects (h : Nat) (s : S) (p : Nat)
    (bound : F.rank s ≤ p + h) (no : ¬F.ok s) : ¬F.state h s p := by
  induction h generalizing s p with
  | zero =>
    rw [state]
    rintro ⟨_, signs⟩
    apply no
    apply (F.exactSigns s).mp
    refine F.mono s _ _ ?_ signs
    intro z guard present
    have := F.projectionHit s z present
    omega
  | succ h ih =>
    rw [state]
    rintro ⟨_, signs⟩
    apply no
    apply (F.exactSigns s).mp
    refine F.mono s _ _ ?_ signs
    intro z signal present
    rcases signal with gone | ⟨j, t, hit, htp, guard, ans⟩
    · exact F.erasedAbsent s z gone present
    have := F.extra s z j hit present
    exact ih (F.child s j) (p - t) (by omega) (fun v => no (F.restricts s j v)) ans

/-- The same weight is split into rank and residual at every root.
    A single good root on each yes input suffices. -/
theorem window {D : Type} (roots : D → S)
    (truth : Prop) (a g weight residual capacity : Nat)
    (band : a ≤ weight ∧ weight ≤ a + g)
    (charge : ∀ i, F.rank (roots i) + residual = weight)
    (fits : ∀ i, F.rank (roots i) ≤ capacity)
    (faithful : ∀ i, F.ok (roots i) → truth)
    (covered : truth → ∃ i, F.kept (roots i)) :
    (∃ i p, p ≤ capacity ∧ a ≤ residual + p ∧ F.state g (roots i) p) ↔ truth := by
  constructor
  · rintro ⟨i, p, _, guard, ans⟩
    by_cases result : truth
    · exact result
    have := charge i
    exact False.elim (F.rejects _ _ _ (by omega)
      (fun v => result (faithful i v)) ans)
  · intro result
    obtain ⟨i, hi⟩ := covered result
    have := charge i
    exact ⟨i, _, fits i, by omega, F.accepts g _ _ rfl hi⟩

end Rules

/-- A tight monotone guard for a hyperplane and a strict guard at the top
    force a monotone restriction to have equal dimensions on both. -/
theorem sameDimension (b small big a c : Nat)
    (mono : small ≤ big) (guard : a ≤ c)
    (tight : a + small + 1 = b) (strict : c + big + 1 ≤ b) :
    small = big := by omega

/-- A signal cannot be independent of a row bit when erasing it puts an
    accepted word below a word it must reject. The dual uses reverse order. -/
theorem pivotal {X : Type} (le : X → X → Prop) (signal : X → Prop) (clear : X → X)
    (x y : X) (mono : ∀ a b, le a b → signal a → signal b)
    (step : le (clear x) y) (hx : signal x) (hy : ¬signal y) :
    ¬(∀ w, signal w ↔ signal (clear w)) :=
  fun ignores => hy (mono _ _ step ((ignores x).mp hx))

#print axioms Rules.window
#print axioms sameDimension
#print axioms pivotal

end BoundaryWindows
