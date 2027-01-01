import Mathlib.Analysis.Convex.Combination
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.Order.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Finite estimates and compactness for the normalized translate argument.
   No countability assumption on the set of tensor coordinates. -/
open Finset
namespace SpectralAverage

/-- Use the weights of a maximizer at length n-1. Each prefix times B
    dominates one since the remaining normalized tail is at most B. -/
theorem mass {n : ℕ} {B : ℝ} (w : ℕ → ℝ) (hb : 0 ≤ B)
    (budget : ∑ k ∈ range n, w k ≤ B)
    (hpre : ∀ k < n, 1 ≤ w k * B) : (n : ℝ) ≤ B^2 := calc
  _ = ∑ _k ∈ range n, (1 : ℝ) := by simp
  _ ≤ ∑ k ∈ range n, w k * B := sum_le_sum (fun k hk => hpre k (mem_range.mp hk))
  _ = (∑ k ∈ range n, w k) * B := (sum_mul _ _ _).symm
  _ ≤ B^2 := by rw [sq]; exact mul_le_mul_of_nonneg_right budget hb

/-- The boundary of a long weighted average can be made negligible. -/
theorem slow (B : ℕ → ℝ) (hb : ∀ n, 0 ≤ B n) (hB : ∀ n : ℕ, (n : ℝ) ≤ B n ^ 2)
    (subexp : ∀ t : ℝ, 1 < t → ∃ C : ℝ, ∀ n, B n ≤ C * t^n)
    {ε : ℝ} (he : 0 < ε) :
    ∃ n, 0 < B n ∧ 1 + B (n+1) - B n ≤ ε * B n := by
  classical
  by_contra! bad
  let u := 1 + ε / 2
  let t := 1 + ε / 4
  have ht : 1 < t := by unfold t; linarith
  have hut : t < u := by unfold u t; linarith
  have tp : 0 < t := by linarith
  have up := tp.trans hut
  obtain ⟨C, hc⟩ := subexp t ht
  obtain ⟨N, hn⟩ := exists_nat_gt ((2/ε)^2)
  have big (k : ℕ) : 2/ε < B (N+k) := by
    have hk : (N : ℝ) ≤ ((N+k : ℕ) : ℝ) := by exact_mod_cast Nat.le_add_right N k
    nlinarith [hB (N+k), hb (N+k), show (0 : ℝ) < 2/ε by positivity]
  have bp : 0 < B N := by simpa using (show (0 : ℝ) < 2/ε by positivity).trans (big 0)
  have growth (k : ℕ) : B N * u^k ≤ B (N+k) := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ, ← mul_assoc, ← Nat.add_assoc]
      apply (mul_le_mul_of_nonneg_right ih up.le).trans
      have h2 := (div_lt_iff₀ he).mp (big k)
      have hp := (show (0 : ℝ) < 2/ε by positivity).trans (big k)
      unfold u
      nlinarith [bad (N+k) hp]
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (C*t^N / B N) ((one_lt_div tp).mpr hut)
  rw [div_pow] at hk
  have hk' := (div_lt_div_iff₀ bp (pow_pos tp k)).mp hk
  have upper := (growth k).trans (hc (N+k))
  rw [pow_add] at upper
  linarith

/-- One coordinate of a translate average. The two endpoints are the
    only terms that do not cancel. -/
theorem defect (w : ℕ → ℝ) {n : ℕ} {r C B D ε : ℝ}
    (hr : 0 < r) (hc : 0 ≤ C) (hb : 0 < B)
    (first : |w 0| ≤ C) (last : |w n| ≤ (D-B) * C)
    (step : 1 + D - B ≤ ε * B) :
    |(∑ k ∈ range n, r * w (k+1)) / B - r * ((∑ k ∈ range n, w k) / B)| ≤
      ε * (r * C) := by
  rw [← mul_sum, ← mul_div_assoc, ← sub_div, ← mul_sub, ← sum_sub_distrib,
    sum_range_sub, abs_div, abs_of_pos hb, abs_mul, abs_of_pos hr, div_le_iff₀ hb]
  calc
    _ ≤ r * ((D-B) * C + C) :=
      mul_le_mul_of_nonneg_left ((abs_sub _ _).trans (add_le_add last first)) hr.le
    _ = (1 + D - B) * (r * C) := by ring
    _ ≤ (ε * B) * (r * C) := mul_le_mul_of_nonneg_right step (mul_nonneg hr.le hc)
    _ = _ := by ring

variable {S : Type*}

