import Mathlib.Tactic

/-! A lift at the probe flat depends only on the old kernel in V.
The result works for either choice of extra column contribution.
The matrix construction and supply of separating probes are external. -/
namespace LiftThree.Demand

section Projection
variable {X B F : Type*} [AddCommGroup X] [AddCommGroup B] [AddCommGroup F]
    (V : AddSubgroup X) (Q : X →+ B) (π : X →+ F)

/-- Equation (7), written with subtraction. Here e is the actual contribution
of the extra column, p represents it in V and v represents the request. -/
theorem atFlat {v p e : X} (hv : v ∈ V) (hp : p ∈ V) (he : Q e = Q p) :
    (∃ u ∈ V, π u = 0 ∧ Q (u + e) = Q v) ↔
    ∃ k ∈ V, Q k = 0 ∧ π k = π (v - p) := by
  constructor
  · rintro ⟨u, hu, hz, hi⟩
    rw [map_add, he] at hi
    refine ⟨v - p - u, V.sub_mem (V.sub_mem hv hp) hu, ?_, ?_⟩
    · rw [map_sub, map_sub, ← hi]
      abel
    · rw [map_sub, hz, sub_zero]
  · rintro ⟨k, hk, hz, hi⟩
    refine ⟨v - p - k, V.sub_mem (V.sub_mem hv hp) hk, ?_, ?_⟩
    · rw [map_sub, hi, sub_self]
    · rw [map_add, he, map_sub, hz, sub_zero, map_sub, sub_add_cancel]

/-- An observable killing the effective kernel forces the bit of every
actual lift, whenever the contribution is normalized to that bit. -/
theorem forced {Z : Type*} [AddCommGroup Z] (Y : F →+ Z)
    (kill : ∀ k ∈ V, Q k = 0 → Y (π k) = 0)
    {v p e : X} (hv : v ∈ V) (hp : p ∈ V) (he : Q e = Q p)
    (witness : ∃ u ∈ V, π u = 0 ∧ Q (u + e) = Q v) :
    Y (π v) = Y (π p) := by
  obtain ⟨k, hk, hz, hi⟩ := (atFlat V Q π hv hp he).mp witness
  have h := kill k hk hz
  rw [hi, map_sub, map_sub] at h
  exact sub_eq_zero.mp h

/-- Each projected value attainable on V still has a lift if the missing
equations can be supplied by the kernel and one permitted contribution. -/
theorem unchanged (extra : Set X)
    (cover : ∀ v ∈ V, ∃ e ∈ extra, ∃ p ∈ V, Q e = Q p ∧
      ∃ k ∈ V, Q k = 0 ∧ π k = π (v - p))
    (inside : ∀ e ∈ extra, ∃ p ∈ V, Q e = Q p) :
    {b | ∃ v ∈ V, Q v = b} =
    {b | ∃ e ∈ extra, ∃ u ∈ V, π u = 0 ∧ Q (u + e) = b} := by
  ext b
  constructor
  · rintro ⟨v, hv, rfl⟩
    obtain ⟨e, he, p, hp, heq, k⟩ := cover v hv
    exact ⟨e, he, (atFlat V Q π hv hp heq).mpr k⟩
  · rintro ⟨e, he, u, hu, _, rfl⟩
    obtain ⟨p, hp, heq⟩ := inside e he
    exact ⟨u + p, V.add_mem hu hp, by rw [map_add, map_add, heq]⟩

/-- The single compulsory operand taking nonzero value under the normal
forces a kernel direction taking the same value. -/
theorem necessary (x : X →+ F) {v u : X} (hv : v ∈ V) (hu : u ∈ V)
    (hits : Q v = Q u) (flat : x u = 0) :
    ∃ k ∈ V, Q k = 0 ∧ x k = x v := by
  exact ⟨v - u, V.sub_mem hv hu, by rw [map_sub, hits, sub_self],
    by rw [map_sub, flat, sub_zero]⟩

end Projection

/-- A single distinguishing input per pair suffices, even if the rest
of the gate evaluations, counts and selectors are shared. -/
theorem wirePrice {I X : Type*} [Fintype I] (ports gates : ℕ)
    (eval : Fin (ports + 2 + gates) → X → Bool)
    (readout : I → Fin (ports + 2 + gates))
    (separate : ∀ i j, i ≠ j → ∃ x, eval (readout i) x ≠ eval (readout j) x) :
    Fintype.card I ≤ ports + 2 + gates := by
  have inj : Function.Injective readout := by
    intro i j h
    by_contra ne
    obtain ⟨x, hx⟩ := separate i j ne
    exact hx (by rw [h])
  simpa using Fintype.card_le_of_injective readout inj

#print axioms atFlat
#print axioms forced
#print axioms unchanged
#print axioms necessary
#print axioms wirePrice

end LiftThree.Demand
