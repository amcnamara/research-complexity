import Mathlib.Topology.Sequences
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Topology.Algebra.Monoid
import Mathlib.Tactic.Linarith

/-! A limiting lower certificate on exactly the contacts, with arbitrary
    real weights. E indexes all cells. The family P can be the entire
    set of nonnegative products and is not assumed compact or finite. -/
open Finset Filter Topology
namespace Contact
variable {E : Type} [Fintype E]

/-- Single-entry challenges and nonnegative total score control both signs. -/
theorem twoSided (z : E → ℝ) (upper : ∀ i, z i ≤ 1)
    (total : 0 ≤ ∑ i, z i) (j : E) :
    |z j| ≤ (Fintype.card E : ℝ) + 1 := by
  classical
  have h : (∑ i ∈ univ.erase j, z i) ≤ (Fintype.card E : ℝ) := by
    calc
      _ ≤ ∑ _i ∈ univ.erase j, (1 : ℝ) := sum_le_sum fun i _ => upper i
      _ ≤ ∑ _i : E, (1 : ℝ) := sum_le_sum_of_subset_of_nonneg (erase_subset j univ)
        (by intros; exact zero_le_one)
      _ = _ := by simp
  rw [← sum_erase_add _ _ (mem_univ j)] at total
  have hn : 0 ≤ (Fintype.card E : ℝ) := Nat.cast_nonneg _
  rw [abs_le]
  constructor <;> linarith [upper j]

/-- A subsequence of the signed tests retains every fixed lower bound on
    the target component. The test inequalities in the conclusion have
    no caps outside S = 0. Zero entries have been given zero weight. -/
theorem extract (P : Set (E → ℝ)) (S H : E → ℝ) (hs : ∀ i, 0 ≤ S i)
    (hh : ∀ i, 0 ≤ H i) (t : ℕ → ℝ) (ht : ∀ n, 1 ≤ t n)
    (grow : Tendsto t atTop atTop) (w : ℕ → E → ℝ)
    (zero : ∀ n i, S i + H i = 0 → w n i = 0)
    (one : ∀ n i, w n i * (t n * S i + H i) ≤ 1)
    (pos : ∀ n, 0 ≤ ∑ i, w n i * (t n * S i + H i))
    (valid : ∀ n X, X ∈ P → (∀ i, X i ≤ t n * S i + H i) →
      ∑ i, w n i * X i ≤ 1)
    (v : ℝ) (score : ∀ n, v ≤ ∑ i, w n i * H i) :
    ∃ a : E → ℝ, (∀ i, 0 < S i → a i = 0) ∧
      v ≤ ∑ i, a i * H i ∧
      ∀ X ∈ P, (∀ i, S i = 0 → X i ≤ H i) → ∑ i, a i * X i ≤ 1 := by
  let K : ℝ := (Fintype.card E : ℝ) + 1
  let B : E → ℝ := fun i => K / (S i + H i)
  have den (n : ℕ) (i : E) : S i + H i ≤ t n * S i + H i := by
    linarith [mul_le_mul_of_nonneg_right (ht n) (hs i)]
  have cap (n : ℕ) (i : E) : |w n i| * (t n * S i + H i) ≤ K := by
    have h := twoSided _ (one n) (pos n) i
    have hp : 0 ≤ t n * S i + H i := le_trans (add_nonneg (hs i) (hh i)) (den n i)
    rwa [abs_mul, abs_of_nonneg hp] at h
  have box (n : ℕ) : w n ∈ Set.Icc (-B) B := by
    have key (i : E) : |w n i| ≤ B i := by
      rcases (add_nonneg (hs i) (hh i)).eq_or_lt with hi|hi
      · simp [B, zero n i hi.symm, hi.symm]
      · exact (le_div_iff₀ hi).mpr ((mul_le_mul_of_nonneg_left
          (den n i) (abs_nonneg _)).trans (cap n i))
    exact ⟨fun i => (abs_le.mp (key i)).1, fun i => (abs_le.mp (key i)).2⟩
  obtain ⟨a, _, φ, hφ, ha⟩ := isCompact_Icc.tendsto_subseq box
  have ev (i : E) := tendsto_pi_nhds.mp ha i
  have pair (X : E → ℝ) :
      Tendsto (fun n => ∑ i, w (φ n) i * X i) atTop (𝓝 (∑ i, a i * X i)) :=
    tendsto_finset_sum _ fun i _ => (ev i).mul_const (X i)
  have big (i : E) (hi : 0 < S i) :
      Tendsto (fun n => t (φ n) * S i + H i) atTop atTop :=
    tendsto_atTop_add_const_right _ _ ((grow.comp hφ.tendsto_atTop).atTop_mul_const hi)
  refine ⟨a, ?_, ge_of_tendsto (pair H) (Eventually.of_forall fun n => score (φ n)), ?_⟩
  · intro i hi
    have lim := (big i hi).const_div_atTop K
    have h (n : ℕ) : |w (φ n) i| ≤ K / (t (φ n) * S i + H i) :=
      (le_div_iff₀ (lt_of_lt_of_le (add_pos_of_pos_of_nonneg hi (hh i))
        (den _ i))).mpr (cap _ i)
    exact abs_eq_zero.mp (le_antisymm (le_of_tendsto_of_tendsto
      (ev i).abs lim (Eventually.of_forall h)) (abs_nonneg _))
  · intro X hx tight
    have legal : ∀ᶠ n in atTop, ∀ i, X i ≤ t (φ n) * S i + H i := by
      apply eventually_all.mpr
      intro i
      rcases (hs i).eq_or_lt with hi|hi
      · exact Eventually.of_forall fun n => by simpa [hi.symm] using tight i hi.symm
      · exact (big i hi).eventually (eventually_ge_atTop (X i))
    exact le_of_tendsto (pair X) (legal.mono fun n hn => valid (φ n) X hx hn)

#print axioms twoSided
#print axioms extract
end Contact
