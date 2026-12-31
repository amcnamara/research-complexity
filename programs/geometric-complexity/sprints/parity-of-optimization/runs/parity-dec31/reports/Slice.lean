import Mathlib.Algebra.Module.Pi
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Rat.Lemmas

/- Finite coding and local identities for the fixed price slice.
   Geometry, choice of a basis at each center and the circuit reduction are by hand. -/
namespace PriceSlice
abbrev K := ZMod 2

variable {I J B T : Type} [DecidableEq I] [DecidableEq B]
abbrev Assign (I J B : Type) := I → J → B
abbrev Grid (I J B : Type) := I → B ⊕ J → K

def name (a : Assign I J B) (i : I) : B ⊕ J → B
  | .inl b => b
  | .inr j => a i j

def block (a : Assign I J B) (i : I) (b : B) : Grid I J B :=
  fun r j => if r = i ∧ name a r j = b then 1 else 0

def Fits (a : Assign I J B) (c : T → Grid I J B) : Prop :=
  (∀ s i j, c s i (.inr j) = c s i (.inl (a i j))) ∧
  ∀ i b, block a i b ∈ Submodule.span K (Set.range c)

/-- Equality on the displayed differences implies equality on their span. -/
theorem pair {a a' : Assign I J B} {c : T → Grid I J B}
    (h : Fits a c) (h' : Fits a' c) : a = a' := by
  funext i j
  have share (z : Grid I J B) (hz : z ∈ Submodule.span K (Set.range c)) :
      z i (.inr j) = z i (.inl (a' i j)) := by
    induction hz using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨s,rfl⟩ := hx
      exact h'.1 s i j
    | zero => rfl
    | add x y _ _ hx hy => simp only [Pi.add_apply, hx, hy]
    | smul r x _ hx => simp only [Pi.smul_apply, hx]
  have ht := share _ (h.2 i (a i j))
  by_contra ne
  simp [block, name, Ne.symm ne] at ht

/-- The encoding uses k physical gate indices and r bits for their ancestor records. -/
theorem count [Fintype I] [Fintype J] [Fintype B] [DecidableEq J]
    (g k r : ℕ)
    (slots : Assign I J B → Fin k → Fin g)
    (bits : Assign I J B → Fin r → Bool)
    (c : Assign I J B → Fin k → Grid I J B)
    (fit : ∀ a, Fits a (c a))
    (read : ∀ a a', slots a = slots a' → bits a = bits a' → c a = c a') :
    Fintype.card B ^ (Fintype.card I * Fintype.card J) ≤ g^k * 2^r := by
  have inj : Function.Injective (fun a => (slots a, bits a)) := by
    intro a a' h
    obtain ⟨hs,hb⟩ := Prod.mk.inj h
    have e := read a a' hs hb
    exact pair (fit a) (e.symm ▸ fit a' : Fits a' (c a))
  simpa [Assign, Fintype.card_fun, pow_mul, Nat.mul_comm (Fintype.card I)]
    using Fintype.card_le_of_injective _ inj

omit [DecidableEq I] [DecidableEq B] in
theorem path {S V : Type} [AddCommGroup V] (E : S → S → Prop)
    (f h : S → V) (step : ∀ x y, E x y → f y - f x = h y - h x)
    {x y : S} (p : Relation.ReflTransGen E x y) :
    f y - f x = h y - h x := by
  induction p with
  | refl => simp
  | @tail u v _ last ih =>
    rw [← sub_add_sub_cancel (f v) (f u) (f x), step u v last, ih, sub_add_sub_cancel]

/-- For each column either the gate bit determines the remaining choice,
    or the jumps agree with a function of previous columns on every wall. -/
theorem profile {S V : Type} [AddCommGroup V] {g r : ℕ}
    (E : S → S → Prop) (conn : ∀ x y, Relation.ReflTransGen E x y)
    (p : S → Fin g → V) (bits : S → Fin r → Bool)
    (gate : ∀ i : Fin g,
      (∃ b : Fin r, ∀ x y, bits x b = bits y b →
        (∀ j, j < i → p x j = p y j) → p x i = p y i) ∨
      (∃ h : S → V, (∀ x y, (∀ j, j < i → p x j = p y j) → h x = h y) ∧
        ∀ x y, E x y → p y i - p x i = h y - h x))
    (x y : S) (same : bits x = bits y) : p x = p y := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    rcases gate i with ⟨b,h⟩ | ⟨h,earlier,jump⟩
    · exact h x y (congrFun same b) ih
    · have e := path E (fun s => p s i) h jump (conn x y)
      rw [earlier x y ih, sub_self] at e
      exact (sub_eq_zero.mp e).symm

/-- Chord loss between successive block sizes. -/
theorem loss (a z b : ℚ) (ha : a < z) (hb : z < b) :
    z^2 - (a^2 + (z-a)*(a+b)) < 0 := by
  nlinarith [mul_pos (sub_pos.mpr ha) (sub_pos.mpr hb)]

/-- Both strict halves of the padding fold cover the whole open range. -/
theorem fold (H y : ℚ) (lo : 0 < y) (hi : 2*y < H) :
    0 < y/2 ∧ 4*(y/2) < H ∧ min (2*(y/2)) (H-2*(y/2)) = y ∧
    H < 4*((H-y)/2) ∧ 2*((H-y)/2) < H ∧
    min (2*((H-y)/2)) (H-2*((H-y)/2)) = y := by
  rw [min_eq_left (by linarith : 2*(y/2) ≤ H-2*(y/2)),
    min_eq_right (by linarith : H-2*((H-y)/2) ≤ 2*((H-y)/2))]
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

#print axioms pair
#print axioms count
#print axioms path
#print axioms profile
#print axioms loss
#print axioms fold
end PriceSlice
