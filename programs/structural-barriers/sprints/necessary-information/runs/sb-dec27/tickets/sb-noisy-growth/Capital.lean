import Small

/-! A step here is one matched edge, with W its set of distinct rows.
Vertex-disjoint edges in a round can be applied in any sequential order. -/

namespace JointReport
variable {I : Type*} [DecidableEq I]

def adjust (h : I → ℤ) (W : Finset I) (a : I) (i : I) : ℤ :=
  h i + (if i ∈ W then 1 else 0) - (if i = a then 101 else 0)

inductive Run : ℕ → (I → ℤ) → Prop where
  | init : Run 0 (fun _ => 4000)
  | pay {h : I → ℤ} {k : ℕ} (before : Run k h) (W : Finset I) (a : I)
      (mem : a ∈ W) (size : W.card ≤ 100) (live : ∀ i ∈ W, 0 < h i) :
      Run (k+1) (adjust h W a)

variable [Fintype I]

lemma paid (h : I → ℤ) (W : Finset I) (a : I) (size : W.card ≤ 100) :
    (∑ i, adjust h W a i) ≤ (∑ i, h i) - 1 := by
  have rise : (∑ i : I, if i ∈ W then (1:ℤ) else 0) = W.card := by
    rw [← Finset.sum_filter]
    have r : Finset.univ.filter (fun i => i ∈ W) = W := by ext; simp
    simp [r]
  have fall : (∑ i : I, if i = a then (101:ℤ) else 0) = 101 := by simp
  simp only [adjust, Finset.sum_sub_distrib, Finset.sum_add_distrib, rise, fall]
  have limit : (W.card:ℤ) ≤ 100 := by exact_mod_cast size
  linarith

lemma ledger {k : ℕ} {h : I → ℤ} (r : Run k h) :
    (∀ i, -99 ≤ h i) ∧ (∑ i, h i) ≤ 4000 * (Fintype.card I:ℤ) - (k:ℤ) := by
  induction r with
  | init =>
    constructor
    · intro i
      norm_num
    · simp [mul_comm]
  | @pay h k _ W a mem size live ih =>
    constructor
    · intro i
      unfold adjust
      by_cases eq : i = a
      · subst i
        simp only [mem, if_true]
        linarith [live a mem]
      · simp only [eq, if_false, sub_zero]
        split <;> linarith [ih.1 i]
    · push_cast
      linarith [ih.2, paid h W a size]

theorem cap {k : ℕ} {h : I → ℤ} (r : Run k h) :
    k ≤ 4099 * Fintype.card I := by
  obtain ⟨floorBound, total⟩ := ledger r
  have low := Finset.sum_le_sum (s := Finset.univ) fun i _ => floorBound i
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at low
  have bound : (k:ℤ) ≤ 4099 * (Fintype.card I:ℤ) := by linarith
  exact_mod_cast bound

#print axioms paid
#print axioms cap
end JointReport
