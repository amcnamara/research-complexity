import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The counting certificate for (5) in probes.md, over exact rationals.
The input is a distribution of nonempty rectangles and the capacity,
projection and weight inequalities in the note. Protocols, private
observation histories and the construction of the cut remain external.
-/
namespace LastProbe

def price (K : ℕ) (C u : ℚ) : ℚ :=
  C + K / 3 * (K ^ 2 * u - 1)

/-- u is w/A, and hence at least 1/m². -/
theorem tangent (K m : ℕ) (hm : 0 < m) (C u : ℚ)
    (hu : 1 ≤ (m:ℚ)^2 * u) :
    C - 2 * ((m:ℚ) - K) / 3 ≤ price K C u := by
  have hm' : 0 < (m:ℚ) := by exact_mod_cast hm
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hm')
  unfold price
  have a := mul_nonneg (show (0:ℚ) ≤ (K:ℚ)^3 by positivity) (sub_nonneg.mpr hu)
  have b := mul_nonneg (sq_nonneg ((K:ℚ) - m))
    (show (0:ℚ) ≤ K + 2 * (m:ℚ) by positivity)
  linarith only [a, b]

lemma pow_lower (j : ℕ) : (j:ℚ) + 1 ≤ 2 ^ j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, Nat.cast_succ]
    linarith [(show (0:ℚ) ≤ j by positivity)]

