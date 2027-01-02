import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Analysis.Convex.Topology
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Finset

noncomputable section
namespace RowReview

variable {I W : Type*} [Fintype I] [Fintype W]

def payment (A : I → W → ℝ) : Set (W → ℝ) :=
  {h | ∃ c : I → ℝ, (∀ i, 0 ≤ c i) ∧ (∑ i, c i • A i) = h}

omit [Fintype W] in
theorem payment_convex (A : I → W → ℝ) : Convex ℝ (payment A) := by
  rintro _ ⟨c, hc, rfl⟩ _ ⟨d, hd, rfl⟩ a b ha hb _
  refine ⟨fun i => a*c i + b*d i, fun i =>
    add_nonneg (mul_nonneg ha (hc i)) (mul_nonneg hb (hd i)), ?_⟩
  simp only [add_smul, mul_smul, sum_add_distrib, smul_sum]

def mass (x : W → ℝ) : ℝ := ∑ w, x w
def normalized (x : W → ℝ) := (mass x)⁻¹ • x

theorem mass_pos {x : W → ℝ} (hx : ∀ w, 0 ≤ x w) (hne : x ≠ 0) : 0 < mass x := by
  have h : ∀ i ∈ univ, 0 ≤ x i := fun i _ => hx i
  refine lt_of_le_of_ne (sum_nonneg h) ?_
  intro e
  exact hne (funext fun i => (sum_eq_zero_iff_of_nonneg h).mp e.symm i (mem_univ i))

theorem hull_pays (A : I → W → ℝ) (nn : ∀ i w, 0 ≤ A i w) :
    convexHull ℝ (Set.range (fun i => normalized (A i))) ⊆ payment A := by
  classical
  refine convexHull_min ?_ (payment_convex A)
  rintro _ ⟨i, rfl⟩
  refine ⟨fun j => if i = j then (mass (A j))⁻¹ else 0, ?_, ?_⟩
  · intro j
    dsimp only
    split
    · exact inv_nonneg.mpr (sum_nonneg fun w _ => nn j w)
    · exact le_rfl
  · simp [ite_smul, normalized]

theorem vector_form (L : (W → ℝ) →L[ℝ] ℝ) (r : ℝ) :
    ∃ p : W → ℝ, ∀ x : W → ℝ, ∑ w, p w * x w = L x - r * mass x := by
  classical
  let e := fun w : W => (Pi.single w (1 : ℝ) : W → ℝ)
  refine ⟨fun w => L (e w) - r, ?_⟩
  intro x
  have id : ∑ w, x w • e w = x := by
    ext i
    simp [sum_apply, e, Pi.single_apply, ite_mul, mul_ite]
  have app := congrArg L id
  simp only [map_sum, map_smul, smul_eq_mul] at app
  simp only [sub_mul, sum_sub_distrib, ← Finset.mul_sum, mass]
  rw [← app, sum_congr rfl (fun w _ => mul_comm (L (e w)) (x w))]

