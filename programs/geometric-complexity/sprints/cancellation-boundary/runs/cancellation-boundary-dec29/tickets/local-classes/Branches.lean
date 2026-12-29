import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Data.Nat.Basic

/- In a doubled slot the two alternatives have three edges each.
   The source and sink of this slot also meet the connectors p and q. -/
namespace Branches

@[ext] structure Slot where
  start : Bool → ℕ
  middle : Bool → ℕ
  finish : Bool → ℕ

def Fits (p q : ℕ) (s : Slot) : Prop :=
  p + s.start false + s.start true = 1 ∧
  q + s.finish false + s.finish true = 1 ∧
  ∀ b, s.start b + s.middle b = 1 ∧ s.finish b + s.middle b = 1

def useEdge (p : ℕ) (b c : Bool) : ℕ := if b = c then 1-p else 0

def fixed (p : ℕ) (b : Bool) : Slot :=
  ⟨useEdge p b, fun c => 1 - useEdge p b c, useEdge p b⟩

theorem allowed (p : ℕ) (hp : p ≤ 1) (b : Bool) :
    Fits p p (fixed p b) ∧ (fixed p b).start (!b) = 0 := by
  cases b <;> simp [Fits, fixed, useEdge] <;> omega

theorem forced {p q : ℕ} {s : Slot} {b : Bool}
    (h : Fits p q s) (off : s.start (!b) = 0) :
    q = p ∧ s = fixed p b := by
  obtain ⟨l, r, h⟩ := h
  have z := h false
  have o := h true
  constructor
  · omega
  · ext c <;> cases b <;> cases c <;> simp [fixed, useEdge] at off ⊢ <;> omega

/-- The same binary word works on every old edge, including edges absent
    from the matching. No unused branch can supply a second completion. -/
theorem series (L : ℕ) (p : ℕ → ℕ) (s : ℕ → Slot) (w : ℕ → Bool)
    (h : ∀ i < L, Fits (p i) (p (i+1)) (s i))
    (off : ∀ i < L, (s i).start (!(w i)) = 0) :
    (∀ i ≤ L, p i = p 0) ∧ (∀ i < L, s i = fixed (p 0) (w i)) := by
  have c (i : ℕ) (hi : i ≤ L) : p i = p 0 := by
    induction i with
    | zero => rfl
    | succ i ih =>
      exact (forced (h i hi) (off i hi)).1.trans (ih (Nat.le_of_succ_le hi))
  refine ⟨c, fun i hi => ?_⟩
  rw [(forced (h i hi) (off i hi)).2, c i (Nat.le_of_lt hi)]

/-- At a single changing old edge read the first edge of each branch.
    The amplitude can be any nonzero displacement in an additive group. -/
theorem word {A : Type} [AddCommGroup A] {I : Type} {u v : I → Bool}
    (a a' : A) (ne : a ≠ 0)
    (h : ∀ (i : I) (b : Bool),
      (if u i = b then -a else 0) = (if v i = b then -a' else 0)) : u = v := by
  funext i
  by_contra bad
  have noteq := Ne.symm bad
  have ch : -a = 0 := by simpa [noteq] using h i (u i)
  apply ne
  simpa using congrArg Neg.neg ch

#print axioms allowed
#print axioms forced
#print axioms series
#print axioms word
end Branches
