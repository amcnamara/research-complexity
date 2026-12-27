import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Choose

/-!
A direct test of score persistence. Give each failing row one witness event
and the first depth at which it fails. In each column use just the earliest
contributor to bound all the incoming weight. No edge deletion is required.
-/
namespace FirstFailure
open Finset
noncomputable section

variable {U V I : Type*} [Fintype V] [Fintype I] [DecidableEq I]

/-- A single charge per column and event, including when the earliest
witness and the later rows use different directions. -/
theorem aggregate (S : Finset U) (p : U → V → ℝ)
    (event : U → I) (rank : U → ℕ) (edges : U → Finset V)
    (cap : V → ℝ) (nn : ∀ v, 0 ≤ cap v)
    (hp : ∀ u v, 0 ≤ p u v)
    (one : ∀ u ∈ S, ∀ v ∈ edges u,
      ∑ w ∈ S.filter (fun w => event w = event u ∧ rank u ≤ rank w), p w v ≤ cap v) :
    ∑ u ∈ S, ∑ v ∈ edges u, p u v ≤ Fintype.card I * ∑ v, cap v := by
  classical
  let W (u : U) (v : V) := if v ∈ edges u then p u v else 0
  have rows (u : U) : ∑ v ∈ edges u, p u v = ∑ v, W u v := by
    have eq : univ.filter (fun v => v ∈ edges u) = edges u := by ext; simp
    simp only [W, ← sum_filter, eq]
  simp_rw [rows]
  rw [sum_comm, mul_sum]
  refine sum_le_sum fun v _ => ?_
  rw [← sum_fiberwise S event (fun u => W u v)]
  have total : ∑ _ : I, cap v = Fintype.card I * cap v := by simp
  rw [← total]
  refine sum_le_sum fun i _ => ?_
  let R := S.filter fun w => event w = i
  let A := R.filter fun w => v ∈ edges w
  change ∑ u ∈ R, W u v ≤ cap v
  simp only [W, ← sum_filter]
  change ∑ u ∈ A, p u v ≤ cap v
  by_cases h : A.Nonempty
  · obtain ⟨u, hu, hmin⟩ := exists_min_image A rank h
    obtain ⟨hr, he⟩ := mem_filter.mp hu
    obtain ⟨hs, hi⟩ := mem_filter.mp hr
    refine le_trans (sum_le_sum_of_subset_of_nonneg ?_ (fun w _ _ => hp w v)) (one u hs v he)
    intro w hw
    obtain ⟨hwS, hwi⟩ := mem_filter.mp (mem_filter.mp hw).1
    exact mem_filter.mpr ⟨hwS, hwi.trans hi.symm, hmin w hw⟩
  · rw [not_nonempty_iff_eq_empty.mp h, sum_empty]
    exact nn v

/-- Two scores agree and have the required margin, including a repeated test. -/
def strong (t : ℝ) (a : Bool → ℝ) : Prop :=
  (∀ i, t ≤ a i) ∨ (∀ i, a i ≤ -t)

theorem transfer {δ t : ℝ} {a z b : Bool → ℝ}
    (prior : strong (t + 2*δ) b)
    (coarse : ∀ i, |a i - z i| ≤ δ) (fine : ∀ i, |z i - b i| ≤ δ) :
    strong t a := by
  rcases prior with h|h
  · left
    intro i
    linarith only [h i, (abs_le.mp (coarse i)).1, (abs_le.mp (fine i)).1]
  · right
    intro i
    linarith only [h i, (abs_le.mp (coarse i)).2, (abs_le.mp (fine i)).2]

section Tails
variable {W : Type*} [Fintype W]

def tail (p : W → ℝ) (d : W → ℝ) (δ : ℝ) : ℝ :=
  ∑ w, if δ < |d w| then p w else 0

