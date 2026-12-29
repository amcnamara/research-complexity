import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

namespace CutSampling

/- Write y for the complement of the actual column. Each component
    communicates to the decoder only through its observed outputs. -/
variable {J C Y P Q A B T : Type}
abbrev Word (J : Type) := J → Bool

def viewAt (L : Word J → P) (R : Word J → Q)
    (a : C → Word J → A) (b : C → Word J → B) (out : C → A → B → T)
    (x y : Word J) : P × Q × (C → T) :=
  (L x, R y, fun i => out i (a i x) (b i y))

/-- Record a pure input on a miss, or whenever the component is large.
    No bit of its left input needs to be stored on a hit. -/
noncomputable def extra (a : C → Word J → A) (b : C → Word J → B)
    (sample : Y → Word J) (large : C → Prop) (x : Word J) (i : C) : Option A := by
  classical
  exact if large i ∨ ¬ ∃ j, b i (sample j) = b i x then some (a i x) else none

variable (L : Word J → P) (R : Word J → Q)
    (a : C → Word J → A) (b : C → Word J → B) (out : C → A → B → T)
    (sample : Y → Word J) (large : C → Prop)

theorem recover [Nonempty Y] (x z : Word J)
    (hs : ∀ j, viewAt L R a b out x (sample j) = viewAt L R a b out z (sample j))
    (he : extra a b sample large x = extra a b sample large z) :
    viewAt L R a b out x x = viewAt L R a b out z x := by
  classical
  obtain ⟨j⟩ := ‹Nonempty Y›
  have first : L x = L z := congrArg Prod.fst (hs j)
  refine Prod.ext first (Prod.ext rfl ?_)
  funext i
  change out i (a i x) (b i x) = out i (a i z) (b i x)
  by_cases h : ∃ k, b i (sample k) = b i x
  · obtain ⟨k, hk⟩ := h
    rw [← hk]
    exact congrArg (fun z => z.2.2 i) (hs k)
  · have e := congrFun he i
    unfold extra at e
    rw [if_pos (Or.inr h)] at e
    split at e
    · rw [Option.some.inj e]
    · contradiction

theorem inject [Nonempty Y]
    (correct : ∀ x z, viewAt L R a b out x x = viewAt L R a b out z x →
      ∀ i, z i = true → x i = true) :
    Function.Injective (fun x => ((fun j => viewAt L R a b out x (sample j)),
      extra a b sample large x)) := by
  intro x z eq
  have h := congrArg Prod.fst eq
  have e := congrArg Prod.snd eq
  have p := correct x z (recover L R a b out sample large x z (congrFun h) e)
  have q := correct z x (recover L R a b out sample large z x (congrFun h.symm) e.symm)
  funext i
  specialize p i
  specialize q i
  cases hx : x i <;> cases hz : z i <;> simp_all

/-- Every sampled column that would be missed when left out has
    a different signature. -/
theorem singletons [Fintype B] (signature : Y → B) (s : Finset Y)
    (alone : ∀ i ∈ s, ∀ j, signature j = signature i → j = i) :
    s.card ≤ Fintype.card B := by
  have inj : Function.Injective (fun i : s => signature i.val) := by
    intro i j e
    exact Subtype.ext (alone j.val j.property i.val e)
  simpa using Fintype.card_le_of_injective _ inj

def units (q a b : ℕ) := if b ≤ q then a else 4 * a

/-- Use quarter-bit units. When both incoming signatures are long
    the loss of one gate can be absorbed by the large denominator. -/
theorem component (q a b g : ℕ) (hq : 1 ≤ q) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (wires : a + b ≤ g + 1) :
    (2*q+1) * (units q a b + units q b a) ≤ (2*q+2) * (4*g) := by
  by_cases both : q < a ∧ q < b
  · simp only [units, if_neg (not_le.mpr both.1), if_neg (not_le.mpr both.2)]
    nlinarith [Nat.mul_le_mul_left (2*q+1) wires, both.1, both.2]
  · have h : units q a b + units q b a ≤ 4*g := by
      unfold units
      split <;> split <;> omega
    exact Nat.mul_le_mul (by omega) h

#print axioms recover
#print axioms inject
#print axioms singletons
#print axioms component

end CutSampling
