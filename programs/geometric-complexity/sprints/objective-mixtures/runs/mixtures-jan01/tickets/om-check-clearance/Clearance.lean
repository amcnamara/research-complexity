import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Topology.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace ClearanceReview
open Finset

section Winner
variable {X I : Type*} [TopologicalSpace X]

private theorem open_piece (F : I → Set X) (closed : ∀ i, IsClosed (F i))
    (s : Finset I) (U : Set X) (op : IsOpen U) (ne : U.Nonempty)
    (cover : ∀ y ∈ U, ∃ i ∈ s, y ∈ F i) :
    ∃ i ∈ s, ∃ V : Set X, IsOpen V ∧ V.Nonempty ∧ V ⊆ F i := by
  classical
  induction s using Finset.induction_on generalizing U with
  | empty =>
    obtain ⟨x, hx⟩ := ne
    obtain ⟨i, hi, _⟩ := cover x hx
    simp at hi
  | @insert i s _ ih =>
    by_cases sub : U ⊆ F i
    · exact ⟨i, mem_insert_self _ _, U, op, ne, sub⟩
    obtain ⟨y, hy, hyi⟩ := Set.not_subset.mp sub
    have smaller : ∀ z ∈ U \ F i, ∃ j ∈ s, z ∈ F j := by
      intro z hz
      obtain ⟨j, hj, he⟩ := cover z hz.1
      rcases mem_insert.mp hj with h | h
      · exact (hz.2 (h ▸ he)).elim
      · exact ⟨j, h, he⟩
    obtain ⟨j, hj, witness⟩ := ih _ (op.sdiff (closed i)) ⟨y, hy, hyi⟩ smaller
    exact ⟨j, mem_insert_of_mem hj, witness⟩

/-- A boundary point is covered by some closed cell containing an open set.
No uniqueness of a maximizer at the point is required. -/
theorem winner [Fintype I] (F : I → Set X) (closed : ∀ i, IsClosed (F i))
    (cover : ∀ y, ∃ i, y ∈ F i) (x : X) :
    ∃ i, x ∈ F i ∧ ∃ V : Set X, IsOpen V ∧ V.Nonempty ∧ V ⊆ F i := by
  classical
  let drop := univ.filter fun i => x ∉ F i
  let U := (⋃ i ∈ drop, F i)ᶜ
  have op : IsOpen U := (isClosed_biUnion_finset (s := drop)
    (f := F) (fun i _ => closed i)).isOpen_compl
  have ne : U.Nonempty := by
    refine ⟨x, fun hx => ?_⟩
    obtain ⟨i, hi, h⟩ := Set.mem_iUnion₂.mp hx
    exact (mem_filter.mp hi).2 h
  let keep := univ.filter fun i => x ∈ F i
  have restricted : ∀ y ∈ U, ∃ i ∈ keep, y ∈ F i := by
    intro y hy
    obtain ⟨i, hi⟩ := cover y
    refine ⟨i, mem_filter.mpr ⟨mem_univ _, ?_⟩, hi⟩
    by_contra hx
    have hd : i ∈ drop := mem_filter.mpr ⟨mem_univ _, hx⟩
    exact hy (Set.mem_iUnion₂.mpr ⟨i, hd, hi⟩)
  obtain ⟨i, hi, v⟩ := open_piece F closed keep U op ne restricted
  exact ⟨i, (mem_filter.mp hi).2, v⟩

end Winner

/-- For the shared slot tables, one inequality for each possible input tuple
forces its prescribed output when the input indicators are integral. -/
theorem table {I J : Type*} [Fintype I] [Fintype J] (D : I → Type*)
    (flag : ∀ i, D i → ℝ) (out : J → ℝ) (f : (∀ i, D i) → J)
    (pos : ∀ j, 0 ≤ out j) (total : ∑ j, out j = 1)
    (rule : ∀ t, 1 ≤ out (f t) + ∑ i, (1 - flag i (t i)))
    (t : ∀ i, D i) (ht : ∀ i, flag i (t i) = 1) :
    out (f t) = 1 ∧ ∀ j, j ≠ f t → out j = 0 := by
  classical
  have hlow : 1 ≤ out (f t) := by simpa [ht] using rule t
  have hup := (single_le_sum (f := out) (fun j _ => pos j) (mem_univ (f t))).trans total.le
  have h := le_antisymm hup hlow
  refine ⟨h, fun j hj => ?_⟩
  have hsum := sum_erase_add univ out (mem_univ (f t))
  rw [total, h] at hsum
  have hz : ∑ i ∈ univ.erase (f t), out i = 0 := by linarith
  exact (sum_eq_zero_iff_of_nonneg (fun i _ => pos i)).mp hz j
    (mem_erase.mpr ⟨hj, mem_univ j⟩)

