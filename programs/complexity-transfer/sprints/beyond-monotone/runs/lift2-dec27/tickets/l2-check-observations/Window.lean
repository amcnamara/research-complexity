import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Independent finite window lemma. The anchor at j adds j to the current
padding offset (clamped at the available length). The counter mark counts
exempt thresholds below or at its argument. Its value distinguishes two
different actual transcripts on the same observed slice.
-/
namespace ObservationCheck
open Finset

variable {S X : Type} {n l g B T : ℕ}

/-- States can include a terminal state after saving the last negative.
Only the states with at most B saved copies need an active column block. -/
structure Model (S X : Type) (n l g B T : ℕ) where
  yes : X → Prop
  wt : X → ℕ
  band : ∀ x, l ≤ wt x ∧ wt x ≤ l + g ∧ wt x ≤ n
  used : S → ℕ
  off : S → ℕ
  start : ∃ s, used s = 0 ∧ off s = 0
  a : S → ℕ → ℕ
  code : S → X → ℕ
  mark : ℕ → ℕ
  marks : Monotone mark
  cap : ∀ j, mark j ≤ B
  bounded : ∀ s j, a s j ≤ T
  ordered : ∀ s, Monotone (a s)
  base : ∀ s, used s ≤ B → off s ≤ g*T + B*n → ∀ x, a s 0 ≤ code s x
  slice : ∀ s, used s ≤ B → off s ≤ g*T + B*n → ∀ x,
    mark (a s (wt x)) = mark (code s x) → a s (wt x) = code s x
  push : ∀ s, used s ≤ B → off s ≤ g*T + B*n → ∀ j, j ≤ n →
    ∃ t, used t = used s ∧ off t = off s + j ∧ ∀ i, a t i = a s (i+j)
  save : ∀ s, used s ≤ B → off s ≤ g*T + B*n → ∀ x, ¬yes x →
    ∃ t, used t = used s + 1 ∧ off t = off s ∧ a t 0 = code s x ∧
      ∀ i, a s i ≤ a t i

private lemma maximum (f : S → ℕ) (P : S → Prop) (start : ∃ s, P s)
    (m : ℕ) (bd : ∀ s, P s → f s ≤ m) :
    ∃ s, P s ∧ ∀ t, P t → f t ≤ f s := by
  induction m with
  | zero =>
    obtain ⟨s, hs⟩ := start
    exact ⟨s, hs, fun t ht => (bd t ht).trans (Nat.zero_le _)⟩
  | succ m ih =>
    by_cases h : ∃ s, P s ∧ f s = m+1
    · obtain ⟨s, hs, e⟩ := h
      exact ⟨s, hs, fun t ht => (bd t ht).trans e.ge⟩
    · apply ih
      intro s hs
      have a := bd s hs
      have b : f s ≠ m+1 := fun e => h ⟨s, hs, e⟩
      omega

namespace Model
variable (p : Model S X n l g B T)

def window (s : S) : ℕ := ∑ i ∈ range g, p.a s (l+i)
def events (s : S) : ℕ := p.mark (p.a s 0)
def price (s : S) : ℕ := p.window s + p.events s * n
def good (s : S) : Prop := p.used s ≤ p.events s ∧ p.off s ≤ p.price s

lemma upper (s : S) : p.price s ≤ g*T + B*n := by
  apply Nat.add_le_add _ (Nat.mul_le_mul_right n (p.cap _))
  unfold window
  calc
    _ ≤ ∑ _i ∈ range g, T := Finset.sum_le_sum (fun i _ => p.bounded s (l+i))
    _ = g*T := by simp

