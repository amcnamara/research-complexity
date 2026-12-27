import Mathlib.Data.List.Basic

/- The visible input symbol is false for zero and true for the permanent
   marker. Each transition records its advance flag and resulting symbol.
   Only the number of remaining zeros is hidden. -/
namespace UnaryTail

abbrev Trace := List (Bool × Bool)

def visible (n : ℕ) : Bool := decide (n = 0)

def Allowed : Bool → Trace → Bool → Prop
  | b, [], e => b = e
  | b, (go, c) :: t, e =>
      (if go then b = true → c = true else b = c) ∧ Allowed c t e

def Reads (n : ℕ) (b : Bool) (t : Trace) (e : Bool) : Prop :=
  b = visible n ∧ match t with
    | [] => b = e
    | (go, c) :: more => Reads (if go then n-1 else n) c more e
termination_by t

theorem splice (p q : Trace) (b c e : Bool)
    (hp : Allowed b p c) (hq : Allowed c q e) : Allowed b (p ++ q) e := by
  induction p generalizing b with
  | nil => simpa [show b = c from hp] using hq
  | cons h t ih =>
    obtain ⟨go, d⟩ := h
    rw [List.cons_append, Allowed]
    rw [Allowed] at hp
    exact ⟨hp.1, ih d hp.2⟩

theorem erased (t : Trace) (b e : Bool) :
    Allowed b t e ↔ ∃ n, Reads n b t e := by
  induction t generalizing b with
  | nil =>
    simp only [Allowed, Reads]
    constructor
    · intro hb
      cases b
      · exact ⟨1, rfl, hb⟩
      · exact ⟨0, rfl, hb⟩
    · rintro ⟨n, _, h⟩
      exact h
  | cons h t ih =>
    obtain ⟨go, c⟩ := h
    rw [Allowed, ih c]
    constructor
    · rintro ⟨step, n, hn⟩
      cases go
      · simp only [Bool.false_eq_true, ↓reduceIte] at step
        subst b
        refine ⟨n, ?_⟩
        rw [Reads]
        exact ⟨by rw [Reads.eq_def] at hn; exact hn.1, hn⟩
      · simp only [↓reduceIte] at step
        cases b
        · refine ⟨n+1, ?_⟩
          rw [Reads]
          exact ⟨by simp [visible], by simpa using hn⟩
        · have hc : c = true := step rfl
          have hn' := hn
          rw [Reads.eq_def] at hn'
          have hzero : n = 0 := by simpa [visible, hc] using hn'.1.symm
          subst n
          refine ⟨0, ?_⟩
          rw [Reads]
          exact ⟨rfl, hn⟩
    · rintro ⟨n, hn⟩
      rw [Reads] at hn
      refine ⟨?_, _, hn.2⟩
      have hc := hn.2
      change Reads (if go then n-1 else n) c t e at hc
      rw [Reads.eq_def] at hc
      cases go
      · simpa using hn.1.trans (by simpa using hc.1.symm)
      · simp only [↓reduceIte]
        intro hb
        have hzero : n = 0 := by simpa [visible, hb] using hn.1.symm
        simpa [hzero, visible] using hc.1

theorem exact_length (accept : Bool → Trace → Bool → Prop) (r : ℕ)
    (wrong : ∀ b t e n, accept b t e → Reads n b t e → n = r) :
    (∃ b t e, accept b t e ∧ Allowed b t e) ↔
      ∃ b t e, accept b t e ∧ Reads r b t e := by
  constructor
  · rintro ⟨b, t, e, a, h⟩
    obtain ⟨n, hn⟩ := (erased _ _ _).mp h
    rw [wrong _ _ _ _ a hn] at hn
    exact ⟨b, t, e, a, hn⟩
  · rintro ⟨b, t, e, a, h⟩
    exact ⟨b, t, e, a, (erased _ _ _).mpr ⟨r, h⟩⟩

theorem promise_gap :
    Allowed false [(true,true)] true ∧ ¬ Reads 2 false [(true,true)] true := by
  simp [Allowed, Reads, visible]

#print axioms splice
#print axioms erased
#print axioms exact_length
#print axioms promise_gap
end UnaryTail
