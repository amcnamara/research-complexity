import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Endpoint expansion implies expansion of the two cycles on edge slots.
    The constant is written as 1 / (d * (K+1)) for source expansion 1 / K. -/

namespace TapeLayout
open Finset

variable {V I : Type} [Fintype V] [Fintype I] [DecidableEq I] [DecidableEq V]

def over (L : V → I) (A : Finset I) : Finset V :=
  univ.filter fun v ↦ L v ∈ A

def out (T : V → V) (S : Finset V) : Finset V :=
  S.filter fun v ↦ T v ∉ S

def full (L : V → I) (T : V → V) (S : Finset V) : Finset I :=
  S.image L \ (out T S).image L

structure Cycles (L : V → I) (T : V → V) (d : ℕ) : Prop where
  degree : ∀ i, (univ.filter fun v ↦ L v = i).card = d
  stay : ∀ v, L (T v) = L v
  connected : ∀ u v, L u = L v → ∃ n : ℕ, T^[n] u = v

variable {L R : V → I} {T U : V → V} {d : ℕ}

omit [Fintype I] [DecidableEq V] in
theorem size_over (h : Cycles L T d) (A : Finset I) :
    (over L A).card = d * A.card := by
  have maps : (over L A).toSet.MapsTo L A := fun _ hu ↦ (mem_filter.mp hu).2
  rw [card_eq_sum_card_fiberwise maps]
  calc
    _ = ∑ _i ∈ A, d := by
      refine sum_congr rfl fun i hi ↦ ?_
      have heq : ((over L A).filter fun v ↦ L v = i) =
          (univ.filter fun v ↦ L v = i) := by
        ext v
        simp only [over, mem_filter, mem_univ, true_and]
        exact ⟨fun q ↦ q.2, fun hv ↦ ⟨hv.symm ▸ hi, hv⟩⟩
      rw [heq, h.degree]
    _ = _ := by simp [Nat.mul_comm]

omit [Fintype I] in
theorem contains_fibers (h : Cycles L T d) (S : Finset V) :
    over L (full L T S) ⊆ S := by
  intro v hv
  obtain ⟨hi, noexit⟩ := mem_sdiff.mp (mem_filter.mp hv).2
  obtain ⟨u, hu, he⟩ := mem_image.mp hi
  obtain ⟨n, hn⟩ := h.connected u v he
  have follows (m : ℕ) : T^[m] u ∈ S ∧ L (T^[m] u) = L v := by
    induction m with
    | zero => exact ⟨hu, he⟩
    | succ m ih =>
      rw [Function.iterate_succ_apply']
      refine ⟨?_, (h.stay _).trans ih.2⟩
      by_contra bad
      exact noexit (mem_image.mpr ⟨_, mem_filter.mpr ⟨ih.1, bad⟩, ih.2⟩)
  exact hn ▸ (follows n).1

omit [Fintype I] in
theorem bounds (h : Cycles L T d) (S : Finset V) :
    d * (full L T S).card ≤ S.card ∧ S.card ≤ d * (S.image L).card ∧
    (S.image L).card ≤ (full L T S).card + (out T S).card := by
  constructor
  · rw [← size_over h]
    exact card_le_card (contains_fibers h S)
  constructor
  · rw [← size_over h]
    exact card_le_card (fun v hv ↦ mem_filter.mpr ⟨mem_univ v, mem_image_of_mem L hv⟩)
  · exact card_le_card_sdiff_add_card.trans (Nat.add_le_add_left card_image_le _)

theorem slot_expansion (hl : Cycles L T d) (hr : Cycles R U d)
    (hd : 0 < d) (K : ℕ)
    (expands : ∀ A : Finset I, 2 * A.card ≤ Fintype.card I →
      (K + 1) * A.card ≤ K * ((over L A).image R).card)
    (S : Finset V) (small : 2 * S.card ≤ Fintype.card V) :
    S.card ≤ d * (K+1) * ((out T S).card + (out U S).card) := by
  obtain ⟨left, upper, mixL⟩ := bounds hl S
  obtain ⟨right, _, mixR⟩ := bounds hr S
  have total : Fintype.card V = d * Fintype.card I := by
    simpa [over] using size_over hl univ
  have hsmall : 2 * (full L T S).card ≤ Fintype.card I := by
    apply Nat.le_of_mul_le_mul_left _ hd
    rw [← total, mul_left_comm]
    exact (Nat.mul_le_mul_left 2 left).trans small
  have nbr : ((over L (full L T S)).image R).card ≤ (S.image R).card :=
    card_le_card (image_subset_image (contains_fibers hl S))
  have exp := (expands _ hsmall).trans (Nat.mul_le_mul_left K (nbr.trans mixR))
  have lbound := Nat.mul_le_mul_left (K + 1)
    (upper.trans (Nat.mul_le_mul_left d mixL))
  have scaled := Nat.mul_le_mul_left d exp
  have rbound := Nat.mul_le_mul_left K right
  have extra : 0 ≤ d * (out U S).card := Nat.zero_le _
  linarith only [lbound, scaled, rbound, extra]

#print axioms size_over
#print axioms contains_fibers
#print axioms slot_expansion

def level (A B C D n i j : ℤ) : ℤ := n * (A*i + B*n) - j * (C*i + D*n)

theorem sweep_update (A B C D n i j x y : ℤ) :
    level A B C D n (i+x) (j+y) =
      level A B C D n i j + x*(n*A-C*j) + y*(-C*i-D*n) - x*y*C ∧
    n*A-C*(j+y) = n*A-C*j-y*C ∧
    -C*(i+x)-D*n = -C*i-D*n-x*C := by
  unfold level
  constructor
  · ring
  constructor <;> ring

/-- If one scan type has affine copy and input progressions with drift h
    and consumption l, eliminate its repetition counter. -/
theorem eliminate_counter (j0 x0 h l t : ℤ) :
    h*(x0 + l*t) - l*(j0 + h*t) = h*x0 - l*j0 := by ring

theorem common_copy (j x y a b c d e f : ℤ)
    (hx : a*x - b*j = c) (hy : d*y - e*j = f) :
    b*d*y - e*a*x = b*f - e*c := by
  have h1 := congrArg (fun t : ℤ ↦ e*t) hx
  have h2 := congrArg (fun t : ℤ ↦ b*t) hy
  dsimp only at h1 h2
  linarith only [h1,h2]

#print axioms sweep_update
#print axioms eliminate_counter
#print axioms common_copy
end TapeLayout
