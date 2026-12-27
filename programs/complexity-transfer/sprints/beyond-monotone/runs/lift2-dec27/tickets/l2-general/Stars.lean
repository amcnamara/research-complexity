import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.ZMod

/-! One physical star and several alternatives on Alice's side.
The sums over alternatives are taken before a correlated restriction.
Subtraction in ZMod 2 is XOR. -/
namespace PathStars
open Finset

variable {I E X : Type} [Fintype I]
abbrev Bit := ZMod 2

def change (s : X → E → Bit) (d : E → Bit) (star : Finset E) (x z : X) : Bit :=
  ∑ e ∈ star, (s x e - s z e) * d e

def total (s : I → X → E → Bit) (x : X) (e : E) : Bit := ∑ i, s i x e

def response (s : X → E → Bit) (d : E → Bit) (star : Finset E) (b : Bit) (x : X) : Bit :=
  b + ∑ e ∈ star, s x e * d e

theorem oneChange (s : X → E → Bit) (d : E → Bit) (star : Finset E) (b : Bit)
    (x z : X) :
    response s d star b x - response s d star b z = change s d star x z := by
  simp only [response, change, sub_mul, sum_sub_distrib, add_sub_add_left_eq_sub]

theorem common (s : I → X → E → Bit) (d : E → Bit) (star : Finset E)
    (a : I) (x z : X)
    (idle : ∀ i, i ≠ a → change (s i) d star x z = 0) :
    change (total s) d star x z = change (s a) d star x z := by
  simp only [change, total, ← sum_sub_distrib, sum_mul]
  rw [sum_comm, sum_eq_single a]
  · intro i _ hi
    exact idle i hi
  · simp

theorem afterFix (s : I → X → E → Bit) (d : E → Bit) (star : Finset E)
    (a : I) (x z : X)
    (idle : ∀ i, i ≠ a → change (s i) d star x z = 0)
    (test : change (s a) d star x z = 0 ∨ ∀ e ∈ star, total s x e = total s z e) :
    change (total s) d star x z = 0 := by
  rcases test with killed | pinned
  · exact (common s d star a x z idle).trans killed
  · exact sum_eq_zero fun e he => by rw [pinned e he, sub_self, zero_mul]

/-- D is the set of physical edges which went constant in this round.
    Old constants contribute zero even before the restriction. The vector
    u can be different for every Bob input, but D must be the same. -/
theorem onDiscarded [DecidableEq E] (s : I → X → E → Bit) (d u : E → Bit) (star D : Finset E)
    (a : I) (b : Bit) (x z : X)
    (idle : ∀ i, i ≠ a → change (s i) d star x z = 0)
    (conserves : change (total s) u star x z = 0)
    (agree : ∀ e ∈ star, e ∉ D → total s x e = total s z e ∨ d e = u e) :
    response (s a) d star b x =
      response (s a) d star b z + change (total s) (fun e => d e - u e) (star ∩ D) x z := by
  apply sub_eq_iff_eq_add'.mp
  rw [oneChange, ← common s d star a x z idle]
  have h : change (total s) (fun e => d e - u e) star x z =
      change (total s) d star x z - change (total s) u star x z := by
    simp only [change, mul_sub, sum_sub_distrib]
  rw [conserves, sub_zero] at h
  rw [← h]
  refine (sum_subset inter_subset_left ?_).symm
  intro e he hn
  have hne : e ∉ D := fun hd => hn (mem_inter.mpr ⟨he, hd⟩)
  rcases agree e he hne with hc | hd
  · rw [hc, sub_self, zero_mul]
  · simp only [hd, sub_self, mul_zero]

#print axioms oneChange
#print axioms common
#print axioms afterFix
#print axioms onDiscarded
end PathStars
