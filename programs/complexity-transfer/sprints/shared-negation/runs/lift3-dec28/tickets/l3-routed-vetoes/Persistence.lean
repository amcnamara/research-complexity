import Mathlib.Tactic

namespace LiftThree.Guard.Persistence

/-- For an increasing pair a hit persists at both positions exactly
    when the lower acceptance and upper non-veto both hold. -/
theorem held (a b c d : Prop) (inc : a → c) (veto : b → d) :
    ((a ∧ ¬ b) ∧ (c ∧ ¬ d)) ↔ a ∧ ¬ d := by
  tauto

/-- At one prefix, losing a hit with growing permissions forces
    a strict rise in the deployed veto count. -/
theorem rise {ι : Type} [Fintype ι] (b c : ι → ℕ)
    (up : ∀ i, b i ≤ c i) (i : ι) (h : b i < c i) :
    ∑ j, b j < ∑ j, c j :=
  Finset.sum_lt_sum (fun j _ => up j) ⟨i, Finset.mem_univ i, h⟩

/-- The top level contributes only through the terminal strip.
    Here all levels are bounded at once, including this strip. -/
theorem gaps (G : ℕ → ℕ) (mon : Monotone G)
    (n d : ℕ) (S : Finset ℕ) (C : Finset ℕ)
    (levels : ∀ i ∈ C, G i ∈ S)
    (inside : ∀ i ∈ C, i ≤ n)
    (step : ∀ i ∈ C, i + d ≤ n → G i < G (i + d)) :
    C.card ≤ S.card * d := by
  have one (q : ℕ) : (C.filter fun i => G i = q).card ≤ d := by
    let T := C.filter fun i => G i = q
    by_cases h : T.Nonempty
    · let k := T.min' h
      have hk : k ∈ T := Finset.min'_mem T h
      obtain ⟨hc, he⟩ := Finset.mem_filter.mp hk
      have sub : T ⊆ Finset.Ico k (k+d) := by
        intro j hj
        obtain ⟨jc, je⟩ := Finset.mem_filter.mp hj
        refine Finset.mem_Ico.mpr ⟨T.min'_le j hj, ?_⟩
        by_contra! fail
        have inc := (step k hc (fail.trans (inside j jc))).trans_le (mon fail)
        rw [he, je] at inc
        exact (lt_irrefl _ inc)
      exact (Finset.card_le_card sub).trans (by simp)
    · change T.card ≤ d
      simp [Finset.not_nonempty_iff_eq_empty.mp h]
  have sub : C ⊆ S.biUnion (fun q => C.filter fun i => G i = q) := by
    intro i hi
    exact Finset.mem_biUnion.mpr ⟨G i, levels i hi, Finset.mem_filter.mpr ⟨hi, rfl⟩⟩
  refine (Finset.card_le_card sub).trans (Finset.card_biUnion_le.trans ?_)
  simpa using (Finset.sum_le_sum (s := S) (fun i _ => one i))

/-- Integrate the charge and absorb all pre-masking errors. -/
theorem ratio (α η free slow fee : ℝ)
    (cover : α ≤ free + slow)
    (persistence : slow ≤ 2*η+fee) (budget : η ≤ α/4) :
    α ≤ 2*(free + fee) := by linarith

/-- One stride moves exactly one bin in the sharp construction. -/
theorem stride (W p d w : ℕ) (hd : 0 < d) (hw : 0 < w) :
    (W + w*((p+d)/d))/w = (W + w*(p/d))/w + 1 := by
  rw [Nat.add_div_right p hd, Nat.mul_add, Nat.mul_one, ← Nat.add_assoc,
    Nat.add_div_right _ hw]

/-- One cube row contributes exactly this sign when the two copies
    of at least one coordinate coincide. -/
theorem doubled (d : ℕ) (f g : Fin d → ZMod 2) :
    ∑ t : Fin d → Bool, (∏ i, if t i then g i else f i) =
    ∏ i, (f i + g i) := by
  classical
  have h := Fintype.prod_sum (fun i (b : Bool) => if b then g i else f i)
  simpa [Fintype.sum_bool, add_comm] using h.symm

/-- Dropping a bounded factor before doubling an axis, in unnormalized form. -/
theorem dropFactor {ι : Type} (S : Finset ι) (a b : ι → ℝ)
    (ha : ∀ i ∈ S, |a i| ≤ 1) :
    (∑ i ∈ S, a i * b i)^2 ≤ (S.card : ℝ) * ∑ i ∈ S, b i ^ 2 := by
  have p : ∑ i ∈ S, a i ^ 2 ≤ ∑ _i ∈ S, (1 : ℝ) := by
    apply Finset.sum_le_sum
    intro i hi
    have h := abs_le.mp (ha i hi)
    nlinarith [h.1, h.2]
  have q := Finset.sum_mul_sq_le_sq_mul_sq S a b
  refine q.trans (mul_le_mul_of_nonneg_right ?_ (by positivity))
  simpa using p

#print axioms doubled
#print axioms dropFactor

#print axioms held
#print axioms rise
#print axioms gaps
#print axioms ratio
#print axioms stride


end LiftThree.Guard.Persistence