/-- The strict off-centre margin includes a possibly full projection. -/
theorem off_center {K h m : ℕ} {C u : ℚ}
    (hk : 2 ≤ K) (hh : 2*K ≤ h) (hm : 0 < m) (mh : m ≤ h)
    (ne : m ≠ K) (hu : 1 ≤ (m:ℚ)^2 * u)
    (cap : (2:ℚ) ^ min m (h-1) ≤ C * 2 ^ K) :
    (7:ℚ)/6 ≤ price K C u := by
  have tan := tangent K m hm C u hu
  have pk : (0:ℚ) < 2^K := by positivity
  have pc : 0 ≤ C := nonneg_of_mul_nonneg_left
    (le_trans (by positivity) cap) pk
  by_cases full : m = h
  · rw [min_eq_right (by omega), show h-1 = h-1-K + K by omega, pow_add] at cap
    have low := (pow_lower (h-1-K)).trans (le_of_mul_le_mul_right cap pk)
    have lim : (K:ℚ) ≤ ↑(h-1-K) + (1:ℚ) := by exact_mod_cast (show K ≤ h-1-K+1 by omega)
    have pu := nonneg_of_mul_nonneg_right
      (le_trans (by norm_num) hu) (show (0:ℚ) < (m:ℚ)^2 by positivity)
    have extra := mul_nonneg (div_nonneg (Nat.cast_nonneg K : (0:ℚ) ≤ K) (by norm_num : (0:ℚ) ≤ 3))
      (mul_nonneg (sq_nonneg (K:ℚ)) pu)
    have hk' : (2:ℚ) ≤ K := by exact_mod_cast hk
    unfold price
    linarith only [extra, lim, low, hk']
  rw [min_eq_left (by omega)] at cap
  rcases lt_or_gt_of_ne ne with lt | gt
  · by_cases next : K = m+1
    · subst K
      rw [pow_succ] at cap
      have half : (1:ℚ) ≤ C * 2 := by
        apply le_of_mul_le_mul_right _ (show (0:ℚ) < 2^m by positivity)
        linarith only [cap]
      rw [Nat.cast_succ] at tan
      linarith only [tan, half]
    have gap : (m:ℚ)+2 ≤ K := by exact_mod_cast (show m+2 ≤ K by omega)
    linarith only [tan, pc, gap]
  · rw [show m = m-K + K by omega, pow_add] at cap
    have low := (pow_lower (m-K)).trans (le_of_mul_le_mul_right cap pk)
    rw [Nat.cast_sub gt.le] at low
    have gap : (K:ℚ)+1 ≤ m := by exact_mod_cast (show K+1 ≤ m by omega)
    linarith only [gap, tan, low]

/-- The centre either has a cost surplus, or sufficient inverse area.
The second alternative covers private cuts or at least K missing edges. -/
lemma center_margin {K : ℕ} {C u : ℚ} (hk : 2 ≤ K)
    (cap : 1 ≤ C) (area : 1 ≤ (K:ℚ)^2 * u)
    (spare : (7:ℚ)/6 ≤ C ∨ 1 ≤ (K:ℚ) * (K-1:ℚ) * u) :
    (7:ℚ)/6 ≤ price K C u := by
  have kp : (2:ℚ) ≤ K := by exact_mod_cast hk
  unfold price
  rcases spare with spare | spare
  · linarith only [spare, mul_nonneg (sub_nonneg.mpr area)
      (show (0:ℚ) ≤ K by linarith)]
  have x := mul_nonneg (sub_nonneg.mpr spare)
    (show (0:ℚ) ≤ K by linarith)
  linarith only [x, cap, area]

variable {I : Type*} [Fintype I] {K h : ℕ} {μ C u : I → ℚ} {m : I → ℕ}

/-- Common hypotheses, with the factor K² cleared from the prefix bound. -/
structure Cuts (K h : ℕ) (μ C u : I → ℚ) (m : I → ℕ) : Prop where
  hk : 2 ≤ K
  hh : 2*K ≤ h
  mass : ∀ i, 0 < μ i
  total : ∑ i, μ i = 1
  size : ∀ i, 0 < m i ∧ m i ≤ h
  area : ∀ i, 1 ≤ (m i:ℚ)^2 * u i
  cap : ∀ i, (2:ℚ) ^ min (m i) (h-1) ≤ C i * 2 ^ K
  prefixBound : (K:ℚ)^2 * ∑ i, μ i * u i ≤ 1

lemma Cuts.center (d : Cuts K h μ C u m) (i : I) (hi : m i = K) :
    1 ≤ C i ∧ 1 ≤ (K:ℚ)^2 * u i := by
  have c := d.cap i
  have a := d.area i
  have := d.hk
  have := d.hh
  rw [hi, min_eq_left (by omega)] at c
  rw [hi] at a
  exact ⟨le_of_mul_le_mul_right (by simpa using c : 1 * (2:ℚ)^K ≤ C i * 2^K)
    (by positivity), a⟩

lemma Cuts.off (d : Cuts K h μ C u m) (i : I) (hi : m i ≠ K) :
    (7:ℚ)/6 ≤ price K (C i) (u i) :=
  off_center d.hk d.hh (d.size i).1 (d.size i).2 hi (d.area i) (d.cap i)

lemma Cuts.mean (d : Cuts K h μ C u m) :
    ∑ i, μ i * price K (C i) (u i) ≤ ∑ i, μ i * C i := by
  have eq : ∀ i, μ i * price K (C i) (u i) = μ i * C i +
      (K:ℚ)/3 * ((K:ℚ)^2 * (μ i * u i) - μ i) := by
    intro i
    unfold price
    ring
  simp_rw [eq, Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib]
  rw [d.total, ← Finset.mul_sum]
  exact add_le_of_nonpos_right (mul_nonpos_of_nonneg_of_nonpos
    (div_nonneg (Nat.cast_nonneg _) (by norm_num)) (sub_nonpos.mpr d.prefixBound))

/-- The positive-late-budget case of (5) and (6). -/
theorem mixed_impossible (d : Cuts K h μ C u m)
    (spare : ∀ i, m i = K →
      (7:ℚ)/6 ≤ C i ∨ 1 ≤ (K:ℚ) * (K-1:ℚ) * u i)
    (cost : ∑ i, μ i * C i ≤ 8/7) : False := by
  have lower : (∑ i, μ i * (7/6)) ≤ ∑ i, μ i * price K (C i) (u i) := by
    refine Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (d.mass i).le
    by_cases hi : m i = K
    · exact center_margin d.hk (d.center i hi).1 (d.center i hi).2 (spare i hi)
    exact d.off i hi
  rw [← Finset.sum_mul, d.total] at lower
  linarith only [lower, d.mean, cost]

/-- No late replies. Equality in the average forces equality cell by cell. -/
theorem no_late_saturation (d : Cuts K h μ C u m)
    (cost : ∑ i, μ i * C i ≤ 1) :
    ∀ i, m i = K ∧ C i = 1 ∧ (K:ℚ)^2 * u i = 1 := by
  have hp : (0:ℚ) < K := by exact_mod_cast (show 0 < K by have := d.hk; omega)
  have lower (i : I) : 1 ≤ price K (C i) (u i) := by
    by_cases hi : m i = K
    · obtain ⟨hc, ha⟩ := d.center i hi
      unfold price
      linarith only [hc, mul_nonneg hp.le (sub_nonneg.mpr ha)]
    linarith only [d.off i hi]
  have zero : ∑ i, μ i * (price K (C i) (u i) - 1) = 0 := by
    refine le_antisymm ?_ (Finset.sum_nonneg fun i _ =>
      mul_nonneg (d.mass i).le (sub_nonneg.mpr (lower i)))
    simp_rw [mul_sub, mul_one, Finset.sum_sub_distrib, d.total]
    exact sub_nonpos.mpr (d.mean.trans cost)
  intro i
  have ident := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ =>
    mul_nonneg (d.mass j).le (sub_nonneg.mpr (lower j)))).mp zero i (Finset.mem_univ _)
  have he := (mul_eq_zero.mp ident).resolve_left (d.mass i).ne'
  have hi : m i = K := by
    by_contra hne
    linarith only [he, d.off i hne]
  obtain ⟨hc, ha⟩ := d.center i hi
  unfold price at he
  have cc : C i = 1 := by
    linarith only [he, hc, mul_nonneg hp.le (sub_nonneg.mpr ha)]
  refine ⟨hi, cc, le_antisymm ?_ ha⟩
  apply le_of_mul_le_mul_left _ hp
  linarith only [cc, he]

#print axioms mixed_impossible
#print axioms no_late_saturation
end LastProbe
