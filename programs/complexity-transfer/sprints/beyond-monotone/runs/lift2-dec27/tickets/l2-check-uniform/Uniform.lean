import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators

/- Independent checks for a fixed graph, so L has one argument only.
   Costs, expansion and integer rounding enter as explicit hypotheses. -/
namespace UniformCheck

/-- One fixed host has two sets of vertices, guest and reservoir.
    Each guest vertex has a distinct matching endpoint in the reservoir.
    The hypotheses use the matching on each side and the reservoir cut. -/
theorem anchoredCut (x y n m boundary δ : ℝ)
    (pos : 0 < δ) (half : 2 * (x + y) ≤ n + m)
    (matched : x ≤ y + boundary)
    (matchedOut : n - x ≤ (m - y) + boundary)
    (core : δ * min y (m - y) ≤ boundary) :
    δ * (x + y) ≤ (2 + δ) * boundary := by
  have aux : x + y ≤ 2 * min y (m - y) + boundary := by
    rcases le_total y (m-y) with h | h
    · rw [min_eq_left h]
      linarith
    · rw [min_eq_right h]
      linarith
  linarith [mul_le_mul_of_nonneg_left aux pos.le]

/-- Each gate allowance has either reached the tail, or has a tested
    allowance at least as large, with scale lost by a bounded factor.
    The cost bound and scale are measured in the same units as in the text. -/
theorem simultaneous
    (L D : ℕ → ℝ) (tested : ℕ → Prop) (A T F B : ℝ)
    (mono : Antitone L) (base : 1 ≤ B)
    (tail : ∀ k, B ≤ L k)
    (nonneg : 0 ≤ T) (fac : 0 ≤ F) (amp : 0 ≤ A)
    (covers : ∀ k, D k ≤ T * B ∨ ∃ j, k ≤ j ∧ tested j ∧ D k ≤ F * D j)
    (lower : ∀ j, tested j → D j ≤ A * L j) :
    ∀ k, B + D k ≤ (1 + T + F*A) * L k := by
  intro k
  have zero : 0 ≤ L k := le_trans zero_le_one (le_trans base (tail k))
  have fa := mul_nonneg (mul_nonneg fac amp) zero
  have tl := mul_le_mul_of_nonneg_left (tail k) nonneg
  have tz := mul_nonneg nonneg zero
  rcases covers k with h | ⟨j, hkj, hj, h⟩
  · linarith [tail k]
  · have hjk := mul_le_mul_of_nonneg_left (mono hkj) amp
    have key := mul_le_mul_of_nonneg_left (le_trans (lower j hj) hjk) fac
    linarith [tail k]

#print axioms anchoredCut
#print axioms simultaneous

section Images
open Finset
abbrev Bit := ZMod 2
variable {I V E : Type} (star : V → Finset E)
    (word : ∀ w, (↥(star w) → Bit) → Prop)

/-- Rows are local at the receiving vertex. The address of block j is zero
    on every edge incident with the vertices of any other block i.
    The arbitrary ports outside all blocks are set to one. -/
theorem jointRow [Fintype I] (inside : I → V → Prop)
    (free : ∀ w, (∀ i, ¬ inside i w) → ∀ a, word w a)
    (pos : ∀ j, ∃ x : E → Bit,
      (∀ w, inside j w → word w (fun e => x e.val)) ∧
      (∀ i, j ≠ i → ∀ w, inside i w → ∀ e ∈ star w, x e = 0)) :
    ∃ x : E → Bit, ∀ w, word w (fun e => x e.val) := by
  classical
  choose x hx using pos
  refine ⟨fun e => ∑ j, x j e, fun w => ?_⟩
  by_cases h : ∃ i, inside i w
  · obtain ⟨i, hi⟩ := h
    have eq : (fun e : ↥(star w) => ∑ j, x j e.val) = (fun e => x i e.val) := by
      funext e
      apply sum_eq_single_of_mem i (mem_univ _)
      exact fun j _ hji => (hx j).2 i hji w hi e.val e.property
    rw [eq]
    exact (hx i).1 w hi
  · exact free w (fun i hi => h ⟨i, hi⟩) _

/-- A single bad block. The slope on external edges vanishes. At each
    exterior vertex all tuples are allowed, regardless of other blocks. -/
theorem oneBad (inside : V → Prop) (charge mark : V → Bit) (mask slope : E → Bit)
    (boundary : ∀ w, (∑ e : ↥(star w), mask e.val) = charge w + mark w)
    (exterior : ∀ w, ¬ inside w → mark w = 0 ∧ ∀ e ∈ star w, slope e = 0)
    (bad : ∀ w, inside w → ∀ a, word w a →
      (∑ e : ↥(star w), slope e.val * a e) = mark w) :
    ∃ table : E → Bit → Bit, ∀ w a, word w a →
      (∑ e : ↥(star w), table e.val (a e)) = charge w := by
  classical
  refine ⟨fun e b => mask e + slope e * b, fun w a ha => ?_⟩
  have h : (∑ e : ↥(star w), slope e.val * a e) = mark w := by
    by_cases h : inside w
    · exact bad w h a ha
    · rw [(exterior w h).1]
      apply sum_eq_zero
      exact fun e _ => by rw [(exterior w h).2 e.val e.property, zero_mul]
  rw [sum_add_distrib, boundary w, h, add_assoc,
      (show ∀ a : Bit, a + a = 0 by decide) (mark w), add_zero]

end Images

/-- Eliminate one NOT on a conjunction of two different partial problems.
    The downstream circuit f may have arbitrary later negations.
    Only one of the two restricted circuits needs to be kept. -/
theorem halve {X Y : Type} (P N : X → Prop) (U V : Y → Prop)
    (top : Y) (ht : U top) (g : X → Y → Bool) (f : X → Y → Bool → Bool)
    (low : ∀ x, g x top = false → ∀ y, g x y = false)
    (acc : ∀ x y, P x → U y → f x y (!(g x y)) = true)
    (rej : ∀ x y, N x ∨ V y → f x y (!(g x y)) = false) :
    (∃ x, P x ∧ (∀ y, U y → f x y true = true) ∧
      (∀ y, V y → f x y true = false)) ∨
    ((∀ x, P x → (g x top && f x top false) = true) ∧
      (∀ x, N x → (g x top && f x top false) = false)) := by
  classical
  by_cases h : ∃ x, P x ∧ g x top = false
  · obtain ⟨x, hp, hx⟩ := h
    refine .inl ⟨x, hp, fun y hy => ?_, fun y hy => ?_⟩
    · simpa only [low x hx y, Bool.not_false] using acc x y hp hy
    · simpa only [low x hx y, Bool.not_false] using rej x y (.inr hy)
  · refine .inr ⟨fun x hx => ?_, fun x hx => ?_⟩
    · cases e : g x top with
      | false => exact (h ⟨x,hx,e⟩).elim
      | true => simpa [e] using acc x top hx ht
    · cases e : g x top with
      | false => rfl
      | true => simpa [e] using rej x top (.inl hx)

#print axioms jointRow
#print axioms oneBad
#print axioms halve
end UniformCheck