theorem eitherTail (p : W → ℝ) (hp : ∀ w, 0 ≤ p w)
    (d : Bool → W → ℝ) (δ r : ℝ) (q : ∀ i, tail p (d i) δ ≤ r)
    (A : Finset W) (miss : ∀ w ∈ A, ¬∀ i, |d i w| ≤ δ) :
    ∑ w ∈ A, p w ≤ 2*r := by
  classical
  let F (i : Bool) (w : W) := if δ < |d i w| then p w else 0
  have nn (i : Bool) (w : W) : 0 ≤ F i w := by unfold F; split <;> simp [hp]
  have bound : ∑ w ∈ A, p w ≤ ∑ w, (F false w + F true w) := by
    refine le_trans (sum_le_sum ?_) (sum_le_sum_of_subset_of_nonneg
      (subset_univ A) (fun w _ _ => add_nonneg (nn false w) (nn true w)))
    intro w hw
    have m := miss w hw
    push_neg at m
    obtain ⟨i, hi⟩ := m
    cases i
    · exact le_add_of_le_of_nonneg (by simp [F, hi]) (nn true w)
    · exact le_add_of_nonneg_of_le (nn false w) (by simp [F, hi])
  rw [sum_add_distrib] at bound
  change _ ≤ tail p (d false) δ + tail p (d true) δ at bound
  linarith only [bound, q false, q true]

end Tails

/-- S consists of rows with a failure somewhere. The pair of directions
can depend on u. For this pair a u is its first failing score, z u v the
intervening column score, and b u w the previous score at row w.
The hypothesis earlier uses the witness of u at w, not the witness of w.
The weight p excludes initially bad edges, while μ is the original marginal. -/
theorem loss [Fintype U] (S : Finset U) (p : U → V → ℝ) (μ : U → ℝ)
    (event : U → I) (rank : U → ℕ) (t : U → ℝ)
    (a : U → Bool → ℝ) (z : U → V → Bool → ℝ) (b : U → U → Bool → ℝ)
    (δ bad : ℝ) (η : V → ℝ) (hp : ∀ u v, 0 ≤ p u v) (hη : ∀ v, 0 ≤ η v)
    (initial : ∑ u ∈ S, (μ u - ∑ v, p u v) ≤ bad)
    (fails : ∀ u ∈ S, ¬ strong (t u) (a u))
    (earlier : ∀ u ∈ S, ∀ w ∈ S, event w = event u → rank u ≤ rank w →
      strong (t u + 2*δ) (b u w))
    (coarse : ∀ u ∈ S, ∀ i, tail (p u) (fun v => a u i - z u v i) δ ≤ μ u / 8)
    (fine : ∀ u ∈ S, ∀ v i,
      tail (fun w => p w v) (fun w => z u v i - b u w i) δ ≤ η v) :
    3 * (∑ u ∈ S, μ u) ≤ 4 * (bad + 2 * Fintype.card I * ∑ v, η v) := by
  classical
  let E (u : U) := univ.filter fun v => ∀ i, |a u i - z u v i| ≤ δ
  have col (u : U) (hu : u ∈ S) (v : V) (hv : v ∈ E u) :
      ∑ w ∈ S.filter (fun w => event w = event u ∧ rank u ≤ rank w), p w v ≤ 2 * η v := by
    refine eitherTail (fun w => p w v) (fun w => hp w v)
      (fun i w => z u v i - b u w i) δ (η v) (fine u hu v) _ ?_
    intro w hw ok
    obtain ⟨hS, hI, hk⟩ := mem_filter.mp hw
    exact fails u hu (transfer (earlier u hu w hS hI hk) (mem_filter.mp hv).2 ok)
  have row (u : U) (hu : u ∈ S) :
      3 * μ u ≤ 4 * ((μ u - ∑ v, p u v) + ∑ v ∈ E u, p u v) := by
    have m := eitherTail (p u) (hp u) (fun i v => a u i - z u v i)
      δ (μ u / 8) (coarse u hu) (univ \ E u) (by
        intro v hv ok
        exact (mem_sdiff.mp hv).2 (mem_filter.mpr ⟨mem_univ _, ok⟩))
    have eq := sum_sdiff (f := p u) (subset_univ (E u))
    linarith only [m, eq]
  have tot := sum_le_sum row
  simp only [← mul_sum, sum_add_distrib] at tot
  have upper := aggregate S p event rank E (fun v => 2*η v)
    (fun v => by exact mul_nonneg (by norm_num) (hη v)) hp col
  rw [← mul_sum] at upper
  linarith only [tot, initial, upper]

