import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A direct finite proof of (6), without permutations. Z is the zero set
of the index bits. In the reciprocal step the high-bit value is paid
everywhere and the nonnegative difference is paid just on a zero bit. -/
namespace JointMasks
open Finset
noncomputable section
variable {J I : Type*} [Fintype J] [DecidableEq J]

def test (U Z : Finset J) : ℝ := if U ⊆ Z then 1 else 0

def Shared (f : Finset J → ℝ) : Prop :=
  ∃ c : Finset J → ℝ, (∀ u, 0 ≤ c u) ∧ ∀ Z, f Z = ∑ u, c u * test u Z

theorem Shared.collect {f : Finset J → ℝ} (hf : Shared f) :
    ∃ c : Finset J → ℝ, (∀ u, 0 ≤ c u) ∧
      (∀ Z, f Z = ∑ u, c u * test u Z) ∧ ∑ u, c u = f univ := by
  obtain ⟨c, h, he⟩ := hf
  exact ⟨c, h, he, by rw [he]; simp [test]⟩

theorem single (u : Finset J) (a : ℝ) (ha : 0 ≤ a) :
    Shared (fun Z => a * test u Z) := by
  refine ⟨fun v => if u = v then a else 0, fun v => ?_, fun Z => ?_⟩
  · by_cases hv : u = v <;> simp [hv, ha]
  · simp

theorem constant (a : ℝ) (ha : 0 ≤ a) : Shared (fun _ : Finset J => a) := by
  simpa [test] using (single (∅ : Finset J) a ha)

theorem Shared.add {f g : Finset J → ℝ} (hf : Shared f) (hg : Shared g) :
    Shared (fun Z => f Z + g Z) := by
  obtain ⟨c, hc, ec⟩ := hf
  obtain ⟨d, hd, ed⟩ := hg
  exact ⟨fun u => c u + d u, fun u => add_nonneg (hc u) (hd u),
    fun Z => by simp [add_mul, sum_add_distrib, ec, ed]⟩

omit [Fintype J] in
theorem union_test (u v Z : Finset J) : test (u ∪ v) Z = test u Z * test v Z := by
  simp only [test, union_subset_iff]
  split_ifs <;> simp_all

theorem Shared.mul {f g : Finset J → ℝ} (hf : Shared f) (hg : Shared g) :
    Shared (fun Z => f Z * g Z) := by
  obtain ⟨c, hc, ec⟩ := hf
  obtain ⟨d, hd, ed⟩ := hg
  refine ⟨fun w => ∑ u, ∑ v, if u ∪ v = w then c u * d v else 0, ?_, ?_⟩
  · intro w
    refine sum_nonneg fun u _ => sum_nonneg fun v _ => ?_
    split
    · exact mul_nonneg (hc u) (hd v)
    · exact le_rfl
  · intro Z
    simp only [ec, ed, sum_mul, mul_sum]
    conv_lhs => rw [sum_comm]
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun u _ => ?_
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun v _ => ?_
    simp [union_test]
    ring

theorem sharedSum (s : Finset I) (f : I → Finset J → ℝ) (h : ∀ i, Shared (f i)) :
    Shared (fun Z => ∑ i ∈ s, f i Z) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using (constant (J := J) 0 le_rfl)
  | @insert i s hi ih => simp_rw [sum_insert hi]; exact (h i).add ih

theorem sharedProd (s : Finset I) (f : I → Finset J → ℝ) (h : ∀ i, Shared (f i)) :
    Shared (fun Z => ∏ i ∈ s, f i Z) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using (constant (J := J) 1 zero_le_one)
  | @insert i s hi ih => simp_rw [prod_insert hi]; exact (h i).mul ih

def inc (w : J → ℝ) (s Z : Finset J) : ℝ :=
  ∑ i ∈ s, if i ∈ Z then 0 else w i

theorem reciprocal (w : J → ℝ) (hw : ∀ i, 0 ≤ w i) (s : Finset J)
    (d : ℝ) (hd : 0 < d) : Shared (fun Z => 1 / (d + inc w s Z)) := by
  induction s using Finset.induction_on generalizing d with
  | empty => simpa [inc] using (constant (J := J) (1/d) (by positivity))
  | @insert i s hi ih =>
    have hdw := add_pos_of_pos_of_nonneg hd (hw i)
    have low := ih d hd
    have high := ih (d + w i) hdw
    have h := high.add (((single {i} (w i) (hw i)).mul low).mul high)
    refine Eq.mp (congrArg Shared ?_) h
    funext Z
    have hn : 0 ≤ inc w s Z := by
      refine sum_nonneg fun j _ => ?_
      split
      · exact le_rfl
      · exact hw j
    have h1 := add_pos_of_pos_of_nonneg hd hn
    have h2 := add_pos_of_pos_of_nonneg hdw hn
    have step : inc w (insert i s) Z = (if i ∈ Z then 0 else w i) + inc w s Z :=
      sum_insert hi
    by_cases hz : i ∈ Z
    · simp only [step, test, singleton_subset_iff, hz, if_true, zero_add, mul_one]
      field_simp
      ring
    · simp [step, test, hz, add_assoc]

/-- Choose terms of a given degree a. All masks together cost exactly the
value of that symmetric sum at the all-zero index. -/
theorem elementary (w : J → ℝ) (hw : ∀ i, 0 ≤ w i)
    (d : I → ℝ) (hd : ∀ i, 0 < d i) (s : Finset I) (a : ℕ) :
    ∃ c : Finset J → ℝ, (∀ u, 0 ≤ c u) ∧
      (∀ Z, (∑ t ∈ s.powersetCard a, ∏ i ∈ t, 1 / (d i + inc w univ Z)) =
        ∑ u, c u * test u Z) ∧
      ∑ u, c u = ∑ t ∈ s.powersetCard a, ∏ i ∈ t, 1 / d i := by
  have h := sharedSum (s.powersetCard a)
    (fun t Z => ∏ i ∈ t, 1 / (d i + inc w univ Z))
    (fun t => sharedProd t (fun i Z => 1 / (d i + inc w univ Z))
      (fun i => reciprocal w hw univ (d i) (hd i)))
  simpa [inc] using h.collect

#print axioms Shared.mul
#print axioms reciprocal
#print axioms elementary
end
end JointMasks
