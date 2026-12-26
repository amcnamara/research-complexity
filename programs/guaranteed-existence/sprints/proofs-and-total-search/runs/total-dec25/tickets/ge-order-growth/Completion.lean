import Mathlib.LinearAlgebra.Lagrange

/-! One step of simultaneous line completion on ordered tuples.
X indexes retained tuples and Y indexes the last rank.
I indexes the required last-line test functions. J indexes earlier
line constraints, including those specifying the other retained coordinates. -/
namespace OrderedRank
open Finset

variable {X Y I J : Type*} [Fintype X] [Fintype Y]

/-- Transpose the two contractions, without any positivity assumptions. -/
theorem commute (h : X → ℚ) (v : X → Y → ℚ) (e : Y → ℚ) :
    ∑ x, h x * (∑ y, v x y * e y) =
    ∑ y, (∑ x, h x * v x y) * e y := by
  simp only [mul_sum, sum_mul, mul_assoc]
  rw [sum_comm]

/-- The input u gives any allowed last-line realizations. The input p gives
the earlier solution assembled from slices. Double contraction is the only
compatibility required of these inputs. Interpolation coefficients L vanish
off B and reproduce test functions. They are cardinal on B. -/
theorem complete (allow : X → Y → Prop) (B : Set Y)
    (nest : ∀ x, (∀ y ∈ B, allow x y) ∨ (∀ y, allow x y → y ∈ B))
    (e : Y → I → ℚ) (L : Y → Y → ℚ)
    (off : ∀ y, y ∉ B → ∀ z, L y z = 0)
    (cardinal : ∀ y z, z ∈ B → z ≠ y → L y z = 0)
    (reproduce : ∀ z i, ∑ y, L y z * e y i = e z i)
    (test : ∀ y, ∃ i, ∀ z, L y z = e z i)
    (h : J → X → ℚ) (p u : X → Y → ℚ)
    (supported : ∀ x y, ¬allow x y → p x y = 0 ∧ u x y = 0)
    (pairwise : ∀ j i, ∑ x, h j x * (∑ z, u x z * e z i) =
      ∑ z, (∑ x, h j x * p x z) * e z i) :
    ∃ w : X → Y → ℚ, (∀ x y, ¬allow x y → w x y = 0) ∧
      (∀ j y, ∑ x, h j x * w x y = ∑ x, h j x * p x y) ∧
      (∀ x i, ∑ y, w x y * e y i = ∑ y, u x y * e y i) := by
  let v (x : X) (z : Y) := u x z - p x z
  let delta (x : X) (y : Y) := ∑ z, v x z * L y z
  have zero (j : J) (i : I) : ∑ x, h j x * (∑ z, v x z * e z i) = 0 := by
    simp only [v, sub_mul, sum_sub_distrib, mul_sub]
    rw [pairwise, commute (h j) p (fun z => e z i), sub_self]
  refine ⟨fun x y => p x y + delta x y, ?_, ?_, ?_⟩
  · intro x y hy
    change p x y + delta x y = 0
    rw [(supported x y hy).1, zero_add]
    apply sum_eq_zero
    intro z _
    by_cases hz : allow x z
    · by_cases hb : y ∈ B
      · have hzb : z ∈ B := by
          rcases nest x with a | a
          · exact (hy (a y hb)).elim
          · exact a z hz
        have hne : z ≠ y := fun he => hy (he ▸ hz)
        rw [cardinal y z hzb hne, mul_zero]
      · rw [off y hb, mul_zero]
    · obtain ⟨hp, hu⟩ := supported x z hz
      simp [v, hp, hu]
  · intro j y
    obtain ⟨i, hi⟩ := test y
    simp only [mul_add, sum_add_distrib, delta, hi, zero j i, add_zero]
  · intro x i
    have eq : ∑ y, delta x y * e y i = ∑ z, v x z * e z i := by
      simp only [delta, sum_mul, mul_assoc]
      rw [sum_comm]
      exact sum_congr rfl fun z _ => by rw [← mul_sum, reproduce]
    simp only [add_mul, sum_add_distrib]
    rw [eq]
    simp only [v, sub_mul, sum_sub_distrib, add_sub_cancel]