/-- Pass to a common exact equation on all coordinates by compactness. -/
theorem exactOfApprox {K : Set (S → ℝ)} (compact : IsCompact K)
    (Y : S → S) (r : ℝ) (L : S → ℝ) (hl : ∀ z, 0 ≤ L z)
    (approx : ∀ ε : ℝ, 0 < ε → ∃ h ∈ K, ∀ z, |h (Y z) - r*h z| ≤ ε * L z) :
    ∃ h ∈ K, ∀ z, h (Y z) = r*h z := by
  classical
  let F (ε : Set.Ioi (0 : ℝ)) : Set (S → ℝ) :=
    ⋂ z, {h | |h (Y z) - r*h z| ≤ ε.val * L z}
  have closed (ε) : IsClosed (F ε) := by
    apply isClosed_iInter
    intro z
    exact isClosed_le ((continuous_apply (Y z)).sub
      (continuous_const.mul (continuous_apply z))).abs continuous_const
  have inter (s : Finset (Set.Ioi (0 : ℝ))) : (K ∩ ⋂ ε ∈ s, F ε).Nonempty := by
    have least : ∃ δ : ℝ, 0 < δ ∧ ∀ ε ∈ s, δ ≤ ε.val := by
      by_cases ne : s.Nonempty
      · obtain ⟨ε, _, hmin⟩ := s.exists_min_image Subtype.val ne
        exact ⟨ε.val, ε.property, hmin⟩
      · exact ⟨1, one_pos, by simp [not_nonempty_iff_eq_empty.mp ne]⟩
    obtain ⟨δ, pos, hmin⟩ := least
    obtain ⟨h, mem, err⟩ := approx δ pos
    refine ⟨h, mem, Set.mem_iInter.mpr fun ε => Set.mem_iInter.mpr fun hε =>
      Set.mem_iInter.mpr fun z => ?_⟩
    exact (err z).trans (mul_le_mul_of_nonneg_right (hmin ε hε) (hl z))
  obtain ⟨h, mem, all⟩ := compact.inter_iInter_nonempty F closed inter
  refine ⟨h, mem, fun z => ?_⟩
  by_contra bad
  have pos := abs_pos.mpr (sub_ne_zero.mpr bad)
  have lp : 0 < L z + 1 := by linarith [hl z]
  let ε : Set.Ioi (0 : ℝ) := ⟨|h (Y z) - r*h z|/(L z + 1), div_pos pos lp⟩
  have err : |h (Y z) - r*h z| ≤ (|h (Y z) - r*h z|/(L z + 1)) * L z :=
    Set.mem_iInter.mp (Set.mem_iInter.mp all ε) z
  rw [div_mul_eq_mul_div, le_div_iff₀ lp] at err
  linarith

variable [Monoid S]

noncomputable def weight (y : S) (r : ℝ) (h : S → ℝ) (j : ℕ) : ℝ :=
  h (y^j) / r^j

/-- The monoid can be the nonzero tensors modulo mutual restriction.
    Assume the usual two consequences of the growth rate r: a witness
    to r^n at each n, and a uniform subexponential bound on partial sums. -/
