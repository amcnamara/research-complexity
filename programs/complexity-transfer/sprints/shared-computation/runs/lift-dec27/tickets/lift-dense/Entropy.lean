import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A finite component partition: charge its entropy by the fraction
of distinct pairs with different names on each coordinate line. -/
namespace DenseEntropy

open Finset Real
open scoped Classical
noncomputable section

theorem chord {b j : ℝ} (hb : 1 < b) (hj : 1 ≤ j) (hle : j ≤ b) :
    log b - log j ≤ (b - j) / (b - 1) * log b := by
  let a := (b - j) / (b - 1)
  let c := (j - 1) / (b - 1)
  have hd := sub_pos.mpr hb
  have ha : 0 ≤ a := div_nonneg (sub_nonneg.mpr hle) hd.le
  have hc : 0 ≤ c := div_nonneg (sub_nonneg.mpr hj) hd.le
  have hs : a + c = 1 := by
    unfold a c
    rw [← add_div, div_eq_iff hd.ne']
    ring
  have avg : a * 1 + c * b = j := by
    unfold a c
    field_simp
    ring
  have h := strictConcaveOn_log_Ioi.concaveOn.2 (zero_lt_one' ℝ)
    (zero_lt_one.trans hb) ha hc hs
  simp only [smul_eq_mul, avg, log_one, mul_zero, zero_add] at h
  change log b - log j ≤ a * log b
  rw [show a = 1 - c by linarith]
  nlinarith

variable {Ω I A J : Type*} [Fintype Ω] [Fintype I] (row : Ω → I → A) (name : Ω → J)

/-- The component of x intersected with its S-coordinate slice. -/
def block (S : Finset I) (x : Ω) : Finset Ω :=
  univ.filter fun y => name y = name x ∧ ∀ i ∉ S, row y i = row x i

theorem mem {S : Finset I} {x y : Ω} :
    y ∈ block row name S x ↔ name y = name x ∧ ∀ i ∉ S, row y i = row x i := by
  simp [block]

theorem size (S : Finset I) (x : Ω) :
    1 ≤ ((block row name S x).card : ℝ) := by
  have self : x ∈ block row name S x := (mem _ _).mpr ⟨rfl, fun _ _ => rfl⟩
  have h : 1 ≤ (block row name S x).card := card_pos.mpr ⟨x, self⟩
  exact_mod_cast h

theorem symm {S : Finset I} {x y : Ω} (h : y ∈ block row name S x) :
    x ∈ block row name S y := by
  obtain ⟨h₁, h₂⟩ := (mem _ _).mp h
  exact (mem _ _).mpr ⟨h₁.symm, fun i hi => (h₂ i hi).symm⟩

theorem center {S U : Finset I} {x y : Ω} (h : y ∈ block row name S x) (sub : S ⊆ U) :
    block row name U y = block row name U x := by
  obtain ⟨h₁, h₂⟩ := (mem _ _).mp h
  ext z
  have same : ∀ i ∉ U, row y i = row x i := fun i hi => h₂ i (fun hin => hi (sub hin))
  rw [mem, mem, h₁]
  exact and_congr_right fun _ => ⟨fun g i hi => (g i hi).trans (same i hi),
    fun g i hi => (g i hi).trans (same i hi).symm⟩

theorem count (inj : Function.Injective row) {S T : Finset I} (dis : Disjoint S T)
    (y : Ω) :
    ∑ x ∈ block row name S y, (block row name T x).card ≤
      (block row name (S ∪ T) y).card := by
  have dp : (block row name S y : Set Ω).PairwiseDisjoint (block row name T) := by
    intro x hx z hz neq
    apply Finset.disjoint_left.mpr
    intro w h₁ h₂
    apply neq
    apply inj
    funext i
    by_cases hi : i ∈ S
    · have out : i ∉ T := fun hit => disjoint_left.mp dis hi hit
      exact (((mem _ _).mp h₁).2 i out).symm.trans (((mem _ _).mp h₂).2 i out)
    · exact (((mem _ _).mp hx).2 i hi).trans (((mem _ _).mp hz).2 i hi).symm
  rw [← card_biUnion dp]
  apply card_le_card
  intro w hw
  obtain ⟨x, hx, h⟩ := mem_biUnion.mp hw
  obtain ⟨h₁, h₂⟩ := (mem _ _).mp hx
  obtain ⟨h₃, h₄⟩ := (mem _ _).mp h
  exact (mem _ _).mpr ⟨h₃.trans h₁, fun i hi =>
    (h₄ i (fun hit => hi (mem_union_right S hit))).trans
      (h₂ i (fun his => hi (mem_union_left T his)))⟩

def wt (S : Finset I) (x : Ω) : ℝ := (block row name S x).card

theorem positive (S : Finset I) (x : Ω) : 0 < wt row name S x :=
  zero_lt_one.trans_le (size _ _ _ _)

theorem ratios (inj : Function.Injective row) {S T : Finset I} (dis : Disjoint S T) :
    ∑ x, wt row name S x * wt row name T x / wt row name (S ∪ T) x ≤
      ∑ _x : Ω, (1 : ℝ) := by
  let f (x : Ω) := wt row name T x / wt row name (S ∪ T) x
  have univ_filter_mem (s : Finset Ω) : univ.filter (fun x => x ∈ s) = s := by
    ext
    simp
  calc
    _ = ∑ x, ∑ y : Ω, if y ∈ block row name S x then f x else 0 := by
      apply sum_congr rfl
      intro x _
      rw [← sum_filter, univ_filter_mem, sum_const, nsmul_eq_mul]
      exact (mul_div_assoc _ _ _)
    _ = ∑ y, ∑ x ∈ block row name S y, wt row name T x / wt row name (S ∪ T) y := by
      rw [sum_comm]
      apply sum_congr rfl
      intro y _
      conv_rhs => rw [← univ_filter_mem (block row name S y), sum_filter]
      apply sum_congr rfl
      intro x _
      by_cases h : y ∈ block row name S x
      · rw [if_pos h, if_pos (symm _ _ h)]
        unfold f wt
        rw [center row name h subset_union_left]
      · rw [if_neg h, if_neg (fun e => h (symm _ _ e))]
    _ ≤ _ := by
      apply sum_le_sum
      intro y _
      simp_rw [div_eq_mul_inv]
      rw [← sum_mul, ← div_eq_mul_inv, div_le_one (positive _ _ _ _)]
      unfold wt
      exact_mod_cast count row name inj dis y

def mass (S : Finset I) := ∑ x, log (wt row name S x)

theorem joint (inj : Function.Injective row) {S T : Finset I} (dis : Disjoint S T) :
    mass row name S + mass row name T ≤ mass row name (S ∪ T) := by
  have h := ratios row name inj dis
  unfold mass
  rw [← sub_nonpos, ← sum_add_distrib, ← sum_sub_distrib]
  refine le_trans ?_ (sub_nonpos.mpr h)
  rw [← sum_sub_distrib]
  apply sum_le_sum
  intro x _
  have p := positive row name S x
  have q := positive row name T x
  have r := positive row name (S ∪ T) x
  rw [← log_mul p.ne' q.ne', ← log_div (mul_pos p q).ne' r.ne']
  exact log_le_sub_one_of_pos (div_pos (mul_pos p q) r)

theorem gather (inj : Function.Injective row) (S : Finset I) :
    ∑ i ∈ S, mass row name {i} ≤ mass row name S := by
  induction S using Finset.induction_on with
  | empty =>
    rw [sum_empty]
    exact sum_nonneg (fun x _ => log_nonneg (size row name _ x))
  | @insert i S hi ih =>
    rw [sum_insert hi, show insert i S = {i} ∪ S by ext; simp]
    exact le_trans (add_le_add le_rfl ih)
      (joint row name inj (disjoint_singleton_left.mpr hi))

/-- On the full product of coordinate sets of sizes b, wt univ x
is the size of the name class. For each i, b i - wt {i} x counts
other names in the i-line, bounded by the number of long edits. -/
theorem bound (inj : Function.Injective row) (b : I → ℝ) (hb : ∀ i, 1 < b i)
    (fit : ∀ i x, wt row name {i} x ≤ b i) :
    ∑ x, ((∑ i, log (b i)) - log (wt row name univ x)) ≤
      ∑ i, ∑ x, (b i - wt row name {i} x) / (b i - 1) * log (b i) := by
  calc
    _ ≤ ∑ i, ∑ x, (log (b i) - log (wt row name {i} x)) := by
      rw [sum_sub_distrib, sum_comm]
      simp_rw [sum_sub_distrib]
      apply sub_le_sub_left
      exact gather row name inj univ
    _ ≤ _ := sum_le_sum fun i _ => sum_le_sum fun x _ =>
      chord (hb i) (size row name _ _) (fit i x)

#print axioms chord
#print axioms joint
#print axioms bound

end
end DenseEntropy
