import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! The section invariant and two-slice obstruction of transport.md.
Use total edge-indexed tuples, ignoring the nonincident entries. -/
namespace TernarySection
open Finset

inductive Letter where
  | zero | one | star

open Letter
abbrev Bit := ZMod 2

def pass : Letter → Letter → Prop
  | zero, one | one, zero | star, star => False
  | _, _ => True

def value : Letter → Letter → Bit
  | one, _ | _, one => 1
  | _, _ => 0

def diff : Letter → Letter → Bit
  | zero, one | one, zero => 1
  | _, _ => 0

theorem edgeLaw (a a' b : Letter) (h : pass a b) (h' : pass a' b) :
    diff a a' = value a b + value a' b := by
  cases a <;> cases a' <;> cases b <;> first | contradiction | rfl

variable {V E : Type} [Fintype V] [Fintype E] [DecidableEq V]
abbrev Word (V E : Type) := V → (E → Letter) → Prop
abbrev Section (V E : Type) := V → E → Letter

structure Ends (V E : Type) where
  left : E → V
  right : E → V

def inside (w : Word V E) (t : Section V E) := ∀ v, w v (t v)
def inhabited (w : Word V E) := ∃ t, inside w t

namespace Ends
variable (g : Ends V E)

def score (t : Section V E) : Bit :=
  ∑ e, diff (t (g.left e) e) (t (g.right e) e)

def pos (w : Word V E) := ∃ t, inside w t ∧
  ∀ e, t (g.left e) e = t (g.right e) e

def obs (b : E → Letter) (v : V) (a : E → Letter) : Bit :=
  ∑ e, ((if g.left e = v then value (a e) (b e) else 0) +
        (if g.right e = v then value (a e) (b e) else 0))

def neg (w : Word V E) (c : V → Bit) := ∃ b, ∀ v a, w v a →
  g.obs b v a = c v ∧ ∀ e, (g.left e = v ∨ g.right e = v) → pass (a e) (b e)

def flip (w : Word V E) := ∃ t u : Section V E, inside w t ∧ inside w u ∧
  g.score t ≠ g.score u ∧ ∃ v, ∀ j, j ≠ v → t j = u j

theorem scoreNeg {w : Word V E} {c : V → Bit} (h : g.neg w c)
    {t : Section V E} (ht : inside w t) : g.score t = ∑ v, c v := by
  obtain ⟨b,hb⟩ := h
  have hc : c = fun v => g.obs b v (t v) := funext fun v => (hb v _ (ht v)).1.symm
  rw [hc]
  unfold obs
  rw [sum_comm]
  apply sum_congr rfl
  intro e _
  rw [sum_add_distrib]
  simp only [sum_ite_eq, mem_univ, if_true]
  exact edgeLaw _ _ _ ((hb _ _ (ht (g.left e))).2 e (Or.inl rfl))
    ((hb _ _ (ht (g.right e))).2 e (Or.inr rfl))

theorem noFlip {w : Word V E} {c : V → Bit} (h : g.neg w c) : ¬ g.flip w := by
  rintro ⟨_,_,ht,hu,ne,_⟩
  exact ne ((scoreNeg g h ht).trans (scoreNeg g h hu).symm)

theorem changeOne {w : Word V E} (h : ¬ g.flip w)
    (t u : Section V E) (ht : inside w t) (hu : inside w u) :
    g.score t = g.score u := by
  let r : Finset V → Section V E := fun S v => if v ∈ S then u v else t v
  have ok : ∀ S, inside w (r S) := by
    intro S v
    simp only [r]
    split
    · exact hu v
    · exact ht v
  have same : ∀ S, g.score t = g.score (r S) := by
    intro S
    induction S using Finset.induction_on with
    | empty => simp [r]
    | @insert a s _ ih =>
      refine ih.trans ?_
      by_contra ne
      apply h
      refine ⟨_,_,ok s,ok (insert a s), ne, a, ?_⟩
      intro j hj
      simp [r, hj]
  simpa [r] using same univ

theorem obstruction {w z : Word V E} {c : V → Bit} (odd : ∑ v, c v = 1)
    (hp : g.pos w) (hn : g.neg z c) (le : ∀ v a, z v a → w v a)
    (ne : inhabited z) : g.flip w := by
  obtain ⟨t, ht, agree⟩ := hp
  obtain ⟨u, hu⟩ := ne
  have zeroScore : g.score t = 0 := by
    apply sum_eq_zero
    intro e _
    rw [agree e]
    cases t (g.right e) e <;> rfl
  by_contra hf
  have eq := changeOne g hf t u ht (fun v => le v _ (hu v))
  rw [zeroScore, scoreNeg g hn hu, odd] at eq
  exact zero_ne_one eq

/-- Either the first slice is separated by the one-change test, or
some second slice is separated by existence of a section. -/
theorem andSlices {X Y : Type} (U W : X → Prop) (P N : Y → Prop)
    (f : X → Word V E) (k : X → Y → Word V E) (c : V → Bit)
    (odd : ∑ v, c v = 1)
    (p : ∀ x, U x → g.pos (f x)) (n : ∀ x, W x → g.neg (f x) c)
    (p' : ∀ x, U x → ∀ y, P y → g.pos (k x y))
    (n' : ∀ x, U x → ∀ y, N y → g.neg (k x y) c)
    (down : ∀ x, U x → ∀ y, N y → ∀ v a, k x y v a → f x v a) :
    ((∀ x, U x → g.flip (f x)) ∧ (∀ x, W x → ¬ g.flip (f x))) ∨
    ∃ x, U x ∧ (∀ y, P y → inhabited (k x y)) ∧
      ∀ y, N y → ¬ inhabited (k x y) := by
  by_cases hf : ∀ x, U x → g.flip (f x)
  · exact .inl ⟨hf, fun x hx => noFlip g (n x hx)⟩
  right
  push_neg at hf
  obtain ⟨x,hx,off⟩ := hf
  refine ⟨x,hx,?_,?_⟩
  · intro y hy
    obtain ⟨t, ht, _⟩ := p' x hx y hy
    exact ⟨t, ht⟩
  · intro y hy hu
    exact off (obstruction g odd (p x hx) (n' x hx y hy) (down x hx y hy) hu)

#print axioms edgeLaw
#print axioms scoreNeg
#print axioms noFlip
#print axioms changeOne
#print axioms obstruction
#print axioms andSlices
end Ends
end TernarySection
