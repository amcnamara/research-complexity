import Mathlib.Order.WellFoundedSet
import Mathlib.Data.Fintype.Pi

/-! The finite replacement step for connected histograms. -/
namespace PlainBalls
variable {ι : Type} [Fintype ι]

private def bottom (s : Set (ι → ℕ)) : Set (ι → ℕ) :=
  {x | x ∈ s ∧ ∀ y ∈ s, ¬ y < x}

private theorem finite_bottom (s : Set (ι → ℕ)) : (bottom s).Finite := by
  by_contra h
  let e := Set.Infinite.natEmbedding (bottom s) h
  let u := fun n ↦ (e n).val
  obtain ⟨g, hg⟩ := (Pi.isPWO (bottom s)).exists_monotone_subseq
    (f := u) (fun n ↦ (e n).property)
  have hle : u (g 0) ≤ u (g 1) := hg (Nat.zero_le 1)
  have hne : u (g 0) ≠ u (g 1) :=
    fun eq ↦ Nat.zero_ne_one (g.injective (e.injective (Subtype.ext eq)))
  exact (e (g 1)).property.2 _ (e (g 0)).property.1 (lt_of_le_of_ne hle hne)

private theorem smaller {s : Set (ι → ℕ)} {x : ι → ℕ} (hx : x ∈ s) :
    ∃ b ∈ bottom s, b ≤ x := by
  let t := {b ∈ s | b ≤ x}
  have ne : t.Nonempty := ⟨x, hx, le_rfl⟩
  have wf := (Pi.isPWO t).isWF
  have hm := wf.min_mem ne
  exact ⟨wf.min ne, ⟨hm.1, fun y hy lt ↦
    wf.not_lt_min ne (show y ∈ t from ⟨hy, lt.le.trans hm.2⟩) lt⟩, hm.2⟩

/-- Period zero designates an exceptional coordinate. Natural remainder
    at zero keeps its entire value. Every other coordinate can be padded
    by the histogram of an actual pure supplier. -/
theorem replacements (s : Set (ι → ℕ)) (p : ι → ℕ) (bound : ℕ)
    (outside : ∀ x ∈ s, ∀ i, p i = 0 → x i ≤ bound) :
    ∃ bases : Set (ι → ℕ), bases.Finite ∧ bases ⊆ s ∧
      ∀ x ∈ s, ∃ b ∈ bases, ∃ copies : ι → ℕ,
        ∀ i, x i = b i + p i * copies i := by
  classical
  let frame := ∀ i, Fin (bound + p i + 1)
  letI : Fintype frame := inferInstanceAs (Fintype (∀ i, Fin (bound + p i + 1)))
  let fibre := fun a : frame ↦ {x ∈ s | ∀ i, x i % p i = (a i).val}
  let bases := ⋃ a : frame, bottom (fibre a)
  refine ⟨bases, Set.finite_iUnion (fun a ↦ finite_bottom (fibre a)), ?_, ?_⟩
  · intro b hb
    obtain ⟨a, ha⟩ := Set.mem_iUnion.mp hb
    exact ha.1.1
  intro x hx
  have fits (i : ι) : x i % p i < bound + p i + 1 := by
    by_cases h : p i = 0
    · have := outside x hx i h
      rw [h, Nat.mod_zero]
      omega
    have := Nat.mod_lt (x i) (Nat.pos_of_ne_zero h)
    omega
  let a : frame := fun i ↦ ⟨_, fits i⟩
  obtain ⟨b, hb, hle⟩ := smaller (show x ∈ fibre a from ⟨hx, fun _ ↦ rfl⟩)
  refine ⟨b, Set.mem_iUnion.mpr ⟨a, hb⟩, fun i ↦ x i / p i - b i / p i, ?_⟩
  intro i
  have hr : b i % p i = x i % p i := hb.1.2 i
  have hm := Nat.mod_add_div (b i) (p i)
  rw [hr] at hm
  have hk := Nat.div_le_div_right (c := p i) (hle i)
  have hmul := Nat.mul_le_mul_left (p i) hk
  rw [Nat.mul_sub]
  have := Nat.mod_add_div (x i) (p i)
  omega

/-- Use the number of large unsupplied components rather than a division
    with rounding. This covers both Section 6 and the mixed estimate (3). -/
theorem absorb (n s b d a p y large : ℕ)
    (large_cost : (2 * b * d + 1) * large ≤ n)
    (remainder : y ≤ p + (2 * d + a) * s + d * large)
    (no_step : n ≤ b * (y + 1)) :
    n ≤ 2 * b * (p + 2 * d + a + 1) * (s + 1) := by
  have h := no_step.trans (Nat.mul_le_mul_left b (Nat.add_le_add_right remainder 1))
  have cancel : 2 * (b * (d * large)) ≤ n := by
    rw [Nat.add_mul] at large_cost
    rw [← Nat.mul_assoc, ← Nat.mul_assoc]
    exact le_trans (Nat.le_add_right _ _) large_cost
  have small : n ≤ 2 * (b * (p + (2 * d + a) * s + 1)) := by
    rw [Nat.add_right_comm _ (d * large) 1, Nat.mul_add] at h
    omega
  refine small.trans ?_
  rw [← Nat.mul_assoc, Nat.mul_assoc (2 * b)]
  apply Nat.mul_le_mul_left
  rw [Nat.mul_add _ s 1, Nat.mul_one]
  have h' : (2 * d + a) * s ≤ (p + 2 * d + a + 1) * s :=
    Nat.mul_le_mul_right s (by omega)
  omega

#print axioms replacements
#print axioms absorb
end PlainBalls
