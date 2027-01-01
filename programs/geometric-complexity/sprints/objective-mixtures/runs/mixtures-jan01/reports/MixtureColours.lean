import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace MixtureColours
open Finset

section Lists
variable {I X C : Type*}
variable (colour : I → X → C) (near zero : X → Prop)

def collision (a : X) (i : I) : Prop :=
  ∃ b, near b ∧ b ≠ a ∧ colour i b = colour i a

def paid (take : X → Finset I) (a : X) (i : I) : Prop :=
  ∃ b, i ∈ take b ∧ colour i b = colour i a

variable (take : X → Finset I)
variable (good : ∀ b i, i ∈ take b → zero b ∧ ¬ collision colour near b i)
variable (contained : ∀ b, zero b → near b)
include good in
theorem forced (a : X) (ha : near a) (i : I) :
    paid colour take a i ↔ i ∈ take a := by
  constructor
  · rintro ⟨b, hb, eq⟩
    by_cases h : a = b
    · rwa [h]
    · exact ((good b i hb).2 ⟨a, ha, h, eq.symm⟩).elim
  · exact fun h => ⟨a, h, rfl⟩

include good contained in
theorem spill (a : X) (ha : ¬near a) (i : I) (h : paid colour take a i) :
    collision colour near a i := by
  obtain ⟨b,hb,eq⟩ := h
  have nb := contained b (good b i hb).1
  exact ⟨b, nb, fun e => ha (e ▸ nb), eq⟩

open scoped Classical in
include good contained in
theorem bounded_count [Fintype I] (a : X) (L : ℕ)
    (few : (univ.filter (collision colour near a)).card < L)
    (quota : ∀ b, zero b → (take b).card = L) :
    let n := (univ.filter (paid colour take a)).card
    (zero a → n = L) ∧ (near a → ¬zero a → n = 0) ∧ (¬near a → n < L) := by
  classical
  have h (ha : near a) : univ.filter (paid colour take a) = take a := by
    ext i
    simp [forced colour near zero take good a ha i]
  dsimp only
  refine ⟨fun hz => by rw [h (contained a hz), quota a hz], ?_, ?_⟩
  · intro ha hn
    rw [h ha, card_eq_zero]
    ext i
    constructor
    · exact fun hi => (hn (good a i hi).1).elim
    · simp
  · intro hn
    apply lt_of_le_of_lt _ few
    apply card_le_card
    intro i hi
    exact mem_filter.mpr ⟨mem_univ i, spill colour near zero take good contained a hn i
      (mem_filter.mp hi).2⟩
end Lists

theorem one_colour {C : Type*} [Fintype C] [DecidableEq C]
    (c : C) (f : C → ℝ) :
    (∑ i : C, (if i = c then (1 : ℝ) else 0)*f i) = f c := by
  simp

/-- Count of near rows in one layer, bounded via extension of the outside part. -/
theorem layers (u v w D L : ℕ) (hu : u ≤ D) (hv : v ≤ L*D)
    (hw : w ≤ L^2*D) :
    u+v+w ≤ (1+L+L^2)*D := by
  rw [add_mul, add_mul, one_mul]
  omega

/-- Union estimate including the integer round-up for the number of rounds. -/
theorem bad_count (m : ℕ) : 4^m * 2^(4*m+4) < 8^(2*m+2) := by
  rw [show (4:ℕ) = 2^2 by decide, show (8:ℕ) = 2^3 by decide,
      ← pow_mul, ← pow_mul, ← pow_add]
  exact Nat.pow_lt_pow_right (by decide) (by omega)

noncomputable def chooseTwo (j : ℝ) := j*(j-1)/2
noncomputable def g (j : ℝ) := 1-j+chooseTwo j

theorem split (j s h : ℝ) :
    g (j+s) = h*g s + (g j-h) + (j-1+h)*s + (1-h)*chooseTwo s := by
  unfold g chooseTwo
  ring

theorem terms (j h : ℝ) (h0 : 0 ≤ h) (h1 : h ≤ 1)
    (hj : (j=0 ∧ h=1) ∨ (j=1 ∧ h=0) ∨ (j=2 ∧ h=0) ∨ 3 ≤ j) :
    0 ≤ g j-h ∧ 0 ≤ j-1+h ∧ 0 ≤ 1-h := by
  unfold g chooseTwo
  rcases hj with ⟨a,b⟩|⟨a,b⟩|⟨a,b⟩|a
  · rw [a,b]; norm_num
  · rw [a,b]; norm_num
  · rw [a,b]; norm_num
  · have t := mul_nonneg (sub_nonneg.mpr a) (show 0 ≤ j by linarith)
    constructor
    · nlinarith
    · constructor <;> linarith

/-- Combining the two choices for a segment of length one or two. -/
theorem fibonacci {a b u : ℝ} (m : ℕ) (hu : u^2=u+1)
    (ha : a ≤ u^m) (hb : b ≤ u^(m+1)) :
    a+b ≤ u^(m+2) := by
  apply (add_le_add ha hb).trans
  rw [pow_add u m 2, hu, pow_succ]
  exact le_of_eq (by ring)

#print axioms forced
#print axioms spill
#print axioms bounded_count
#print axioms one_colour
#print axioms layers
#print axioms bad_count
#print axioms split
#print axioms terms
#print axioms fibonacci
end MixtureColours
