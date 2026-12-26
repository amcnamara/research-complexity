import Slices

/-! The controller gauge in a noncommutative group, and the matching
separation premise for a fixed alphabet and a fixed walk length. -/

namespace Transport

section Gauge

variable {S T G : Type} [Group G] (τ : S → T → G) (a : S) (b : T)

def rectangle (s : S) (t : T) : G :=
  τ a b * (τ a t)⁻¹ * τ s t * (τ s b)⁻¹

def label (x : G) (s : S) (t : T) : G := x * τ s t * (τ s b)⁻¹

theorem horizontal (x : G) (s r : S) (t : T) :
    label τ b x s t * (rectangle τ a b s t)⁻¹ * rectangle τ a b r t =
    label τ b x r t := by
  simp [label, rectangle, mul_assoc]

theorem vertical (x x' : G) (s : S) (t u : T) (h : x * τ s t = x' * τ s u) :
    label τ b x s t = label τ b x' s u := by
  simp only [label, h]

/-- Ignore an exceptional set of controller pairs. Between good endpoints
a horizontal step preserves a left coset of K, with no normality assumption. -/
theorem good_step (K : Subgroup G) (x : G) (s r : S) (t : T)
    (hs : rectangle τ a b s t ∈ K) (hr : rectangle τ a b r t ∈ K) :
    ∃ k ∈ K, label τ b x s t * k = label τ b x r t := by
  exact ⟨_, K.mul_mem (K.inv_mem hs) hr, by rw [← mul_assoc]; apply horizontal⟩

end Gauge

open Cslib Cslib.RotationMap Cslib.CryptoNotes.MonotoneMatching

/-- This uses only the general powered walk lemma from the earlier ticket.
The primitive graph need not arise from a zig-zag product. -/
theorem uniform_seed (A : Type) [Fintype A] [Nonempty A] (k : ℕ) :
    ∃ t > 0, ∃ m₀ : ℕ, ∀ (P : Type) [Fintype P] [Nonempty P] [DecidableEq P]
      (W : RotationMap P A)
      (perms : ∀ i, Function.Bijective (fun x => W.neighbor x i)),
      (W.pow k).spectralExpansion ≤ 1 / 2 → m₀ ≤ Fintype.card P →
      HardToSeparate (blowUp (Masked.paths W perms k) (Fin t))
        (2 ^ (2 * Fintype.card P)) := by
  obtain ⟨t, ht, m, hard⟩ := blowUp_hard (Fin k → A)
  refine ⟨t, ht, m, ?_⟩
  intro P _ _ _ W perms gap large
  exact hard _ _ (Masked.expansion W perms k gap) large

#print axioms good_step
#print axioms vertical
#print axioms uniform_seed

end Transport
