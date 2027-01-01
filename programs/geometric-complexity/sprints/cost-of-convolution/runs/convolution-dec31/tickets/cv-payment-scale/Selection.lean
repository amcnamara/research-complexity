import Active

/-! Weighted selection for (6). Active.small, Active.boundary and Active.residual
    are the pinned support lemmas of cv-active-control, checked by replay.py.
    No common coefficients are assumed across different prices. -/
namespace PaymentSelection
open Finset Module Active
noncomputable section

variable {I E : Type*} [Fintype I] [AddCommGroup E] [Module ℝ E]

/-- If the total score is at least one threshold per live position, a
    nonnegative dependence on at most rank + 1 rows attains the threshold,
    with each coefficient bounded by the original one. -/
theorem peel {d : I → E} (A : Submodule ℝ E) [FiniteDimensional ℝ A]
    (hd : ∀ i, d i ∈ A) (score : I → ℝ) (t : ℝ) (ht : 0 < t)
    (x : I → ℝ) (hx : Bal d x) (ne : (live x).Nonempty)
    (total : (live x).card * t ≤ ∑ i, x i * score i) :
    ∃ w : I → ℝ, Bal d w ∧ (∀ i, w i ≤ x i) ∧
      (live w).card ≤ finrank ℝ A + 1 ∧ t ≤ ∑ i, w i * score i := by
  classical
  generalize hv : live x = s
  induction s using Finset.strongInductionOn generalizing x with
  | _ s ih =>
    subst s
    obtain ⟨y, hy, yn, sub, bound⟩ := small hx ne A (fun i _ => hd i)
    have ho : ∀ i, i ∉ live x → y i = 0 :=
      fun i hi => off hy.1 (fun h => hi (sub h))
    obtain ⟨c, hc, nn, dec⟩ := boundary hx.1 ho yn
    by_cases done : t ≤ ∑ i, c * y i * score i
    · refine ⟨fun i => c * y i, ⟨fun i => mul_nonneg hc.le (hy.1 i), ?_⟩,
          fun i => sub_nonneg.mp (nn i), ?_, done⟩
      · simp only [mul_smul, ← smul_sum, hy.2, smul_zero]
      · apply le_trans _ bound
        apply card_le_card
        intro i hi
        exact (live_iff y i).mpr (pos_of_mul_pos_right ((live_iff (fun j => c * y j) i).mp hi) hc.le)
    · let z := fun i => x i - c * y i
      have hz : Bal d z := residual hx hy.2 c nn
      have debt : ((live z).card : ℝ) * t < ∑ i, z i * score i := by
        have decrease : ((live z).card : ℝ) + 1 ≤ (live x).card := by
          exact_mod_cast Nat.succ_le_of_lt (card_lt_card dec)
        have less := mul_le_mul_of_nonneg_right decrease ht.le
        simp only [z, sub_mul, sum_sub_distrib]
        linarith only [less, total, not_le.mp done]
      have nz : (live z).Nonempty := by
        apply Classical.byContradiction
        intro hnz
        have zero : ∀ i, z i = 0 := fun i => off (x := z) hz.1 (fun h => hnz ⟨i, h⟩)
        rw [sum_eq_zero (fun i _ => by rw [zero, zero_mul])] at debt
        exact (not_lt.mpr (mul_nonneg (Nat.cast_nonneg _) ht.le)) debt
      obtain ⟨w, hw, smaller, size, mass⟩ := ih _ dec z hz nz debt.le rfl
      exact ⟨w, hw, fun i => (smaller i).trans
        (sub_le_self (x i) (mul_nonneg hc.le (hy.1 i))), size, mass⟩

/-- Use h = twice the permitted positive error radius and δ = 1/b.
    The true entries y at one test cell add up to 2. After the aggregate
    repair, e bounds the row errors and the d restrictions sum to zero. -/
theorem choosePayment (d : I → E) (A : Submodule ℝ E) [FiniteDimensional ℝ A]
    (hd : ∀ i, d i ∈ A) (hz : ∑ i, d i = 0)
    (y e : I → ℝ) (he : ∀ i, 0 ≤ e i) (bill : ∑ i, y i = 2)
    (h δ : ℝ) (hh : 0 < h) (hδ : 0 < δ) (radius : ∑ i, e i ≤ h)
    (count : (Fintype.card I : ℝ) * δ ≤ 1) :
    ∃ w : I → ℝ, Bal d w ∧ (∀ i, w i ≤ 1) ∧ (live w).card ≤ finrank ℝ A + 1 ∧
      δ ≤ ∑ i, w i * y i ∧ (∑ i, w i * e i) ≤ h * ∑ i, w i * y i := by
  classical
  let x : I → ℝ := fun _ => 1
  have hx : Bal d x := ⟨fun _ => zero_le_one, by simpa [x] using hz⟩
  have ne : (live x).Nonempty := by
    by_contra no
    have zero : ∀ i, x i = 0 := fun i => off hx.1 (fun h => no ⟨i, h⟩)
    have ys : (∑ i, y i) = 0 :=
      sum_eq_zero fun i _ => False.elim (one_ne_zero (zero i))
    linarith
  have total : (live x).card * (h * δ) ≤ ∑ i, x i * (h * y i - e i) := by
    have cardx : (live x).card = Fintype.card I := by simp [live, x]
    simp only [cardx, x, one_mul, sum_sub_distrib, ← mul_sum, bill]
    linarith only [mul_le_mul_of_nonneg_left count hh.le, radius]
  obtain ⟨w, hw, lim, size, score⟩ :=
    peel A hd (fun i => h * y i - e i) (h * δ) (mul_pos hh hδ) x hx ne total
  have equiv : (∑ i, w i * (h * y i - e i)) =
      h * (∑ i, w i * y i) - ∑ i, w i * e i := by
    rw [mul_sum, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [equiv] at score
  have err : 0 ≤ ∑ i, w i * e i :=
    sum_nonneg fun i _ => mul_nonneg (hw.1 i) (he i)
  refine ⟨w, hw, lim, size, ?_, ?_⟩
  · by_contra! less
    linarith only [score, err, mul_lt_mul_of_pos_left less hh]
  · linarith only [score, mul_pos hh hδ]

end
end PaymentSelection

#print axioms PaymentSelection.peel
#print axioms PaymentSelection.choosePayment
