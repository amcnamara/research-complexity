import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Pointwise geometry and iteration for the cross-polytope depth bound.
The index set lists the signed coordinates, including both signs of each.
The measure comparison and applicability to charts are hand arguments. -/

namespace ChartDepth

variable {I : Type*} {p x x' : I → ℝ} {r r' b b' e K : ℝ}

/-- The first cube entry from p towards x occurs at fraction 1/r.
The same inequalities encode the scale of an image before entry. -/
def Entry (p x : I → ℝ) (r : ℝ) : Prop :=
  (∀ i, r * (p i - 1) ≤ p i - x i) ∧
    ∃ i, 1 < p i ∧ r * (p i - 1) = p i - x i

theorem entryExists [Fintype I] (hx : ∀ i, x i < 1) (hp : ∃ i, 1 < p i) :
    ∃ r, 1 < r ∧ Entry p x r := by
  classical
  let faces := Finset.univ.filter (fun i => 1 < p i)
  have mem (i) : i ∈ faces ↔ 1 < p i := by simp [faces]
  obtain ⟨j, hj⟩ := hp
  let ratio := fun i => (p i - x i) / (p i - 1)
  obtain ⟨k, hk, least⟩ := Finset.exists_min_image faces ratio ⟨j, (mem j).2 hj⟩
  have pk := (mem k).1 hk
  have hr : 1 < ratio k := (lt_div_iff₀ (sub_pos.mpr pk)).2 (by linarith [hx k])
  refine ⟨ratio k, hr, ?_, k, pk, div_mul_cancel₀ _ (sub_ne_zero.mpr pk.ne')⟩
  intro i
  by_cases hi : 1 < p i
  · exact (le_div_iff₀ (sub_pos.mpr hi)).1 (least i ((mem i).2 hi))
  · nlinarith only [hx i, mul_nonpos_of_nonneg_of_nonpos
      (sub_nonneg.mpr hr.le) (sub_nonpos.mpr (le_of_not_gt hi))]

theorem entryUnique (h : Entry p x r) (h' : Entry p x r') : r = r' := by
  obtain ⟨i, hi, ei⟩ := h.2
  obtain ⟨j, hj, ej⟩ := h'.2
  exact le_antisymm
    (le_of_mul_le_mul_right ((h.1 j).trans ej.ge) (sub_pos.mpr hj))
    (le_of_mul_le_mul_right ((h'.1 i).trans ei.ge) (sub_pos.mpr hi))

/-- b is the fraction measured *from p*, with b*r = 1 - e*(r-1). -/
noncomputable def move (p x : I → ℝ) (b : ℝ) : I → ℝ :=
  fun i => p i - b * (p i - x i)

theorem scaled (h : Entry p x r) (hb : 0 < b) : Entry p (move p x b) (b * r) := by
  obtain ⟨j, hj, ej⟩ := h.2
  refine ⟨fun i => ?_, j, hj, ?_⟩
  · unfold move
    rw [mul_assoc, sub_sub_cancel]
    exact mul_le_mul_of_nonneg_left (h.1 i) hb.le
  · unfold move
    rw [mul_assoc, ej, sub_sub_cancel]

theorem moveInjective (he : 0 < e) (h : Entry p x r) (h' : Entry p x' r')
    (hr : 1 < r) (hb : 0 < b) (hb' : 0 < b')
    (rate : b * r = 1 - e * (r - 1)) (rate' : b' * r' = 1 - e * (r' - 1))
    (same : move p x b = move p x' b') : x = x' := by
  have first := scaled h hb
  rw [same] at first
  have eq := entryUnique first (scaled h' hb')
  have er : e * (r - 1) = e * (r' - 1) := by linarith only [eq, rate, rate']
  have rr : r = r' := sub_left_inj.mp (mul_left_cancel₀ he.ne' er)
  subst r'
  have bb : b = b' := mul_right_cancel₀ (by linarith : r ≠ 0) eq
  subst b'
  funext i
  have hi := congrFun same i
  unfold move at hi
  exact sub_right_inj.mp (mul_left_cancel₀ hb.ne' (sub_right_inj.mp hi))

theorem transverse (h : Entry p x r) (hr : 1 < r)
    (hx : ∀ i, -1 ≤ x i) (hp : ∃ i, p i = K)
    (hK : 4 ≤ K) (he : 0 < e) (small : e ≤ 1 / 2)
    (rate : b * r = 1 - e * (r - 1)) :
    0 < (K - 1 - 2 * e) / (K + 1) ∧ (K - 1 - 2 * e) / (K + 1) ≤ b ∧ b < 1 := by
  obtain ⟨i, hi⟩ := hp
  have span : r * (K - 1) ≤ K + 1 := by
    have hi' := h.1 i
    rw [hi] at hi'
    linarith [hx i]
  have iden : (b + e) * r = 1 + e := by linarith only [rate]
  have pos : 0 < b + e := pos_of_mul_pos_left
    (iden.symm ▸ (by linarith : 0 < 1 + e)) (by linarith : 0 ≤ r)
  refine ⟨div_pos (by linarith) (by linarith), (div_le_iff₀ (by linarith : 0 < K + 1)).2 ?_, ?_⟩
  · have comp := mul_le_mul_of_nonneg_left span pos.le
    rw [← mul_assoc, iden] at comp
    linarith
  · apply lt_of_mul_lt_mul_right _ (by linarith : 0 ≤ r)
    nlinarith only [rate, hr, mul_pos he (sub_pos.mpr hr)]

theorem strip (h : Entry p x r) (hr : 1 < r) (hx : ∀ i, -1 ≤ x i)
    (he : 0 < e) (hb : 0 < b) (rate : b * r = 1 - e * (r - 1)) :
    (∃ i, 1 < move p x b i) ∧ (∀ i, move p x b i ≤ 1 + 2 * e) := by
  obtain ⟨j, hj, ej⟩ := (scaled h hb).2
  refine ⟨⟨j, ?_⟩, fun i => ?_⟩
  · have hbr : b * r < 1 := by linarith only [rate, mul_pos he (sub_pos.mpr hr)]
    nlinarith only [ej, mul_lt_mul_of_pos_right hbr (sub_pos.mpr hj)]
  · have hi := mul_le_mul_of_nonneg_left (h.1 i) (by linarith : 0 ≤ b + e)
    rw [← mul_assoc, show (b + e) * r = 1 + e by linarith only [rate]] at hi
    unfold move
    linarith only [hi, mul_le_mul_of_nonneg_left (hx i) he.le]

/-- M is cumulative ray measure and N the cumulative number of cones.
The one-layer inequality assumes the geometric disjointness and Jacobian bound. -/
theorem iterate (M N : ℕ → ℝ) {q B : ℝ} (hq : 1 ≤ q) (hB : 0 ≤ B)
    (M0 : M 0 = 0) (N0 : N 0 = 0) (mono : ∀ j, N j ≤ N (j + 1))
    (step : ∀ j, M (j + 1) ≤ q * M j + (N (j + 1) - N j) * B) (h : ℕ) :
    M (h + 1) ≤ q ^ h * (N (h + 1) * B) := by
  induction h with
  | zero => simpa [M0, N0] using step 0
  | succ h ih =>
    have inc := mul_nonneg (sub_nonneg.mpr (mono (h + 1))) hB
    calc
      _ ≤ _ := step (h + 1)
      _ ≤ q * (q ^ h * (N (h + 1) * B)) +
          q ^ (h + 1) * ((N (h + 1 + 1) - N (h + 1)) * B) :=
        add_le_add (mul_le_mul_of_nonneg_left ih (by linarith))
          (le_mul_of_one_le_left inc (one_le_pow₀ hq))
      _ = _ := by rw [pow_succ]; ring

#print axioms entryExists
#print axioms entryUnique
#print axioms scaled
#print axioms moveInjective
#print axioms transverse
#print axioms strip
#print axioms iterate

end ChartDepth
