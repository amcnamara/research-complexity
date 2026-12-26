import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PoolScore
open Finset

-- Both parities, both ends of the allowed density band, including
-- the complete pool at the upper end and the empty one at the lower end.
theorem padding (v : ℕ) (hv : 16 ≤ v) :
    let V := v*v
    let B := V/4
    let H := (V+1)/2 - (v+1)/2
    let N := V*(V-1)/2
    v ≤ B ∧ H+B ≤ V ∧ H+(v+1)/2 = (V+1)/2 ∧
    v/3 + v/8 < (v+1)/2 ∧
    N ≤ 3 * (H*(H-1)/2 + H*B) ∧ 3 * ((H+B)*(H+B-1)/2) ≤ 2*N := by
  intro V B H N
  have a : 16*v ≤ V := Nat.mul_le_mul_right v hv
  have c : 9*(H-1) ≥ 4*V := by omega
  have d : 9*B ≥ 2*V := by omega
  have e : 4*(H+B) ≤ 3*V := by omega
  have g : 9*H ≥ 4*V := by omega
  have h := Nat.mul_le_mul g c
  have i := Nat.mul_le_mul g d
  have j := Nat.mul_le_mul e e
  have h₁ : 16*(V*V) ≤ 81*(H*(H-1)) := by nlinarith only [h]
  have h₂ : 8*(V*V) ≤ 81*(H*B) := by nlinarith only [i]
  have h₃ : 16*((H+B)*(H+B-1)) ≤ 9*(V*V) := by
    have k := Nat.mul_le_mul_left (H+B) (Nat.sub_le (H+B) 1)
    nlinarith only [j, k]
  have h₄ : V*(V-1)+V = V*V := by
    rw [← Nat.mul_succ, show (V-1).succ = V by omega]
  have h₅ : 16*V ≤ V*V := Nat.mul_le_mul_right V (by omega)
  omega

-- X is the set of present edges in the small support T. The values
-- of a continuation at the entire input are represented by cont.
-- neg Z is a hardwired choice for each enumerated Z, never an input NOT.
variable {E : Type}

def cut (T X : Finset E) (neg : Finset E → Bool) (cont : Bool → Bool) (k : ℕ) : Prop :=
  k < X.card ∨ ∃ Z ∈ T.powersetCard k, Z ⊆ X ∧ cont (neg Z) = true

theorem cutSpec (T X : Finset E) (hx : X ⊆ T) (neg : Finset E → Bool)
    (cont : Bool → Bool) (k : ℕ) :
    cut T X neg cont k ↔ k+1 ≤ X.card + (cont (neg X)).toNat := by
  unfold cut
  constructor
  · rintro (h | ⟨Z, hZ, inc, bit⟩)
    · omega
    · have size := (mem_powersetCard.mp hZ).2
      by_cases h : k < X.card
      · omega
      · have eq := eq_of_subset_of_card_le inc (by omega)
        rw [← eq, bit]
        simp [size]
  · intro h
    cases bit : cont (neg X) <;> rw [bit] at h
    · simp at h
      left
      omega
    · simp at h
      by_cases large : k < X.card
      · exact Or.inl large
      · exact Or.inr ⟨X, mem_powersetCard.mpr ⟨hx, by omega⟩, Subset.rfl, bit⟩

-- This also checks the two raw positive bits in the pinned implementation.
theorem raw (g : Bool) (cont : Bool → Bool) :
    (cont true || g).toNat + (cont false && g).toNat =
      (cont (!g)).toNat + g.toNat := by
  cases g <;> simp [Nat.add_comm]

-- Only the marginal inclusion probabilities must agree, even if the masks
-- come from isomorphic relabellings of very different graphs.
variable {I : Type} [DecidableEq E]

theorem meanLoad (Ω : Finset I) (weight : I → ℝ) (mask : I → Finset E) (X : Finset E)
    (slope : ℝ)
    (uniform : ∀ e, (∑ i ∈ Ω, if e ∈ mask i then weight i else 0) = slope) :
    (∑ i ∈ Ω, weight i * ((X ∩ mask i).card : ℝ)) = slope * X.card := by
  calc
    _ = ∑ i ∈ Ω, ∑ e ∈ X, if e ∈ mask i then weight i else 0 := by
      refine sum_congr rfl fun i _ => ?_
      rw [sum_ite_mem, sum_const, nsmul_eq_mul, mul_comm]
    _ = _ := by rw [sum_comm]; simp only [uniform, sum_const, nsmul_eq_mul, mul_comm]

-- On a yes input at worst all omitted cases were correct. On a no input
-- omission only helps. A single threshold handles both signs.
theorem separate (gamma slope a b t y lost z : ℝ) (label : Bool)
    (pos : 0 < gamma) (inc : 0 ≤ slope) (lo : a ≤ t) (hi : t ≤ b)
    (span : slope * (b-a) ≤ gamma / 4)
    (accuracy : if label then (1+gamma)/2 ≤ y else y ≤ (1-gamma)/2)
    (nl : 0 ≤ lost) (tail : lost ≤ gamma/4)
    (sample : |z - (y - lost + slope*t)| ≤ gamma/8) :
    (1/2 + slope*a ≤ z ↔ label = true) := by
  obtain ⟨errL, errH⟩ := abs_le.mp sample
  have left := mul_le_mul_of_nonneg_left lo inc
  have right := mul_le_mul_of_nonneg_left hi inc
  cases label <;> simp at accuracy ⊢ <;> linarith

#print axioms padding
#print axioms cutSpec
#print axioms raw
#print axioms meanLoad
#print axioms separate
end PoolScore