/-- Validity just on affine combinations of the sampled slack vectors suffices.
A constant-one column ensures the separating coefficients have positive sum. -/
theorem signed_to_payment [Nonempty W]
    (A : I → W → ℝ) (nn : ∀ i w, 0 ≤ A i w) (one : ∃ i, A i = 1)
    (h : W → ℝ) (hn : ∀ w, 0 ≤ h w)
    (test : ∀ q : W → ℝ, ∑ w, q w = 1 →
      (∀ i, 0 ≤ ∑ w, q w * A i w) → 0 ≤ ∑ w, q w * h w) :
    h ∈ payment A := by
  by_cases hz : h = 0
  · exact ⟨fun _ => 0, fun _ => le_rfl, by simp [hz]⟩
  have pos := mass_pos hn hz
  suffices normalized h ∈ convexHull ℝ (Set.range fun i => normalized (A i)) by
    obtain ⟨c, hc, he⟩ := hull_pays A nn this
    refine ⟨fun i => mass h * c i, fun i => mul_nonneg pos.le (hc i), ?_⟩
    simp only [mul_smul, ← smul_sum, he, normalized, smul_inv_smul₀ pos.ne']
  by_contra outside
  obtain ⟨L, r, neg, good⟩ := geometric_hahn_banach_point_closed (convex_convexHull ℝ _)
    (Set.finite_range _).isClosed_convexHull outside
  obtain ⟨p, hp⟩ := vector_form L r
  have target : ∑ w, p w * h w < 0 := by
    rw [hp, sub_neg]
    unfold normalized at neg
    rw [map_smul, smul_eq_mul] at neg
    exact (inv_mul_lt_iff₀' pos).mp neg
  have strict : ∀ i, A i ≠ 0 → 0 < ∑ w, p w * A i w := by
    intro i hi
    have hh := good _ (subset_convexHull ℝ _ (Set.mem_range_self i))
    change r < L (normalized (A i)) at hh
    unfold normalized at hh
    rw [map_smul, smul_eq_mul] at hh
    rw [hp, sub_pos, mul_comm]
    exact (lt_inv_mul_iff₀ (mass_pos (nn i) hi)).mp hh
  have pm : 0 < ∑ w, p w := by
    obtain ⟨i, hi⟩ := one
    have hnz : A i ≠ 0 := by rw [hi]; exact one_ne_zero
    simpa [hi] using strict i hnz
  have unsigned : ∀ i, 0 ≤ ∑ w, p w * A i w := by
    intro i
    by_cases hi : A i = 0
    · simp [hi]
    exact (strict i hi).le
  have contradiction := test (fun w => (∑ t, p t)⁻¹ * p w)
    (by rw [← Finset.mul_sum, inv_mul_cancel₀ pm.ne'])
    (fun i => by
      simp only [mul_assoc, ← Finset.mul_sum]
      exact mul_nonneg (inv_nonneg.mpr pm.le) (unsigned i))
  simp only [mul_assoc, ← Finset.mul_sum] at contradiction
  exact not_lt_of_ge contradiction (mul_neg_of_pos_of_neg (inv_pos.mpr pm) target)

/-- The necessary direction permits unrestricted signed coefficients. -/
theorem payment_to_signed (A : I → W → ℝ) (h : W → ℝ) (paid : h ∈ payment A)
    (q : W → ℝ) (ok : ∀ i, 0 ≤ ∑ w, q w * A i w) :
    0 ≤ ∑ w, q w * h w := by
  obtain ⟨c, hc, rfl⟩ := paid
  simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  rw [sum_comm]
  apply sum_nonneg
  intro i _
  simp only [mul_left_comm _ (c i), ← Finset.mul_sum]
  exact mul_nonneg (hc i) (ok i)

variable {R Y : Type*} [Fintype R] [DecidableEq R]

/-- Extend one common family by one indicator for each exceptional row. -/
def extended (A : I → W → ℝ) : I ⊕ R → W ⊕ R → ℝ
  | .inl i, .inl w => A i w
  | .inr r, .inr s => if r = s then 1 else 0
  | _, _ => 0

theorem full_table [Nonempty W] (A : I → W → ℝ)
    (nn : ∀ i w, 0 ≤ A i w) (one : ∃ i, A i = 1)
    (h : W ⊕ R → Y → ℝ) (hn : ∀ w y, 0 ≤ h w y)
    (test : ∀ y, ∀ q : W → ℝ, ∑ w, q w = 1 →
      (∀ i, 0 ≤ ∑ w, q w * A i w) → 0 ≤ ∑ w, q w * h (.inl w) y) :
    (∀ i x, 0 ≤ extended (R := R) A i x) ∧
    ∃ c : I ⊕ R → Y → ℝ, (∀ i y, 0 ≤ c i y) ∧
      ∀ x y, ∑ i, extended A i x * c i y = h x y := by
  constructor
  · rintro (i|r) (w|s) <;> simp [extended, nn]
    split <;> simp
  have pay : ∀ y, ∃ c : I → ℝ, (∀ i, 0 ≤ c i) ∧
      (∑ i, c i • A i) = fun w => h (.inl w) y :=
    fun y => signed_to_payment A nn one _ (fun w => hn (.inl w) y) (test y)
  choose c hc he using pay
  refine ⟨Sum.elim (fun i y => c y i) (fun r y => h (.inr r) y), ?_, ?_⟩
  · rintro (i|r) y
    · exact hc y i
    · exact hn (.inr r) y
  · rintro (w|r) y
    · have hv := congrFun (he y) w
      simpa [Fintype.sum_sum_type, extended, sum_apply, mul_comm] using hv
    · simp [Fintype.sum_sum_type, extended, ite_mul]

#print axioms signed_to_payment
#print axioms payment_to_signed
#print axioms full_table
end RowReview
end
