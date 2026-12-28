import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite implications of the work-clock argument. The tape, key, legality
   of splicing, spacing, and movement implementation are external. -/
namespace DelayColumn

/-- Per cut, choose a witnessing interior for each realized key. Splicing
    each history into its witness must preserve the physical first slot.
    Cancellation recovers the exterior count vector from a completion. -/
theorem histories {History Key Word : Type} [Fintype History] [Fintype Key]
    {n : ℕ} (key : History → Key) (word : History → Word)
    (index : Key → Word → Fin n)
    (inside : Key → Fin 5 → ℕ) (outside : History → Fin 5 → ℕ)
    (zeros : Word → Fin 5 → ℕ)
    (splice : ∀ h i, zeros (word h) i = inside (key h) i + outside h i)
    (completions : ∀ h h', key h = key h' →
      index (key h) (word h) = index (key h') (word h') → word h = word h')
    (det : ∀ h h', key h = key h' → outside h = outside h' → h = h') :
    Fintype.card History ≤ Fintype.card Key * n := by
  let f : History → Key × Fin n := fun h => (key h, index (key h) (word h))
  have inj : Function.Injective f := by
    intro h g he
    have hk : key h = key g := congrArg Prod.fst he
    have hw := completions h g hk (congrArg Prod.snd he)
    apply det h g hk
    funext i
    have hs := splice h i
    rw [hw, hk, splice g i] at hs
    exact (Nat.add_left_cancel hs).symm
  simpa using Fintype.card_le_of_injective f inj

/-- Test marks only, with 0 the saved point and a late sentinel at the top. -/
def seek (early : ℕ → Bool) : ℕ → ℕ → ℕ → ℕ
  | 0, lo, _ => lo
  | fuel+1, lo, hi =>
    if hi ≤ lo+1 then lo else
    let mid := (lo+hi)/2
    if early mid then seek early fuel mid hi else seek early fuel lo mid

/-- Even with arbitrary failures, the result is a tested early point. -/
theorem sound (early : ℕ → Bool) (fuel lo hi : ℕ) (good : early lo = true) :
    early (seek early fuel lo hi) = true := by
  induction fuel generalizing lo hi with
  | zero => exact good
  | succ n ih =>
    rw [seek]
    split
    · exact good
    · dsimp only
      split
      · exact ih _ _ ‹_›
      · exact ih _ _ good

/-- On positives only, a threshold at the last pre-event move suffices.
    The procedure can afford late tests that never reach the requested mark. -/
theorem complete (early : ℕ → Bool) (last : ℕ)
    (threshold : ∀ i, early i = true ↔ i ≤ last)
    (fuel lo hi : ℕ) (left : lo ≤ last) (right : last < hi)
    (budget : hi-lo ≤ 2^fuel) : seek early fuel lo hi = last := by
  induction fuel generalizing lo hi with
  | zero =>
    rw [seek]
    simp only [pow_zero] at budget
    omega
  | succ n ih =>
    rw [pow_succ] at budget
    rw [seek]
    split
    · omega
    · dsimp only
      split
      · rename_i h
        exact ih _ _ ((threshold _).mp h) right (by omega)
      · rename_i h
        rw [threshold] at h
        exact ih _ _ left (by omega) (by omega)

/-- Some separating band charges its crossing count against total motion.
    The additive log-sized field represented by u still pays for the trip. -/
theorem transport {α : Type} (bands : Finset α) (k : α → ℕ)
    (d u T : ℕ) (far : 8 < d) (many : d ≤ bands.card + 5)
    (total : ∑ i ∈ bands, k i ≤ T) :
    ∃ i ∈ bands, (d + 4) * (u + k i) ≤ (d + 4) * u + 4*T := by
  have hpos : 0 < bands.card := by omega
  have av : ∃ i ∈ bands, bands.card * k i ≤ T := by
    by_contra! h
    have hlt := Finset.sum_lt_sum_of_nonempty (Finset.card_pos.mp hpos) h
    rw [Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum] at hlt
    exact (not_lt_of_ge (Nat.mul_le_mul_left bands.card total)) hlt
  obtain ⟨i, hi, small⟩ := av
  refine ⟨i, hi, ?_⟩
  rw [mul_add]
  apply Nat.add_le_add_left
  calc
    _ ≤ 4 * bands.card * k i := Nat.mul_le_mul_right _ (by omega)
    _ ≤ 4 * T := by rw [mul_assoc]; exact Nat.mul_le_mul_left _ small

/-- The signed matching is represented as a total mate map with arbitrary
    values at unused slots. delta may be zero when the clock resets timing. -/
theorem twoRates (mate : ℤ → ℤ) (p r i j L d e f delta r₁ r₂ : ℤ)
    (truth : mate p = r) (distinct : i ≠ j) (pos : 0 < L)
    (first : mate r₁ = p + i * L * d) (second : mate r₂ = p + j * L * d)
    (back : mate (p + i * L * d) = r₁)
    (timed : r₁ = r + L * e + delta * (i * L * d))
    (last₁ : (r₁ - r) + L * f = 0) (last₂ : (r₂ - r) + L * f = 0) :
    d = 0 ∧ e = 0 ∧ f = 0 := by
  have hr : r₁ = r₂ := by linarith
  rw [← hr, first] at second
  have h : (i - j) * L * d = 0 := by
    rw [sub_mul, sub_mul]
    linarith
  have hd := (mul_eq_zero.mp h).resolve_left
    (mul_ne_zero (sub_ne_zero.mpr distinct) (ne_of_gt pos))
  simp only [hd, mul_zero, add_zero, truth] at back timed
  have he : L * e = 0 := by linarith
  have hf : L * f = 0 := by linarith
  exact ⟨hd, (mul_eq_zero.mp he).resolve_left (ne_of_gt pos),
    (mul_eq_zero.mp hf).resolve_left (ne_of_gt pos)⟩

#print axioms histories
#print axioms sound
#print axioms complete
#print axioms transport
#print axioms twoRates

end DelayColumn
