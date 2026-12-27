import Envelope

namespace LocalSum
open Finset
variable {X I : Type} [DecidableEq X]

noncomputable section
variable (s : Finset I) (S : I → Finset X) (w : I → ℝ) (f : I → Score X)

def mass (W : Finset X) : ℝ := ∑ e ∈ s, w e * f e (W ∩ S e)

theorem portion (d : I → ℝ) (W : Finset X) :
    mass s S w f W =
      mass s S d f W + mass (s.filter (fun e => d e ≠ w e)) S (fun e => w e - d e) f W := by
  unfold mass
  rw [sum_filter, ← sum_add_distrib]
  apply sum_congr rfl
  intro e _
  by_cases same : d e = w e
  · simp [same]
  rw [if_pos same, sub_mul, add_sub_cancel]

variable (A : Finset X)

def group (i H W : Finset X) : ℝ :=
  ∑ e ∈ s with S e ∩ A = i, w e * f e (H ∪ (W ∩ (S e \ A)))

/-- Use s for the residual indices and w for their residual masses.
    The grouping identity also works with irrelevant inputs in S e. -/
theorem partition (W : Finset X) :
    mass s S w f W =
      ∑ i ∈ s.image (fun e => S e ∩ A), group s S w f A i (W ∩ i) W := by
  have maps : ∀ e ∈ s, S e ∩ A ∈ s.image (fun j => S j ∩ A) :=
    fun e he => mem_image_of_mem (fun j => S j ∩ A) he
  unfold mass group
  rw [← sum_fiberwise_of_maps_to (g := fun e => S e ∩ A) maps]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro e he
  have same : W ∩ S e = W ∩ i ∪ W ∩ (S e \ A) := by
    rw [← (mem_filter.mp he).2]
    ext v
    by_cases h : v ∈ A <;> simp [h]
  rw [same]

theorem group_inc (pos : ∀ e ∈ s, 0 ≤ w e) (inc : ∀ e ∈ s, Monotone (f e))
    (i H K W N : Finset X) (ah : H ⊆ K) (sub : W ⊆ N) :
    group s S w f A i H W ≤ group s S w f A i K N := by
  apply sum_le_sum
  intro e he
  have mem := (mem_filter.mp he).1
  apply mul_le_mul_of_nonneg_left _ (pos e mem)
  apply inc e mem
  intro v hv
  rcases mem_union.mp hv with h | h
  · exact mem_union.mpr (.inl (ah h))
  · obtain ⟨hit,out⟩ := mem_inter.mp h
    exact mem_union.mpr (.inr (mem_inter.mpr ⟨sub hit,out⟩))

/-- For the fixed scale take all assignment bits high in one residual. -/
theorem force (pos : ∀ e ∈ s, 0 ≤ w e) (inc : ∀ e ∈ s, Monotone (f e))
    (W : Finset X) :
    mass s S w f W ≤ mass s S w f (W ∪ A) ∧
      (A ⊆ W → mass s S w f W = mass s S w f (W ∪ A)) := by
  constructor
  · apply sum_le_sum
    intro e he
    apply mul_le_mul_of_nonneg_left _ (pos e he)
    apply inc e he
    intro v hv
    obtain ⟨hit,inS⟩ := mem_inter.mp hv
    exact mem_inter.mpr ⟨mem_union.mpr (.inl hit),inS⟩
  · intro h
    rw [union_eq_left.mpr h]

#print axioms portion
#print axioms partition
#print axioms group_inc
#print axioms force
end
end LocalSum
