import Mathlib.Tactic

/-! The numerical bounds and the quantifier order of the repeated rank test.
The host, contact hardness and implementation by positive cuts are hand arguments. -/
namespace LiftThree.Reuse

open Finset
/-- A perfect matching forces the parity of all private bits to be even. -/
theorem even_matching {I : Type*} [Fintype I] (σ : Equiv.Perm I)
    (left right : I → ZMod 2) (h : ∀ i, left i = right (σ i)) :
    (∑ i, left i) + (∑ i, right i) = 0 := by
  have ha : (∑ i, left i) = ∑ i, right i := by
    simp_rw [h]
    exact Equiv.sum_comp σ right
  have hz : (2 : ZMod 2) = 0 := by decide
  rw [ha, ← two_mul, hz, zero_mul]

theorem demand {z x : ZMod 2} (h : z + x = 1) (even : x = 0) : z = 1 := by
  simpa [even] using h

theorem color_feasible {z x : ZMod 2} (h : z = 0) (odd : x = 1) :
    z + x = 1 := by simp [h, odd]

/-- Each counted insertion has enough room at both ends of the comparison. -/
theorem eligible (w S s c E old fresh : ℕ) (hsize : 15*S ≤ 16*s)
    (hex : c ≤ E + old + fresh)
    (h0 : 16*w*(E+1) ≤ S) (h1 : 32*w*old ≤ S) (h2 : 16*w*fresh ≤ S) :
    w*(c+1) ≤ s := by
  have ht := Nat.mul_le_mul_left w (Nat.succ_le_succ hex)
  simp only [Nat.succ_eq_add_one] at ht
  linarith only [hsize, ht, h0, h1, h2, Nat.zero_le S]

theorem saturated (w S s c u : ℕ) (h : 0 < S) (hsize : s ≤ 2*S)
    (htaps : 2*S ≤ w*u) (hex : 2*u ≤ c) : s < w*(c+1) := by
  have h1 := Nat.mul_le_mul_left w hex
  linarith only [h, hsize, htaps, h1, Nat.zero_le w]

/-- Normalize by the current base mass. The next piece retains at most
    4n/H new pads, each carrying at most 6S/w units of tap excess. -/
theorem carry (H n w S c t j : ℕ)
    (prior : H*w*c ≤ 24*j*S) (new : H*w*t ≤ 24*n*S) :
    H*w*(n*c + t) ≤ 24*(j+1)*(S*n) := by
  have p := Nat.mul_le_mul_left n prior
  linarith only [p,new]

theorem floor_gain (S w : ℕ) (hw : 0 < w) (hs : 64*w ≤ S) :
    S ≤ 64*w*(S / (32*w)) := by
  have h₁ : 0 < 32*w := by omega
  have h₂ := Nat.mod_lt S h₁
  have h₃ := Nat.mod_add_div S (32*w)
  linarith only [h₂, h₃, hs]

/-- History is chosen after the rank. Every matching trial has a walk paying
at least 'gain'. Only the alternative clearing the demands enters the next step. -/
theorem iterate {X : Type*} (good : ℕ → X → Prop) (pays : ℕ → X → X → Prop)
    (R : X → ℕ) (gain J : ℕ) (x₀ : X) (init : good 0 x₀)
    (walk : ∀ j < J, ∀ x, good j x → ∀ y, pays j x y → R x + gain ≤ R y)
    (compare : ∀ j < J, ∀ x, good j x → ∀ z : ℕ,
      (∀ y, pays j x y → z ≤ R y) → ∃ u, good (j+1) u ∧ z ≤ R u) :
    ∃ u, good J u ∧ R x₀ + J*gain ≤ R u := by
  have aux : ∀ i ≤ J, ∃ u, good i u ∧ R x₀ + i*gain ≤ R u := by
    intro i hi
    induction i with
    | zero => exact ⟨x₀, init, by simp⟩
    | succ i ih =>
      obtain ⟨x, hx, hr⟩ := ih (by omega)
      have hj : i < J := by omega
      obtain ⟨u, hu, h⟩ := compare i hj x hx _ (walk i hj x hx)
      exact ⟨u, hu, by rw [Nat.succ_mul]; omega⟩
  exact aux J le_rfl

/- The inner proof may choose a different good history for each matching.
   Completing each inner matrix upward produces a common input per outer graph. -/
theorem nested {X G : Type*} (R : X → ℕ) (base gain pads : ℕ)
    (matching : G → Prop) (complete : G → X) (outerGood : X → Prop)
    (start : G → X) (good : G → ℕ → X → Prop)
    (pays : G → ℕ → X → X → Prop)
    (init : ∀ g, matching g → good g 0 (start g) ∧ base ≤ R (start g))
    (walk : ∀ g, matching g → ∀ j < pads, ∀ x, good g j x →
      ∀ y, pays g j x y → R x + gain ≤ R y)
    (inner : ∀ g, matching g → ∀ j < pads, ∀ x, good g j x → ∀ z : ℕ,
      (∀ y, pays g j x y → z ≤ R y) → ∃ u, good g (j+1) u ∧ z ≤ R u)
    (top : ∀ g, matching g → ∀ u, good g pads u → R u ≤ R (complete g))
    (outer : ∀ z : ℕ, (∀ g, matching g → z ≤ R (complete g)) →
      ∃ x, outerGood x ∧ z ≤ R x) :
    ∃ x, outerGood x ∧ base + pads * gain ≤ R x := by
  apply outer
  intro g hg
  obtain ⟨hs,hb⟩ := init g hg
  obtain ⟨u,hu,hr⟩ := iterate (good g) (pays g) R gain pads (start g)
    hs (walk g hg) (inner g hg)
  exact (Nat.add_le_add_right hb _).trans (hr.trans (top g hg u hu))

theorem both_pairs {z a b : ZMod 2} (h : z + a + b = 1)
    (he : a = 0) (hf : b = 0) : z = 1 := by simpa [he,hf] using h

theorem either_alternative {a b : ZMod 2}
    (h : (a = 1 ∧ b = 0) ∨ (b = 1 ∧ a = 0)) : 0 + a + b = 1 := by
  rcases h with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩ <;> simp [h₁,h₂]

#print axioms nested
#print axioms both_pairs
#print axioms either_alternative
#print axioms even_matching
#print axioms demand
#print axioms color_feasible
#print axioms eligible
#print axioms saturated
#print axioms carry
#print axioms floor_gain
#print axioms iterate
end LiftThree.Reuse
