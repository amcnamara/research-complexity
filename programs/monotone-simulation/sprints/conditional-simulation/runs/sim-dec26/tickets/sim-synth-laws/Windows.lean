import Std

/- Local-to-global implications on an ordered sequence of domains.
   The tests here are abstract. Gate costs are accounted for separately. -/
namespace LawWindows

variable {X : Type} {m : Nat}
abbrev Family (X : Type) := Nat → X → Prop

structure Chain (m : Nat) (D C : Family X) : Prop where
  start : ∀ x, C 0 x
  stop : ∀ x, ¬ C m x
  step : ∀ i, i < m → ∀ x, D i x → C i x → C (i+1) x

def merge (j : Nat) (A B : Family X) : Family X :=
  fun i x => if i ≤ j then A i x ∧ B i x else A i x ∨ B i x

theorem splitAt {D L R A B : Family X} {j : Nat} (hj : j < m)
    (left : Chain m L A) (right : Chain m R B)
    (shared : ∀ i, i < m → i ≠ j → ∀ x, D i x → L i x ∧ R i x)
    (cover : ∀ x, D j x → L j x ∨ R j x) : Chain m D (merge j A B) := by
  constructor
  · intro x
    simpa [merge] using And.intro (left.start x) (right.start x)
  · intro x
    simp [merge, Nat.not_le.mpr hj, left.stop x, right.stop x]
  · intro i hi x hx h
    by_cases e : i = j
    · subst i
      simp [merge, show ¬ j+1 ≤ j by omega] at h ⊢
      rcases cover x hx with a | b
      · exact .inl (left.step j hj x a h.1)
      · exact .inr (right.step j hj x b h.2)
    obtain ⟨a, b⟩ := shared i hi e x hx
    by_cases ij : i < j
    · simp [merge, Nat.le_of_lt ij, show i+1 ≤ j by omega] at h ⊢
      exact ⟨left.step i hi x a h.1, right.step i hi x b h.2⟩
    · have lo : j < i := by omega
      simp [merge, Nat.not_le.mpr lo, show ¬ i+1 ≤ j by omega] at h ⊢
      exact h.imp (left.step i hi x a) (right.step i hi x b)

/-- Number of retained positions in the first i slots is p i.
    Repeat the very same test on both sides of each omitted position. -/
theorem reinsert {D E C : Family X} {r : Nat} (ok : Chain r E C) (p : Nat → Nat)
    (first : p 0 = 0) (last : p m = r)
    (step : ∀ i, i < m → p (i+1) = p i ∨
        (p i < r ∧ p (i+1) = p i + 1 ∧ ∀ x, D i x → E (p i) x)) :
    Chain m D (fun i => C (p i)) := by
  constructor
  · simpa [first] using ok.start
  · simpa [last] using ok.stop
  · intro i hi x h
    rcases step i hi with e | ⟨hr, e, sub⟩
    · rw [e]
      exact fun a => a
    · rw [e]
      exact ok.step (p i) hr x (sub x h)

def upto (C : Family X) (x : X) (i : Nat) : Prop :=
  ∀ j, j ≤ i → C j x

private theorem lastTrue (C : Family X) (x : X) (start : C 0 x) (stop : ¬ C m x) :
    ∃ j < m, upto C x j ∧ ¬ C (j+1) x := by
  classical
  have helper (a : Nat) (h0 : ¬ upto C x a) :
      ∃ j < a, upto C x j ∧ ¬ C (j+1) x := by
    induction a with
    | zero => exact (h0 (by simpa [upto] using start)).elim
    | succ a rec =>
      by_cases ha : upto C x a
      · refine ⟨a, by omega, ha, fun yes => h0 ?_⟩
        intro k hk
        by_cases eq : k = a+1
        · rwa [eq]
        · exact ha k (by omega)
      obtain ⟨j, lt, rest⟩ := rec ha
      exact ⟨j, by omega, rest⟩
  exact helper m (fun p => stop (p m (by omega)))

theorem recover {K : Nat} (f : X → Bool) (C : Family X)
    (H : Chain (2*K) (fun i x => (f x).toNat ≠ i % 2) C) (x : X) :
    ∃ r < K, ∀ i, upto C x i ↔ i ≤ 2*r + (f x).toNat := by
  obtain ⟨j, hj, before, after⟩ := lastTrue C x (H.start x) (H.stop x)
  have par : (f x).toNat = j % 2 := by
    apply Classical.byContradiction
    intro neq
    exact after (H.step j hj x neq (before j (by omega)))
  refine ⟨j/2, by omega, fun i => ⟨fun h => ?_, fun h k hk => before k (by omega)⟩⟩
  by_cases p : j < i
  · exact (after (h (j+1) (by omega))).elim
  · omega

#print axioms splitAt
#print axioms reinsert
#print axioms recover
end LawWindows