/-- Residual words and one removable block per remaining word suffice. -/
theorem deletion {I : Type*} (F : Finset I → ℝ) (small : Finset I → Prop)
    (checked : ∀ S, small S → 0 ≤ F S)
    (step : ∀ S, ¬small S → ∃ T, T ⊂ S ∧ F T ≤ F S) (S : Finset I) :
    0 ≤ F S := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases h : small S
    · exact checked S h
    obtain ⟨T, sub, le⟩ := step S h
    exact (ih T sub).trans le

/-- A binomial bound including the endpoint. The weights are 4^(-i)
with denominators cleared. -/
theorem weighted (m N : ℕ) (hm : m ≤ N) :
    (∑ i ∈ range (m+1), N.choose i) * 4^N ≤ 4^m * 5^N := by
  have full : (5:ℕ)^N = ∑ i ∈ range (N+1), 4^(N-i)*N.choose i := by
    simpa using (add_pow (1:ℕ) 4 N)
  rw [sum_mul, full, mul_sum]
  refine le_trans (b := ∑ i ∈ range (m+1), 4^m * (4^(N-i)*N.choose i)) ?_
    (sum_le_sum_of_subset_of_nonneg (range_mono (by omega)) (by intros; omega))
  refine sum_le_sum fun i hi => ?_
  have h := mem_range.mp hi
  rw [← mul_assoc, ← pow_add, mul_comm (N.choose i)]
  exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (by omega))

theorem slot_bound (m N : ℕ) (h : 8*m ≤ N) :
    (∑ i ∈ range (m+1), N.choose i)^12 ≤ 2^(7*N) := by
  have h₀ := Nat.pow_le_pow_left (weighted m N (by omega)) 12
  rw [mul_pow, mul_pow] at h₀
  have h₁ : (4^m)^12 ≤ (2^3)^N := by
    rw [show (4:ℕ) = 2^2 by decide, ← pow_mul, ← pow_mul, ← pow_mul]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have h₂ : (5^N)^12 ≤ (2^28)^N := by
    rw [← pow_mul, Nat.mul_comm N, pow_mul]
    exact Nat.pow_le_pow_left (by decide) N
  apply Nat.le_of_mul_le_mul_right _ (show 0 < (4^N)^12 by positivity)
  refine h₀.trans ((Nat.mul_le_mul h₁ h₂).trans ?_)
  rw [← mul_pow, ← pow_mul 4, Nat.mul_comm N, pow_mul 4 12, pow_mul 2 7, ← mul_pow]
  exact Nat.pow_le_pow_left (by decide) N

/-- Index by (retained point, facet, enabled test) for the small shifts,
then by (output vertex, facet, word) for the final common scale. -/
theorem common_scale {I : Type*} [Fintype I] (slack movement : I → ℝ)
    (nonneg : ∀ i, 0 ≤ slack i)
    (contact : ∀ i, slack i = 0 → 0 ≤ movement i) :
    ∃ g : ℝ, 1 ≤ g ∧ ∀ i, 0 ≤ g * slack i + movement i := by
  let cost (i : I) := |movement i| / slack i
  have hn (i : I) (_ : i ∈ univ) : 0 ≤ cost i :=
    div_nonneg (abs_nonneg _) (nonneg i)
  have total := sum_nonneg hn
  refine ⟨1 + ∑ i, cost i, by linarith, fun i => ?_⟩
  rcases (nonneg i).eq_or_lt with hz|hp
  · simpa [← hz] using contact i hz.symm
  have h : cost i ≤ ∑ j, cost j := single_le_sum hn (mem_univ i)
  have h₁ : |movement i| ≤ (∑ j, cost j) * slack i := (div_le_iff₀ hp).mp h
  linarith [neg_le_abs (movement i)]

#print axioms winner
#print axioms table
#print axioms deletion
#print axioms weighted
#print axioms slot_bound
#print axioms common_scale

end ClearanceReview