theorem eigen {K : Set (S → ℝ)} (compact : IsCompact K) (cvx : Convex ℝ K)
    (pos : ∀ h ∈ K, ∀ z, 0 < h z) (G : S → ℝ) (gn : ∀ z, 0 ≤ G z)
    (upper : ∀ h ∈ K, ∀ z, h z ≤ G z)
    (stable : ∀ h ∈ K, ∀ x, (fun z => h (x*z) / h x) ∈ K)
    (y : S) {r : ℝ} (hr : 0 < r)
    (peak : ∀ n : ℕ, ∃ h ∈ K, r^n ≤ h (y^n))
    (growth : ∀ t : ℝ, 1 < t → ∃ C : ℝ, ∀ n : ℕ, ∀ h ∈ K,
      ∑ j ∈ range n, weight y r h j ≤ C * t^n) :
    ∃ h ∈ K, ∀ z, h (y*z) = r*h z := by
  classical
  let W (n : ℕ) (h : S → ℝ) := ∑ j ∈ range n, weight y r h j
  have wp (h) (hh : h ∈ K) (j) : 0 < weight y r h j :=
    div_pos (pos h hh _) (pow_pos hr _)
  have cont (n : ℕ) : Continuous (W n) := by
    exact continuous_finset_sum _ (fun i _ => (continuous_apply _).div_const _)
  obtain ⟨z₀,hz₀,_⟩ := peak 0
  choose f mem best using fun n =>
    compact.exists_isMaxOn ⟨z₀,hz₀⟩ (cont n).continuousOn
  let B (n : ℕ) := W n (f n)
  have bmax (n) (h) (hh : h ∈ K) : W n h ≤ B n := best n hh
  have bn (n) : 0 ≤ B n := sum_nonneg fun j _ => (wp _ (mem n) j).le
  have sqbound (n : ℕ) : (n : ℝ) ≤ B n ^ 2 := by
    obtain ⟨h,hh,ph⟩ := peak (n-1)
    apply mass (weight y r h) (bn n) (bmax n h hh)
    intro k hk
    let g := fun z => h (y^k*z) / h (y^k)
    have hg : g ∈ K := stable h hh _
    have idx : n-1-k ∈ range n := mem_range.mpr (by omega)
    have small : weight y r g (n-1-k) ≤ W n g :=
      single_le_sum (fun i _ => (wp g hg i).le) idx
    calc
      (1 : ℝ) ≤ h (y^(n-1)) / r^(n-1) :=
        (one_le_div (pow_pos hr _)).mpr ph
      _ = weight y r h k * weight y r g (n-1-k) := by
        have eqn : k+(n-1-k) = n-1 := by omega
        have eqY : y^(n-1) = y^k*y^(n-1-k) := by rw [← pow_add, eqn]
        have eqR : r^(n-1) = r^k*r^(n-1-k) := by rw [← pow_add, eqn]
        rw [eqY, eqR]
        unfold weight g
        have hp := pos h hh (y^k)
        field_simp
        ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (small.trans (bmax n g hg)) (wp h hh _).le
  have subexp (t : ℝ) (ht : 1 < t) : ∃ C, ∀ n, B n ≤ C*t^n := by
    obtain ⟨C,hC⟩ := growth t ht
    exact ⟨C, fun n => hC n (f n) (mem n)⟩
  apply exactOfApprox compact (fun z => y*z) r (fun z => r*G z)
    (fun z => mul_nonneg hr.le (gn z))
  intro ε he
  obtain ⟨n,hb,hs⟩ := slow B bn sqbound subexp he
  let h := f n
  have hh : h ∈ K := mem n
  let v (k : ℕ) (z : S) := h (y^k*z) / h (y^k)
  have hv (k) : v k ∈ K := stable h hh _
  have sum_div (f : ℕ → ℝ) (c : ℝ) : (∑ k ∈ range n, f k) / c = ∑ k ∈ range n, f k / c := by
    simp only [div_eq_mul_inv, sum_mul]
  let a (k : ℕ) := weight y r h k / B n
  have asum : ∑ k ∈ range n, a k = 1 := by
    unfold a
    rw [← sum_div]
    exact div_self hb.ne'
  let H := ∑ k ∈ range n, a k • v k
  have hH : H ∈ K := cvx.sum_mem
    (fun k _ => (div_pos (wp h hh k) hb).le) asum (fun k _ => hv k)
  have form (z) : H z = (∑ k ∈ range n, h (y^k*z)/r^k) / B n := by
    unfold H
    rw [sum_apply, sum_div]
    apply sum_congr rfl
    intro k _
    rw [Pi.smul_apply, smul_eq_mul]
    unfold a weight v
    have hp := pos h hh (y^k)
    field_simp
    ring
  refine ⟨H,hH,fun z => ?_⟩
  let w (k : ℕ) := h (y^k*z) / r^k
  have first : |w 0| ≤ G z := by
    simpa [w, abs_of_pos (pos h hh z)] using upper h hh z
  have last : |w n| ≤ (B (n+1)-B n) * G z := by
    have one : weight y r h n ≤ B (n+1) - B n := by
      have t := bmax (n+1) h hh
      unfold W at t
      rw [sum_range_succ] at t
      exact le_sub_iff_add_le.mpr (by rw [add_comm]; exact t)
    rw [abs_of_pos (show 0 < w n from div_pos (pos h hh _) (pow_pos hr _))]
    calc
      _ = weight y r h n * v n z := by
        unfold weight w v
        have hp := pos h hh (y^n)
        field_simp
        ring
      _ ≤ _ := mul_le_mul one (upper _ (hv n) z) (pos _ (hv n) z).le
        ((wp h hh n).le.trans one)
  have shift (k : ℕ) : h (y^k*(y*z)) / r^k = r * w (k+1) := by
    unfold w
    rw [pow_succ, pow_succ, mul_assoc]
    field_simp
    ring
  rw [form, form]
  simp_rw [shift]
  exact defect w hr (gn z) hb first last hs

#print axioms eigen
end SpectralAverage