lemma slide {s t : S} (shift : ∀ i, p.a t i = p.a s (i+1)) :
    p.window t + p.a s l = p.window s + p.a s (l+g) := by
  let f := fun i => p.a s (l+i)
  have h := (sum_range_succ' f g).symm.trans (sum_range_succ f g)
  simpa only [window, shift, f, Nat.add_zero] using h

lemma rises {s t : S} (rise : ∀ i, p.a s i ≤ p.a t i) :
    p.window s ≤ p.window t :=
  Finset.sum_le_sum fun i _ => rise (l+i)

/-- At a maximizer, exhausting a new exceptional threshold cannot be
paid for by a second choice of state with the indicated reuse bounds. -/
private lemma impossible {s t : S} (hn : 1 ≤ n) (gs : p.good s)
    (maximal : ∀ t, p.good t → p.price t ≤ p.price s)
    (reuse : p.used t ≤ p.used s + 1) (pay : p.off t ≤ p.off s + n)
    (rise : ∀ i, p.a s i ≤ p.a t i) (hit : p.events s < p.events t) : False := by
  have cost : p.price s + n ≤ p.price t := by
    have m := Nat.mul_le_mul_right n (show p.events s + 1 ≤ p.events t from hit)
    rw [Nat.add_mul, Nat.one_mul] at m
    unfold price
    rw [Nat.add_assoc]
    exact Nat.add_le_add (p.rises rise) m
  obtain ⟨i, j⟩ := gs
  have gt : p.good t := ⟨by omega, by omega⟩
  have := maximal t gt
  omega

/-- One offset and one comparison word serve the whole band. At zero
exceptions every actual code equals that word, even on a singleton band. -/
theorem extract (hn : 1 ≤ n) :
    ∃ s a, p.used s ≤ B ∧ p.off s ≤ g*T + B*n ∧
      ∀ x, p.a s (p.wt x) = a ∧
        (p.yes x → a ≤ p.code s x) ∧
        (¬ p.yes x → p.code s x ≤ a) ∧
        (B = 0 → p.code s x = a) := by
  have initial : ∃ s, p.good s := by
    obtain ⟨s, hi, hu⟩ := p.start
    exact ⟨s, hi.le.trans (Nat.zero_le _), hu.le.trans (Nat.zero_le _)⟩
  obtain ⟨s, gs, best⟩ :=
    maximum p.price p.good initial (g*T+B*n) (fun t _ => p.upper t)
  have ih : p.used s ≤ B := gs.1.trans (p.cap _)
  have oh := gs.2.trans (p.upper s)
  have flat : p.a s l = p.a s (l+g) := by
    apply le_antisymm (p.ordered s (Nat.le_add_right _ _))
    by_contra h
    obtain ⟨t, it, ot, sh⟩ := p.push s ih oh 1 hn
    have e : p.events s ≤ p.events t := by
      unfold events
      rw [sh]
      exact p.marks (p.ordered s (Nat.zero_le _))
    have w := p.slide sh
    have cp : p.price s < p.price t := by
      unfold price
      exact Nat.add_lt_add_of_lt_of_le (by omega) (Nat.mul_le_mul_right n e)
    have gt : p.good t :=
      ⟨it.le.trans (gs.1.trans e), ot.le.trans (Nat.succ_le_succ gs.2 |>.trans cp)⟩
    exact (Nat.not_le.mpr cp) (best t gt)
  refine ⟨s, p.a s l, ih, oh, ?_⟩
  intro x
  obtain ⟨lo, hi, small⟩ := p.band x
  have eq := le_antisymm ((p.ordered s hi).trans flat.ge) (p.ordered s lo)
  have same := p.slice s ih oh x
  rw [eq] at same
  refine ⟨eq, ?_, ?_, ?_⟩
  · intro _
    by_contra h
    have lt := Nat.lt_of_not_ge h
    have strict : p.mark (p.code s x) < p.mark (p.a s l) :=
      lt_of_le_of_ne (p.marks lt.le) (fun e => lt.ne (same e.symm).symm)
    obtain ⟨t, it, ot, sh⟩ := p.push s ih oh (p.wt x) small
    apply p.impossible (t := t) hn gs best (it.le.trans (Nat.le_succ _))
      (ot.le.trans (Nat.add_le_add_left small _))
    · intro i
      rw [sh]
      exact p.ordered s (Nat.le_add_right _ _)
    · unfold events
      rw [sh, Nat.zero_add, eq]
      exact lt_of_le_of_lt (p.marks (p.base s ih oh x)) strict
  · intro neg
    by_contra h
    have lt := Nat.lt_of_not_ge h
    have strict : p.mark (p.a s l) < p.mark (p.code s x) :=
      lt_of_le_of_ne (p.marks lt.le) (fun e => lt.ne (same e))
    obtain ⟨t, it, ot, z, rise⟩ := p.save s ih oh x neg
    apply p.impossible (t := t) hn gs best it.le
      (ot.le.trans (Nat.le_add_right _ _)) rise
    unfold events
    rw [z]
    exact lt_of_le_of_lt (p.marks (p.ordered s (Nat.zero_le _))) strict
  · intro none
    have u := p.cap (p.a s l)
    have v := p.cap (p.code s x)
    exact (same (by omega)).symm

#print axioms extract
end Model
end ObservationCheck
