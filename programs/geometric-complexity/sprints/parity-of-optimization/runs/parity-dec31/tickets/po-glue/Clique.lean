import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Option
import Mathlib.Algebra.Module.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

namespace WallClique

/-- If two labels collide at a gate, any third image must coincide too.
    The only geometric premise apart from parallelism is that the two
    secant lines through a third vertex meet only at that vertex. -/
theorem rigid {X V K : Type*} [AddCommGroup V] [SMul K V]
    (p f : X → V)
    (lines : ∀ i j k, i ≠ j → ∀ a b : K,
      a • (p k - p i) = b • (p k - p j) → a • (p k - p i) = (0 : V))
    (par : ∀ i j, ∃ a : K, f i - f j = a • (p i - p j)) :
    Function.Injective f ∨ ∀ i j, f i = f j := by
  by_cases h : Function.Injective f
  · exact .inl h
  right
  unfold Function.Injective at h
  push_neg at h
  obtain ⟨i, j, he, hn⟩ := h
  have all : ∀ k, f k = f i := by
    intro k
    obtain ⟨a, ha⟩ := par k i
    obtain ⟨b, hb⟩ := par k j
    rw [← he] at hb
    exact sub_eq_zero.mp (ha.trans (lines i j k hn a b (ha.symm.trans hb)))
  exact fun u v => (all u).trans (all v).symm

/-- One basic port per retained nonconstant node, one extra per retained
    maximum. A port goes to a node or a single terminal label.
    The depth is any strictly descending numbering on followed arcs. -/
theorem ports {X I M : Type*} [Fintype X] [Fintype I] [Fintype M]
    (root : I) (dest : I ⊕ M → I ⊕ X)
    (seen : ∀ i, i = root ∨ ∃ e, dest e = .inl i)
    (height : I → ℕ) (carries : I → X → Prop)
    (start : ∀ x, carries root x)
    (step : ∀ i x, carries i x →
      (∃ e, dest e = .inr x) ∨
      ∃ j, height j < height i ∧ carries j x) :
    Fintype.card X ≤ Fintype.card M + 1 := by
  let send : Option (I ⊕ M) → I ⊕ X := fun e =>
    match e with
    | none => .inl root
    | some a => dest a
  have endAt (x : X) (i : I) (h : carries i x) : ∃ e, dest e = .inr x := by
    induction i using (measure height).wf.induction with
    | h i ih =>
      rcases step i x h with done | ⟨j, hj, h'⟩
      · exact done
      · exact ih j hj h'
  have onto : Function.Surjective send := by
    rintro (i | x)
    · rcases seen i with rfl | ⟨e, he⟩
      · exact ⟨none, rfl⟩
      · exact ⟨some e, he⟩
    · obtain ⟨e, he⟩ := endAt x root (start x)
      exact ⟨some e, he⟩
  have size := Fintype.card_le_of_surjective send onto
  rw [Fintype.card_option, Fintype.card_sum, Fintype.card_sum] at size
  omega

/-- Two families of vanishing minors in the matrix whose top row
    is s and whose lower block R is symmetric with diagonal s.
    They force a scalar multiple of a binary outer product. -/
theorem anchored {ι : Type*} (s : ι → ℤ) (R : ι → ι → ℤ)
    (symm : ∀ i j, R i j = R j i)
    (lower : ∀ i j, R i j * R j i = s i * s j)
    (upper : ∀ i j, s i * R i j = s i * s j) :
    ∃ c : ℤ, (∀ i, s i = if s i = 0 then 0 else c) ∧
      ∀ i j, R i j = if s i = 0 then 0 else s j := by
  have row (i j : ι) : R i j = if s i = 0 then 0 else s j := by
    by_cases h : s i = 0
    · have z := lower i j
      rw [symm j i, h, zero_mul] at z
      rw [if_pos h]
      exact (mul_eq_zero.mp z).elim id id
    · rw [if_neg h]
      exact mul_left_cancel₀ h (upper i j)
  by_cases h : ∃ i, s i ≠ 0
  · obtain ⟨i, hi⟩ := h
    refine ⟨s i, ?_, row⟩
    intro j
    by_cases hj : s j = 0
    · simp [hj]
    · have a := symm i j
      rw [row i j, row j i, if_neg hi, if_neg hj] at a
      exact a.trans (if_neg hj).symm
  · push_neg at h
    exact ⟨0, fun j => by simp [h], row⟩

#print axioms rigid
#print axioms ports
#print axioms anchored
end WallClique
