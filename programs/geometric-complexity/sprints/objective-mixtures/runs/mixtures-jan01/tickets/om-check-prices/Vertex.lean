import Mixtures

/- Fixed marginal test on the historical score table. -/
namespace PriceVertex
open Finset

/-- For either tilt the best index is unique, even when the nominal
    bound on alpha is attained. The actual drop lies strictly inside. -/
theorem strict_slot {K H d u : ℝ} (hk : 0 < K) (hu : 0 ≤ u) (hU : u ≤ H)
    (lo : H-K < 2*K*d) (hi : 2*K*d < K) (m : ℤ) (hm : m ≠ 0) :
    2*K*d*m - K*(m:ℝ)^2 + u*(d-m) < u*d := by
  have neg : (m:ℝ) * (2*K*d - K*m - u) < 0 := by
    rcases lt_or_gt_of_ne hm with h | h
    · have h1 : (m:ℝ) ≤ -1 := by exact_mod_cast (show m ≤ -1 by omega)
      have h2 : K*m ≤ K*(-1) := mul_le_mul_of_nonneg_left h1 hk.le
      exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
    · have h1 : (1:ℝ) ≤ m := by exact_mod_cast (show 1 ≤ m by omega)
      have h2 : K*1 ≤ K*m := mul_le_mul_of_nonneg_left h1 hk.le
      exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
  linarith

variable {R V : Type} [Fintype V]

/-- The maximizing generator may have ceased to be a vertex. One
    decomposition on the actual vertices works for every row. -/
theorem simultaneous (score : R → V → ℝ) (cap : R → ℝ) (p : V → ℝ)
    (hp : ∀ v, 0 ≤ p v) (unit : ∑ v, p v = 1)
    (upper : ∀ i v, score i v ≤ cap i)
    (realize : ∀ i, ∑ v, p v * score i v = cap i) :
    ∃ v, ∀ i, score i v = cap i := by
  have pos : ∃ v, 0 < p v := by
    by_contra! h
    have z : ∑ v, p v = 0 := sum_eq_zero fun v _ => le_antisymm (h v) (hp v)
    linarith
  obtain ⟨v, hv⟩ := pos
  refine ⟨v, fun i => le_antisymm (upper i v) ?_⟩
  have h : p v * (cap i - score i v) ≤ ∑ w, p w * (cap i - score i w) :=
    single_le_sum (f := fun w => p w * (cap i - score i w))
      (fun w _ => mul_nonneg (hp w) (sub_nonneg.mpr (upper i w))) (mem_univ v)
  simp_rw [mul_sub, sum_sub_distrib, ← sum_mul, unit, one_mul, realize i] at h
  exact le_of_not_gt fun lt => by linarith [mul_pos hv (sub_pos.mpr lt)]

variable {n b : ℕ}
abbrev Mask (n : ℕ) := Finset (Fin n)

/-- Only the pinned word columns are required here. F is the r-layer on U.
    The upper bounds and common combination concern all its rows. -/
theorem vertex_bound (F : Finset (Mask n)) (S : Mask n) (sh : F.Shatters S)
    (t : ℝ) (ht : 0 < t)
    (score : Mask n → V → ℝ) (cap : Mask n → ℝ) (p : V → ℝ)
    (hp : ∀ v, 0 ≤ p v) (unit : ∑ v, p v = 1)
    (upper : ∀ A ∈ F, ∀ v, score A v ≤ cap A)
    (realize : ∀ A ∈ F, ∑ v, p v * score A v = cap A)
    (w : Fin b → Mask n → ℝ) (col : Fin b → V → Mask n → ℝ)
    (hw : ∀ i, ∀ A ∈ F, 0 ≤ w i A) (hc : ∀ i v X, 0 ≤ col i v X)
    (table : ∀ A ∈ F, ∀ v X, ∑ i, w i A * col i v X =
      t * (((A ∩ X).card : ℝ) - 1) * (((A ∩ X).card : ℝ) - 2) / 2 +
      (cap A - score A v)) :
    3 ^ S.card ≤ b * 2 ^ S.card := by
  obtain ⟨v, win⟩ := simultaneous (fun A : ↥F => score A.val)
    (fun A => cap A.val) p hp unit (fun A => upper _ A.property)
    (fun A => realize _ A.property)
  refine (Mixtures.common_bound F S ?_ sh).2
  apply Mixtures.one_point F (fun _ => t) w (fun i => col i v)
    (fun _ _ => ht) hw (fun i => hc i v)
  intro A ha X
  have eq : score A v = cap A := win ⟨A, ha⟩
  rw [table A ha v X, eq, sub_self, add_zero]

#print axioms strict_slot
#print axioms simultaneous
#print axioms vertex_bound
end PriceVertex