open Polynomial

/-- Specialization to all polynomials of degree below b. The shorter case
where the stencil exhausts Y requires reproduction only at its own nodes. -/
theorem polynomialStep [DecidableEq Y] (b : ℕ) (node : Y → ℚ) (B : Finset Y)
    (nodes : Set.InjOn node B) (len : B.card ≤ b) (full : B.card = b ∨ B = univ)
    (allow : X → Y → Prop)
    (nest : ∀ x, (∀ y ∈ B, allow x y) ∨ (∀ y, allow x y → y ∈ B))
    (h : J → X → ℚ) (p u : X → Y → ℚ)
    (supported : ∀ x y, ¬allow x y → p x y = 0 ∧ u x y = 0)
    (pairwise : ∀ j (f : ℚ[X]), f.degree < b →
      ∑ x, h j x * (∑ z, u x z * f.eval (node z)) =
      ∑ z, (∑ x, h j x * p x z) * f.eval (node z)) :
    ∃ w : X → Y → ℚ, (∀ x y, ¬allow x y → w x y = 0) ∧
      (∀ j y, ∑ x, h j x * w x y = ∑ x, h j x * p x y) ∧
      (∀ (f : ℚ[X]), f.degree < b →
        ∀ x, ∑ y, w x y * f.eval (node y) = ∑ y, u x y * f.eval (node y)) := by
  let I := { f : ℚ[X] // f.degree < b }
  let e (z : Y) (f : I) := f.val.eval (node z)
  let L (y z : Y) := if y ∈ B then (Lagrange.basis B node y).eval (node z) else 0
  have off (y : Y) (hy : y ∉ (B : Set Y)) (z : Y) : L y z = 0 :=
    if_neg (show y ∉ B from hy)
  have cardinal (y z : Y) (hz : z ∈ (B : Set Y)) (hne : z ≠ y) : L y z = 0 := by
    by_cases hy : y ∈ B
    · rw [show L y z = _ from if_pos hy, Lagrange.eval_basis_of_ne hne.symm hz]
    · exact off y hy z
  have rep (z : Y) (f : I) : ∑ y, L y z * e y f = e z f := by
    have atZ : (Lagrange.interpolate B node (fun y => e y f)).eval (node z) = e z f := by
      rcases full with hf | hf
      · have hd : f.val.degree < B.card := by simpa only [hf] using f.property
        exact congrArg (eval (node z)) (Lagrange.eq_interpolate nodes hd).symm
      · exact Lagrange.eval_interpolate_at_node _ nodes (hf ▸ mem_univ z)
    rw [Lagrange.interpolate_apply, eval_finset_sum] at atZ
    simp only [L, ite_mul, zero_mul, ← sum_filter, filter_mem_eq_inter]
    rw [univ_inter]
    refine Eq.trans (sum_congr rfl fun y _ => ?_) atZ
    rw [eval_mul, eval_C, mul_comm]
  have test (y : Y) : ∃ i : I, ∀ z, L y z = e z i := by
    by_cases hy : y ∈ B
    · have hp : 0 < B.card := card_pos.mpr ⟨y, hy⟩
      have hd : (Lagrange.basis B node y).degree < b := by
        rw [Lagrange.degree_basis nodes hy, Nat.cast_withBot, Nat.cast_withBot,
          WithBot.coe_lt_coe]
        omega
      exact ⟨⟨_, hd⟩, fun _ => if_pos hy⟩
    · refine ⟨⟨0, by rw [degree_zero, Nat.cast_withBot]; exact WithBot.bot_lt_coe _⟩, fun z => ?_⟩
      simp [L, hy, e]
  obtain ⟨w, a, c, d⟩ := complete allow (B : Set Y) nest e L off cardinal rep test h p u
    supported (fun j f => pairwise j f.val f.property)
  exact ⟨w, a, c, fun f hf x => d x ⟨f, hf⟩⟩

#print axioms commute
#print axioms complete
#print axioms polynomialStep
end OrderedRank