/-- Direct implication from the two directional tails to a uniform margin
for all tested pairs. I indexes events, Y indexes all possible observers,
V only the current observer support. There is no cardinality cost for Y. -/
theorem uniform [Fintype U] [DecidableEq U] [Nonempty I] {Y : Type*} [Nonempty Y]
    (p : U → V → ℝ) (μ : U → ℝ) (A : I → Finset U) (active : I → Y → Prop)
    (K : ℕ) (δ bad : ℝ) (η : V → ℝ) (m : ℕ → ℝ)
    (F : I → Y → ℕ → U → Bool → ℝ) (G : I → Y → ℕ → V → Bool → ℝ)
    (hp : ∀ u v, 0 ≤ p u v) (hη : ∀ v, 0 ≤ η v)
    (cap : ∀ u, ∑ v, p u v ≤ μ u)
    (initial : ∑ u, (μ u - ∑ v, p u v) ≤ bad)
    (step : ∀ k, m (k+1) + 2*δ = m k)
    (start : ∀ u i, u ∈ A i → ∀ y, active i y → strong (m 0) (F i y 0 u))
    (coarse : ∀ i y, active i y → ∀ k, k < K → ∀ u l,
      tail (p u) (fun v => F i y (k+1) u l - G i y k v l) δ ≤ μ u / 8)
    (fine : ∀ i y, active i y → ∀ k, k < K → ∀ v l,
      tail (fun w => p w v) (fun w => G i y k v l - F i y k w l) δ ≤ η v) :
    ∃ D : Finset U,
      3 * (∑ u ∈ Dᶜ, μ u) ≤ 4 * (bad + 2 * Fintype.card I * ∑ v, η v) ∧
      ∀ u ∈ D, ∀ k ≤ K, ∀ i, u ∈ A i → ∀ y, active i y → strong (m k) (F i y k u) := by
  classical
  let ok (u : U) (k : ℕ) :=
    ∀ i, u ∈ A i → ∀ y, active i y → strong (m k) (F i y k u)
  let faults (u : U) := (range K).filter fun j => ¬ok u (j+1)
  let S := univ.filter fun u => (faults u).Nonempty
  have pick : ∀ u, ∃ (j : ℕ) (i : I) (y : Y), u ∈ S →
      j < K ∧ u ∈ A i ∧ active i y ∧ ¬ strong (m (j+1)) (F i y (j+1) u) ∧
      ∀ k ≤ j, ok u k := by
    intro u
    by_cases hu : u ∈ S
    · obtain ⟨j, hj, first⟩ := exists_min_image (faults u) id (mem_filter.mp hu).2
      obtain ⟨hjK, fail⟩ := mem_filter.mp hj
      have lt := mem_range.mp hjK
      unfold ok at fail
      push_neg at fail
      obtain ⟨i, hi, y, hy, badpair⟩ := fail
      refine ⟨j, i, y, fun _ => ⟨lt, hi, hy, badpair, ?_⟩⟩
      rintro (_|k) hk
      · exact start u
      · refine Classical.byContradiction fun h => ?_
        have mem : k ∈ faults u := mem_filter.mpr ⟨mem_range.mpr
          (lt_trans (Nat.lt_of_succ_le hk) lt), h⟩
        exact (Nat.not_le_of_gt (Nat.lt_of_succ_le hk)) (first k mem)
    · exact ⟨0, Classical.arbitrary I, Classical.arbitrary Y, fun h => (hu h).elim⟩
  choose rank event test wit using pick
  have bounded := loss S p μ event rank (fun u => m (rank u + 1))
    (fun u => F (event u) (test u) (rank u + 1) u)
    (fun u => G (event u) (test u) (rank u))
    (fun u => F (event u) (test u) (rank u)) δ bad η hp hη
    (le_trans (sum_le_sum_of_subset_of_nonneg (subset_univ S)
      (fun x _ _ => sub_nonneg.mpr (cap x))) initial)
    (fun u hu => (wit u hu).2.2.2.1)
    (fun u hu w hw same le => by
      rw [step]
      have belong := (wit w hw).2.1
      rw [same] at belong
      exact (wit w hw).2.2.2.2 _ le _ belong _ (wit u hu).2.2.1)
    (fun u hu => coarse _ _ (wit u hu).2.2.1 _ (wit u hu).1 _)
    (fun u hu => fine _ _ (wit u hu).2.2.1 _ (wit u hu).1)
  refine ⟨Sᶜ, by simpa using bounded, ?_⟩
  intro u hu k hk
  change ok u k
  cases k with
  | zero => exact start u
  | succ j =>
    refine Classical.byContradiction fun fail => ?_
    have mem : j ∈ faults u := mem_filter.mpr ⟨mem_range.mpr hk, fail⟩
    exact (mem_compl.mp hu) (mem_filter.mpr ⟨mem_univ _, j, mem⟩)

#print axioms aggregate
#print axioms transfer
#print axioms loss
#print axioms uniform
end
end FirstFailure
