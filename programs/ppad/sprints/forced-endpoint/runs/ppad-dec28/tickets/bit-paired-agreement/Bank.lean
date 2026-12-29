import Std

/-!
Left tags denote old endpoints, right tags the corresponding ends of
the new detached edges. A sum is used separately for each side.
-/
namespace PairedAgreement
open Sum

structure Graph (V : Type) where
  s : V
  f : V → V
  g : V → V
  step : g (f s) = s
  free : f (g s) ≠ s

namespace Graph

variable {V : Type} [DecidableEq V] (x : Graph V)

def pos : V ⊕ V → Prop
  | inl v => x.f (x.g v) = v ∧ x.g (x.f v) ≠ v
  | inr _ => True

def neg : V ⊕ V → Prop
  | inl v => x.g (x.f v) = v ∧ x.f (x.g v) ≠ v ∧ v ≠ x.s
  | inr _ => True

def toNeg : V ⊕ V → V ⊕ V
  | inl v => inr v
  | inr v =>
    if x.f (x.g v) = v then inr (x.g v)
    else if x.g (x.f v) = v then inl v
    else inr v

def toPos : V ⊕ V → V ⊕ V
  | inl v => inr v
  | inr v =>
    if x.g (x.f v) = v then inr (x.f v)
    else if x.f (x.g v) = v then inl v
    else inr v

theorem forwards (p : V ⊕ V) (hp : x.pos p) (hn : p ≠ inr x.s) :
    x.neg (x.toNeg p) ∧ x.toPos (x.toNeg p) = p := by
  cases p with
  | inl v =>
    change x.f (x.g v) = v ∧ x.g (x.f v) ≠ v at hp
    simp [toNeg, toPos, neg, hp.2, hp.1]
  | inr v =>
    have hs : v ≠ x.s := fun e => hn (congrArg inr e)
    by_cases i : x.f (x.g v) = v
    · have o : x.g (x.f (x.g v)) = x.g v := congrArg x.g i
      simp [toNeg, toPos, neg, i, o]
    · by_cases o : x.g (x.f v) = v <;> simp [toNeg, toPos, neg, i, o, hs]

theorem backwards (n : V ⊕ V) (hn : x.neg n) :
    x.pos (x.toPos n) ∧ x.toPos n ≠ inr x.s ∧ x.toNeg (x.toPos n) = n := by
  cases n with
  | inl v =>
    change x.g (x.f v) = v ∧ x.f (x.g v) ≠ v ∧ v ≠ x.s at hn
    simp [toNeg, toPos, pos, hn.2.1, hn.1, hn.2.2]
  | inr v =>
    by_cases o : x.g (x.f v) = v
    · have i : x.f (x.g (x.f v)) = x.f v := congrArg x.f o
      have ne : x.f v ≠ x.s := by
        intro e
        apply x.free
        rw [← e]
        exact i
      simp [toNeg, toPos, pos, o, i, ne]
    · have ne : v ≠ x.s := fun e => o (e.symm ▸ x.step)
      by_cases i : x.f (x.g v) = v <;> simp [toNeg, toPos, pos, i, o, ne]

def exchange (w : V) : V ⊕ V → V ⊕ V
  | inl v => inl v
  | inr v => if v = w then inr x.s else if v = x.s then inr w else inr v

theorem involution (w : V) (p : V ⊕ V) :
    x.exchange w (x.exchange w p) = p := by
  cases p with
  | inl v => rfl
  | inr v =>
    by_cases hw : w = x.s
    · subst w
      by_cases hv : v = x.s <;> simp [exchange, hv]
    by_cases e : v = w
    · subst v
      simp [exchange, hw, Ne.symm hw]
    by_cases h : v = x.s <;> simp [exchange, h, e, hw, Ne.symm hw]

theorem exchange_pos (w : V) (p : V ⊕ V) (h : x.pos p) :
    x.pos (x.exchange w p) := by
  cases p with
  | inl v => exact h
  | inr v =>
    simp only [exchange]
    split
    · exact True.intro
    · split <;> exact True.intro

theorem shifted (w : V) :
    (∀ p, x.pos p → p ≠ inr w →
      x.neg (x.toNeg (x.exchange w p)) ∧
      x.exchange w (x.toPos (x.toNeg (x.exchange w p))) = p) ∧
    (∀ n, x.neg n →
      x.pos (x.exchange w (x.toPos n)) ∧ x.exchange w (x.toPos n) ≠ inr w ∧
      x.toNeg (x.exchange w (x.exchange w (x.toPos n))) = n) := by
  have e : x.exchange w (inr w) = inr x.s := by simp [exchange]
  have f : x.exchange w (inr x.s) = inr w := by rw [← e, involution]
  constructor
  · intro p hp hne
    have ne : x.exchange w p ≠ inr x.s := by
      intro eq
      apply hne
      rw [← x.involution w p, eq, f]
    obtain ⟨ha, hb⟩ := x.forwards _ (x.exchange_pos w p hp) ne
    exact ⟨ha, (congrArg (x.exchange w) hb).trans (x.involution w p)⟩
  · intro n hn
    obtain ⟨ha, hb, hc⟩ := x.backwards n hn
    refine ⟨x.exchange_pos w _ ha, ?_, ?_⟩
    · intro he
      apply hb
      rw [← x.involution w (x.toPos n), he, e]
    · rw [involution, hc]

#print axioms forwards
#print axioms backwards
#print axioms involution
#print axioms shifted

end Graph
end PairedAgreement
